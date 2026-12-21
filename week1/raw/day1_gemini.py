# raw/day1_gemini.py
import os
from dotenv import load_dotenv
from google import genai

load_dotenv()
client = genai.Client(api_key=os.getenv('api_gemini'))
MODEL = 'gemini-3.5-flash-lite'  # Grab a current model name from Gemini's docs

res = client.models.generate_content(
    model=MODEL,
    contents='Explain what a token is in one sentence.',
)
print("\n GEMINI:")
print(res.text)  
print("\nPrompt Tokens:")
print(res.usage_metadata.prompt_token_count)