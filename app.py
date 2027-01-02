import os
import streamlit as st
from database import db
from services import storage_service, content_service, translation_service, export_service, llm, insights, timing, transcription_service
from utils.helpers import video_id
from ui import theme, chat_page, output

APP = "TubeMind"
st.set_page_config(page_title=f"{APP}: YouTube content studio", layout="wide", page_icon="▶️")
try:
    LOGIN = "auth" in st.secrets
except FileNotFoundError:
    LOGIN = False
if LOGIN and not st.user.is_logged_in:
    st.title(APP)
    st.write("Sign in to see your own projects and chats.")
    st.button("Sign in with Google", type="primary", on_click=st.login)
    st.stop()
if st.session_state.get("owner", db.user_id()) != db.user_id():
    st.session_state.clear()
st.session_state.owner = db.user_id()
if os.getenv("APP_PASSWORD") and not st.session_state.get("ok"):
    if st.text_input("App password", type="password") != os.getenv("APP_PASSWORD"):
        st.stop()
    st.session_state.ok = True
    st.rerun()
theme.apply()
LABEL = lambda k: k.replace("_", " ").capitalize()
pid = st.session_state.get("pid")
project = db.load(pid) if pid else None
name = (project["title"] or project["video_id"]) if project else "New project"

def current():
    if not project:
        st.info("Paste a YouTube link first.")
        st.page_link(HOME, label="Go to new project", icon="➕")
        st.stop()
    return project

def process(pid):
    if not llm.ready():
        st.error(f"Add your {llm.provider()} API key in Settings first.")
        return
    bar = st.progress(0.0)
    try:
        storage_service.run(pid, lambda f, t: bar.progress(f, text=t))
    except Exception as e:
        st.error(f"Stopped: {e} Finished steps are saved. Check Settings, then select Continue processing.")
        return
    st.rerun()

def home():
    if not project:
        st.write("Paste one YouTube link to get a transcript, chat, posts, Hindi translation and downloads.")
        with st.form("new"):
            url = st.text_input("YouTube video link", placeholder="https://youtu.be/...")
            go = st.form_submit_button("Create project", type="primary")
        st.caption("Only process videos you own or have permission to reuse.")
        if go:
            vid = video_id(url)
            if not vid:
                st.error("Enter a valid YouTube video link.")
            elif not llm.ready():
                st.error(f"Add your {llm.provider()} API key in Settings first.")
            else:
                st.session_state.pid = db.get_or_create(vid)
                process(st.session_state.pid)
        return
    st.video(f"https://www.youtube.com/watch?v={project['video_id']}", width=640)
    done = [("Transcript", "transcript"), ("Content", "assets"), ("Hindi", "hindi")]
    for col, (label, key) in zip(st.columns(3), done):
        col.metric(label, "Ready" if project.get(key) else "Pending")
    if not all(project.get(k) for _, k in done) and st.button("Continue processing", type="primary"):
        process(project["id"])
    for page in PAGES[1:6]:
        st.page_link(page)
    if st.button("Start another project"):
        st.session_state.pid = None
        st.rerun()

def chat():
    chat_page.page(current())

def transcript():
    p = current()
    text = st.text_area("Edit transcript", p.get("transcript", ""), height=420, key=f"t{p['id']}")
    if st.button("Save transcript"):
        db.save(p["id"], transcript=text)
        st.success("Saved. Regenerate assets in Content Studio to use the changes.")

def studio():
    p = current()
    assets = p.get("assets")
    if not assets:
        st.info("No content yet. Process the video first.")
        return
    for tab, (name, value) in zip(st.tabs([LABEL(k) for k in assets]), assets.items()):
        with tab:
            with st.container(border=True):
                output.markdown(value)
            with st.expander("Edit text"):
                text = st.text_area(LABEL(name), value, height=300, key=f"{p['id']}{name}{hash(value)}")
            a, b = st.columns(2)
            new = text if a.button("Save", key=f"s{name}") else None
            if b.button("Regenerate", key=f"r{name}"):
                try:
                    with st.spinner("Regenerating"):
                        new = content_service.generate(p, (name,))[name]
                except Exception as e:
                    st.error(f"Could not regenerate: {e}")
            if new is not None:
                db.save(p["id"], "generated", assets={**assets, name: new}, hindi={})
                st.rerun()

def hindi():
    p = current()
    if p.get("assets") and st.button("Translate latest content"):
        try:
            with st.spinner("Translating"):
                db.save(p["id"], "complete", hindi=translation_service.to_hindi(p["assets"]))
            st.rerun()
        except Exception as e:
            st.error(f"Translation failed: {e}")
    for name, value in p.get("hindi", {}).items():
        with st.expander(LABEL(name)):
            output.markdown(value)

def export():
    p = current()
    st.download_button("Download all as ZIP", export_service.zip_bytes(p), f"{p['video_id']}.zip", type="primary")
    for name, text in export_service.files(p).items():
        st.download_button(name, text, name.replace("/", "_"), key=name)

def projects():
    rows = db.history()
    if not rows:
        st.info("No projects yet.")
    for r in rows:
        a, b = st.columns([5, 1])
        if a.button(r["title"] or "Untitled", key=f"o{r['id']}", width="stretch"):
            st.session_state.pid = r["id"]
            st.switch_page(HOME)
        if b.button("Delete", key=f"d{r['id']}", width="stretch"):
            db.delete_project(r["id"])
            if r["id"] == pid:
                st.session_state.pid = None
            st.rerun()

