from database import db
from services import insights, llm

def test_save_and_strip(monkeypatch):
    monkeypatch.setattr(insights, "ask", lambda i, t: "```dot\ndigraph{a->b}\n```")
    insights.make("testvideo02", "mindmap", "x", "y")
    assert db.extra("testvideo02", "mindmap") == "digraph{a->b}"
