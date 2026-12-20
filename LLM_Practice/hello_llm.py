from dotenv import load_dotenv
from google import genai

MODEL = "gemini-3.5-flash-lite"

load_dotenv()
client = genai.Client()
response = client.models.generate_content(
    model=MODEL,
    contents="In two sentences, what is a WAF?",
)
print(response.text)