"""Week 7 - Next-Token Probabilities: inspect logits and top-k candidates.

Loads a small open model (GPT-2) with Hugging Face Transformers, and for
each prompt prints the top-5 most likely next tokens with their
probabilities (softmax over the last-position logits). Results are
saved to week7_probability_results.csv (4 prompts x 5 ranks = 20 rows).

First run needs internet: GPT-2 (~500 MB) downloads from Hugging Face
into the local cache; after that it runs offline.

Run:  python main.py
Offline logic check:  python test_week7.py
"""
import csv

import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

# ------------------------------------------------
# 1. Load a small open-source language model
# ------------------------------------------------
MODEL_NAME = "openai-community/gpt2"
TOP_K = 5
OUTPUT_FILE = "week7_probability_results.csv"

PROMPTS = [
    "The cat is",
    "Artificial intelligence is",
    "India is a",
    "Machine learning helps",
]


def top_k_next_tokens(prompt, tokenizer, model, top_k=TOP_K):
    """Return (input_token_ids, [(rank, token_text, token_id, probability), ...])."""
    inputs = tokenizer(prompt, return_tensors="pt")
    with torch.no_grad():
        outputs = model(**inputs)

    # Logits for the next token position (last position in the sequence)
    logits = outputs.logits[0, -1, :]

    # Convert logits into probabilities
    probabilities = torch.softmax(logits, dim=-1)

    # Get top-k candidates
    top_probs, top_ids = torch.topk(probabilities, top_k)

    candidates = []
    for rank, (token_id, probability) in enumerate(zip(top_ids, top_probs), start=1):
        token = tokenizer.decode([token_id.item()])
        candidates.append((rank, token, token_id.item(), probability.item()))
    return inputs["input_ids"][0].tolist(), candidates


def main():
    print("Loading GPT-2 model...")
    tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
    model = AutoModelForCausalLM.from_pretrained(MODEL_NAME)
    model.eval()
    print("Model loaded successfully!")

    results = []

    # ------------------------------------------------
    # 3. Inspect logits and probabilities
    # ------------------------------------------------
    for prompt in PROMPTS:
        print("\n" + "=" * 60)
        print("PROMPT:", prompt)
        print("=" * 60)

        token_ids, candidates = top_k_next_tokens(prompt, tokenizer, model)

        print("Input Token IDs:", token_ids)
        print("\nTop", TOP_K, "Next-Token Candidates:")
        print("-" * 50)

        for rank, token, token_id, prob in candidates:
            print(f"Rank: {rank} | Token: {token!r} | Probability: {prob:.6f}")
            results.append([prompt, rank, token, token_id, round(prob, 6)])

    # ------------------------------------------------
    # 4. Save results to CSV
    # ------------------------------------------------
    with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["Prompt", "Rank", "Candidate Token", "Token ID", "Probability"])
        writer.writerows(results)

    print(f"\nResults saved to {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
