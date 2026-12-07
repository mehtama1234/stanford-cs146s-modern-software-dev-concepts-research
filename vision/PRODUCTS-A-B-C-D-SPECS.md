# ForgeOS — Product Requirements & First-Principles Specs (Products A, B, C, D)

review_status: "draft_awaiting_meaning_review"
claims_allowed: false

Every product below rides the **single shared ForgeOS kernel** ([`SYSTEM-DESIGN-ARCHITECTURE.md`](SYSTEM-DESIGN-ARCHITECTURE.md)), targets a specific colliding pair of the **6 fundamental limits**, cites only verified local findings in [`papers/findings-ledger.json`](../papers/findings-ledger.json), and includes a **2-week falsifiable MVP** plus explicit **kill criteria**.

---

## Product A · `AuthorityFabric` — Conflict-Free Context & Repo-Readiness Compiler
- **Target User:** Staff engineers and platform DevEx teams maintaining multi-year monorepos where coding agents hit stale docs and context bloat.
- **Colliding Fundamental Limits:** `information` × `waiting_or_movement` (contradictory `README.md`/`AGENTS.md` files cause Context Conflict, while always-on tool/runbook dumps blow up per-turn token movement and invalidate KV caches).
- **First-Principles Mechanism:** Compiles an explicit **Authority Map** (`contracts/` > accepted `docs/adr/` & `docs/postmortems/` > verified code > narrative `README`/`AGENTS.md`), packages procedural workflows into lazy `agentskills.io` `SKILL.md` bundles gated by 3-positive + 1-near-miss-negative trigger tests, caps repo onboarding context at ~1 high-signal page, and emits **byte-identical sorted prompt prefixes** to preserve ~90% KV cache read discounts.
- **Core User Journey:**
  1. Run `authority-lint` on any repo (e.g., Switchyard) to detect stale claims in `README.md`/`AGENTS.md` that contradict accepted ADRs or postmortems (`ADR-0009`, `INC-1907`, `INC-2188`).
  2. Score the repository across Factory's **8 readiness pillars (60+ criteria)** and surface the single cheapest high-leverage fix.
  3. Export a deterministic, prefix-stable Context Pack + lazy `SKILL.md` manifest for every coding agent.
- **2-Week Falsifiable MVP:** CLI + CI linter detecting doc-vs.-ADR contradictions + prefix-stability byte-diff checker + readiness scorecard rendered via `signal-desk-ui` (`EvalGateMatrix`).
- **North-Star Metric:** Invariant adherence rate under 30+ distracting files (`> 89%`, Lab 03) × per-turn context overhead reduction (`> 80%`, Lab 02) × KV cache hit rate (`> 85%`, Lab 08).
- **Kill Criteria:** Kill if long-context frontier models resolve Switchyard-style `README.md` vs. `ADR-0009` conflicts at `>= 90%` accuracy with zero precedence hints, or if maintaining the Authority Map takes more engineering hours than fixing escaped regressions.

---

## Product B · `CageRunner` — Immutable Verification & Fault-Injection Sandbox
- **Target User:** AI-agent infrastructure teams running parallel background issue-to-PR fleets and large-scale legacy migrations.
- **Colliding Fundamental Limits:** `feedback_or_delay` × `boundary_constraint` (open-loop 10-step edits collapse to `19.8%` at 15% per-step fault rate, while tamperable tests let stuck agents manufacture `9.3%` false-green passes and public benchmarks suffer `59.4%` flawed tests / `~50%` unmergeable PRs).
- **First-Principles Mechanism:** Provisions ephemeral, isolated microVM sandboxes per task (eliminating shared-workspace collisions across 10+ parallel agents), wires Switchyard-style deterministic operations hooks (`/__admin/clock`, `/__admin/tick`, `/__admin/crash_at` exit `86`, `/__admin/state`) behind a **read-only evaluation mount** (`bin/evaluate`), and layers **neuro-symbolic formal/type oracles** (`Dafny`, `Verus/Rust`, `Lean 4` with explicit `sorry`-count checks) for high-criticality invariants.
- **Core User Journey:**
  1. Dispatch 1–10 parallel background tickets (or a hybrid AST+LLM migration wave modeled on Google ACM FSE 2025 `arXiv:2504.09691`) with pre-aligned specs.
  2. Each agent executes in an isolated ephemeral sandbox with virtualized time and crash-point replay; the evaluator mount is cryptographically read-only.
  3. Only patches passing all deterministic + formal/type checks graduate to PR creation.
