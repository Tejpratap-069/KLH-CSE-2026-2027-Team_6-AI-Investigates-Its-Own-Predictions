# Week 7 — Next-Token Probabilities: Logits & Top-k (GPT-2)

Inspect how a language model actually picks the next token: load the
small open model **GPT-2** with Hugging Face Transformers, take the
**logits** at the last position, turn them into **probabilities** with
softmax, and list the **top-5 candidates** for four prompts. Results
go to `week7_probability_results.csv`.

## Files
- `main.py` — the complete lab program (guide Step 2, cleaned up —
  see fixes below)
- `requirements.txt` — `torch`, `transformers` (already installed on
  your laptop from the Week 5 Hugging Face prep: torch 2.15.0,
  transformers 5.23.0 — verified then, so install should be instant)
- `test_week7.py` — offline logic test with a tiny fake model
  (extra file; proves the top-k/softmax logic without a download)
- `output.txt` — a **real verified GPT-2 run** with all 20 candidates
- `week7_probability_results.csv` — the CSV from that verified run;
  your run overwrites it with your own copy
- `LAB_REPORT.md` — write-up for your record

## Run in VS Code (PowerShell terminal)
Extract `week-7` into `C:\Users\PRANAV\Desktop\KLH\Generative AI\`,
open the `week-7` folder in VS Code, then:

```powershell
..\skill\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python test_week7.py
python main.py
```

- `test_week7.py` → **4 tests, OK**
- `main.py` → **first run downloads GPT-2 (~500 MB) from Hugging
  Face** — needs internet, allow a few minutes. After that it runs
  offline from the cache. Expected top-1 results (full table in
  `output.txt`): "The cat is" → ` a` (0.064), "Artificial
  intelligence is" → ` a` (0.120), "India is a" → ` country` (0.078),
  "Machine learning helps" → ` us` (0.299).

## Guide fixes applied
1. Guide Step 4 says `pip install requirements.py` — typo. Correct:
   `python -m pip install -r requirements.txt`.
2. The guide's printed code is mangled in the document (italics ate
   the underscores/backticks in `return_tensors="pt"`, `dim=-1`,
   `start=1` and the f-strings). The delivered `main.py` is the same
   program with that formatting restored, and the per-prompt work is
   factored into `top_k_next_tokens()` so `test_week7.py` can test
   the logic directly — output format and CSV are unchanged.
3. Guide folder is `D:\KLH\Gen AI\Programs\week7` — yours is
   `C:\Users\PRANAV\Desktop\KLH\Generative AI\week-7`, as in Weeks 1–6.

## Troubleshooting
| Symptom | Cause / fix |
|---|---|
| Download stalls / retry messages from huggingface.co | Normal on a slow connection — the run retries by itself; compare two screenshots before deciding it is stuck |
| `ModuleNotFoundError: torch` / `transformers` | `(skill)` missing in prompt, or re-run the pip install line |
| Probabilities slightly differ in the last digits | Fine — CPU/library micro-differences; token ranking should be identical |
| Slow first prompt | Model loading; later prompts are fast |
