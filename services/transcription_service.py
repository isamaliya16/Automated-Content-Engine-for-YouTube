from openai import OpenAI
from config import TRANSCRIBE_MODEL

def transcribe(chunks, progress=lambda f: None):
    client, texts = OpenAI(max_retries=3), []
    for i, path in enumerate(chunks, 1):
        with open(path, "rb") as f:
            texts.append(client.audio.transcriptions.create(model=TRANSCRIBE_MODEL, file=f).text)
        progress(i / len(chunks))
    text = " ".join(texts).strip()
    if len(text.split()) < 30:
        raise ValueError("Transcript is too short. The video may have little or no speech.")
    return text
