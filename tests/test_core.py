import io, zipfile, pytest
from utils.helpers import video_id
from services.export_service import zip_bytes

@pytest.mark.parametrize("url", ["https://youtu.be/dQw4w9WgXcQ", "youtube.com/watch?v=dQw4w9WgXcQ",
                                 "https://m.youtube.com/shorts/dQw4w9WgXcQ"])
def test_valid(url):
    assert video_id(url) == "dQw4w9WgXcQ"

@pytest.mark.parametrize("url", ["", "https://evil.com/watch?v=dQw4w9WgXcQ", "youtube.com/watch?v=short"])
def test_invalid(url):
    assert video_id(url) is None

def test_zip():
    z = zipfile.ZipFile(io.BytesIO(zip_bytes({"transcript": "hi", "assets": {"blog": "x"}})))
    assert "english/blog.md" in z.namelist()
