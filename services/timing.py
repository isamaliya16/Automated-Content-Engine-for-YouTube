"""Timestamps: stored beside the transcript as [start, end, text] segments."""
import json
from database import db

def clock(sec):
    h, rest = divmod(int(sec), 3600)
    m, s = divmod(rest, 60)
    return f"{h}:{m:02}:{s:02}" if h else f"{m:02}:{s:02}"

def save(vid, segments):
    db.save_extra(vid, "segments", json.dumps(segments, ensure_ascii=False))

def load(vid, transcript):
    """Segments, or [] if there are none or the transcript was edited since."""
    segs = json.loads(db.extra(vid, "segments") or "[]")
    same = " ".join(s[2] for s in segs).split() == (transcript or "").split()
    return segs if same else []

def lines(segments):
    return "\n".join(f"[{clock(a)}] {t}" for a, _, t in segments)

def srt(segments, size=12):
    stamp = lambda x: f"{int(x//3600):02}:{int(x//60%60):02}:{int(x%60):02},{int(x%1*1000):03}"
    cues = []
    for start, end, text in segments:
        words = text.split()
        for i in range(0, len(words), size):
            part = words[i:i + size]
            a = start + (end - start) * i / len(words)
            b = start + (end - start) * (i + len(part)) / len(words)
            cues.append(f"{len(cues) + 1}\n{stamp(a)} --> {stamp(b)}\n{' '.join(part)}\n")
    return "\n".join(cues)
