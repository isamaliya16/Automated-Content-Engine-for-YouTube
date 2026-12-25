import os
import streamlit as st
from config import TEXT_MODEL, TRANSCRIBE_MODEL
from database import db
from services import storage_service, content_service, translation_service, export_service
from utils.helpers import video_id
from ui import theme

st.set_page_config(page_title="Content Engine for YouTube", layout="wide", page_icon="⚡")
theme.apply()
LABEL = lambda k: k.replace("_", " ").capitalize()

def current():
    pid = st.session_state.get("pid")
    if not pid:
        st.info("Start a new project, or open one from History.")
        st.stop()
    p = db.load(pid)
    st.caption(f"{p['title'] or p['video_id']} ({p['status']})")
    return p

def dashboard():
    rows = db.history()
    theme.hero(len(rows), sum(r["status"] == "complete" for r in rows))

def new_project():
    st.title("New project")
    url = st.text_input("YouTube video URL")
    st.caption("Only process videos you own or have permission to reuse.")
    if st.button("Process video", type="primary"):
        vid = video_id(url)
        if not vid:
            st.error("Enter a valid YouTube video URL.")
            return
        if not (os.getenv("OPENAI_API_KEY") and os.getenv("YOUTUBE_API_KEY")):
            st.error("Add both API keys in Settings first.")
            return
        st.session_state.pid = db.get_or_create(vid)
        bar = st.progress(0.0)
        try:
            storage_service.run(st.session_state.pid, lambda f, t: bar.progress(f, text=t))
            st.success("Content is ready. Open Content Studio.")
        except Exception as e:
            st.error(f"Stopped: {e} Completed steps are saved; press Process video to resume.")

def transcript():
    st.title("Transcript")
    p = current()
    text = st.text_area("Edit transcript", p.get("transcript", ""), height=420, key=f"t{p['id']}")
    if st.button("Save transcript"):
        db.save(p["id"], transcript=text)
        st.success("Saved. Regenerate assets in Content Studio to use the changes.")

def studio():
    st.title("Content Studio")
    p = current()
    assets = p.get("assets")
    if not assets:
        st.info("No content yet. Process the video first.")
        return
    for tab, (name, value) in zip(st.tabs([LABEL(k) for k in assets]), assets.items()):
        with tab:
            text = st.text_area(LABEL(name), value, height=350, key=f"{p['id']}{name}{hash(value)}")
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
    st.title("Hindi translation")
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
            st.markdown(value)

def export():
    st.title("Export Center")
    p = current()
    st.download_button("Download all as ZIP", export_service.zip_bytes(p), f"{p['video_id']}.zip", type="primary")
    for name, text in export_service.files(p).items():
        st.download_button(name, text, name.replace("/", "_"), key=name)

def history():
    st.title("History")
    for r in db.history():
        if st.button(f"{r['title'] or 'Untitled'} ({r['status']}, {r['created']})", key=r["id"]):
            st.session_state.pid = r["id"]
            st.success("Project opened.")

def settings():
    st.title("Settings")
    st.write("Keep keys in `.env`. Keys entered here last until the app restarts and are shared by everyone using this server.")
    for k in ("OPENAI_API_KEY", "YOUTUBE_API_KEY"):
        v = st.text_input(f"{k} ({'set' if os.getenv(k) else 'missing'})", type="password")
        if v:
            os.environ[k] = v
    st.write(f"Text model: `{TEXT_MODEL}`. Transcription model: `{TRANSCRIBE_MODEL}`.")

PAGES = [(dashboard, "Dashboard", "🏠"), (new_project, "New Project", "➕"), (transcript, "Transcript", "📜"),
         (studio, "Content Studio", "🎨"), (hindi, "Hindi Translation", "🇮🇳"), (export, "Export Center", "📦"),
         (history, "History", "🕘"), (settings, "Settings", "⚙️")]
st.navigation([st.Page(f, title=t, icon=i) for f, t, i in PAGES]).run()
