import json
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

def get_or_create(vid):
    with Session(engine) as s:
        p = s.scalar(select(Project).where(Project.video_id == vid))
        if not p:
            p = Project(video_id=vid); s.add(p); s.commit()
        return p.id

def load(pid):
    with Session(engine) as s:
        p = s.get(Project, pid)
        return dict(json.loads(p.data), id=p.id, video_id=p.video_id, title=p.title, status=p.status)

def save(pid, status=None, title=None, **data):
    with Session(engine) as s:
        p = s.get(Project, pid)
        p.data = json.dumps({**json.loads(p.data), **data}, ensure_ascii=False)
        p.status, p.title = status or p.status, title or p.title
        s.commit()

def history():
    with Session(engine) as s:
        return [{"id": p.id, "title": p.title, "status": p.status, "created": str(p.created)}
                for p in s.scalars(select(Project).order_by(Project.id.desc()))]
