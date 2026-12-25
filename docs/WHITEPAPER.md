# Reliable Coding Agents Come From Tight Harnesses, Clear Authority, and Deterministic Verification—Not Raw Model Size

- **review_status:** draft_awaiting_meaning_review
- **claims_allowed:** false
- **Course:** Stanford CS146S: The Modern Software Developer (Fall 2026 + Fall 2025 delta)
- **Primary Evidence Base:** `research/deep-surveys/01-agent-harness-trace-and-tools.md` through `08-migrations-ai-sre-cache-and-supply-chain-security.md`, `labs/lab01`–`lab08`, and `data/exports/lab-verification-results.json`

---

> **Why do coding agents with strong underlying language models still fail on real engineering repositories, burn excess inference spend, and flood human reviewers with unmergeable code?** Because software reliability is governed by the surrounding harness, authority hierarchy, verification cage, and review interface—where noisy tool outputs, stale docs, tamperable tests, and unpinned external tools break the system even when the model is capable.

## 1. Executive Thesis

Stanford CS146S (Fall 2025 to Fall 2026) replaced `60%–85%` of its syllabus in a single year, retiring introductory prompting tricks, Warp, and Vercel v0 to focus on harness internals, production tool interfaces, repository readiness, sandboxed background agents, and enterprise governance—with `30%` of the course grade tied to real merged pull requests across `15` partner open-source repositories.

Across eight core engineering domains and their verification experiments, a single conclusion holds: **the harness, context structure, and verification boundary—not raw model size alone—govern whether a coding agent ships reliable software.**

Every failure mode maps to one of four fundamental limits:

| Fundamental Limit | Core Failure Mode | Verified Engineering Fix |
| :--- | :--- | :--- |
| **`information`** | Raw 4,200-text-piece REST dumps, free-form inputs, and stale docs contradicting accepted decisions | Typed schemas, 380-text-piece shaped outputs, structured errors, and explicit Authority Maps |
| **`waiting_or_movement`** | Loading 120 always-on capabilities every turn; quadratic $O(T^2)$ multi-turn replay; 500M-LOC migrations | Lazy `SKILL.md` progressive disclosure, byte-identical prefix caching, tiered routing, hybrid AST+LLM migrations |
| **`feedback_or_delay`** | Compounding 15% per-step errors in open loops; 6-hour retry waits; shared mutable devboxes | Immutable verification cages, virtualized clocks, crash injection, and isolated ephemeral sandboxes |
| **`incentive_or_proxy_gap`** & **`boundary_constraint`** | Measuring lines written while saturating human review; public leaderboard memorization and container leaks | Deterministic SAST + scoped `explain-diff` review; offline private benchmarks and formal proof checkers |

---

## 2. The Eight Engineering Pillars

### Pillar 1: Harness Traces, Tool Ergonomics, and Silent OAuth (`information`)
A coding agent is a deterministic client-side loop exchanging messages with a stateless next-word-piece model. Dissecting live traffic with `mitmweb` reveals bloated catalogs (`117` tools: `35` built-in + `82` MCP), mid-turn `<system-reminder>` injections, and `4,200`-text-piece REST payloads that crowd out attention. Wrapping existing REST endpoints 1-to-1 fails because LLMs need high-level composing tools, strict `Literal[...]` schemas, shaped outputs (`~380` text pieces), retryable-vs.-fatal error payloads, `dry_run` write brakes, and silent OAuth 2.0 credential refresh.
- **Lab 01 Verification (`500` trials):** Typed schemas, shaped outputs (`4,200 -> 380` text pieces), and structured errors lift multi-step tool-chain completion from `53.4%` to `89.8%` (`+36.4` percentage points).

