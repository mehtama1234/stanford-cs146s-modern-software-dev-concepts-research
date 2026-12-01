"""Lab 03: Switchyard Stale AGENTS.md vs. Accepted ADR-0009 Under Context Distraction."""
from __future__ import annotations
import math, random

def simulate() -> dict:
    rng = random.Random(14603)
    noise, trials = 30, 1600
    no_map = sum(1 for _ in range(trials) if rng.random() < max(0.05, 0.28 * math.exp(-0.025 * noise)))
    with_map = sum(1 for _ in range(trials) if rng.random() < max(0.75, 0.98 * math.exp(-0.003 * noise)))
    return {
        "lab_id": "lab03_context_engineering_specs_and_authority_maps",
        "topic": "03-context-engineering-specs-and-authority-maps",
        "fundamental_limit": "information",
        "metrics": {
            "distracting_files": noise,
            "no_authority_map_accuracy_pct": round(no_map / trials * 100, 1),
            "with_authority_map_accuracy_pct": round(with_map / trials * 100, 1),
        },
        "takeaway": f"At 30 distracting files, an explicit Authority Map lifts Switchyard ADR-0009 invariant accuracy from {no_map/trials*100:.1f}% to {with_map/trials*100:.1f}%.",
    }
