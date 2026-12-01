"""Lab 08: 80-Turn Coding Loop KV Prompt-Cache Prefix Stability & Tiered Routing Cost."""
from __future__ import annotations

def simulate() -> dict:
    base_prefix, growth, out_tok, turns = 12000, 1100, 350, 80
    uncached, cached_routed = 0.0, 0.0
    for t in range(turns):
        ctx = base_prefix + t * growth
        uncached += (ctx * 5.0 + out_tok * 25.0) / 1e6
        is_fast = (t % 10) < 6
        c_read = 0.01 if is_fast else 0.50
        c_write = 0.125 if is_fast else 6.25
        o_rate = 0.35 if is_fast else 25.00
        if t > 0:
            cached_routed += (ctx * 0.90 * c_read + ctx * 0.10 * c_write + out_tok * o_rate) / 1e6
        else:
            cached_routed += (ctx * (0.10 if is_fast else 5.0) + out_tok * o_rate) / 1e6
    savings = round((1 - cached_routed / uncached) * 100, 1)
    return {
        "lab_id": "lab08_migrations_ai_sre_cache_and_supply_chain_security",
        "topic": "08-migrations-ai-sre-cache-and-supply-chain-security",
        "fundamental_limit": "waiting_or_movement",
        "metrics": {
            "turns": turns,
            "uncached_frontier_usd": round(uncached, 2),
            "prefix_cached_tiered_usd": round(cached_routed, 2),
            "cost_reduction_pct": savings,
        },
        "takeaway": f"Over 80 agent turns, byte-identical KV prompt caching + 60% fast-model routing cuts cost by {savings:.1f}% (${uncached:.2f} -> ${cached_routed:.2f}).",
    }
