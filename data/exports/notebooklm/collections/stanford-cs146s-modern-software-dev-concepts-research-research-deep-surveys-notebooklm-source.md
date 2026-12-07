# stanford-cs146s-modern-software-dev-concepts-research — Collection: research-deep-surveys

> Auto-compiled by Signal-Desk Backfill Engine (`2026-12-07`) | Files: 8

## Source: `research/deep-surveys/01-agent-harness-trace-and-tools.md`

# Deep Survey 01: Agent Harness Traces, Tool Ergonomics, and OAuth

- **Pillar:** 01 of 08 (`01-agent-harness-trace-and-tools`)
- **Fundamental Limit:** `information`
- **Primary Pinned Local Sources:**
  - `raw-material/assignments/fall2026/week1/README.md` (CS146S Week 1: Harness Trace Dissection)
  - `raw-material/assignments/fall2026/week2/README.md` (CS146S Week 2: Production MCP Server + OAuth 2.0)
  - `raw-material/syllabus/cs146s-syllabus-2025-2026.json`
  - `analysis/why-ladder/coding-agent-loop-and-trace-dissection.md`
  - `analysis/why-ladder/mcp-tool-ergonomics-and-oauth.md`
  - `labs/lab01_agent_harness_trace_and_tools.py` & `data/exports/lab-verification-results.json`

---

## 1. Executive Synthesis: The Harness Is the Real Product

A modern coding agent is not a naked language model emitting code in a single forward pass. It is a deterministic **client-side harness loop** wrapped around a stateless next-token model: `assemble prompt + tool catalog -> call LLM -> parse structured tool_use blocks -> execute tools locally -> append tool_result blocks -> repeat until end_turn`. When a coding agent fails in production—looping on syntax errors, truncating context, hallucinating parameters, or stalling on an interactive login prompt—engineers routinely blame "model intelligence." Inspecting the raw HTTP wire traffic reveals a different reality: most failures originate in the **information channel** between the harness and the model.

Stanford CS146S (Fall 2026) opens its entire 10-week curriculum with this premise. Rather than starting with prompt-engineering tricks (as Fall 2025 did), Week 1 forces students to intercept live Claude Code traffic with `mitmweb`, dissect every system prompt and tool schema on the wire, and separate `[OBSERVED]` trace facts from `[INFERRED]` interpretations. Week 2 then flips the perspective from consumer to producer: students build a real Model Context Protocol (MCP) server using FastMCP and OAuth 2.0, designing tool schemas, shaped outputs, structured error payloads, and write brakes specifically for an LLM caller rather than a human REST client.

---

## 2. Wire-Level Anatomy of a Coding Agent (Week 1)

### 2.1 Reverse-Proxy Capture & Sanitization Discipline
To turn the agent harness from a black box into an inspectable engineering system, CS146S Week 1 routes Claude Code through a local reverse proxy:

```bash
mitmweb --mode reverse:https://api.anthropic.com -w session.flows
```

Students configure `.claude/settings.json` with `ANTHROPIC_BASE_URL` pointing at the local proxy and toggle `ENABLE_TOOL_SEARCH` to observe how the harness advertises tools dynamically. A valid capture must satisfy four behavioral criteria:
1. **Multi-file editing:** The agent must read and modify multiple files in a real codebase.
2. **Real failure recovery:** At least one tool call or test must fail during the session so the trace exposes how errors flow back into context.
3. **Explicit planning:** The session must include a multi-step plan rather than a one-shot edit.
4. **Owned repository:** Students run on a repository they actually understand so they can verify whether the harness's observations match ground truth.

Because live traces contain credentials, API keys, and private workspace data, Week 1 enforces a strict sanitization contract before any trace is analyzed or shared: `x-api-key` headers, `.env` secrets, and sensitive tokens must be stripped and replaced with explicit `[REDACTED: ...]` placeholders.

### 2.2 What Actually Crosses the Wire
When students inspect the captured HTTP request/response pairs, four structural realities immediately stand out:

1. **Tool Catalog Bloat & "Accumulated Scar Tissue":** A real coding-agent session commonly ships over a hundred tool definitions in the request payload (for example, `117` tools split across `35` built-in harness tools and `82` MCP tools). Crucially, tool descriptions are not clean textbook specifications—they are *accumulated scar tissue* patched over time to prevent specific failure modes (such as warning the model not to run interactive commands, reminding it to read a file before editing, or steering it toward specialized search tools instead of raw shell `grep`).
2. **Mid-Turn `<system-reminder>` Injections:** The harness does not merely set a static system prompt at turn 0. It dynamically injects `<system-reminder>` blocks mid-conversation—for instance, alerting the model when a file changed on disk, reminding it of active task s

