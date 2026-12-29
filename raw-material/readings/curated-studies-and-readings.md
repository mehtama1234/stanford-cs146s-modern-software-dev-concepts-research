# Curated Readings, Empirical Studies & Practitioner Signals Referenced in CS146S

This file pins the primary empirical studies, essays, and practitioner talks surfaced in Stanford CS146S (Fall 2025 & Fall 2026) and Mihail Eric's public course discussions (including the Nov 2026 Latent Space interview). Every figure below is strictly scoped to what was verified in public sources.

## 1. Semgrep AI Security Scanning Study (CS146S Security Week)
- **Context:** Referenced in CS146S Security week (guest: Isaac Evans, CEO of Semgrep).
- **Verified Finding:** Running coding agents (Claude Code) for security scanning across 11 large open-source projects surfaced **46 real vulnerabilities**, but with an **82–86% false-positive rate** and **non-deterministic findings on identical code**.
- **Engineering Consequence:** LLM security review catches real semantic flaws that pure pattern-matchers miss, but its noise floor and non-determinism mean it **cannot** serve as a standalone merge gate; it must be paired with deterministic SAST/SCA rules and human/verifier triage.

## 2. Faros Study on AI Adoption & Code Review Bottlenecks (CS146S Review Week)
- **Context:** Referenced in Mihail Eric's Nov 2026 Latent Space discussion ("How Stanford Teaches AI-Native Engineering") alongside "How to Kill the Code Review".
- **Verified Finding:** Engineering teams with high AI coding adoption merged **98% more pull requests**, while their **PR review time increased by 91%**.
- **Engineering Consequence:** Generating code is no longer the throughput constraint; **human comprehension and review bandwidth** become the binding bottleneck when diff volume doubles without matching verification automation.

## 3. Geoffrey Litt — Understanding as the New Bottleneck (`explain-diff`)
- **Context:** Referenced in CS146S Fall 2026 review/comprehension discussions.
- **Core Idea:** When an agent writes a large diff, the developer's risk shifts from *writing bugs* to *approving code they do not understand*. Tools like `explain-diff` turn a patch into a structured walkthrough and quiz the human author/reviewer on behavioral invariants before merge.

