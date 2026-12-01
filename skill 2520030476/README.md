# Generative AI — Lab Work (Y25-GenAI)

My Generative AI course lab experiments, week by week.
All work lives in the **Skill** folder.

## Structure

- **Skill/Week-1** — First LLM API call using Gemini (`main.py`)
- **Skill/Week-2** — Provider-agnostic LLM client over Gemini + local Ollama (`llm_client.py`, `main.py`, `test_client.py`)
- **Skill/Week-3** — LLM monitoring: every call logs tokens, latency and cost to a local MongoDB database (`llm_client.py`, `mongo_logger.py`, `cost_calculator.py`, `main.py`)
- **Skill/Week-4** — Tokenizer Lab: comparing BPE (GPT-2), WordPiece (multilingual BERT) and SentencePiece (XLM-R) on English, Telugu and Hindi text (`tokenizer_comparison.py`, sample run in `output.txt`)

## Setup

Each week has its own `requirements.txt`:

```powershell
py -3.14 -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Weeks 1–3 need a `.env` file with a Gemini API key (see `.env.example`
in each folder). The `.env` file itself is **not** in this repo —
API keys are never committed.
