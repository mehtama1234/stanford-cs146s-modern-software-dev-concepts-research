# ForgeOS — Shared Kernel & System Design Architecture

review_status: "draft_awaiting_meaning_review"
claims_allowed: false

## 1. Closed-Loop Software-Factory Architecture

All four ForgeOS products share **one deterministic kernel** so that every production incident, postmortem, and code review automatically strengthens the context, sandboxes, and gateways for the next agent run:

```text
  [1. AuthorityFabric (Product A)]                 [2. CageRunner (Product B)]
  - Authority Map (contracts > ADR > postmortem)   - Ephemeral microVM per task
  - ~1-page AGENTS.md + lazy SKILL.md bundles      - Virtual clock (/__admin/clock)
  - Byte-identical sorted KV prompt prefix         - Crash points (/__admin/crash_at, exit 86)
                   │                               - Read-only bin/evaluate + Dafny/Verus/Lean
                   ▼                                                │
           Verified Context Pack  ─────────────────────────►  Verified Patch + Proof
                                                                    │
                                                                    ▼
  [4. PinGate (Product D)]                         [3. ExplainGate (Product C)]
  - Cryptographic MCP schema hash pinning          - Deterministic SAST/SCA + typecheck gate
  - dry_run write brakes + silent OAuth 2.0        - Adversarial second-agent critic
  - Prefix-stable KV cache + 60% tiered routing    - Semantic explain-diff invariant summary
  - Post-alert AI SRE (AIOpsLab / ITBench)         - Queue utilization guard (< 75%)
                   ▲                                                │
                   └────────── Merged Code & Incident Postmortem ◄──┘
```

---

## 2. Shared Data Contracts (Cross-Product Primitives)

| Contract | Producer | Consumers | Key Fields & Invariants |
| :--- | :--- | :--- | :--- |
| **`AuthorityPack`** | `AuthorityFabric` | `CageRunner`, `ExplainGate`, `PinGate` | `authority_rank[]`, `pinned_sha256`, `active_skills[]`, `byte_stable_prefix_hash` |
| **`CageVerdict`** | `CageRunner` | `ExplainGate`, `PinGate` | `sandbox_id`, `evaluator_digest` (read-only), `virtual_clock_scenarios[]`, `formal_sorry_count` (`0`), `pass_at_k` |
| **`SemanticDiffBrief`** | `ExplainGate` | Human Reviewer, `signal-desk-ui` | `sast_deterministic_findings[]`, `critic_invariants[]`, `concept_groups[]`, `queue_util_pct` |
| **`PinnedToolManifest`** | `PinGate` | All Agents | `server_id`, `schema_sha256`, `read_only_hint`, `dry_run_supported`, `egress_allowlist[]`, `oauth_refresh_mode` |

---

## 3. Integration With the Broader Ecosystem

1. **`agent-os-platform`:** `AuthorityPack` feeds AgentOS run planning; `CageVerdict` maps directly to AgentOS `pass^k` promotion gates and `ForgeProof` MicroVM sandboxes; `PinnedToolManifest` aligns with AgentOS fail-closed WebMCP manifest generation and vLLM TITO proxy routing.
2. **`frontier-signal-atlas`:** `papers/findings-ledger.json` and `vision/PRODUCTS-A-B-C-D-SPECS.md` roll up directly into the Atlas cross-theme portfolio and `/fabric` → `/agents` planning flows.
3. **`signal-desk-ui`:** `site/vision.html` renders the Papers & Findings Board, 5-Rung `TraceabilityDrawer`, and ForgeOS Portfolio/Economics/Kill-Switch Boards using the bundled `site/sd-kit/site.css` tokens and OFL typography (`Fraunces`, `Source Serif 4`, `IBM Plex Sans Condensed`, `IBM Plex Mono`) with zero external CDN dependencies.
