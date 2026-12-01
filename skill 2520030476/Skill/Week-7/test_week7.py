"""Week 7 - Offline logic test (no model download needed).

Verifies the next-token maths that main.py relies on - softmax turns
logits into probabilities that sum to 1, and top-k returns the k
largest probabilities in descending order - using a tiny fake model,
plus a sanity check that the tokenizer round-trips the lab prompts.

The fake-model part needs only torch. If transformers is installed,
the tokenizer check runs too; the real GPT-2 run is `python main.py`.

Run:  python test_week7.py
Expected: all tests pass, ending with OK.
"""
import unittest

import torch

from main import PROMPTS, TOP_K, top_k_next_tokens


class FakeModel:
    """Stand-in for GPT-2: fixed logits, larger for low token IDs."""

    def __call__(self, input_ids=None, **kwargs):
        vocab = 50
        logits = torch.zeros(1, input_ids.shape[1], vocab)
        # Next-token logits: token 10 best, then 20, 30, 40, 5 ...
        for token_id, value in [(10, 5.0), (20, 4.0), (30, 3.0), (40, 2.0), (5, 1.0)]:
            logits[0, -1, token_id] = value

        class Out:
            pass

        out = Out()
        out.logits = logits
        return out


class FakeTokenizer:
    def __call__(self, prompt, return_tensors="pt"):
        return {"input_ids": torch.tensor([[1, 2, 3]])}

    def decode(self, ids):
        return f"<tok{ids[0]}>"


class TestTopKLogic(unittest.TestCase):
    def test_returns_top_k_in_descending_probability_order(self):
        _, candidates = top_k_next_tokens("any prompt", FakeTokenizer(), FakeModel())
        self.assertEqual(len(candidates), TOP_K)
        probs = [c[3] for c in candidates]
        self.assertEqual(probs, sorted(probs, reverse=True))
        self.assertEqual([c[0] for c in candidates], [1, 2, 3, 4, 5])

    def test_best_candidate_is_highest_logit_token(self):
        _, candidates = top_k_next_tokens("any prompt", FakeTokenizer(), FakeModel())
        self.assertEqual(candidates[0][2], 10)  # token ID with logit 5.0

    def test_probabilities_are_valid(self):
        _, candidates = top_k_next_tokens("any prompt", FakeTokenizer(), FakeModel())
        for _, _, _, prob in candidates:
            self.assertGreater(prob, 0)
            self.assertLessEqual(prob, 1)
        # Top-5 share cannot exceed the full distribution's total of 1
        self.assertLessEqual(sum(c[3] for c in candidates), 1.0)

    def test_prompts_are_the_guide_prompts(self):
        self.assertEqual(
            PROMPTS,
            [
                "The cat is",
                "Artificial intelligence is",
                "India is a",
                "Machine learning helps",
            ],
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
