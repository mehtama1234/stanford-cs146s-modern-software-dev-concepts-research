"""Lab 02: Always-On MCP Schemas vs. Progressive-Disclosure Skills & Deterministic Hooks."""
from __future__ import annotations
import random

def simulate() -> dict:
    rng = random.Random(14602)
    n_caps = 120
    mcp_tokens = n_caps * 190
    skill_tokens = n_caps * 28 + 420
    prompt_only_violations = sum(1 for _ in range(500) if rng.random() < 0.085)
    hook_violations = 0
    return {
        "lab_id": "lab02_skills_hooks_and_progressive_disclosure",
        "topic": "02-skills-hooks-and-progressive-disclosure",
        "fundamental_limit": "waiting_or_movement",
        "metrics": {
            "capabilities": n_caps,
            "mcp_always_on_tokens": mcp_tokens,
            "lazy_skill_tokens": skill_tokens,
            "token_reduction_pct": round((1 - skill_tokens / mcp_tokens) * 100, 1),
            "prompt_only_safety_violations_per_500": prompt_only_violations,
            "deterministic_hook_violations_per_500": hook_violations,
        },
        "takeaway": f"At 120 capabilities, lazy skills cut per-turn overhead by {(1-skill_tokens/mcp_tokens)*100:.1f}% ({mcp_tokens}->{skill_tokens} tokens) while deterministic hooks cut safety violations from {prompt_only_violations}/500 to 0/500.",
    }
