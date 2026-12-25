import re
from urllib.parse import urlparse, parse_qs

def video_id(url: str):
    u = urlparse(url.strip() if "://" in url else "https://" + url.strip())
    host = (u.hostname or "").removeprefix("www.").removeprefix("m.")
    vid = ""
    if host == "youtu.be":
        vid = u.path.strip("/")
    elif host == "youtube.com":
        parts = u.path.strip("/").split("/")
        if parts[0] == "watch":
            vid = parse_qs(u.query).get("v", [""])[0]
        elif parts[0] in ("shorts", "live", "embed") and len(parts) > 1:
            vid = parts[1]
    return vid if re.fullmatch(r"[\w-]{11}", vid) else None