## 4. Four Context Failure Modes (Context Engineering Week)
- **Core Taxonomy:** Context degradation in coding agents splits into four distinct failure modes:
  1. **Context Poisoning:** An early hallucination or wrong assumption enters the context window and gets repeatedly cited as ground truth.
  2. **Context Distraction:** Long, irrelevant history dilutes attention away from the active specification or invariant.
  3. **Context Confusion:** Unneeded tool definitions, schemas, or tangential files cause the model to invoke wrong tools or invent inconsistent interfaces.
  4. **Context Conflict:** Contradictory instructions or stale docs vs. newer code/ADRs (explicitly constructed in CS146S Fall 2026 Week 6's Switchyard repo!) leave the agent oscillating or picking the wrong source of truth.

## 5. Basis's Authority Map & Switchyard (`week6/app`)
- **Core Idea:** Large repositories accumulate stale READMEs, superseded ADRs, legacy code, and postmortems. An **Authority Map** explicitly tells an agent *which source wins* for current behavior, historical decisions, and merchant/user intent.
- **Direct Assignment Evidence:** In `raw-material/assignments/fall2026/week6/app/`, `README.md` promises **"At most once"** webhook delivery and says `services/api` assigns delivery IDs, whereas `docs/adr/0009-at-least-once-delivery.md` and `docs/adr/0008-router-owns-delivery-identity.md` supersede those rules!

## 6. Background Agents & The Software Factory (Weeks 8–9)
- **Practitioner Anchors:**
  - **Stripe's Minions:** Production background coding agents given isolated devboxes, deterministic lint/test feedback cages, and a structured path to an engineer-reviewed PR.
  - **Monaco's Agent-Developer Workspaces:** Giving agents an environment where they can actually boot, run, and test the application rather than editing code blind.
  - **Human-in-the-Loop vs. Human-on-the-Loop:** Moving humans from approving every edit step to defining executable specs, owning the quality bar/verifiers, and intervening at high-risk boundaries.
- **Open-Source Maintainer Reality Check:** Fall 2026 allocates 30% of grading to real PRs merged into 15 open-source partner repositories (OpenHands, Marimo, CrewAI, Semgrep, Milvus, Unsloth, cmux, Pi, Phoenix, Browserbase, CopilotKit, HeyGen, Vercel, Warp, Anyscale) — forcing students to confront maintainer intent, regression risk, and codebase fit rather than toy greenfield demos.

## 7. Companion Fall 2026 Agent Courses (Cross-Reference)
- **Stanford CS146S (Mihail Eric):** Applied AI-native software engineering — harnesses, MCP/skills, context engineering, repo readiness, security/review gates, software factories.
- **Stanford CS329A (Self-Improving AI Agents):** Test-time compute scaling, verifier selection gaps, self-play/RLVR, and iterative self-improvement of the *agent itself*.
- **Stanford CS329Z (Diyi Yang — Engineering AI Agents):** System design and evaluation of AI agents.
- **CMU 11-768 (Graham Neubig & Daniel Fried — AI Agents):** Publicly recorded lectures covering agent architectures, tool use, and evaluation benchmarks.

## 8. Official Fall 2026 Syllabus Readings & Public Transcripts (`themodernsoftware.dev`)
- **Public Lecture Transcripts (SHA-256 pinned under `raw-material/transcripts/`):**
  - `9-24-26-transcript.txt` (Week 1 Thu — System prompts & coding agent design)
  - `9-29-26-transcript.txt` (Week 2 Tue — Advanced prompting, RePPIT, spec-driven development)
  - `10-1-26-transcript.txt` (Week 2 Thu — Full introduction to MCP and tool-calling)
- **Key Fall 2026 Readings by Week:**
  - **Week 1:** *Building a Coding Agent*, *Lessons from Building Claude Code* (`@trq212`), *Dive into Claude Code* (`arXiv:2604.14228`).
  - **Week 2:** *The Context Tax: When to Compact* (LangWatch), *OpenSpec*, *Superpowers* (`obra/superpowers`), *Enterprise MCP* (Cloudflare).
  - **Week 3 (Guest: Lee Robinson, SpaceX):** *pstack* (Cursor), *Matt Pocock's Skills*, *browse.sh*.
  - **Week 4 (Guest: Boris Cherny, Anthropic):** *I Still Prefer MCP Over Skills*, *AGENTS.md* (Factory Docs), *Steering Claude Code*, *Writing a Good CLAUDE.md*.
  - **Week 5 (Guest: Eno Reyes, Factory):** *Making Codebases Agent Ready*, *Making Ergonomic Repositories* (`@trybasis`).
  - **Week 6 (Guest: Silas Alberti, Cognition):** *Layered Code Review and Risk-Based Human Oversight*, *Coordinating Specialist Review Agents at Scale* (Cloudflare), *Beyond the Diff* (Greptile).
  - **Week 7 (Guest: Isaac Evans, Semgrep):** SAST/SCA, prompt injection, agent-assisted triage & remediation.
  - **Week 8 (Guest: Rajesh Bhatia, Cloudflare):** *Spotify: From Migration Scripts to Agent Fleets*, *Stripe: Minions*, *Ramp: Giving Agents the Tools to Prove Their Work*, *LangChain: Open SWE*.
  - **Week 9 (Guest: Michele Catasta, Replit):** *Warp Factory Example (02-sdlc-issue-to-pr)*, *The Software Factory*, *OpenInspect*, *WarpBench*.
  - **Week 10:** *SlopCodeBench*, *Does AI Spending Translate to Faster Shipping?*, *Steps of AI Adoption*, *Uber Engineering: Managing AI Coding Costs*.

