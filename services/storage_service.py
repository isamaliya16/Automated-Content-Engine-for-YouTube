import tempfile
from database import db
from services import youtube_service, audio_service, transcription_service, content_service, translation_service
from config import log

def run(pid, step):
    """Run the pipeline, skipping stages already saved, so a retry resumes where it failed."""
    p = db.load(pid)
    try:
        if not p.get("duration"):
            step(0.1, "Reading video details")
            meta = youtube_service.metadata(p["video_id"])
            db.save(pid, "metadata", **meta)
        if not p.get("transcript"):
            step(0.25, "Extracting audio")
            with tempfile.TemporaryDirectory() as tmp:
                chunks = audio_service.extract(p["video_id"], tmp)
                step(0.45, "Transcribing")
                db.save(pid, "transcribed", transcript=transcription_service.transcribe(chunks))
        if not db.load(pid).get("assets"):
            step(0.65, "Writing content")
            db.save(pid, "generated", assets=content_service.generate(db.load(pid)))
        if not db.load(pid).get("hindi"):
            step(0.85, "Translating to Hindi")
            db.save(pid, "complete", hindi=translation_service.to_hindi(db.load(pid)["assets"]))
        step(1.0, "Done")
    except Exception:
        log.exception("Pipeline failed for project %s", pid)
        raise
