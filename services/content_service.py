import json
from openai import OpenAI
from pydantic import BaseModel, Field, create_model
from config import TEXT_MODEL, log
from prompts.prompts import FIELDS, SYSTEM

RULES = {"blog": {"min_length": 2000}, "seo_title": {"max_length": 100}}

def schema(keys):
    return create_model("Assets", **{k: (str, Field(min_length=1) if k not in RULES else Field(**RULES[k])) for k in keys})

def ask_json(system, user, model: type[BaseModel], attempts=3):
    client = OpenAI(max_retries=3)
    messages = [{"role": "system", "content": system}, {"role": "user", "content": user}]
    for i in range(attempts):
        out = client.chat.completions.create(model=TEXT_MODEL, messages=messages,
              response_format={"type": "json_object"}).choices[0].message.content
        try:
            return model.model_validate_json(out).model_dump()
        except ValueError as e:
            log.warning("Invalid output, attempt %s: %s", i + 1, e)
            messages += [{"role": "assistant", "content": out}, {"role": "user", "content": f"Fix these errors: {e}"}]
    raise ValueError("The model did not return valid content. Try again.")

def generate(project, keys=tuple(FIELDS)):
    spec = "\n".join(f"- {k}: {FIELDS[k]}" for k in keys)
    video = json.dumps({k: project.get(k, "") for k in ("title", "description", "transcript")}, ensure_ascii=False)
    return ask_json(SYSTEM, f"Create these JSON keys:\n{spec}\n\nVideo data:\n{video}", schema(keys))
