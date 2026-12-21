import json

with open("LLM_Practice/prompts.json") as f:
    prompts = json.load(f)

for p in prompts:
    print(p["id"], p["category"], p["prompt"])