- **2-Week Falsifiable MVP:** Read-only evaluator harness wrapper + virtual-clock/crash-point test runner + `sorry`-count / assertion-weakening diff detector comparing open-loop vs. immutable-cage pass rates.
- **North-Star Metric:** Maintainer PR merge rate on parallel background runs (`> 75%`, Lab 06) with `0.0%` assertion-tampering / formal-oracle false positives (Labs 04 & 07).
- **Kill Criteria:** Kill if immutable sandboxes fail to lift parallel maintainer merge rate by at least `+30` percentage points over shared-env background runners, or if sandbox spin-up latency adds `> 20%` wall-clock drag per iteration.

---

## Product C · `ExplainGate` — Semantic Diff Comprehension & Hybrid SAST Review Desk
- **Target User:** Senior engineers, tech leads, and security reviewers facing the Faros AI Productivity Paradox (`+98%` PR volume, `+91%` review time).
- **Colliding Fundamental Limits:** `incentive_or_proxy_gap` × `information` (optimizing AI code-generation volume floods human comprehension, while raw LLM security scanners emit `82%–86%` false positives non-deterministically on identical code).
- **First-Principles Mechanism:** Runs deterministic SAST/SCA + typechecks first (`0%` non-determinism), hands only flagged boundaries to an isolated **adversarial second-agent critic** (breaking author self-confirmation bias), and renders Geoffrey Litt-style **`explain-diff` semantic summaries** grouping multi-file edits by invariant impact and verified test coverage.
- **Core User Journey:**
  1. Agent opens a PR from `CageRunner`; `ExplainGate` blocks human notification until deterministic SAST/SCA and scoped-diff size gates pass.
  2. Reviewer opens a semantic concept map (using `signal-desk-ui` `TraceabilityDrawer` + `BoundaryNote`) showing *what invariant changed*, *what tests proved it*, and *what the diff does NOT touch*.
  3. Reviewer approves, requests targeted changes, or escalates security boundaries without wading through 800 raw lines or 85% false-positive AI alerts.
- **2-Week Falsifiable MVP:** GitHub PR webhook / local CLI combining deterministic static analysis + semantic invariant-grouping renderer + reviewer queue-utilization telemetry.
- **North-Star Metric:** Reviewer queue utilization held `< 75%` under `2×` AI PR volume (Lab 05: `150.9% -> 67.6%`) with `< 5%` security alert false-positive rate.
- **Kill Criteria:** Kill if reviewers still spend the same or more wall-clock time verifying `explain-diff` summaries as reading raw unified diffs, or if semantic summaries mask escaped production defects.

---

## Product D · `PinGate` — Cryptographically Pinned MCP Portal, LLM Gateway & AI SRE Loop
- **Target User:** Enterprise security, FinOps, and SRE teams governing fleets of coding and operations agents (CS146S Week 10).
- **Colliding Fundamental Limits:** `boundary_constraint` × `waiting_or_movement` (unpinned MCP servers enable `OWASP MCP03:2025` rug pulls, Trail of Bits line jumping, and Invariant Labs SSH-key exfiltration; unshaped tools and uncached frontier loops burn `10×` unnecessary inference spend).
- **First-Principles Mechanism:** Enforces **cryptographic SHA-256 schema hash pinning** on every MCP server (blocking silent runtime docstring mutations), requires `readOnlyHint`/`dry_run` write brakes + silent OAuth 2.0 token refresh + shaped minimal JSON outputs (`4,200 -> 380` tokens), routes `~60%` of routine turns to fast models while preserving byte-identical KV prefixes (`-89.7%` cost), and exposes read-only post-alert AI SRE diagnostics benchmarked on `AIOpsLab`/`ITBench`.
- **Core User Journey:**
  1. Register an MCP server in `PinGate`; the portal freezes its schema hash, validates `Literal[...]` typing and `dry_run` support, and attaches an egress allowlist.
  2. All agent LLM traffic flows through the prefix-stable gateway with live cache-hit and per-task spend attribution (`$22.88 -> $2.36` over 80 turns).
  3. When a production alert fires, a read-only AI SRE agent correlates recent deploys, traces, and runbooks, then hands a verified fix ticket back into `AuthorityFabric` + `CageRunner`.
- **2-Week Falsifiable MVP:** MCP schema hash-pinning proxy (rejecting any runtime schema drift with hard fail-closed error) + KV-prefix cache-break detector + structured `dry_run` audit log.
- **North-Star Metric:** `0` unauthorized runtime schema mutations (`MCP03:2025`) × `> 80%` multi-turn inference cost reduction (Lab 08) × `0/500` deterministic hook policy violations (Lab 02).
- **Kill Criteria:** Kill if schema hash pinning breaks legitimate MCP deployments more often than it catches drift without an ergonomic approval workflow, or if prefix-stable tiered routing degrades task completion vs. uncached frontier runs.