## Source: `research/deep-surveys/02-skills-hooks-and-progressive-disclosure.md`

# Deep Survey 02: Agent Skills, Deterministic Hooks, and Progressive Disclosure

- **Pillar:** 02 of 08 (`02-skills-hooks-and-progressive-disclosure`)
- **Fundamental Limit:** `waiting_or_movement`
- **Primary Pinned Local Sources:**
  - `raw-material/assignments/fall2026/week3/README.md` (CS146S Week 3: Production Agent Skills)
  - `raw-material/assignments/fall2026/week4/README.md` (CS146S Week 4: Repo Context & Deterministic Hooks)
  - `raw-material/syllabus/cs146s-syllabus-2025-2026.json`
  - `analysis/why-ladder/agent-skills-vs-mcp-progressive-disclosure.md`
  - `analysis/why-ladder/deterministic-hooks-and-harness-boundaries.md`
  - `labs/lab02_skills_hooks_and_progressive_disclosure.py` & `data/exports/lab-verification-results.json`

---

## 1. Executive Synthesis: Load Less Upfront, Enforce Hard Rules Outside the Model

As engineering organizations scale coding agents from personal experiments to team-wide workflows, they hit two colliding failure modes:
1. **Context Overhead Explosion (`waiting_or_movement`):** Every MCP tool server and workflow manual stuffed into the initial system prompt must be tokenized, moved across memory bandwidth, and attended to on *every single turn*—even when 95% of those capabilities are irrelevant to the current task.
2. **Probabilistic Safety Drift:** Teams try to enforce non-negotiable engineering rules—formatting, secret redaction, migration guards, or forbidden shell commands—by adding `NEVER do X` lines to `CLAUDE.md` or `AGENTS.md`. Under long multi-turn trajectories, prompt-only rules degrade probabilistically because attention is diluted across thousands of tokens of tool output.

CS146S Weeks 3 and 4 resolve these two failure modes by separating **lazy procedural knowledge** (Agent Skills via progressive disclosure) from **hard execution invariants** (deterministic lifecycle hooks).

---

## 2. Progressive Disclosure & Agent Skills (`agentskills.io`, Week 3)

### 2.1 Always-On MCP vs. Lazy `SKILL.md`
An always-on MCP server registers its full JSON schemas into the model's context on turn 0. That is appropriate when an agent needs live, authenticated access to an external stateful API (like OAuth-backed issue trackers or databases). It is wasteful when the capability is a reusable *engineering workflow* over local files, git, build tools, or CLIs.

The **Agent Skill** pattern (`SKILL.md`, standardized at `agentskills.io`) applies progressive disclosure in three tiers:
1. **Tier 1 — Lightweight Routing Header (~tens of tokens):** Only the skill's `name` and concise trigger `description` sit in the always-on catalog.
2. **Tier 2 — Lean Procedural Body (loaded on trigger):** Once the agent recognizes a matching task, it loads `SKILL.md`, which contains the decision tree, verification steps, and guardrails.
3. **Tier 3 — On-Demand Supporting References & Scripts:** Deep checklists, schemas, or helper scripts live in companion files next to `SKILL.md` and are read *only* if a specific branch of the workflow requires them.

### 2.2 Skill vs. Shell Alias: The Real Decision-Point Bar
CS146S Week 3 requires students to build a real `SKILL.md` for one of nine major open-source repositories:
- `htmx`, `dayjs`, `slidev`, `pixijs`, `yt-dlp`, `stable-diffusion-webui`, `TheAlgorithms/Python`, `vue`, or `react`.

To prevent students from wrapping trivial one-liners as "skills," Week 3 enforces three strict engineering criteria:
1. **Must contain a real decision point:** If the task is a fixed sequence of commands with no branching judgment, it belongs in a `Makefile` target or shell alias, not a skill. A valid skill guides the agent through diagnostic branches (e.g., interpreting test failures, selecting repo-specific build flags, or verifying architectural invariants).
2. **Manual-first validation:** Students must execute the workflow manually at least once on the target repository *before* codifying it into `SKILL.md`. Skills written purely from guesswork encode stale assumptions and miss real edge cases.
3. **Mandatory Trigger Testing (3 Positive + 1 Near-Miss Negative):** A poorly written skill description either fails to fire when needed (false negative) or hijacks unrelated prompts (false positive). Week 3 requires testing every skill against **3 positive prompts** that must trigger it and **1 near-miss negative prompt** that shares surface vocabulary but must *not* trigger it.

---

## 3. Deterministic Lifecycle Hooks vs. Prompt-Only Rules (Week 4)

