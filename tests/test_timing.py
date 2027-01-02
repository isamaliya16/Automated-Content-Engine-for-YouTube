from database import db
from services import timing, rag_service

def test_times():
    segs = [[0, 30, "a " * 200], [3600, 3630, "b " * 40]]
    text = " ".join(s[2] for s in segs)
    timing.save("testvideo04", segs)
    assert timing.load("testvideo04", text) and not timing.load("testvideo04", "edited")
    assert timing.clock(3605) == "1:00:05"
    assert "01:00:00,000 -->" in timing.srt(segs)
    assert rag_service.timed_chunks(segs)[0][0] == 0
