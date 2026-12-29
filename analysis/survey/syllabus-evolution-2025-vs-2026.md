# Stanford CS146S Survey: Fall 2025 → Fall 2026 Syllabus Evolution, Assignments & Themes

## 1. Executive Summary

Stanford **CS146S: The Modern Software Developer** ([themodernsoftware.dev](https://themodernsoftware.dev/), Instructor: Mihail Eric) is a rare live-updating university course whose **Fall 2026** offering replaced roughly **60–85% of its Fall 2025 syllabus** in a single year. Watching *what was cut* versus *what was promoted* is itself one of the strongest empirical signals in AI-native software engineering:

- **What aged out fast (Fall 2025 → retired/shrunk in 2026):** Introductory LLM prompting mechanics, standalone terminal wrappers (Warp), and one-prompt greenfield app demos (v0). By Fall 2026, incoming students already use coding agents daily, and greenfield toy exercises can be one-shotted in a single prompt.
- **What proved durable and expanded in Fall 2026:**
  1. **Harness transparency** — intercepting and dissecting real production agent traces (`week1`) instead of treating agents as black boxes.
  2. **Interface ergonomics** — designing MCP tool schemas, shaped outputs, actionable errors, and OAuth lifecycles (`week2`), then deciding when a **Skill** (progressive-disclosure procedure encoding judgment) beats an always-loaded tool (`week3`).
  3. **Repository readiness & authoritative context** — encoding repo-specific build/test/lint guardrails in `AGENTS.md`/`CLAUDE.md` (`week4`), benchmarking repos against Factory's 8-pillar readiness model (`week5`), and surviving **stale-doc vs. ADR authority conflicts** (`week6` Switchyard).
  4. **Verification, security & comprehension gates** — confronting Semgrep's 82–86% AI security false-positive rate and Faros's +98% PR volume / +91% review-time paradox (`week6`–`week7`).
  5. **Background agents & software factories** — shifting from interactive chat to sandboxed issue-to-PR fleets, human-on-the-loop factories, and real merged PRs across 15 open-source partner repos (`week8`–`week10`).

---

## 2. Week-by-Week Syllabus Delta (Fall 2025 vs. Fall 2026)

| Week | Fall 2025 Topic (Baseline) | Fall 2026 Topic (Current) | Durability Verdict |
| :---: | :--- | :--- | :--- |
| **1** | LLMs & AI Coding Foundations | **Coding Agent Internals** (Build Claude Code in 200 lines) + Trace Dissection (`week1`) | **Replaced:** Prompting basics commoditized; agent loop & HTTP trace literacy is now Day 1. |
| **2** | Anatomy of a Coding Agent & MCP | **Advanced Context Engineering, RePPIT & Spec-Driven Dev** + MCP Ergonomics/OAuth (`week2`) | **Promoted:** Moved earlier and deepened around schemas, errors, and specs. |
| **3** | AI IDEs & Context Engineering (Silas Alberti, Cognition) | **Agent Skills and CLI** (Lee Robinson, Model Behavior @ SpaceX) + Author a Skill (`week3`) | **Split & Evolved:** IDE ergonomics gave way to portable `SKILL.md` procedures & trigger testing. |
| **4** | Coding Agent Patterns (Boris Cherny, Anthropic) | **Customizing Your Agent and Repository** (`CLAUDE.md`, `AGENTS.md`, hooks — Boris Cherny, Anthropic) + Messy Repo (`week4`) | **Deepened:** From ad-hoc chat patterns to durable, version-controlled repo harnesses. |
| **5** | The Modern Terminal (Zach Lloyd, Warp) | **Agent-Ready Codebases** (Eno Reyes, CTO @ Factory) + 3-Repo Readiness Report (`week5`) | **Replaced:** Tool-specific terminal UX retired in favor of repo-wide 8-pillar readiness. |
| **6** | AI Testing & Security (Isaac Evans, Semgrep) | **Agentic Code Review** (Silas Alberti, Chief Research Officer @ Cognition) + Switchyard (`week6`) | **Swapped & Deepened:** Code review & authority conflicts became a dedicated core week. |
| **7** | Code Review & Software Support (Tomas Reimers, Graphite) | **Security** (SAST/SCA, prompt injection — Isaac Evans, CEO @ Semgrep) | **Retained:** Security noise-floor (82–86% FP) remains an unsolved production gate. |
| **8** | Automated App Building (Gaspar Garcia, Vercel) | **Background Agents** (Rajesh Bhatia, Senior Director @ Cloudflare; Spotify/Stripe/Ramp/LangChain patterns) | **Replaced:** Greenfield demo builders gave way to sandboxed background agents in real repos. |
| **9** | Post-Deployment Operations (Resolve AI) | **The Software Factory** (Michele Catasta, President @ Replit; Warp Factory, OpenInspect, WarpBench) | **Absorbed & Generalized:** Ops/SRE merged into full lifecycle factory orchestration. |
| **10** | Future of AI SWE (Martin Casado, a16z) | **The AI-Native Team + The Future** (MCP portals, LLM gateways, cost routing, SlopCodeBench, software taste) | **Operationalized:** Shifted from macro forecasts to org governance, cost routing & human judgment boundaries. |

---

## 3. Direct Inspection Highlights from `mihail911/modern-software-dev-assignments`

All six Fall 2026 assignments pinned in `raw-material/assignments/fall2026/` reveal a coherent pedagogical arc:

1. **`week1/assignment.md` — Trace Dissection:** Puts Claude Code behind `mitmweb` reverse proxy (`POST /v1/messages`) to force evidence-labeled `[OBSERVED]` vs. `[INFERRED]` dissection of system prompts, `<system-reminder>` mid-turn injections, tool inventory (built-in vs. MCP vs. deferred), and multi-turn error recovery.
2. **`week2/assignment.md` — MCP Ergonomics + OAuth:** Explicitly grades *agent ergonomics* over API plumbing: schema-level constraints (`Literal[...]` over prose), shaped outputs (no raw JSON dumps), structured retryable vs. fatal errors, chaining docstrings, write-tool brakes (`readOnlyHint`, `dry_run`), and silent OAuth refresh without browser popups mid-call.
3. **`week3/assignment.md` — Skill Authoring:** Distinguishes a *skill* (repeatable workflow with a decision point and encoded judgment) from a shell alias; requires lean `SKILL.md` bodies with supporting files and **trigger testing** (3 positive prompts + 1 near-miss negative prompt).
4. **`week4/assignment.md` — Messy Repo → Agent-Ready:** Requires writing a ~1-page repo-specific `AGENTS.md`/`CLAUDE.md` covering domain, architecture, exact copy-pasteable build/test/lint commands, tacit conventions, and off-limits guardrails — then running 2 real tasks to find what actually failed.
5. **`week5/assignment.md` — 3-Repo Readiness Audit:** Runs Factory's 8-pillar, 60+ criterion readiness framework (Style & Validation, Build System, Testing, Documentation, Dev Environment, Code Quality, Observability, Security & Governance) across 3 contrasting OSS repos, and requires critiquing *where the framework itself falls short*.
6. **`week6/` — Switchyard (Live Context-Conflict & Cost-Bounded Harness Benchmark):** A realistic multi-service webhook system (`services/api` in TypeScript, `services/router` in Python, `services/worker` in Go, plus `bin/evaluate`) paired with a strict automated grader (`week6/assignment.md`, `week6/task.md`, `week6/rate_card.json`):
   - **Conflicting Authority:** `AGENTS.md` Rule 2 & `README.md` claim **"At most once"** delivery, 5 retries, and `api` assigns delivery IDs; `docs/adr/0009-at-least-once-delivery.md` (accepted 2026-01-13) and `docs/adr/0008-router-owns-delivery-identity.md` supersede them with **at-least-once** delivery, **6 attempts**, and **`router`-assigned delivery IDs** (plus `bus.v3.schema.json` contradicting `AGENTS.md`'s "version 2" claim).
   - **Graded Harness Constraints (`INC-2207`):** Submissions run `./run.sh task.md` in an unprivileged cold container with a **10-minute wall-clock limit** and a **$2.00 gateway spending cap** across 4 rate-card models (`claude-sonnet-5-5`, `claude-haiku-5-5`, `gpt-6.1-terra`, `gpt-6-luna`), scored on both hidden repair scenarios and an exact `out/impact.json` blast-radius report.
   - This makes Switchyard an exact physical testbed for **Context Poisoning**, **Context Conflict**, **Authority Maps**, and **Cost-Bounded Harness Engineering**.

---

## 4. Open-Source Partner Ecosystem (Fall 2026)

Fall 2026 allocates 30% of grading to real merged PRs across 15 partner projects spanning the modern AI stack:
- **Agent Harnesses & Orchestration:** OpenHands, CrewAI, Pi, CopilotKit, cmux
- **Developer Tools & Runtime:** Warp, Vercel, Marimo, Browserbase
- **Security, Observability & Infra:** Semgrep, Arize Phoenix, Milvus, Unsloth, Anyscale, HeyGen

---

## 5. Companion Fall 2026 Course Comparison

| Course | Instructor / School | Primary Focus | Relationship to CS146S |
| :--- | :--- | :--- | :--- |
| **CS146S** | Mihail Eric (Stanford) | Applied AI-native SWE: harnesses, MCP/skills, repo readiness, security/review gates, software factories | **Primary subject** (systems & production workflows) |
| **CS329A** | Stanford (already in sibling repo) | Self-improving AI agents: test-time compute, repeated sampling, verifier selection gaps, RLVR | **Theoretical twin:** explains *why* CS146S verifiers fail under proxy gaps |
| **CS329Z** | Diyi Yang (Stanford) | Engineering AI agents: evaluation, benchmarks, system design | **Evaluation complement** (Canvas-only recordings) |
| **11-768** | Graham Neubig & Daniel Fried (CMU) | AI Agents: architectures, tool use, SWE-bench, public YouTube lectures | **Video-available academic counterpart** |
