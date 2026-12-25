import io, json, zipfile

def files(p):
    out = {"transcript.txt": p.get("transcript", "")}
    for folder, key in (("english", "assets"), ("hindi", "hindi")):
        for name, text in p.get(key, {}).items():
            out[f"{folder}/{name}.{'md' if name == 'blog' else 'txt'}"] = text
    out["project.json"] = json.dumps(p, ensure_ascii=False, indent=2)
    return out

def zip_bytes(p):
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as z:
        for name, text in files(p).items():
            z.writestr(name, text)
    return buf.getvalue()
