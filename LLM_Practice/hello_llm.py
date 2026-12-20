import os
from dotenv import load_dotenv
from google import genai

load_dotenv()
MODEL = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")

client = genai.Client()
response = client.models.generate_content(
    model=MODEL,
    contents="In two sentences, what is a WAF?",
)
print(response.text)
response = client.models.generate_content(
    model=MODEL,
    contents="Explain a WAF to a network engineer who only knows stateful firewalls",
)
print(response.text)