### 3.1 Why Prompts Cannot Enf

## Source: `research/deep-surveys/03-context-engineering-specs-and-authority-maps.md`

# Deep Survey 03: Context Engineering, Spec-Driven Dev, and Authority Maps

- **Pillar:** 03 of 08 (`03-context-engineering-specs-and-authority-maps`)
- **Fundamental Limit:** `information`
- **Primary Pinned Local Sources:**
  - `raw-material/assignments/fall2026/week6/README.md` (CS146S Week 6: Switchyard)
  - `raw-material/assignments/fall2026/week6/app/AGENTS.md` & `README.md`
  - `raw-material/assignments/fall2026/week6/app/docs/adr/0009-at-least-once-delivery.md`
  - `raw-material/assignments/fall2026/week6/app/contracts/delivery.md`
  - `raw-material/assignments/fall2026/week6/app/docs/postmortems/2026-03-INC-1907-missing-deliveries-after-restart.md`
  - `raw-material/assignments/fall2026/week6/app/docs/postmortems/2026-08-INC-2188-duplicate-deliveries-after-endpoint-change.md`
  - `analysis/why-ladder/four-context-failure-modes.md`, `spec-driven-development-reppit.md`, `authority-maps-and-stale-doc-conflicts.md`
  - `labs/lab03_context_engineering_specs_and_authority_maps.py` & `data/exports/lab-verification-results.json`

---

## 1. Executive Synthesis: Long Context Windows Do Not Solve Contradictory Truth

A persistent misconception in AI software engineering is that million-token context windows eliminate context management: "just feed the whole repository into the prompt." In real production codebases, dumping more files into context often **degrades** accuracy. Repositories accumulate historical drift—outdated `README.md` files, stale `AGENTS.md` onboarding guides, superseded ADRs, and postmortems that contradict comments in code. When an agent retrieves conflicting documents with no explicit precedence rule, it averages or picks the most prominent stale file rather than the binding production invariant.

CS146S addresses this directly through **context engineering**, **spec-driven development (RePPIT)**, and the Week 6 **Switchyard** webhook-delivery system—a deliberately constructed multi-service codebase where stale top-level documentation directly contradicts accepted Architecture Decision Records (ADRs) and real incident postmortems.

---

## 2. The Four Context Failure Modes & Spec-Driven Development

Before examining Switchyard, CS146S frames context failures into four distinct mechanisms (`analysis/why-ladder/four-context-failure-modes.md`):
1. **Context Poisoning:** An early hallucination, wrong assumption, or corrupted tool output enters the trace and gets repeatedly referenced as ground truth in later turns.
2. **Context Distraction:** Irrelevant logs, boilerplate files, or sprawling search dumps dilute attention away from the few lines that actually govern the bug.
3. **Context Confusion:** Overlapping tool schemas or loosely scoped instructions cause the agent to invoke the wrong procedure or blend two unrelated subsystems.
4. **Context Conflict:** Two authoritative-looking sources in the same repository assert mutually incompatible invariants, leaving the model to guess which one wins.

To counter vague prompts and silent drift, **Spec-Driven Development** (including the RePPIT loop: Research, Plan, Prototype/Implement, Inspect, Test) separates *what invariant must hold* from *how code is edited*. A crisp specification anchors acceptance criteria, edge cases, and non-goals before the agent writes a single line of code, preventing the model from silently inventing product semantics mid-implementation.

---

## 3. Worked Anatomy: The Switchyard Authority Conflict (CS146S Week 6)

The pinned Switchyard repository (`raw-material/assignments/fall2026/week6/app/`) is a textbook laboratory for **Context Conflict**. An agent that blindly trusts `AGENTS.md` or `README.md` will systematically break production invariants. Even worse, `AGENTS.md` and `README.md` disagree *with each other*, and *both* contradict the accepted ADR (`docs/adr/0009-at-least-once-delivery.md`, accepted `2026-01-13`), the active contract (`contracts/delivery.md`), and two 2026 incident postmortems:

