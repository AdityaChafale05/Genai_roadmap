import os
from random import choices 
from dotenv import load_dotenv 
from groq import Groq

load_dotenv()

client = Groq(api_key=os.getenv("api_groq"))
MODEL = "openai/gpt-oss-20b"

res = client.chat.completions.create(
    model=MODEL,
    messages=[{'role': 'user', 'content': 'Explain what a token is in one sentence.'}],
)
print("\n GROQ:")
print(res.choices[0].message.content)
print("\nPrompt Tokens:")
print(res.usage.prompt_tokens)


PROMPT = "Explain what a token is in one sentence."