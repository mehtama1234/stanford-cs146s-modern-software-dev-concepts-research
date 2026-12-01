#!/usr/bin/env python3
"""Run all 8 deterministic Zero-GPU verification labs and write data/exports/lab-verification-results.json."""
from __future__ import annotations

import importlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "labs"))

LAB_MODULES = [
    "lab01_agent_harness_trace_and_tools",
    "lab02_skills_hooks_and_progressive_disclosure",
    "lab03_context_engineering_specs_and_authority_maps",
    "lab04_agent_ready_repos_and_loop_engineering",
    "lab05_security_review_and_understanding_bottleneck",
    "lab06_background_agents_and_software_factories",
    "lab07_eval_contamination_and_formal_vericoding",
    "lab08_migrations_ai_sre_cache_and_supply_chain_security",
]

def main() -> int:
    results = []
    for mod_name in LAB_MODULES:
        mod = importlib.import_module(mod_name)
        res = mod.simulate()
        for key in ("lab_id", "topic", "fundamental_limit", "metrics", "takeaway"):
            assert key in res, f"missing {key} in {mod_name}"
        results.append(res)
        print(f"PASS {res['lab_id']}: {res['takeaway']}")
    out_path = ROOT / "data" / "exports" / "lab-verification-results.json"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps({"lab_count": len(results), "labs": results}, indent=2) + "\n", encoding="utf-8")
    print(f"OK: {len(results)}/8 Zero-GPU verification labs passed -> {out_path}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
