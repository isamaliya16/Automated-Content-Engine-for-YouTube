from streamlit.testing.v1 import AppTest
from database import db
from services import rag_service

def test_index_and_app(monkeypatch, tmp_path):
    monkeypatch.setattr(rag_service, "CHROMA_DIR", str(tmp_path))
    monkeypatch.setattr(rag_service, "embed", lambda t: [[1.0, 0.0]] * len(t))
    monkeypatch.setenv("OPENAI_API_KEY", "test")
    vid = "testvideo01"
    pid = db.get_or_create(vid)
    db.save(pid, title="My video", transcript="word " * 500)
    rag_service.index(vid)
    assert len(rag_service.retrieve(vid, "q")) == 3
    at = AppTest.from_file("../app.py", default_timeout=30)
    at.session_state["pid"] = pid
    at.run()
    assert not at.exception and at.title[0].value == "My video"
