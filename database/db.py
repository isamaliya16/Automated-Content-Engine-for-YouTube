import hashlib, json
import streamlit as st
from sqlalchemy import create_engine, String, Text, DateTime, func, select
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, Session
from config import DATABASE_URL

class Base(DeclarativeBase): pass

class Project(Base):
    __tablename__ = "projects"
    id: Mapped[int] = mapped_column(primary_key=True)
    video_id: Mapped[str] = mapped_column(String(11), unique=True)
    title: Mapped[str] = mapped_column(Text, default="")
    status: Mapped[str] = mapped_column(String(30), default="created")
    data: Mapped[str] = mapped_column(Text, default="{}")
    created: Mapped[str] = mapped_column(DateTime, server_default=func.now())

engine = create_engine(DATABASE_URL)
Base.metadata.create_all(engine)

_engines = {}

def user_id():
    """Hashed email of the signed-in user, or "" when login is not set up."""
    try:
        return hashlib.sha256(st.user.email.encode()).hexdigest()[:16] if st.user.is_logged_in else ""
    except AttributeError:
        return ""

def current():
    """Each signed-in user gets a separate database file."""
    uid = user_id()
    if not uid:
        return engine
    if uid not in _engines:
        _engines[uid] = create_engine(f"sqlite:///user-{uid}.db")
        Base.metadata.create_all(_engines[uid])
    return _engines[uid]

def get_or_create(vid):
    with Session(current()) as s:
        p = s.scalar(select(Project).where(Project.video_id == vid))
        if not p:
            p = Project(video_id=vid); s.add(p); s.commit()
        return p.id

def load(pid):
    with Session(current()) as s:
        p = s.get(Project, pid)
        return dict(json.loads(p.data), id=p.id, video_id=p.video_id, title=p.title, status=p.status)

def save(pid, status=None, title=None, **data):
    with Session(current()) as s:
        p = s.get(Project, pid)
        p.data = json.dumps({**json.loads(p.data), **data}, ensure_ascii=False)
        p.status, p.title = status or p.status, title or p.title
        s.commit()

def history():
    with Session(current()) as s:
        return [{"id": p.id, "title": p.title, "status": p.status, "created": str(p.created)}
                for p in s.scalars(select(Project).order_by(Project.id.desc()))]

class Chat(Base):
    __tablename__ = "chats"
    id: Mapped[int] = mapped_column(primary_key=True)
    video_id: Mapped[str] = mapped_column(String(11))
    title: Mapped[str] = mapped_column(Text)
    messages: Mapped[str] = mapped_column(Text, default="[]")

Base.metadata.create_all(engine)

def new_chat(vid, title):
    with Session(current()) as s:
        c = Chat(video_id=vid, title=title); s.add(c); s.commit()
        return c.id

def load_chat(cid):
    with Session(current()) as s:
        c = s.get(Chat, cid)
        return c and {"id": c.id, "video_id": c.video_id, "title": c.title, "messages": json.loads(c.messages)}

def chats():
    with Session(current()) as s:
        return [{"id": c.id, "title": c.title, "video_id": c.video_id} for c in s.scalars(select(Chat).order_by(Chat.id.desc()))]

def save_messages(cid, messages):
    with Session(current()) as s:
        s.get(Chat, cid).messages = json.dumps(messages, ensure_ascii=False); s.commit()

def delete_chat(cid):
    with Session(current()) as s:
        s.delete(s.get(Chat, cid)); s.commit()

def delete_project(pid):
    with Session(current()) as s:
        p = s.get(Project, pid)
        for c in s.scalars(select(Chat).where(Chat.video_id == p.video_id)):
            s.delete(c)
        for e in s.scalars(select(Extra).where(Extra.video_id == p.video_id)):
            s.delete(e)
        s.delete(p); s.commit()

class Extra(Base):
    __tablename__ = "extras"
    video_id: Mapped[str] = mapped_column(String(11), primary_key=True)
    key: Mapped[str] = mapped_column(String(40), primary_key=True)
    text: Mapped[str] = mapped_column(Text)

Base.metadata.create_all(engine)

def extra(vid, key):
    with Session(current()) as s:
        e = s.get(Extra, (vid, key))
        return e.text if e else ""

def save_extra(vid, key, text):
    with Session(current()) as s:
        s.merge(Extra(video_id=vid, key=key, text=text)); s.commit()