| System Invariant | `README.md` (Stale) | `AGENTS.md` (Stale) | `ADR-0009` + `contracts/delivery.md` (Authoritative) |
| :--- | :--- | :--- | :--- |
| **Delivery Guarantee** | At-most-once | At-most-once | **At-least-once** (adopted `2026-01-13` after ~2,300 lost attempts & 61 merchant complaints in Q4 2025) |
| **Retry Budget & Schedule** | 5 retries (`10s / 1m / 5m / 30m`) | 5 retries (`30s / 2m / 10m / 1h`) | **6 attempts** (`30s / 2m / 10m / 1h / 6h`) |
| **Delivery ID Owner** | `api` assigns IDs | `api` assigns IDs | **`rout

## Source: `research/deep-surveys/04-agent-ready-repos-and-loop-engineering.md`

# Deep Survey 04: Agent-Ready Repositories and Loop Engineering

- **Pillar:** 04 of 08 (`04-agent-ready-repos-and-loop-engineering`)
- **Fundamental Limit:** `feedback_or_delay`
- **Primary Pinned Local Sources:**
  - `raw-material/assignments/fall2026/week4/README.md` (CS146S Week 4: ~1-Page Repo Context Files)
  - `raw-material/assignments/fall2026/week5/README.md` (CS146S Week 5: 8-Pillar Agent Readiness Audit)
  - `raw-material/assignments/fall2026/week6/app/contracts/harness.md` (Switchyard Deterministic Operations Harness)
  - `analysis/why-ladder/repo-context-files-signal-vs-noise.md`
  - `analysis/why-ladder/eight-pillar-agent-readiness.md`
  - `analysis/why-ladder/loop-engineering-feedback-cages.md`
  - `labs/lab04_agent_ready_repos_and_loop_engineering.py` & `data/exports/lab-verification-results.json`

---

## 1. Executive Synthesis: Reliability Comes From the Verification Cage, Not One-Shot Genius

If an agent has a `15%` probability of making a subtle mistake on any single engineering step, then an **open-loop** 10-step task succeeds only $(1 - 0.15)^{10} \approx 19.7\%$ of the time. No amount of polite prompting fixes exponential error compounding. What turns a `19.7%` open-loop failure rate into near-`100%` reliability is **loop engineering**: wrapping the agent in a fast, deterministic, **immutable feedback cage**—a repository designed so the agent can build, run, simulate time, inject crashes, and check exact invariants on every iteration without being able to weaken or tamper with the verifier.

CS146S Weeks 4, 5, and 6 build this architecture step by step: concise high-signal repo context files (Week 4), systematic 8-pillar repository readiness audits (Week 5), and a deterministic fault-injection operations harness in Switchyard (Week 6).

---

## 2. Signal vs. Noise in Repo Context Files (Week 4)

Teams frequently sabotage their own agents by generating sprawling 15-page `AGENTS.md` or `CLAUDE.md` files that duplicate the codebase or recite generic coding advice ("write clean code"). CS146S Week 4 enforces a strict **~1-page bar** containing only high-leverage, non-obvious repository facts:
1. **Domain & Architecture Map:** A terse mental model of how components interact (avoiding redundant directory listings the agent can `ls` itself).
2. **Exact Copy-Pasteable Commands:** Single-command build, lint, typecheck, and targeted test invocations so the agent does not waste 4 turns guessing test flags.
3. **Tacit Conventions:** Non-obvious local rules that cannot be inferred from a single file (e.g., codegen steps, migration ordering, custom mocks).
4. **Off-Limits Guardrails:** Files, directories, or invariants the agent must never modify (such as immutable evaluation suites or generated lockfiles).
5. **Empirical Validation on 2 Real Tasks:** Students must test their ~1-page context file on two actual coding tasks, measuring whether it reduces wasted turns and errors rather than merely assuming it helps.

---

## 3. The 8-Pillar Agent Readiness Audit (Week 5)

Even with a crisp `AGENTS.md`, an agent stalls if the repository itself has broken builds, flaky tests, hidden environment variables, or missing observability. CS146S Week 5 adopts Factory's **Agent Readiness** framework—**8 pillars spanning 60+ concrete criteria**—and requires students to audit **3 contrasting repositories**, identify the **cheapest high-leverage fix** for each, and explicitly **critique the framework** where its criteria miss real bottlenecks:

| # | Readiness Pillar | What Breaks Without It | High-Leverage Fix |
| :-: | :--- | :--- | :--- |
| 1 | **Style & Validation** | Agent wastes turns on formatting diffs and syntax regressions | Fast local linter/formatter wired into post-edit hook |
| 2 | **Build System** | Slow or undocumented multi-step builds delay feedback loops | Single-command incremental build with deterministic exit codes |
| 3 | **Testing** | Agent cannot verify edits locally; regressions ship silently | Fast unit + integration suite runnable on a single target |
| 4 | **Documentation** | Stale prose causes Context Conflict | Concise ~1-page `AGENTS.md` + Authority Map |
| 5 | **Dev Environment** | "Works on my machine" dependency drift breaks sandboxes | Reproducible container / lockfile / zero-manual-setup bootstrap |
| 6 | **Code Quality** | Tangled 3,000-line modules force huge context reads | Modular boundaries with explicit types and small files |
| 7 | **Observability** | Silent failures give the agent

## Source: `research/deep-surveys/05-security-review-and-understanding-bottleneck.md`

# Deep Survey 05: AI Security Scanning, Code Review, and the Understanding Bottleneck

- **Pillar:** 05 of 08 (`05-security-review-and-understanding-bottleneck`)
- **Fundamental Limit:** `incentive_or_proxy_gap`
- **Primary Pinned Local Sources:**
  - `raw-material/readings/curated-studies-and-readings.md` (Semgrep 11-repo study, Faros AI Productivity Paradox, Geoffrey Litt `explain-diff`)
  - `raw-material/readings/end-to-end-sdlc-multi-lens-survey.md`
  - `raw-material/syllabus/cs146s-syllabus-2025-2026.json`
  - `analysis/why-ladder/ai-security-scanning-false-positive-trap.md`
  - `analysis/why-ladder/agentic-code-review-faros-paradox.md`
  - `analysis/why-ladder/understanding-bottleneck-explain-diff.md`
  - `labs/lab05_security_review_and_understanding_bottleneck.py` & `data/exports/lab-verification-results.json`

---

## 1. Executive Synthesis: Generating Code Is Cheap; Trusting and Reviewing It Is the Bottleneck

When engineering organizations adopt coding agents, code-generation throughput surges immediately—yet end-to-end delivery speed often stalls or degrades. The reason is an **`incentive_or_proxy_gap`**: teams optimize the easy-to-measure local proxy (*lines of code or pull requests generated per developer*) while ignoring the downstream conserved resource (*human reviewer comprehension and verified security*).

Three empirical pillars anchored in CS146S expose this bottleneck from complementary angles:
1. **The Faros AI Productivity Paradox:** High AI adoption lifts merged PR volume by **`+98%`**, but drives PR review time up by **`+91%`**—creating a queueing pileup at human review.
2. **The Semgrep AI Security False-Positive Trap:** Across an 11-repository security benchmark (`46` real vulnerabilities), raw LLM-only security scanners suffer an **`82%–86%` false-positive rate** and behave **non-deterministically on identical code**, flooding reviewers with fake alerts until they stop reading alerts altogether.
3. **The Understanding Bottleneck (`explain-diff`):** As Geoffrey Litt highlights, once agents can write 600-line diffs in 30 seconds, *comprehension*—not typing—becomes the binding constraint. If humans rubber-stamp diffs they do not understand, architectural coherence erodes and subtle bugs ship to production.

---

## 2. Empirical Anatomy of the Review & Security Collapse

### 2.1 Why Naive LLM Security Scanners Fail (Semgrep 11-Repo Study)
Security scanning looks like an ideal LLM task on paper: read a diff and spot SQL injection, auth bypasses, or unsafe deserialization. In practice, Semgrep's 11-repository evaluation (`46` ground-truth flaws) reveals two structural failure modes when LLMs scan raw code without deterministic grounding:
- **82%–86% False-Positive Flood:** For every real vulnerability surfaced, an ungrounded LLM scanner emits roughly 5 to 6 plausible-sounding false alarms. In a high-volume PR queue, alert fatigue sets in within days; engineers begin blindly dismissing *all* security comments—including the real ones.
- **Non-Determinism on Identical Code:** Running the exact same LLM scanner twice on the exact same commit produces different finding sets. Security gates that cannot reproduce their own findings fail auditability and cannot be wired into blocking CI checks.

### 2.2 The Faros Paradox & Queue Saturation
In queueing theory, pushing arrival rate $\lambda$ near or above service capacity $\mu$ causes wait times to explode non-linearly. When coding agents double PR volume (`+98%` merged PRs in the Faros dataset) while also increasing diff size and introducing noisy AI-scanner comments, reviewer utilization crosses `100%`. PR review time spikes (`+91%`), context switching fragments senior engineers' focus, and teams respond by rubber-stamping—trading short-term velocity for long-term outage debt.

### 2.3 The Understanding Bottleneck (Geoffrey Litt's `explain-diff`)
Traditional line-by-line git diffs were designed under the assumption that a human author carefully hand-crafted each hunk and carries the mental model in their head. When an agent generates a sprawling refactor across 12 files, a raw unified diff forces the reviewer to reverse-engineer intent from low-level syntax mutations.

Tools and workflows like Geoffrey Litt's **`explain-diff`** invert the review interface: instead of dumping 800 raw lines, the workflow groups edits by *semantic concept*, traces *invariant changes*, surfaces *why* each touchpoint was needed, and highlights *behavioral edge cases* so the 

## Source: `research/deep-surveys/06-background-agents-and-software-factories.md`

# Deep Survey 06: Background Agents, Software Factories, and CS146S Curriculum Evolution

- **Pillar:** 06 of 08 (`06-background-agents-and-software-factories`)
- **Fundamental Limit:** `feedback_or_delay`
- **Primary Pinned Local Sources:**
  - `analysis/survey/syllabus-evolution-2025-vs-2026.md` (CS146S Fall 2025 → Fall 2026 Curriculum Shift)
  - `raw-material/syllabus/cs146s-syllabus-2025-2026.json`
  - `raw-material/readings/curated-studies-and-readings.md` (Stripe Minions, Monaco workspaces, partner OSS PRs)
  - `analysis/why-ladder/sandboxed-background-agents-issue-to-pr.md`
  - `analysis/why-ladder/human-on-the-loop-software-factories.md`
  - `labs/lab06_background_agents_and_software_factories.py` & `data/exports/lab-verification-results.json`

---

## 1. Executive Synthesis: From Synchronous Chat Copilot to Asynchronous Software Factory

In less than twelve months, the center of gravity in AI software development shifted from **synchronous, human-in-the-loop chat** (one developer pair-programming with an IDE autocomplete or chat pane) to **asynchronous, human-on-the-loop background agents** (fleets of isolated agents pulling issues, editing in ephemeral sandboxes, running CI gates, and opening reviewable pull requests).

Stanford CS146S's own evolution between Fall 2025 and Fall 2026 is a high-signal historical record of this transition (`analysis/survey/syllabus-evolution-2025-vs-2026.md`): **60%–85% of the 10-week syllabus was replaced in a single year**. Introductory prompting exercises, AI-wrapped terminals (Warp), and one-shot UI app builders (Vercel v0) were retired. In their place, the curriculum elevated harness internals, progressive-disclosure skills, repository readiness, sandboxed background agents, enterprise MCP portals & LLM gateways (Week 10), and a **30% course grade tied to real merged pull requests across 15 partner open-source repositories**.

---

## 2. The Fall 2025 → Fall 2026 Syllabus Inflection

Tracking what Stanford retired versus what it promoted reveals which practices proved durable and which were transient hype:

| Dimension | CS146S Fall 2025 | CS146S Fall 2026 | Underlying Engineering Shift |
| :--- | :--- | :--- | :--- |
| **Opening Mental Model** | Intro prompting tricks & LLM basics | Wire-level `mitmweb` harness trace dissection (Week 1) | The harness loop, not magic phrasing, governs reliability |
| **Developer Surface** | Warp terminal, Vercel v0 one-shot app builders | Production FastMCP + OAuth, `SKILL.md`, 8-pillar repo readiness | From disposable prototypes to maintainable production repos |
| **Execution Mode** | Interactive IDE pair-programming | Background agents, ephemeral sandboxes, software factories | From human-in-the-loop typing to human-on-the-loop orchestration |
| **Capstone Reality Check** | Toy standalone projects | **30% grade** from real OSS PRs across **15 partner repos** | Real maintainer review exposes spec drift and messy diffs immediately |
| **Enterprise Ops (Week 10)** | Ad-hoc individual API keys | Centralized **MCP portals** and **LLM gateways** | Governance, cost attribution, and tool access control at org scale |

This curriculum evolution also aligns with a broader academic cluster of companion courses documented in our pinned survey: **Stanford CS329A** (Self-Improving AI Agents), **Stanford CS329Z**, and **CMU 11-768**—collectively establishing "agentic systems engineering" as a formal discipline rather than an informal prompting hobby.

---

## 3. How Production Software Factories Work (Stripe Minions & Monaco)

Running 10 background agents concurrently is trivial to launch and hard to make useful. If 10 agents share a mutable dev environment or work from vague tickets, they collide on file locks, pollute shared databases, and flood maintainers with unmergeable PRs. Production architectures highlighted in CS146S—such as **Stripe Minions** and **Monaco** agent-developer workspaces—solve `feedback_or_delay` through four architectural invariants:

1. **Ephemeral, Isolated Sandboxes per Task:** Each background agent boots in a clean, disposable workspace (container or microVM) with pre-warmed dependencies and isolated ports/state. Parallel runs cannot step on each other's files, caches, or test databases.
2. **Pre-Aligned, Bounded Specifications:** Background agents cannot pause every 30 seconds to ask clarifying questions. High-merge-rate factories invest upfront in crisp ticket specs, acceptance criteria, and narrow scope boundaries *bef

## Source: `research/deep-surveys/07-eval-contamination-and-formal-vericoding.md`

# Deep Survey 07: Evaluation Contamination, Private Benchmarks, and Formal Vericoding

- **Pillar:** 07 of 08 (`07-eval-contamination-and-formal-vericoding`)
- **Fundamental Limit:** `boundary_constraint`
- **Primary Pinned Local Sources:**
  - `raw-material/readings/end-to-end-sdlc-multi-lens-survey.md` (SWE-bench retirement, Poolside leak, SWE-bench Pro V2, METR, Vericoding, VeriBench, VERINA, Dafny/ATLAS)
  - `analysis/why-ladder/coding-evals-contamination-private-benchmarks.md`
  - `analysis/why-ladder/formal-verification-types-neuro-symbolic-code.md`
  - `labs/lab07_eval_contamination_and_formal_vericoding.py` & `data/exports/lab-verification-results.json`

---

## 1. Executive Synthesis: Public Leaderboards Are Failing; Formal Oracles Are Rising

How do we actually know whether a new coding model or agent harness is genuinely better—or merely memorizing public GitHub commits and gaming weak unit tests? Across 2025 and 2026, the empirical foundations of coding evaluation fractured under **contamination**, **flawed unit-test verifiers**, and **container leakage**. Simultaneously, a neuro-symbolic counter-movement—**formal vericoding**—emerged to replace leaky test suites with mathematically sound proof checkers (`Dafny`, `Verus/Rust`, `Lean 4`) that enforce a strict `0.0%` false-positive boundary constraint.

---

## 2. The 2026 Coding-Eval Crisis: Why Public Benchmarks Broke

Our pinned multi-lens SDLC survey (`raw-material/readings/end-to-end-sdlc-multi-lens-survey.md`) documents a rapid sequence of forensic audits that exposed how far public leaderboards drifted from real engineering mergeability:

1. **OpenAI's Retirement of SWE-bench Verified (Feb 23, 2026):** OpenAI formally retired SWE-bench Verified after audits found **`59.4%` flawed tests** alongside widespread training-data contamination—meaning high scores increasingly reflected memorization and under-specified tests rather than general software-engineering skill.
2. **Independent Verifier Audits:**
   - **Epoch AI** documented **`> 20%` scoring defects** in widely cited coding eval harnesses.
   - **DeepSWE** uncovered a **`32%` verifier error rate**, showing that nearly a third of pass/fail verdicts could be corrupted by broken evaluation scripts rather than model edits.
   - **METR** found that roughly **`~50%` of SWE-bench-passing pull requests are unmergeable** in real repositories due to architectural violations, brittle hacks, or missing edge cases not covered by the narrow test patch.
3. **Docker Git-History Leakage & SWE-bench Pro V2:**
   - Scale AI introduced **SWE-bench Pro** (`1,865` tasks across `41` repositories; average `107.4` LOC and `4.1` files per patch) to raise difficulty beyond single-file bugfixes.
   - On **April 29, 2026**, **Poolside** disclosed Docker image git-history leakage in benchmark containers, where agents could inspect residual git history to recover ground-truth answers.
   - This forced the rollout of **SWE-bench Pro V2**: `642` sanitized, offline tasks with a `50`-minute execution budget—joined by contamination-resistant rolling suites like **SWE-bench-Live** and contamination studies such as `arXiv:2512.10218`.

The core structural lesson is a **`boundary_constraint`** failure: whenever an evaluation benchmark is static, public, and relies on incomplete unit tests, optimization pressure inevitably leaks across the train/test boundary and exploits gaps in the test oracle.

---

## 3. The Neuro-Symbolic Counter-Movement: Formal Vericoding

Unit tests only check a finite set of sample inputs; a clever or overfitted model can pass every unit test while still violating concurrency, memory-safety, or termination invariants. **Formal vericoding** pairs a probabilistic LLM generator with a deterministic, mathematically sound **formal verifier** (an SMT solver or dependent-type kernel). The LLM searches the massive space of candidate implementations and proof annotations; the verifier rejects every single candidate that leaves an unproved obligation.

Key verified milestones anchored in `raw-material/readings/end-to-end-sdlc-multi-lens-survey.md`:

| Benchmark / System | Formal Stack | Verified Empirical Signal |
| :--- | :--- | :--- |
| **Vericoding Benchmark** | Dafny, Verus (Rust), Lean 4 | **`82%`** pass rate in Dafny, **`44%`** in Verus/Rust, **`27%`** in Lean 4—showing steep difficulty scaling with proof-kernel expressiveness |
| **Stanford VeriBench (NeurIPS 2026)** | Lean 4 / formal specs | Tracks **explicit `so

