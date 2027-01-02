"""One place for OpenAI, Gemini and Groq. All three accept the OpenAI client."""
import base64, os, time
import streamlit as st
from openai import OpenAI

# key variable, base URL, (chat, speech-to-text, embedding): each is (env name, default)
PROVIDERS = {
 "OpenAI": ("OPENAI_API_KEY", None, {"chat": ("TEXT_MODEL", "gpt-6-luna"),
    "stt": ("TRANSCRIBE_MODEL", "gpt-transcribe"), "embed": ("EMBED_MODEL", "text-embedding-3-large")}),
 "Gemini": ("GEMINI_API_KEY", "https://generativelanguage.googleapis.com/v1beta/openai/",
    {"chat": ("GEMINI_MODEL", "gemini-3.8-flash"), "stt": ("GEMINI_MODEL", "gemini-3.8-flash"),
     "embed": ("GEMINI_EMBED_MODEL", "gemini-embedding-2")}),
 "Groq": ("GROQ_API_KEY", "https://api.groq.com/openai/v1",
    {"chat": ("GROQ_MODEL", "openai/gpt-oss-120b"), "stt": ("GROQ_STT_MODEL", "whisper-large-v3-turbo"),
     "embed": ("GROQ_EMBED_MODEL", "local")}),  # Groq has no embedding models
}

def setting(name, default=""):
    """This visitor's own value first, then .env."""
    return st.session_state.get("cfg", {}).get(name) or os.getenv(name) or default

def provider():
    p = setting("PROVIDER", "OpenAI")
    return p if p in PROVIDERS else "OpenAI"

def model(kind):
    env, default = PROVIDERS[provider()][2][kind]
    v = setting(env)
    return default if not v or v.startswith("your_") else v

def ready():
    v = setting(PROVIDERS[provider()][0])
    return bool(v) and not v.startswith("your_")

def client():
    key, url, _ = PROVIDERS[provider()]
    return OpenAI(api_key=setting(key), base_url=url, max_retries=3)

def complete(**kw):
    """Wait and retry when the per-minute limit is reached."""
    for attempt in range(8):
        try:
            return _complete(**kw)
        except Exception as e:
            text = str(e).lower()
            if attempt == 7 or "429" not in text or "per day" in text or "quota" in text:
                raise
            st.toast("Rate limit reached. Waiting 30 seconds.")
            time.sleep(30)

def _complete(**kw):
    """Chat call. If the chosen provider fails, try others that have a key."""
    cfg = st.session_state.get("cfg", {})
    first = provider()
    others = [p for p, v in PROVIDERS.items() if p != first and setting(v[0]) and not setting(v[0]).startswith("your_")]
    if setting("FALLBACK", "on") != "on":
        others = []
    error = None
    for name in [first, *others]:
        key, url, models = PROVIDERS[name]
        env, default = models["chat"]
        chosen = setting(env)
        try:
            r = OpenAI(api_key=setting(key), base_url=url, max_retries=2).chat.completions.create(
                model=default if not chosen or chosen.startswith("your_") else chosen, **kw)
        except Exception as e:
            error = error or e
            continue
        if name != first:
            st.toast(f"{first} failed, so {name} was used.")
        return r
    raise error

def list_models():
    return sorted(m.id.removeprefix("models/") for m in client().models.list())

def transcribe(path):
    with open(path, "rb") as f:
        if provider() != "Gemini":
            return client().audio.transcriptions.create(model=model("stt"), file=f).text
        audio = base64.b64encode(f.read()).decode()
    return client().chat.completions.create(model=model("stt"), messages=[{"role": "user", "content": [
        {"type": "text", "text": "Transcribe this audio. Reply with the transcript only."},
        {"type": "input_audio", "input_audio": {"data": audio, "format": "mp3"}}]}]).choices[0].message.content or ""

def piece_seconds():
    # Groq returns real timestamps; others are timed by cutting the audio into short pieces
    return 600 if provider() == "Groq" else 30

def transcribe_timed(path, offset):
    if provider() != "Groq":
        text = transcribe(path).strip()
        return [[offset, offset + piece_seconds(), text]] if text else []
    with open(path, "rb") as f:
        r = client().audio.transcriptions.create(model=model("stt"), file=f, response_format="verbose_json")
    get = lambda s, k: s[k] if isinstance(s, dict) else getattr(s, k)
    return [[offset + get(s, "start"), offset + get(s, "end"), get(s, "text").strip()] for s in r.segments]

def embed(texts):
    if provider() == "Groq":
        from chromadb.utils.embedding_functions import DefaultEmbeddingFunction
        return [v.tolist() for v in DefaultEmbeddingFunction()(texts)]
    size = 1 if provider() == "Gemini" else 100
    api, out = client(), []
    for i in range(0, len(texts), size):
        out += [d.embedding for d in api.embeddings.create(model=model("embed"), input=texts[i:i + size]).data]
    return out
