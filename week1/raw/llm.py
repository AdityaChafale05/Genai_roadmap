import time, json
import os
from dotenv import load_dotenv
from groq import Groq

from google import genai
from google.genai import types

load_dotenv() 
groq_client = Groq(api_key=os.getenv("api_groq"))
GROQ_MODEL = "openai/gpt-oss-20b"  # Update if you switch models

gemini_client = genai.Client(api_key=os.getenv("api_gemini"))
GEMINI_MODEL = "gemini-3.5-flash-lite"  # Matches what worked on Day 1


def _call_groq(messages, **params):
    res = groq_client.chat.completions.create(model = GROQ_MODEL , messages = messages , **params)
    return [res.choices[0].message.content,res.usage.prompt_tokens,res.usage.completion_tokens ]


def _call_gemini(messages, **params):
    system_parts = []
    contents = []
    for msg in messages:
        role = msg["role"]
        content = msg["content"]
        if role == "system":
            system_parts.append(content)
        elif role == "assistant":
            contents.append({"role": "model", "parts": [{"text": content}]})
        else:  # "user"
            contents.append({"role": "user", "parts": [{"text": content}]})

    config_args = dict(params)
    if system_parts:
        config_args["system_instruction"] = "\n".join(system_parts)

    res = gemini_client.models.generate_content(
        model=GEMINI_MODEL,
        contents=contents,
        config=types.GenerateContentConfig(**config_args),
    )
    return (
        res.text,
        res.usage_metadata.prompt_token_count,
        res.usage_metadata.candidates_token_count,
    )
    
PRICES = {  # USD per 1M tokens — fill from official pricing pages
    "groq": {"input": 1.0, "output": 2.0},   # TODO: replace with actual Groq price
    "gemini": {"input": 1.0, "output": 2.0}, # TODO: replace with actual Gemini price
}


def chat(provider, messages, **params):
    if provider == "groq":
        helper , model  = _call_groq , GROQ_MODEL
        
    elif provider == "gemini" :
        helper , model = _call_gemini ,GEMINI_MODEL
        
    else:
        raise ValueError(f"Unknown provider: {provider} . Use 'groq' or 'gemini'.")
    
    #setting time for latency measurement
    start = time.time()
    max_attempts = 3
    
    for attempts in range(max_attempts):
        try:
            text , prompt_tokens , completion_tokens = helper(messages, **params)
            break
        except Exception as e:
            print(f"Attempt {attempts + 1} failed: {e}")
            if attempts == max_attempts - 1:
                raise
            time.sleep(2)  # Wait before retrying
            
    latency_seconds = round(time.time() - start, 3)     
    cost_usd = (prompt_tokens * PRICES[provider]["input"] + completion_tokens * PRICES[provider]["output"]) / 1_000_000
    result = {
        "text": text,
        "provider": provider,
        "model": model,
        "prompt_tokens": prompt_tokens,
        "completion_tokens": completion_tokens,
        "latency_seconds": latency_seconds,
        "cost_usd": cost_usd,
    }
    with open("llm_calls.jsonl", "a") as f:
        f.write(json.dumps(result) + "\n")
    return result 






if __name__ == "__main__":
    user_text = input("Ask :").strip()
    msgs = [{"role": "user" , "content": user_text}]
    
resp = chat("groq",msgs,temperature=0.2)
print(resp)
print("\n")
resp = chat("gemini",msgs,temperature=0.2)
print(resp)

"""
text , prompt_tokens , completion_tokens = _call_groq(msgs,temperature=0.2)
print(f"Response: {text}")
print(f"Prompt tokens: {prompt_tokens}, Completion tokens: {completion_tokens}")

print("\n\n")
text , prompt_tokens , completion_tokens = _call_gemini(msgs,temperature=0.2)
print(f"Response: {text}")
print(f"Prompt tokens: {prompt_tokens}, Completion tokens: {completion_tokens}")
"""