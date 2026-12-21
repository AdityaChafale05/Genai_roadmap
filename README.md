# Week 1: Model Layer Learning Plan

Hands-on repo for mastering the LLM model layer before building agents. The core rule for every topic: **write the plain Python (raw) version first, then rebuild it with LangChain, then compare.**

## Progress Tracker

- [x] **Day 0:** Environment setup, virtual environment, and `.env` configuration
- [x] **Day 1:** Tokens, context windows, roles, and first raw calls (Groq & Gemini)
- [x] **Day 2:** Sampling parameters (`temperature`, `top_p`, `max_tokens`, `stop`)
- [x] **Day 3:** Unified raw interface (`raw/llm.py`) with retries, cost, latency, and JSONL logging
- [ ] **Day 4:** LangChain chat models (`framework/lc_llm.py`)
- [ ] **Day 5:** Prompt templates, output parsers, and chains (`framework/lc_templates.py`)
- [ ] **Day 6:** Benchmark 10 prompts (raw vs. LangChain) and write `compare_week1.md`
- [ ] **Day 7:** Buffer, repo cleanup, and self-quiz

## Folder Layout

```text
week1/
├── raw/
│   ├── day1_groq.py      # First raw Groq chat completion call
│   ├── day1_gemini.py    # First raw Gemini generate_content call
│   ├── day2_sampling.py  # Sampling parameter experiments (temperature, top_p)
│   └── llm.py            # Unified chat() wrapper for Groq & Gemini
├── framework/
│   ├── lc_llm.py         # LangChain chat model wrapper (Day 4)
│   └── lc_templates.py   # Prompt templates, chains & JSON parser (Day 5)
├── prompts.json          # 10 mixed test prompts (Day 6)
├── llm_calls.jsonl       # Append-only log of raw chat() calls
├── failure_log.md        # Every error hit, its cause, and the fix
└── compare_week1.md      # Raw vs. LangChain comparison (Day 6)
```

## Setup

Requires **Python 3.10+**.

1. **Create and activate a virtual environment:**
   ```bash
   python -m venv .venv
   # macOS / Linux
   source .venv/bin/activate
   # Windows
   .venv\Scripts\activate
   ```

2. **Install dependencies:**
   ```bash
   pip install groq google-genai python-dotenv langchain-core langchain-groq langchain-google-genai
   ```

3. **Configure API keys:**
   Create a `.env` file in the root directory (already ignored by `.gitignore`):
   ```env
   GROQ_API_KEY=your_groq_key_here
   GEMINI_API_KEY=your_gemini_key_here
   ```
   *(Note: If you named your Groq variable differently, e.g., `api_groq`, keep it consistent in your scripts.)*

## Usage

Run scripts from inside `week1/`:

```bash
# Day 1: Raw provider calls
python raw/day1_groq.py
python raw/day1_gemini.py

# Day 2: Sampling parameter experiments
python raw/day2_sampling.py

# Day 3: Unified raw interface (writes to llm_calls.jsonl)
python raw/llm.py
```

## Week 1 Deliverables

- `raw/llm.py`: Single `chat(provider, messages, **params) -> dict` function returning `text`, `provider`, `model`, `prompt_tokens`, `completion_tokens`, `latency_seconds`, and `cost_usd` with exponential-backoff retries and JSONL logging.
- `framework/lc_llm.py` & `framework/lc_templates.py`: Equivalent functionality built with LangChain.
- `failure_log.md`: Documented errors, root causes, and takeaways (aim for 10+ entries).
- `compare_week1.md`: Honest comparison of raw Python vs. LangChain across debugging, code length, and abstractions.
