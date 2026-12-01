# stanford-cs146s-modern-software-dev-concepts-research — What separates a background coding fleet that merges real PRs from one that floods teams with slop?

# Deep Survey 06: Sandboxed Background Agents, Software Factories & OSS Maintainer Gates

## Verified Local Sources
- `raw-material/syllabus/cs146s-syllabus-2025-2026.json` (Fall 2026 Weeks 8–10 & 15 OSS Partner Repos)
- `raw-material/readings/curated-studies-and-readings.md` (Section 6: Stripe Minions, Monaco, 30% OSS PR grade)
- `analysis/survey/syllabus-evolution-2025-vs-2026.md`
- `analysis/why-ladder/sandboxed-background-agents-issue-to-pr.json`
- `analysis/why-ladder/human-on-the-loop-software-factories.json`

## Evidence-Pinned Findings
1. **From Toy Apps to Background Fleets (`syllabus-evolution-2025-vs-2026.md`):** Fall 2026 replaced Fall 2025's one-prompt demo app week (v0) with **Background Agents & Fleets** (Week 8: Stripe Minions, Monaco agent-developer workspaces) and **The Software Factory** (Week 9: human-on-the-loop orchestration).
2. **Real External Acceptance Gate (`curated-studies-and-readings.md`):** Fall 2026 allocates **30% of grading** to real PRs merged into **15 open-source partner repos** (OpenHands, Marimo, CrewAI, Semgrep, Milvus, Unsloth, cmux, Pi, Phoenix, Browserbase, CopilotKit, HeyGen, Vercel, Warp, Anyscale)—testing maintainer intent, regression risk, and codebase fit rather than toy laptop demos.
3. **Team Governance (`cs146s-syllabus-2025-2026.json`, Week 10):** Scaling fleets across organizations requires MCP portals, LLM gateways, and explicit human ownership of intent and high-risk boundaries.

## Evidence Boundaries
Synthesized from Fall 2026 Weeks 8–10 syllabus, 15 partner list, and public practitioner interviews; internal Stripe/Monaco production merge metrics are not publicly disclosed.

---

# What separates a background coding fleet that merges real PRs from one that floods teams with slop?

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** room, goal, gate, owner, fleet

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** When agents run in parallel cloud workshops from issue to pull request, what keeps them from flooding maintainers with unwanted code?

Each helper needs its own isolated room to boot the app and run tests without colliding with others. Yet a fast fleet with vague goals only floods reviewers with broken work. A human owner must set a clear goal, own the automated gate, and align with real maintainers before shipping.

## 5-Rung Why-Ladder (Fundamental Limit: `feedback_or_delay`)
1. **What changed:** CS146S Weeks 8–10 move from synchronous laptop chat to isolated background agent workspaces (Stripe Minions, Monaco), human-on-the-loop Software Factories, and real merged PRs into 15 OSS partner repos.
2. **Why it helps:** Per-agent sandboxes eliminate local file/database collisions and let agents verify runtime behavior asynchronously, while real OSS maintainer gates enforce intent alignment and codebase fit.
3. **Why that matters:** It resolves the feedback_or_delay and waiting limits of single-threaded laptop coding only when paired with clear specs and external quality bars.
4. **Simple picture:** A modern bottling plant lets machines fill thousands of bottles in separate lanes while engineers own the pressure sensors and reject gates—and the supermarket still refuses any crate that leaks.
5. **What would disprove it:** If unreviewed autonomous agent fleets running on shared staging environments with vague tickets achieved high merge rates into mature OSS repositories, isolated sandboxes and human-on-the-loop intent alignment would be unnecessary.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** A test kitchen gives each cook a separate station with identical stoves and ingredients, while the head chef approves the menu and tastes every dish before service.
- **Where the analogy breaks:** Kitchen stations do not face git merge conflicts or credential-egress rules when parallel agents touch overlapping modules in the same repository.
- **Boundary / counterexample:** Parallelizing ambiguous product tickets multiplies wasted review load rather than useful shipped features.
- **Transfer puzzle:** A startup launches 10 overnight background agents against one shared staging database on vague tickets. By morning tests cross-contaminate and 9 of 10 PRs conflict or miss the real need. *What two prerequisites were missing before scaling fleet concurrency?*
  - *Strong answer:* Identifies missing per-agent environment/database isolation and underspecified tickets, recommending ephemeral sandboxes plus crisp executable specs and human-on-the-loop intent gates.
  - *Common misconception:* Assumes higher agent concurrency automatically increases merged feature throughput.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **Human-on-the-Loop Software Factory** (human owner setting goals and quality gates while a fleet runs routine loops), **Agent-Developer Workspace (Stripe Minions / Monaco)** (isolated cloud room where an agent boots and tests the app)
- **Source:** `research/deep-surveys/06-background-agents-and-software-factories.md` (SHA-256: `d4651ee28e841f1f…`)
- **What proof does not establish:** Synthesizes inspected local course assignments, syllabus metadata, and pinned 2025-2026 empirical citations; does not claim live proprietary telemetry beyond cited sources.
