import streamlit as st
from database import db
from services import rag_service, llm, timing

IDEAS = ["Summarise this video", "What are the key points?", "What should I do after watching?"]

def picker(vid, title):
    mine = {c["id"]: c for c in db.chats() if c["video_id"] == vid}
    if st.session_state.get("chat") not in mine:
        st.session_state.chat = next(iter(mine), None) or db.new_chat(vid, title)
        mine = {c["id"]: c for c in db.chats() if c["video_id"] == vid}
    ids = list(mine)
    a, b, c = st.columns([3, 1, 1], vertical_alignment="bottom")
    cid = a.selectbox("Saved chats", ids, index=ids.index(st.session_state.chat),
                      format_func=lambda i: f"Chat {len(ids) - ids.index(i)}")
    st.session_state.chat = cid
    if b.button("New chat", type="primary", width="stretch"):
        st.session_state.chat = db.new_chat(vid, title)
        st.rerun()
    if c.button("Delete chat", width="stretch"):
        db.delete_chat(cid)
        st.session_state.chat = None
        st.rerun()
    return cid

def sources_box(sources, msg=0):
    with st.expander("Transcript passages used"):
        for s in sources:
            t = s.get("start", -1)
            if t >= 0:
                st.button(f"▶ Play from {timing.clock(t)}", key=f"play{msg}-{s['part']}",
                          on_click=st.session_state.update, kwargs={"seek": (st.session_state.chat, t)})
            st.caption(s["text"])

def page(project):
    vid = project["video_id"]
    if not project.get("transcript"):
        st.info("The transcript is not ready. Finish processing on the project page.")
        return
    cid = picker(vid, project["title"] or vid)
    chat = db.load_chat(cid)
    at_chat, seek = st.session_state.get("seek", (None, 0))
    with st.expander("Watch video", expanded=at_chat == cid):
        st.video(f"https://www.youtube.com/watch?v={vid}", start_time=seek if at_chat == cid else 0)
    history = chat["messages"]
    for n, m in enumerate(history):
        with st.chat_message(m["role"]):
            st.markdown(m["content"])
            if m.get("sources"):
                sources_box(m["sources"], n)
    picked = None
    ideas = [q for q in db.extra(vid, "questions").splitlines() if q.strip()][:4] or IDEAS
    if not history:
        for col, idea in zip(st.columns(len(ideas)), ideas):
            if col.button(idea, width="stretch"):
                picked = idea
    if history:
        st.download_button("Download chat", "\n\n".join(f"**{m['role']}**: {m['content']}" for m in history), "chat.md")
    if not llm.ready():
        st.warning(f"Add your {llm.provider()} API key in Settings to ask questions.")
        return
    question = st.chat_input("Ask about this video") or picked
    if not question:
        return
    with st.chat_message("user"):
        st.markdown(question)
    with st.chat_message("assistant"):
        try:
            with st.spinner("Searching the video"):
                rag_service.index(vid)  # picks up edits and model changes
                sources, stream = rag_service.answer(chat["video_id"], history, question)
            text = st.write_stream(stream)
        except Exception as e:
            st.error(f"No answer: {e} Please send your question again.")
            return
        sources_box(sources, len(history) + 1)
    db.save_messages(cid, history + [{"role": "user", "content": question},
                                     {"role": "assistant", "content": text, "sources": sources}])
    st.rerun()
