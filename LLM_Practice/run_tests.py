import json
import os
import time

from dotenv import load_dotenv
from google import genai
from google.genai import errors

load_dotenv()
MODEL = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")
client = genai.Client()


def ask(prompt, retries=3):
    for attempt in range(retries):
        try:
            return client.models.generate_content(model=MODEL, contents=prompt)
        except errors.APIError as e:
            code = getattr(e, "code", None)
            if code in (429, 503) and attempt < retries - 1:
                wait = 5 * (2 ** attempt)  # 5s, then 10s
                print("  retrying in", wait, "s (error", code, ")")
                time.sleep(wait)
                continue
            raise


with open("LLM_Practice/prompts.json") as f:
    prompts = json.load(f)

results = []

for p in prompts:
    record = {"id": p["id"], "category": p["category"], "prompt": p["prompt"]}
    try:
        response = ask(p["prompt"])
        record["status"] = "ok"
        record["response"] = response.text
    except errors.APIError as e:
        record["status"] = "error"
        record["response"] = None
        record["error"] = str(e)[:200]
    results.append(record)
    preview = (record["response"] or "")[:150].replace("\n", " ")
    print(record["id"], record["status"], record.get("error", ""), preview)
    time.sleep(2)

ok = sum(1 for r in results if r["status"] == "ok")
print("OK:", ok, "Errors:", len(results) - ok)