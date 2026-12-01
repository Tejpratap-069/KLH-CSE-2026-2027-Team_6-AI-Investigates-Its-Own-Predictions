# Week 7 Lab Report — Next-Token Probabilities: Logits & Top-k
**Subject: GenAI (Y25) — Student: K.Pranav (2520030477), KLH**

## Aim
Inspect next-token probabilities from a small open model: load GPT-2
with Hugging Face Transformers, extract the logits for the next
position, convert them to a probability distribution with softmax,
and examine the top-k (k = 5) candidate tokens for given prompts.

## Method
1. Load `openai-community/gpt2` tokenizer + `AutoModelForCausalLM`, set `model.eval()`.
2. For each prompt, tokenize (`return_tensors="pt"`) and run the model under `torch.no_grad()`.
3. Take `logits[0, -1, :]` — the scores for the *next* token only.
4. `torch.softmax(logits, dim=-1)` → probabilities over the full vocabulary (they sum to 1).
5. `torch.topk(probabilities, 5)` → the 5 most likely next tokens, decoded with the tokenizer.
6. Save all 20 rows (4 prompts × 5 ranks) to `week7_probability_results.csv`.

## Results (verified real run — torch 2.15.0+cpu, transformers 5.23.0)
| Prompt | Rank 1 | Rank 2 | Rank 3 | Rank 4 | Rank 5 |
|---|---|---|---|---|---|
| The cat is | ` a` 0.064336 | ` still` 0.033348 | ` not` 0.029782 | ` now` 0.023039 | ` in` 0.020841 |
| Artificial intelligence is | ` a` 0.120447 | ` the` 0.052540 | ` not` 0.043237 | ` an` 0.030922 | ` now` 0.020619 |
| India is a | ` country` 0.078008 | ` very` 0.030765 | ` nation` 0.030166 | ` major` 0.024701 | ` world` 0.019369 |
| Machine learning helps | ` us` 0.298617 | ` you` 0.126126 | ` to` 0.085233 | ` people` 0.027375 | ` the` 0.017392 |

Input token IDs: "The cat is" [464, 3797, 318] · "Artificial
intelligence is" [8001, 9542, 4430, 318] · "India is a" [21569, 318,
257] · "Machine learning helps" [37573, 4673, 5419].

## Observations
1. **The distribution is the decision.** Greedy decoding (Week 6,
   Q018) would always pick Rank 1; sampling (Q019–Q022) picks from
   this distribution — temperature reshapes it, top-k/top-p truncate it.
2. **Confidence depends on constraint.** "Machine learning helps" is
   sharply peaked (` us` at 29.9% — the phrase strongly expects an
   object), while "The cat is" is flat (top token only 6.4% — many
   continuations are plausible). Flat vs peaked distributions are
   exactly what temperature acts on.
3. **Candidates carry leading spaces** (`' a'`, `' country'`) — GPT-2's
   BPE tokens include the space, which is why `repr()` is used when
   printing them.
4. The top-5 probabilities sum to far less than 1 (e.g. 0.171 for
   "The cat is") — the remaining probability mass is spread over the
   other ~50,000 vocabulary tokens.

## Verification
- Offline logic tests (fake model): top-k ordering, best-token
  selection, probability validity — **4/4 passed**.
- Real GPT-2 run completed; CSV checked: header + 20 rows, ranks in
  descending probability order for every prompt.

## Conclusion
Logits are raw scores, softmax turns them into the next-token
probability distribution, and top-k inspection makes that
distribution visible. This is the mechanism underneath every
generation strategy covered in the Week 6 golden set.
