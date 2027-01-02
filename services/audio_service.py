import subprocess
from pathlib import Path
import imageio_ffmpeg, yt_dlp

def extract(vid, folder, seconds=600):
    """Download audio and split into 10-minute mono MP3 chunks (well under API size limits)."""
    opts = {"format": "bestaudio/best", "outtmpl": f"{folder}/source.%(ext)s",
            "noplaylist": True, "quiet": True, "retries": 3}
    with yt_dlp.YoutubeDL(opts) as y:
        info = y.extract_info(f"https://www.youtube.com/watch?v={vid}")
        src = y.prepare_filename(info)
    subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(), "-y", "-i", src, "-vn", "-ac", "1", "-ar", "16000",
        "-b:a", "32k", "-f", "segment", "-segment_time", str(seconds), f"{folder}/part_%03d.mp3"],
        check=True, capture_output=True)
    return sorted(Path(folder).glob("part_*.mp3"))
