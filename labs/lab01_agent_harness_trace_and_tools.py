"""Lab 01: MCP Ergonomic Typed Schemas & Structured Errors vs. Raw Vendor JSON Dumps."""
from __future__ import annotations
import random

def simulate() -> dict:
    rng = random.Random(14601)
    trials = 500
    raw_ok, ergo_ok = 0, 0
    for _ in range(trials):
        # Raw API wrapper: prose-only schema + traceback crashes turn on transient error
        if rng.random() > 0.34 and rng.random() > 0.25:
            raw_ok += 1
        # Ergonomic MCP: Literal schema + structured retryable error allows 2-step recovery
        if rng.random() > 0.04 and (rng.random() > 0.25 or rng.random() > 0.25):
            ergo_ok += 1
    return {
        "lab_id": "lab01_agent_harness_trace_and_tools",
        "topic": "01-agent-harness-trace-and-tools",
        "fundamental_limit": "information",
        "metrics": {
            "trials": trials,
            "raw_wrapper_completion_pct": round(raw_ok / trials * 100, 1),
            "ergonomic_mcp_completion_pct": round(ergo_ok / trials * 100, 1),
            "raw_payload_tokens": 4200,
            "shaped_payload_tokens": 380,
        },
        "takeaway": f"Typed schemas, shaped outputs (4200->380 tokens), and structured retryable errors lift tool-chain completion from {raw_ok/trials*100:.1f}% to {ergo_ok/trials*100:.1f}%.",
    }
