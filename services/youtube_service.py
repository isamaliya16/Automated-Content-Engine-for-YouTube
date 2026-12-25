import os, requests

def metadata(vid):
    r = requests.get("https://www.googleapis.com/youtube/v3/videos",
        params={"part": "snippet,contentDetails", "id": vid, "key": os.environ["YOUTUBE_API_KEY"]}, timeout=20)
    if not r.ok:
        raise ValueError(f"YouTube API error {r.status_code}. Check your key and quota.")
    items = r.json().get("items")
    if not items:
        raise ValueError("Video not found, private or removed.")
    sn = items[0]["snippet"]
    if sn.get("liveBroadcastContent") != "none":
        raise ValueError("Live and upcoming videos are not supported.")
    return {"title": sn["title"], "description": sn.get("description", ""),
            "channel": sn["channelTitle"], "duration": items[0]["contentDetails"]["duration"]}
