        
from day1_groq import MODEL,client


PROMPT = "Explain what a token is in two clear sentences."

# 1. max_tokens=5 (Watch the text and finish_reason!)
r_max = client.chat.completions.create(
    model=MODEL,
    messages=[{"role": "user", "content": PROMPT}],
    max_tokens=5,
)
print("MAX_TOKENS=5:", repr(r_max.choices[0].message.content))
print("FINISH_REASON:", r_max.choices[0].finish_reason)

# 2. stop=["."] (Ends the moment a period is produced)
r_stop = client.chat.completions.create(
    model=MODEL,
    messages=[{"role": "user", "content": PROMPT}],
    stop=["."],
)
print("STOP=['.']:", repr(r_stop.choices[0].message.content))
print("FINISH_REASON:", r_stop.choices[0].finish_reason)

# 3. top_p=0.1 vs 1.0 at the same temperature (0.7)
for p in [0.1, 1.0]:
    r_p = client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "user", "content": PROMPT}],
        temperature=0.7,
        top_p=p,
    )
    print(f"TOP_P={p}:", r_p.choices[0].message.content)

# 4. Very high temperature (validation error)
for p in [0.1, 1.0]:
    r_p = client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "user", "content": PROMPT}],
        temperature=5.0,
        top_p=p,
    )
    print(f"TOP_P={p}:", r_p.choices[0].message.content)
    