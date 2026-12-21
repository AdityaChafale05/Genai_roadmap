check for model name ( check for typo )
## Day 1 — Tokens, Context Windows & Raw Calls

### 1. Nonexistent model name (Groq)
- **What I did:** Sent `MODEL = "openai/gpt-oss=20b"` (`=` instead of `-`).
- **Error:** `404 NotFoundError` (`invalid_request_error`, `code: 'model_not_found'`).
- **Cause:** Typo in the model ID string; proves API key authenticated cleanly since it didn't return 401.
- **Fix:** Changed `=` to `-` (`openai/gpt-oss-20b`).

### 2. Wrong API key (Groq & Gemini)
- **What I did:** Passed an invalid API key.
- **Error (Groq):** `401 Unauthorized` (`invalid_request_error`, `code: 'invalid_api_key'`).
- **Error (Gemini):** `400 INVALID_ARGUMENT` (`reason: 'API_KEY_INVALID'`).
- **Takeaway:** Different providers return different HTTP status codes for the same auth failure (`401` vs. `400`). Never auto-retry either in a retry loop.

### 3. Empty message (`''`)
- **What I did:** Sent an empty user prompt.
- **Result:** Neither API threw an error. Groq replied asking how it could help; Gemini guessed I wanted a translation and asked for the source language.
- **Takeaway:** Always validate non-empty input in Python before calling the API so you don't pay for hallucinated replies.




## Day 2 — Sampling Parameters

### 1. Empty output with `max_tokens=5` (Groq reasoning model)
- **What I did:** Sent a prompt to `openai/gpt-oss-20b` with `max_tokens=5`.
- **Result:** `content` came back as `''` (empty string) and `finish_reason` was `'length'`.
- **Cause:** `max_tokens` caps total generated tokens (hidden reasoning tokens + visible answer combined). The reasoning model spent all 5 tokens starting its internal thought and hit the hard limit before writing any visible text.
- **Takeaway:** On reasoning models, a very small `max_tokens` can result in a blank `content` field with `finish_reason: length`.

### 2. Temperature above maximum allowed (`temperature=5.0`, Groq)
- **What I did:** Passed `temperature=5.0` in the API call.
- **Error:** HTTP `400 Bad Request` (validation error showing the max allowed temperature is `2`).
- **Cause:** Request broke the API's parameter validation rules.
- **Takeaway:** Never auto-retry `400` errors in a retry loop—fix the invalid parameter value instead.

### 3. Unexpected output from importing `day1_groq.py`
- **What I did:** Imported `day1_groq` inside `day2_sampling.py`.
- **Result:** Python ran `day1_groq.py`'s top-level API call and printed its output before the Day 2 code ran.
- **Cause:** Top-level script code runs immediately on import unless guarded with `if __name__ == "__main__":`.
- **Fix:** Removed the unnecessary import (or guard script code inside `if __name__ == "__main__":`).

### 4. Tuning observations (`top_p` and `stop`)
- **`top_p=0.1` vs `1.0`:** `top_p=0.1` kept output more precise/predictable; `top_p=1.0` allowed a wider word pool and more variation.
- **Rule of thumb:** Change one sampling parameter at a time (`temperature` or `top_p`, not both) so you can tell which knob caused the change.