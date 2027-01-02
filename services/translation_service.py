from services import llm
import json
from pydantic import Field, create_model
from services.content_service import ask_json

def translate(assets):
    model = create_model("Hindi", **{k: (str, Field(min_length=1)) for k in assets})
    return ask_json("Translate every value into natural Hindi (Devanagari). Keep JSON keys, Markdown, "
                    "brand names and hashtags. Reply with JSON only.",
                    json.dumps(assets, ensure_ascii=False), model)

def to_hindi(assets):
    if llm.provider() != "Groq":
        return translate(assets)
    out = {}  # one field per request stays under Groq's limit
    for key, value in assets.items():
        out.update(translate({key: value}))
    return out