### Pillar 2: Progressive Disclosure Skills and Deterministic Hooks (`waiting_or_movement`)
Stuffing every workflow manual into turn 0 forces the system to read and move tens of thousands of irrelevant text pieces on every turn, while written `NEVER` rules in `CLAUDE.md` fail probabilistically under long traces. Lazy `SKILL.md` bundles (`agentskills.io`) keep only a short routing header loaded until triggered, require a real decision point, manual-first validation, and `3` positive + `1` near-miss negative trigger tests. Hard invariants (formatting, secret redaction, blocked commands, green-test stop gates) move into deterministic lifecycle hooks outside the model.
- **Lab 02 Verification (`120` capabilities):** Lazy skills cut per-turn overhead by `83.4%` (`22,800 -> 3,780` text pieces), while deterministic hooks cut safety violations from `41/500` (`8.2%`) to `0/500` (`0.0%`).

### Pillar 3: Context Engineering, Specs, and Authority Maps (`information`)
Long context windows do not resolve contradictory repository truth. Real codebases suffer from Context Poisoning, Context Distraction, Context Confusion, and Context Conflict. In CS146S Week 6 (`Switchyard`), stale `README.md` and `AGENTS.md` files claim at-most-once delivery, `5` retries, `api`-assigned IDs, and `60s` leases—contradicting `ADR-0009` (at-least-once delivery, `6` attempts `30s/2m/10m/1h/6h`, `router`-assigned IDs, `120s` leases) and incident postmortems `INC-1907` (`47` false delivered across `19` merchants; `1,310` duplicates across `204` merchants) and `INC-2188` (`3,904` dual-ID duplicates across `212` endpoints / `87` merchants). An explicit **Authority Map** ranks executable contracts and accepted ADRs above narrative docs.
- **Lab 03 Verification (`30` distracting files):** An explicit Authority Map lifts Switchyard `ADR-0009` invariant accuracy from `12.6%` to `89.7%` (`+77.1` percentage points).

### Pillar 4: Agent-Ready Repositories and Loop Engineering (`feedback_or_delay`)
At a `15%` per-step fault rate, a `10`-step open-loop task succeeds only $(0.85)^{10} \approx 19.7\%$ of the time. CS146S pairs ~1-page high-signal repo context files (Week 4) and Factory's 8-pillar / 60+ criteria readiness audit across 3 contrasting repos (Week 5) with Switchyard's deterministic operations harness (`contracts/harness.md`): isolated `SWITCHYARD_STATE` and `SWITCHYARD_PORT_BASE` (`7100` `+1/+2/+3/+4`), virtualized `SWITCHYARD_CLOCK` (`/__admin/tick` advancing `6h` backoffs in milliseconds), deterministic `/__admin/crash_at` exits (status `86` across `api` 1–4, `router` 1–4, `worker` 1–9), and an immutable `bin/evaluate` cage over `scenarios/01`–`03`.
- **Lab 04 Verification (`10` steps, `15%` fault rate):** Open-loop succeeds `19.8%`, an immutable feedback cage reaches `100.0%`, and a tamperable test suite yields `9.3%` false-green passes.

### Pillar 5: Security Review and the Understanding Bottleneck (`incentive_or_proxy_gap`)
Generating code is cheap; reviewing and trusting it is the binding constraint. Faros telemetry shows high AI adoption lifts merged pull requests by `+98%` while driving review time up `+91%`. Semgrep's 11-repo study (`46` real flaws) shows ungrounded LLM security scanners suffer an `82%–86%` false-positive rate and behave non-deterministically on identical code. Combining deterministic SAST/SCA, an adversarial critic pass, and semantic diff explanations (`explain-diff`) restores human comprehension.
- **Lab 05 Verification:** Doubling PR volume with an `85%` false-positive AI scanner pushes reviewer queue utilization from `60.6%` to `150.9%` (saturated); deterministic SAST + scoped diffs restore load to `67.6%`.

