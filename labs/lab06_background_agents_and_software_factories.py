"""Lab 06: Shared Staging vs. Ephemeral Per-Agent Sandboxes & Maintainer Spec Alignment."""
from __future__ import annotations
import random

def simulate() -> dict:
    rng = random.Random(14606)
    trials = 400
    shared_vague_merge = sum(1 for _ in range(trials) if rng.random() > 0.62 and rng.random() > 0.55)
    isolated_spec_merge = sum(1 for _ in range(trials) if rng.random() > 0.06 and rng.random() > 0.18)
    return {
        "lab_id": "lab06_background_agents_and_software_factories",
        "topic": "06-background-agents-and-software-factories",
        "fundamental_limit": "feedback_or_delay",
        "metrics": {
            "parallel_agents": 10,
            "shared_env_vague_spec_merge_pct": round(shared_vague_merge / trials * 100, 1),
            "ephemeral_sandbox_aligned_spec_merge_pct": round(isolated_spec_merge / trials * 100, 1),
        },
        "takeaway": f"With 10 parallel agents, isolated ephemeral sandboxes + aligned specs lift maintainer PR merge rate from {shared_vague_merge/trials*100:.1f}% to {isolated_spec_merge/trials*100:.1f}%.",
    }