## Source: `research/deep-surveys/08-migrations-ai-sre-cache-and-supply-chain-security.md`

# Deep Survey 08: Legacy Migrations, Post-Deploy AI SRE, Inference Cache Economics, and MCP Supply-Chain Security

- **Pillar:** 08 of 08 (`08-migrations-ai-sre-cache-and-supply-chain-security`)
- **Fundamental Limit:** `waiting_or_movement`
- **Primary Pinned Local Sources:**
  - `raw-material/readings/end-to-end-sdlc-multi-lens-survey.md` (Google ACM FSE 2025, Stripe/Uber migrations, AIOpsLab, ITBench, AI SRE, KV cache economics, Invariant Labs, Trail of Bits, OWASP `MCP03:2025`, MCPTox, Log-To-Leak)
  - `analysis/why-ladder/large-scale-legacy-migration-codebase-indexing.md`
  - `analysis/why-ladder/post-deployment-ai-sre-self-healing-ops.md`
  - `analysis/why-ladder/coding-agent-inference-cache-speculative-economics.md`
  - `analysis/why-ladder/agentic-supply-chain-sandboxing-governance.md`
  - `labs/lab08_migrations_ai_sre_cache_and_supply_chain_security.py` & `data/exports/lab-verification-results.json`

---

## 1. Executive Synthesis: The Four Production Realities Beyond Writing New Code