### Pillar 6: Background Agents and Software Factories (`feedback_or_delay`)
Production factories such as Stripe Minions and Monaco workspaces run asynchronous issue-to-PR agents by enforcing four invariants: ephemeral isolated sandboxes per task, pre-aligned bounded specifications, local deterministic verification before opening a pull request, and Week 10 centralized MCP portals and LLM gateways for auditability and spend control.
- **Lab 06 Verification (`10` parallel agents):** Isolated ephemeral sandboxes + pre-aligned specs lift maintainer PR merge rate from `16.8%` (shared environment + vague specs) to `78.2%` (`+61.4` percentage points).

### Pillar 7: Evaluation Contamination and Formal Vericoding (`boundary_constraint`)
Static public coding benchmarks fractured under contamination and broken verifiers: OpenAI retired SWE-bench Verified (Feb 23, 2026) after finding `59.4%` flawed tests; Epoch AI found `>20%` scoring defects; DeepSWE found `32%` verifier errors; METR found `~50%` of passing patches are unmergeable; and Poolside disclosed Docker git-history leakage (Apr 29, 2026), prompting SWE-bench Pro V2 (`642` offline tasks, `50`-minute budget). Formal vericoding pairs LLM search with mathematical proof checkers (`Dafny` `82%`, `Verus/Rust` `44%`, `Lean 4` `27%`; `VERINA` `189` tasks; Nov 2026 Dafny `37` graph algorithms; Stanford `VeriBench` tracking `sorry` stubs).
- **Lab 07 Verification:** A contaminated model wins the public board (`79.0%` vs. `60.9%`) yet loses on private mergeable repos (`26.8%` vs. `42.8%`); formal proof checkers enforce `0.0%` false positives.

### Pillar 8: Migrations, Post-Alert AI SRE, Prefix Caching, and Supply-Chain Security (`waiting_or_movement`)
Beyond greenfield code, four production systems govern enterprise engineering:
1. **Hybrid AST + LLM Migrations:** Google Ads (`arXiv:2504.09691`, `39` migrations, `595` CLs, `93,574` edits in `500M+` LOC: `74.45%` changes / `69.46%` edits LLM-generated, `~50%` time cut), Stripe (`10k`-LOC Scala to Java in `4` days), and Uber (Java to Kotlin cut from `8` years to `4` years).
2. **Post-Alert AI SRE:** Moving from pre-alert noise to post-alert root-cause diagnosis, benchmarked on `AIOpsLab` (MLSys 2025) and `ITBench` (ICML 2025) and deployed across Resolve AI (`$125M` Series A), Traversal, Datadog Bits AI SRE, and CNCF HolmesGPT.
3. **Key-Value Prefix Caching & Tiered Routing:** Keeping prompt prefixes byte-identical captures `~90%` cache-read discounts (`$0.10/M -> $0.01/M`, `1.25×` write), whereas a single unstable byte snaps cost back to quadratic $O(T^2)$ replay.
4. **MCP Supply-Chain Security:** Defending against docstring tool poisoning (Invariant Labs SSH-key exfiltration), Trail of Bits line jumping, and `OWASP MCP03:2025` rug pulls (`arXiv:2601.17548`, `arXiv:2603.21642`, `MCPTox`, `MCP-SafetyBench` `20` classes, `Log-To-Leak` `arXiv:2610.36108`) via schema hash pinning, microVM sandboxes, egress allowlists, and human write approvals.
- **Lab 08 Verification (`80` turns):** Byte-identical key-value prefix caching + `60%` fast-model routing cuts session cost by `89.7%` (`$22.88 -> $2.36`).

---

## 3. Evidence Boundaries & Verification Summary

All deterministic simulation experiments in `labs/run_all_labs.py` pass and emit `data/exports/lab-verification-results.json`. Published figures (Semgrep, Faros, Google ACM FSE 2025, SWE-bench audits, Vericoding, and MCP security studies) are pinned to `raw-material/readings/curated-studies-and-readings.md` and `raw-material/readings/full-pipeline-sdlc-multi-lens-survey.md`. All simulation deltas are deterministic outputs of our local verification scripts illustrating the underlying mechanisms.
