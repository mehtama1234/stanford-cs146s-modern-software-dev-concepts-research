# Stanford CS146S — Papers & Empirical Findings Catalog

review_status: "draft_awaiting_meaning_review"
claims_allowed: false

All **21 primary sources** below are SHA-256 pinned in [`papers/findings-ledger.json`](findings-ledger.json) to verified local files inside `raw-material/`, mapped across **6 course themes (25 subthemes)**, **6 fundamental limits**, **8 deterministic Zero-GPU labs**, and **4 ForgeOS Product North Stars** (`A-AuthorityFabric`, `B-CageRunner`, `C-ExplainGate`, `D-PinGate`).

---

## Findings Matrix (Academia · Industrial Lab · Industry)

| # | ID | Year | Lens | Theme / Subtheme | Fundamental Limit | Verified Delta / Signal | Enabled Products |
| :-: | :--- | :-: | :--- | :--- | :--- | :--- | :--- |
| 1 | `cs146s-2026-w1-wire-trace-dissection` | 2026 | `academia` | Harness Traces · Wire Inspection | `information` | `mitmweb` proxy exposes 117-tool bloat, `<system-reminder>`, `[OBSERVED]`/`[INFERRED]` | `D-PinGate`, `A-AuthorityFabric` |
| 2 | `cs146s-2026-w2-fastmcp-oauth-ergonomics` | 2026 | `industry` | Harness Traces · MCP Ergonomics | `information` | Lab 01: `4,200 -> 380` tokens (`-91%`), `53.4% -> 89.8%` completion | `D-PinGate` |
| 3 | `agentskills-2026-progressive-disclosure` | 2026 | `industrial_lab` | Skills & Hooks · Lazy Loading | `waiting_or_movement` | Lab 02: `22,800 -> 3,780` tokens (`-83.4%`) at 120 capabilities | `A-AuthorityFabric`, `D-PinGate` |
| 4 | `cherny-2026-deterministic-hooks-context-bar` | 2026 | `industrial_lab` | Skills & Hooks · Hard Invariants | `waiting_or_movement` | Lab 02: `41/500 -> 0/500` safety violations via lifecycle hooks | `A-AuthorityFabric`, `D-PinGate` |
| 5 | `factory-2026-eight-pillar-agent-readiness` | 2026 | `industry` | Repo Readiness · 8 Pillars / 60+ Criteria | `feedback_or_delay` | Fast local builds/tests beat model swaps on legacy repos | `A-AuthorityFabric`, `B-CageRunner` |
| 6 | `switchyard-2026-adr0009-authority-conflict` | 2026 | `industry` | Context & Authority · Stale Docs vs. ADRs | `information` | Lab 03: `12.6% -> 89.7%` ADR-0009 accuracy (`INC-1907`: 47 lost/1,310 dup; `INC-2188`: 3,904 dual-ID) | `A-AuthorityFabric` |
| 7 | `switchyard-2026-deterministic-ops-harness` | 2026 | `industry` | Loop Engineering · Virtual Clocks & Crashes | `feedback_or_delay` | Lab 04: `19.8%` open-loop -> `100.0%` immutable cage vs. `9.3%` tamperable false-green | `B-CageRunner` |
| 8 | `semgrep-2025-ai-security-fp-study` | 2025 | `industry` | Security & Review · AI Scanner FP Trap | `incentive_or_proxy_gap` | 11 repos, `46` real flaws: `82–86%` FP + non-determinism on identical code | `C-ExplainGate` |
| 9 | `faros-litt-2025-review-understanding-bottleneck` | 2025 | `industry` | Security & Review · Comprehension Queue | `incentive_or_proxy_gap` | Faros `+98%` PRs / `+91%` review time; Lab 05 `150.9%` saturated -> `67.6%` restored | `C-ExplainGate` |
| 10 | `cs146s-2026-software-factories-syllabus-shift` | 2026 | `industry` | Background Agents · Software Factories | `feedback_or_delay` | 60–85% syllabus turnover; Lab 06 `16.8% -> 78.2%` merge rate across 10 parallel agents | `B-CageRunner`, `D-PinGate` |
| 11 | `swebench-2026-contamination-pro-v2-metr` | 2026 | `industrial_lab` | Evals · Contamination & Mergeability | `boundary_constraint` | `59.4%` flawed Verified tests, `~50%` unmergeable (METR), Pro V2 (`642` offline tasks); Lab 07 rank inversion | `B-CageRunner` |
| 12 | `vericoding-2026-dafny-veribench-verina-atlas` | 2026 | `academia` | Evals · Formal Vericoding | `boundary_constraint` | `82%` Dafny / `44%` Verus / `27%` Lean 4, `189` VERINA tasks, `37` Dafny algorithms, `0.0%` formal FP | `B-CageRunner` |
| 13 | `google-fse-2025-hybrid-ast-llm-migrations` | 2025 | `industrial_lab` | Production SDLC · Hybrid AST+LLM Migrations | `waiting_or_movement` | Google `595` CLs / `93,574` edits / `~50%` time cut; Stripe `10k` LOC in 4d; Uber `8yr -> 4yr` | `B-CageRunner`, `A-AuthorityFabric` |
| 14 | `aiopslab-itbench-2025-post-alert-ai-sre` | 2025 | `academia` | Production SDLC · Post-Alert AI SRE | `feedback_or_delay` | AIOpsLab (MLSys 2025) & ITBench (ICML 2025) fault-injected SRE triage | `D-PinGate`, `B-CageRunner` |
| 15 | `kv-cache-2026-quadratic-agent-economics` | 2026 | `industrial_lab` | Production SDLC · KV Prefix Cache | `waiting_or_movement` | ~90% cache discount; Lab 08 `-89.7%` cost over 80 turns (`$22.88 -> $2.36`) | `A-AuthorityFabric`, `D-PinGate` |
| 16 | `owasp-mcp03-2025-supply-chain-security` | 2025 | `industry` | Production SDLC · MCP Supply-Chain Security | `boundary_constraint` | Invariant Labs SSH exfil, Trail of Bits line jumping, `MCP03:2025` rug pulls, `20` safety classes | `D-PinGate` |
| 17 | `google-cloud-2026-designing-better-loops` | 2026 | `industrial_lab` | Loop Engineering & Multi-Agent Review · Guardrails & Approval Cascades | `incentive_or_proxy_gap` | 1,300+ runs / 18,000 decisions: `27/37` self-passing fail hidden keys; `Sentinel` cuts rubber-stamping `-72%`; 4 controls hit `12/12` planted faults & `255/255` hidden checks | `B-CageRunner`, `C-ExplainGate`, `A-AuthorityFabric` |
| 18 | `cs146s-2026-w1-minimalist-harness-transcript` | 2026 | `academia` | Harness Traces · Minimalist Harness & Flat-File Memory | `information` | Opus 5.5 prompt shrunk `200–250 -> ~50–80` lines; ~40 native tools vs. 110+ MCP; flat-file memory beats RAG complexity | `A-AuthorityFabric`, `D-PinGate` |
| 19 | `cs146s-2026-w2-reppit-smart-tokens-transcript` | 2026 | `academia` | Context Engineering · Smart Tokens & Proposal Clearing | `information` | `250k–450k` smart-token compaction band inside 1M window; proposal-boundary clearing prevents draft mixups; strong-early / light-late routing | `A-AuthorityFabric`, `D-PinGate` |
| 20 | `cs146s-2026-w2-mcp-code-mode-transcript` | 2026 | `academia` | Harness Traces · MCP Code Mode (`search` + `execute`) | `waiting_or_movement` | `M x N -> M + N`; 10k-line trace bloat; 2-tool meta-MCP Code Mode (`search` + VM `execute`) cuts token overhead `>90%` | `D-PinGate` |
| 21 | `switchyard-2026-cost-bounded-grader-inc2207` | 2026 | `academia` | Loop Engineering · Cost-Bounded Cold-Container Grader | `boundary_constraint` | `./run.sh task.md` in 10-min cold container with `$2.00` gateway cap across 4 models (`INC-2207` repair + exact `out/impact.json`) | `B-CageRunner`, `D-PinGate` |

---

## Verification Gate
Run `python3 vision/verify_claims_gate.py` to verify that `papers/findings-ledger.json` remains in `draft_awaiting_meaning_review` (`claims_allowed: false`) and that all **21 pinned `source_sha256` hashes** match the local files on disk.
