import tempfile
from services import llm, audio_service, timing

def transcribe(vid, progress=lambda f: None):
    """Download, transcribe and save timestamps. Returns the plain transcript."""
    seconds, segments = llm.piece_seconds(), []
    with tempfile.TemporaryDirectory() as tmp:
        parts = audio_service.extract(vid, tmp, seconds)
        for i, path in enumerate(parts):
            segments += llm.transcribe_timed(path, i * seconds)
            progress((i + 1) / len(parts))
    text = " ".join(s[2] for s in segments).strip()
    if len(text.split()) < 30:
        raise ValueError("Transcript is too short. The video may have little or no speech.")
    timing.save(vid, segments)
    return text
