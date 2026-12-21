"""
# raw/day2_sampling.py
import json
import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
client = Groq(api_key=os.getenv("api_groq"))  
MODEL = "openai/gpt-oss-20b"  # Update if you switched models
PROMPT = "Suggest a name for a coffee shop that only sells tea."

temps = [0, 0.7, 1.5]
results = {}
for temp in temps:
    results[str(temp)] = []
    print(f"\n--- Running temperature={temp} ---", flush=True)
    for i in range(5):
        resp = client.chat.completions.create(
            model=MODEL,
            messages=[{"role": "user", "content": PROMPT}],
            temperature=temp,
        )
        text = resp.choices[0].message.content
        results[str(temp)].append(resp.choices[0].message.content)
        print(f"  {i + 1}/5: {text}", flush=True)

with open("day2_groq_results.json", "w") as f:
    json.dump(results, f, indent=2)
print("\nSaved to day2_groq_results.json")

for temp, outputs in results.items():
    print(f"\n=== Temperature: {temp} ===")
    for i, text in enumerate(outputs, 1):
        print(f"{i}. {text}")
        
        """
        
