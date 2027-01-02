import json
from services import llm, limits
from pydantic import BaseModel, Field, create_model
from config import log
from prompts.prompts import FIELDS, SYSTEM

RULES = {"blog": {"min_length": 2000}, "seo_title": {"max_length": 100}}

def schema(keys):
    return create_model("Assets", **{k: (str, Field(min_length=1) if k not in RULES else Field(**RULES[k])) for k in keys})

def ask_json(system, user, model: type[BaseModel], attempts=3):
    messages = [{"role": "system", "content": system}, {"role": "user", "content": user}]
    for i in range(attempts):
        try:
            r = llm.complete(messages=messages, response_format={"type": "json_object"})
        except Exception as e:
            if "json" not in str(e).lower():
                raise
            # some providers reject their own imperfect JSON: ask again without JSON mode
            log.warning("JSON mode failed, retrying without it: %s", e)
            r = llm.complete(messages=messages)
        out = r.choices[0].message.content or ""
        try:
            data = json.loads(out[out.find("{"):out.rfind("}") + 1], strict=False)
            return model.model_validate(data).model_dump()
        except ValueError as e:
            log.warning("Invalid output, attempt %s: %s", i + 1, e)
            # do not resend the rejected reply: it makes the request too large
            messages[1:] = [{"role": "user", "content": f"{user}\n\nYour last reply had these errors, fix them: {str(e)[:500]}"}]
    raise ValueError("The model did not return valid content. Try again.")

def generate(project, keys=tuple(FIELDS)):
    spec = "\n".join(f"- {k}: {FIELDS[k]}" for k in keys)
    video = json.dumps({k: project.get(k, "") for k in ("title", "description")} | {"transcript": limits.fit(project.get("transcript", ""))}, ensure_ascii=False)
    return ask_json(SYSTEM, f"Create these JSON keys:\n{spec}\n\nVideo data:\n{video}", schema(keys))
