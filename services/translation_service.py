import json
from pydantic import Field, create_model
from services.content_service import ask_json

def to_hindi(assets):
    model = create_model("Hindi", **{k: (str, Field(min_length=1)) for k in assets})
    return ask_json("Translate every value into natural Hindi (Devanagari). Keep JSON keys, Markdown, "
                    "brand names and hashtags. Reply with JSON only.",
                    json.dumps(assets, ensure_ascii=False), model)