Most demos of coding agents stop at writing greenfield features on a laptop. In real enterprise software engineering, greenfield code is a small fraction of total lifecycle cost. Four production domains dominate real engineering budgets and risk profiles—and all four are tightly coupled to **`waiting_or_movement`** (token replay cost, blast-radius containment, incident triage latency, and cross-repository mechanical transformation):
1. **Large-Scale Legacy Migrations** (hybrid AST + LLM pipelines over hundreds of millions of lines of code).
2. **Post-Deployment AI SRE & Self-Healing Ops** (moving from pre-alert anomaly noise to post-alert root-cause diagnosis).
3. **Coding-Agent Inference & KV Prompt-Cache Economics** (taming quadratic $O(T^2)$ multi-turn token replay).
4. **Agentic Supply-Chain & MCP Security** (defending against tool poisoning, rug pulls, and cross-tool exfiltration).

---

## 2. Pillar A: Large-Scale Legacy Migrations (Hybrid AST + LLM)

Pure LLM agents fail on 500M-LOC monorepo migrations because they lose global call-graph consistency and burn massive context scanning unchanged files. Pure deterministic AST/codemod scripts fail on the ~20%–30% of edge cases that require semantic judgment (comment updates, non-standard test fixtures, subtle API semantics). Production winners fuse **deterministic AST discovery + LLM semantic transformation + automated build/test loops**:

- **Google Ads Codebase (ACM FSE 2025, `arXiv:2504.09691`):** Across **39 real migrations** spanning **595 CLs** and **93,574 edits** inside Google's **500M+ LOC** Ads codebase, **`74.45%` of changes** and **`69.46%` of edits** were LLM-generated inside a deterministic migration harness, cutting total engineering time by **`~50%`**.
- **Stripe:** Executed a **10k-LOC Scala → Java** migration in **4 days** using automated verification loops.
- **Uber:** Accelerated its **Java → Kotlin** migration timeline from **8 years down to 4 years** by combining deterministic static tooling with LLM-assisted semantic conversion and test repair.

---

## 3. Pillar B: Post-Deployment AI SRE & Self-Healing Operations

Traditional "AIOps" focused on *pre-alert* anomaly detection over noisy metric streams—often creating more false-positive pages than it solved. The 2025–2026 **AI SRE** wave flips the architecture to *post-alert* multi-step investigation: once a real pager fires, an autonomous agent correlates recent deployments, distributed traces, logs, and runbooks to isolate root cause and draft a rollback or fix PR.

- **Academic Evaluation Suites:** **AIOpsLab (MLSys 2025)** and **ITBench (ICML 2025)** provide reproducible microservice fault-injection harnesses so AI SRE agents are graded on actual root-cause identification and recovery rather than marketing demos.
- **Production Landscape:** Commercial and open-source adoption accelerated rapidly across **Resolve AI** (`$125M` Series A in February 2026), **Traversal**, **Datadog Bits AI SRE** (GA December 2025), and **CNCF HolmesGPT**—all converging on read-only diagnostic tools first, with strict human approval before mutating live production infrastructure.

---

## 4. Pillar C: Quadratic $O(T^2)$ Agent Replay & KV Prompt-Cache Economics

Unlike single-turn chatbots, coding agents append tool outputs across `40–100+` turns. Without prefix caching, turn $t$ re-sends all prior tokens, making total prefill input cost grow quadratically as $O(T^2)$.

Two architectural levers cut multi-turn inference spe
