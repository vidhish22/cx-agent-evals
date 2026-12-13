from dotenv import load_dotenv
from google import genai

load_dotenv()              # reads GEMINI_API_KEY from .env
client = genai.Client()    # picks up the key automatically

response = client.models.generate_content(
    model="models/gemini-4-hydrogen",   # or copy a Flash model name from AI Studio
    contents="Say hello in one short sentence.",
)
print(response.text)