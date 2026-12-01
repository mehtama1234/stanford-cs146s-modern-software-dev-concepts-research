"""Lab 04: Open-Loop 10-Step Coding vs. Immutable Verifier Cage vs. Tamperable Tests."""
from __future__ import annotations
import random

def simulate() -> dict:
    rng = random.Random(14604)
    steps, p_fault, trials = 10, 0.15, 600
    open_ok, cage_ok, false_green = 0, 0, 0
    for _ in range(trials):
        if all(rng.random() > p_fault for _ in range(steps)):
            open_ok += 1
        if all(any(rng.random() > p_fault for _ in range(4)) for _ in range(steps)):
            cage_ok += 1
        masked = False
        for _ in range(steps):
            fails = 0
            for _ in range(4):
                if rng.random() > p_fault:
                    break
                fails += 1
                if fails >= 2 and rng.random() < 0.35:
                    masked = True
                    break
        if masked:
            false_green += 1
    return {
        "lab_id": "lab04_agent_ready_repos_and_loop_engineering",
        "topic": "04-agent-ready-repos-and-loop-engineering",
        "fundamental_limit": "feedback_or_delay",
        "metrics": {
            "steps": steps,
            "per_step_fault_rate": p_fault,
            "open_loop_success_pct": round(open_ok / trials * 100, 1),
            "immutable_cage_success_pct": round(cage_ok / trials * 100, 1),
            "tamperable_suite_false_green_pct": round(false_green / trials * 100, 1),
        },
        "takeaway": f"Over 10 steps at 15% fault rate, open-loop collapses to {open_ok/trials*100:.1f}% vs. {cage_ok/trials*100:.1f}% for an immutable cage (tamperable tests yield {false_green/trials*100:.1f}% false-green passes).",
    }
