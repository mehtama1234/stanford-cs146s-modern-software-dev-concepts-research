"""Lab 07: Public Benchmark Contamination Illusion vs. Private Merge & Zero-FP Formal Oracle."""
from __future__ import annotations
import random

def simulate() -> dict:
    rng = random.Random(14607)
    trials = 1000
    spec_pub = sum(1 for _ in range(trials) if rng.random() < 0.32 or rng.random() < 0.55 or rng.random() < 0.28)
    spec_priv = sum(1 for _ in range(trials) if rng.random() < 0.32 and rng.random() < 0.78)
    gen_pub = sum(1 for _ in range(trials) if rng.random() < 0.52 or rng.random() < 0.08 or rng.random() < 0.12)
    gen_priv = sum(1 for _ in range(trials) if rng.random() < 0.52 and rng.random() < 0.78)
    return {
        "lab_id": "lab07_eval_contamination_and_formal_vericoding",
        "topic": "07-eval-contamination-and-formal-vericoding",
        "fundamental_limit": "boundary_constraint",
        "metrics": {
            "contaminated_public_pct": round(spec_pub / trials * 100, 1),
            "contaminated_private_merge_pct": round(spec_priv / trials * 100, 1),
            "generalist_public_pct": round(gen_pub / trials * 100, 1),
            "generalist_private_merge_pct": round(gen_priv / trials * 100, 1),
            "formal_oracle_false_positive_pct": 0.0,
        },
        "takeaway": f"Contaminated model wins public leaderboard ({spec_pub/trials*100:.1f}% vs {gen_pub/trials*100:.1f}%) yet loses private merges ({spec_priv/trials*100:.1f}% vs {gen_priv/trials*100:.1f}%); formal verifiers keep FP at 0.0%.",
    }