def settings():
    st.write("Pick a provider, add its key, then choose a model. Your settings stay only in your browser session."
             " Enter them again after a refresh.")
    names = list(llm.PROVIDERS)
    p = st.radio("AI provider", names, index=names.index(llm.provider()), horizontal=True)
    cfg = st.session_state.setdefault("cfg", {})
    cfg["PROVIDER"] = p
    auto = st.toggle("If this provider fails, use another one I have a key for",
                     llm.setting("FALLBACK", "on") == "on", help="Applies to writing and chat answers, not transcription or search.")
    cfg["FALLBACK"] = "on" if auto else "off"
    key_name, _, models = llm.PROVIDERS[p]
    key = st.text_input(f"{p} API key ({'saved' if llm.ready() else 'missing'})", type="password", key=key_name)
    if key:
        cfg[key_name] = key.strip()
    if st.button("Test key and load models", disabled=not llm.ready()):
        try:
            st.session_state[f"list{p}"] = llm.list_models()
            st.success("Key works. Models loaded.")
        except Exception as e:
            st.error(f"Key check failed: {e}")
    env, now = models["chat"][0], llm.model("chat")
    options = list(dict.fromkeys([now, *st.session_state.get(f"list{p}", [])]))
    cfg[env] = st.selectbox("Chat and writing model", options, accept_new_options=True, key=env) or now
    st.caption(f"Speech to text: {llm.model('stt')}. Search embeddings: "
               + ("local Chroma model (Groq has none)." if p == "Groq" else llm.model("embed")))

def show(vid, key, label, instruction, source):
    if st.button(f"Create {label.lower()}", key=f"b{key}", disabled=not llm.ready()):
        try:
            with st.spinner("Working"):
                insights.make(vid, key, instruction, source)
        except Exception as e:
            st.error(f"Could not create it: {e}")
    out = db.extra(vid, key)
    if not out:
        return
    if key == "mindmap":
        st.graphviz_chart(out)
    elif key in insights.TIMED:
        output.timeline(vid, out)
    else:
        output.markdown(out)
    if key == "chapters":  # the format YouTube descriptions accept
        out = "\n".join(f"{t} {body.split('|')[0].strip()}" for t, _, body in output.rows(out)) or out
    st.download_button("Download", out, f"{key}.txt", key=f"d{key}")

def tools():
    p = current()
    if not p.get("transcript"):
        st.info("The transcript is not ready yet.")
        return
    if not llm.ready():
        st.warning("Add your API key in Settings.")
    names = [v[0] for v in insights.TOOLS.values()] + [v[0] for v in insights.TIMED.values()] + ["Subtitles (SRT)", "More languages"]
    choice = st.selectbox("What do you want to create?", names)
    for key, (label, instruction) in insights.TOOLS.items():
        if label == choice:
            show(p["video_id"], key, label, instruction, p["transcript"])
    if choice == "Subtitles (SRT)" or choice in [v[0] for v in insights.TIMED.values()]:
        vid = p["video_id"]
        segments = timing.load(vid, p["transcript"])
        if not segments:
            st.info("No timestamps for this transcript (older or edited). Creating them transcribes the audio "
                    "again and replaces transcript edits.")
            if st.button("Add timestamps", disabled=not llm.ready()):
                bar = st.progress(0.0)
                try:
                    db.save(p["id"], transcript=transcription_service.transcribe(vid, bar.progress))
                except Exception as e:
                    st.error(f"Could not add timestamps: {e}")
                else:
                    st.rerun()
        elif choice == "Subtitles (SRT)":
            st.download_button("Download subtitles", timing.srt(segments), f"{vid}.srt")
            st.caption("Timing is close, not frame exact. Check it before uploading.")
        else:
            for key, (label, instruction) in insights.TIMED.items():
                if label == choice:
                    show(vid, key, label, instruction, timing.lines(segments))
    if choice == "More languages":
        lang = st.selectbox("Language", insights.LANGUAGES)
        source = "\n\n".join(str(v) for v in (p.get("assets") or {}).values()) or p["transcript"]
        show(p["video_id"], f"lang-{lang}", f"{lang} version", f"Translate everything into {lang}.", source)

def titled(fn, heading):
    def run():
        st.title(heading)
        if project and fn not in (home, projects, settings):
            st.caption(name)
        fn()
    run.__name__ = fn.__name__
    return run

PAGES = [st.Page(titled(f, h or name), title=t, icon=i, url_path=f.__name__, default=f is home) for f, h, t, i in [
    (home, None, name[:28], "🎬"), (chat, "Chat with the video", "Video chat", "💬"), (tools, "Learn and create", "Learn and create", "✨"),
    (transcript, "Transcript", "Transcript", "📜"), (studio, "Content studio", "Content studio", "✍️"),
    (hindi, "Hindi translation", "Hindi", "🌐"), (export, "Downloads", "Downloads", "📦"),
    (projects, "My projects", "My projects", "🗂️"), (settings, "Settings", "Settings", "⚙️")]]
HOME = PAGES[0]
st.logo("docs/assets/logo.svg", size="large")
nav = st.navigation(PAGES)
st.sidebar.caption(f"AI provider: {llm.provider()}")
if LOGIN:
    st.sidebar.button("Sign out", on_click=st.logout)
nav.run()
