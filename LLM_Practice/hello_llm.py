import os
from dotenv import load_dotenv
from google import genai
from google.genai import errors

load_dotenv()
MODEL = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")

client = genai.Client()

try:
    response = client.models.generate_content(
        model=MODEL,
        contents="In two sentences, what is a WAF?",
    )
    print(response.text)
except errors.APIError as e:
    print("API error", e.code, e.message)

try:
    response = client.models.generate_content(
        model=MODEL,
        contents="Explain a WAF to a network engineer who only knows stateful firewalls",
    )
    print(response.text)
except errors.APIError as e:
    print("API error", e.code, e.message)