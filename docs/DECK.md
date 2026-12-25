# Coding-Agent Reliability Comes From the Harness, Authority, and Verification Cage—Not Model Weights Alone

- **review_status:** draft_awaiting_meaning_review
- **claims_allowed:** false
- **Course:** Stanford CS146S: The Modern Software Developer (Fall 2026 + Fall 2025 delta)
- **Grounded In:** `research/deep-surveys/01`–`08`, `labs/lab01`–`lab08`, `data/exports/lab-verification-results.json`

---

> **Why do capable language models still stall, break invariants, and saturate code review on real repositories?** Because coding-agent reliability is bounded by the information channel, context overhead, feedback delay, and verification boundary around the model—not raw model intelligence alone.

---

## Why Coding Courses Dropped Prompt Tricks for Agent Harnesses
- **What changed:** Stanford CS146S replaced `60%–85%` of its syllabus in one year, retiring prompting tricks, Warp, and Vercel v0.
- **What replaced them:** Wire-level harness traces, production MCP + OAuth, lazy `SKILL.md` bundles, 8-pillar repo readiness, sandboxed background agents, and Week 10 MCP portals / LLM gateways.
- **Reality check:** `30%` of course grade comes from real merged pull requests across partner open-source repositories.

---

## Composing Tools and Shaped Outputs Beat 1-to-1 REST Wrappers (`information`)
- **Problem:** Live traces (`mitmweb`) expose `117`-tool catalogs (`35` built-in + `82` MCP) and `4,200`-text-piece REST dumps that break attention and stall on interactive logins.
- **Fix:** High-level composing tools, `Literal[...]` schemas, `~380`-text-piece shaped outputs, retryable-vs.-fatal errors, `dry_run` write brakes, and silent OAuth 2.0 credential refresh.
- **Experiment 01 (`500` trials):** Tool-chain completion rises from `53.4%` to `89.8%` (`+36.4` pp); payload size drops `91.0%` (`4,200 -> 380` text pieces).

---

## Lazy Skills Cut Overhead While Hooks Enforce Hard Rules (`waiting_or_movement`)
- **Problem:** Always-on tool manuals bloat every turn, while written `NEVER` rules in `CLAUDE.md` fail probabilistically as traces grow.
- **Fix:** Progressive-disclosure `SKILL.md` (`agentskills.io`) with real decision points and `3` positive + `1` near-miss negative tests; move hard invariants into deterministic `PreToolUse` / `PostToolUse` / `Stop` hooks.
- **Experiment 02 (`120` capabilities):** Per-turn overhead drops `83.4%` (`22,800 -> 3,780` text pieces); safety violations drop from `41/500` to `0/500`.

---

## Explicit Authority Maps Beat Long Context When Docs Conflict (`information`)
- **Problem:** Long context windows do not resolve Context Conflict. In `Switchyard` (Week 6), stale `README.md` and `AGENTS.md` contradict `ADR-0009` and postmortems `INC-1907` (`47` false delivered, `1,310` duplicates) and `INC-2188` (`3,904` dual-ID duplicates).
- **Fix:** Rank executable contracts and accepted ADRs above narrative onboarding docs using an explicit Authority Map.
- **Experiment 03 (`30` distracting files):** `ADR-0009` invariant accuracy jumps from `12.6%` to `89.7%` (`+77.1` pp).

---

## Immutable Feedback Cages Stop Compounding Errors and Tampering (`feedback_or_delay`)
- **Problem:** At a `15%` per-step fault rate, a `10`-step open loop succeeds only `19.8%` of the time; tamperable tests invite false-green passes.
- **Fix:** ~1-page repo context files, Factory's 8-pillar readiness audit, and Switchyard's deterministic harness (`SWITCHYARD_CLOCK` `/__admin/tick`, `/__admin/crash_at` exit `86`, immutable `bin/evaluate`).
- **Experiment 04 (`10` steps):** Open-loop `19.8%` vs. immutable feedback cage `100.0%` (tamperable tests yield `9.3%` false-green passes).

---

## Generating Code Is Cheap; Understanding and Reviewing It Is the Bottleneck (`incentive_or_proxy_gap`)
- **Problem:** Faros telemetry shows `+98%` merged PRs drive `+91%` review time; Semgrep's 11-repo study (`46` flaws) shows ungrounded LLM scanners hit `82%–86%` false positives and non-determinism.
- **Fix:** Deterministic SAST/SCA pre-filtering, adversarial second-agent critics, and semantic `explain-diff` review.
- **Experiment 05:** `2×` PR volume + `85%` FP AI scanner saturates review load (`60.6% -> 150.9%`); deterministic SAST + scoped diffs restore load to `67.6%`.

---

## Ephemeral Sandboxes and Bounded Specs Make Parallel Agents Mergeable (`feedback_or_delay`)
- **Problem:** Spawning `10` parallel agents on a shared mutable workspace with vague tickets causes state collisions and rejected pull requests.
- **Fix:** Ephemeral isolated sandboxes per task (Stripe Minions, Monaco), pre-aligned specs, local verification before PR creation, and centralized MCP portals / LLM gateways.
- **Experiment 06 (`10` parallel agents):** Maintainer PR merge rate rises from `16.8%` to `78.2%` (`+61.4` pp).

---

## Private Offline Benchmarks and Proof Checkers Replace Contaminated Boards (`boundary_constraint`)
- **Problem:** OpenAI retired SWE-bench Verified (`59.4%` flawed tests); Epoch (`>20%` defects), DeepSWE (`32%` verifier error), METR (`~50%` unmergeable), and Poolside Docker git-history leakage broke static leaderboards.
- **Fix:** Offline sanitized private evals (SWE-bench Pro V2, `642` tasks) and formal proof checkers (`Dafny` `82%`, `Verus` `44%`, `Lean 4` `27%`; `VERINA` `189` tasks; `VeriBench`).
- **Experiment 07:** Contaminated model wins public board (`79.0%` vs. `60.9%`) yet loses private merges (`26.8%` vs. `42.8%`); formal proof checkers keep false positives at `0.0%`.

---

## Byte-Identical Prefix Caching, AST Migrations, and Pinned Tool Schemas (`waiting_or_movement`)
- **Migrations & AI SRE:** Hybrid AST+LLM migrations cut Google Ads time `~50%` (`595` CLs, `500M+` LOC), Stripe `10k` LOC in `4` days, Uber `8yr -> 4yr`; post-alert AI SRE (`AIOpsLab`, `ITBench`) replaces pre-alert noise.
- **Cache & Security:** Byte-identical key-value prefix caching (`~90%` read discount) + `60%` fast-model routing beats unstable prefixes; schema hash pinning + microVMs block `OWASP MCP03:2025` rug pulls and docstring exfiltration.
- **Experiment 08 (`80` turns):** Session cost drops `89.7%` (`$22.88 -> $2.36`).
