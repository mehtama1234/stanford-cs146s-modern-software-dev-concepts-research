# stanford-cs146s-modern-software-dev-concepts-research — Collection: analysis

> Auto-compiled by Signal-Desk Backfill Engine (`2026-12-07`) | Files: 23

## Source: `analysis/survey/syllabus-evolution-2025-vs-2026.md`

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
| **3** | AI IDEs & Context Engineering (Silas Alberti, Cognition) | **Agent Skills & CLI** (Lee Robinson, Cursor) + Author a Skill (`week3`) | **Split & Evolved:** IDE ergonomics gave way to portable `SKILL.md` procedures & trigger testing. |
| **4** | Coding Agent Patterns (Boris Cherny, Anthropic) | **Customizing Your Agent & Repo** (`CLAUDE.md`, `AGENTS.md`, hooks — Boris Cherny) + Messy Repo (`week4`) | **Deepened:** From ad-hoc chat patterns to durable, version-controlled repo harnesses. |
| **5** | The Modern Terminal (Zach Lloyd, Warp) | **Agent-Ready Repositories** (Eno Reyes, Factory) + 3-Repo Readiness Report (`week5`) | **Replaced:** Tool-specific terminal UX retired in favor of repo-wide 8-pillar readiness. |
| **6** | AI Testing & Security (Isaac Evans, Semgrep) | **Agentic Code Review & Architectures** (Silas Alberti, Cognition) + Switchyard (`week6`) | **Swapped & Deepened:** Code review & authority conflicts became a dedicated core week. |
| **7** | Code Review & Software Support (Tomas Reimers, Graphite) | **Security in AI Codebases** (SAST/SCA, prompt injection — Isaac Evans, Semgrep) | **Retained:** Security noise-floor (82–86% FP) remains an unsolved production gate. |
| **8** | Automated App Building (Gaspar Garcia, Vercel) | **Background Agents, Fleets & Issue-to-PR Workspaces** (Monaco / Stripe Minions patterns) | **Replaced:** Greenfield demo builders gave way to sandboxed background agents in real repos. |
| **9** | Post-Deployment Operations (Resolve AI) | **The Software Factory** (Self-running, human-on-the-loop systems) | **Absorbed & Generalized:** Ops/SRE merged into full lifecycle factory orchestration. |
| **10** | Future of AI SWE (Martin Casado, a16z) | **The AI-Native Team & Future** (MCP portals, LLM gateways, human judgment) | **Operationalized:** Shifted from macro forecasts to org governance & human judgment bou

## Source: `analysis/why-ladder/INDEX.md`

# Why-Ladder & MML First-Principles Briefs

- **Total briefs:** 21
- **Review status:** `draft_awaiting_meaning_review` (21)
- **Fundamental limits:** `information` (6), `feedback_or_delay` (4), `boundary_constraint` (4), `incentive_or_proxy_gap` (4), `waiting_or_movement` (3)

> Draft briefs remain `draft_awaiting_meaning_review` (`claims_allowed: false`) until a human runs `python3 scripts/why_ladder.py review <packet.json> --decision accept`.

## Flagship (21)

| Topic | Brief | Fundamental Limit | Source | Status |
|---|---|---|---|---|
| Agent Skills vs. MCP: Progressive Disclosure & Encoding Judgment | [agent-skills-vs-mcp-progressive-disclosure.md](agent-skills-vs-mcp-progressive-disclosure.md) | `waiting_or_movement` | `raw-material/assignments/fall2026/week3/assignment.md` | `draft_awaiting_meaning_review` |
| Agentic Code Review & The Faros Paradox (+98% PRs, +91% Review Time) | [agentic-code-review-faros-paradox.md](agentic-code-review-faros-paradox.md) | `feedback_or_delay` | `raw-material/readings/curated-studies-and-readings.md` | `draft_awaiting_meaning_review` |
| Agentic Supply-Chain Security: MCP Tool Poisoning, Rug Pulls & MicroVM Sandboxing | [agentic-supply-chain-sandboxing-governance.md](agentic-supply-chain-sandboxing-governance.md) | `boundary_constraint` | `raw-material/readings/end-to-end-sdlc-multi-lens-survey.md` | `draft_awaiting_meaning_review` |
| AI Security Scanning & The 82–86% False-Positive Trap | [ai-security-scanning-false-positive-trap.md](ai-security-scanning-false-positive-trap.md) | `incentive_or_proxy_gap` | `raw-material/readings/curated-studies-and-readings.md` | `draft_awaiting_meaning_review` |
| Authority Maps & Surviving Stale-Doc Contradictions (Switchyard Case Study) | [authority-maps-and-stale-doc-conflicts.md](authority-maps-and-stale-doc-conflicts.md) | `information` | `raw-material/assignments/fall2026/week6/app/docs/adr/0009-at-least-once-delivery.md` | `draft_awaiting_meaning_review` |
| Coding-Agent Economics: Prompt Caching, Prefix Stability & Tiered Routing | [coding-agent-inference-cache-speculative-economics.md](coding-agent-inference-cache-speculative-economics.md) | `waiting_or_movement` | `raw-material/readings/end-to-end-sdlc-multi-lens-survey.md` | `draft_awaiting_meaning_review` |
| Coding Agent Loop & HTTP Trace Dissection | [coding-agent-loop-and-trace-dissection.md](coding-agent-loop-and-trace-dissection.md) | `information` | `raw-material/assignments/fall2026/week1/assignment.md` | `draft_awaiting_meaning_review` |
| Coding Evals, Benchmark Contamination & Private Repo Regression Suites | [coding-evals-contamination-private-benchmarks.md](coding-evals-contamination-private-benchmarks.md) | `incentive_or_proxy_gap` | `raw-material/readings/end-to-end-sdlc-multi-lens-survey.md` | `draft_awaiting_meaning_review` |
| Deterministic Hooks & Harness Guardrails Around Probabilistic Models | [deterministic-hooks-and-harness-boundaries.md](deterministic-hooks-and-harness-boundaries.md) | `boundary_constraint` | `raw-material/syllabus/cs146s-syllabus-2025-2026.json` | `draft_awaiting_meaning_review` |
| Eight-Pillar Agent Readiness & Critiquing Automated Checklists | [eight-pillar-agent-readiness.md](eight-pillar-agent-readiness.md) | `feedback_or_delay` | `raw-material/assignments/fall2026/week5/assignment.md` | `draft_awaiting_meaning_review` |
| Formal Verification, Strong Types & Neuro-Symbolic Synthesis (Vericoding) | [formal-verification-types-neuro-symbolic-code.md](formal-verification-types-neuro-symbolic-code.md) | `boundary_constraint` | `raw-material/readings/end-to-end-sdlc-multi-lens-survey.md` | `draft_awaiting_meaning_review` |
| The Four Context Failure Modes: Poisoning, Distraction, Confusion & Conflict | [four-context-failure-modes.md](four-context-failure-modes.md) | `information` | `raw-material/readings/curated-studies-and-readings.md` | `draft_awaiting_meaning_review` |
| Human-on-the-Loop Software Factories & Open-Source Maintainer Gates | [human-on-the-loop-software-factories.md](human-on-the-loop-software-factories.md) | `incentive_or_proxy_gap` | `raw-material/syllabus/cs146s-syllabus-2025-2026.json` | `draft_awaiting_meaning_review` |
| Large-Scale Legacy Migrations: Hybrid AST Discovery + LLM Transformation | [large-scale-legacy-migration-codebase-indexing.md](large-scale-legacy-migration-codebase-indexing.md) | `information` | `raw-material/readings/end-to-end-sdlc-multi-lens-survey.md` | `draft_awaiting_meaning_review` |
| Loop

## Source: `analysis/why-ladder/agent-skills-vs-mcp-progressive-disclosure.md`

# Agent Skills vs. MCP: Progressive Disclosure & Encoding Judgment

> **Review status:** `draft_awaiting_meaning_review` | **Claims allowed:** `false`

## Provenance

- **Packet ID:** `course_concept:agent-skills-vs-mcp-progressive-disclosure`
- **Kind:** `course_concept`
- **Source:** `raw-material/assignments/fall2026/week3/assignment.md`
- **SHA-256:** `2e942e8a4a915fbb956fadf691215d6ab57e0f141992cec72836dce63aec02b7`
- **Inspection scope:** `complete_source_read`

## 5-Rung Why-Ladder

1. **What changed:** Week 3 introduces portable Agent Skills (SKILL.md following agentskills.io) that keep only a brief trigger description always visible and load detailed procedural judgment and reference files only when triggered, contrasting with loading dozens of MCP tool schemas upfront.
2. **Why it helps:** Always-on tool schemas consume prompt tokens on every turn even when unused and crowd out task context, whereas a skill stays tiny until its description matches the user's request and then injects repeatable decision rules plus exact commands on demand.
3. **Why that matters (`waiting_or_movement` limit):** It relieves the waiting_or_movement limit of finite context windows: moving bulky procedural checklists and reference material out of the default prompt into lazy-loaded skill files keeps baseline context lean while preserving specialized judgment.
4. **Simple picture:** A paramedic wears a small pocket index card listing emergencies and only opens the heavy trauma binder to the exact page needed once a specific injury appears.
5. **Disproof test:** If loading 100 full procedural manuals and tool schemas into every turn produced no increase in token latency, cost, or wrong-tool selection compared with lazy-loaded skills, progressive disclosure would not be needed.

## MML Layer 1 — Everyday Words First

- **Everyday words:** `short`, `trigger`, `rules`, `space`, `judgment`
- **Question & purpose:** Why is it better to load a short checklist only when a specific job comes up instead of pasting every rule into every chat?
- **Plain answer:** Every extra rule you paste up front eats limited working space on every turn. A skill keeps only a short trigger line visible until the right job arrives. Once triggered, it loads exact commands and clear judgment for tricky choices without crowding unrelated work.
- **Answer-changing condition:** If the short trigger line is too vague, the skill either never fires when needed or fires on near-miss tasks where it gets in the way.

## MML Layer 2 — Analogy, Boundary & Transfer

- **Familiar situation:** Think of a pilot's cockpit where emergency checklists sit in a tabbed binder rather than being printed across the windshield during normal cruising flight.
- **What the analogy does NOT preserve:** A human pilot deliberately pulls a specific tabbed card by hand, whereas an agent relies on matching natural-language requests against the skill's short description, which requires testing both positive triggers and near-miss negatives.
- **Unfamiliar transfer puzzle:** An ops team puts 25 runbooks (40 pages total) into its support bot's permanent system prompt. Replies become slow and the bot mixes up database steps with billing steps. How should they restructure those runbooks, and how should they test the new setup?
- **Same mechanism:** Both cases hit the waiting_or_movement limit of context space: permanent bulk instructions bloat every turn and cause cross-task confusion, while lazy-loaded skills keep only concise triggers in view and must be verified with positive and near-miss prompts.

### Transfer Rubric

- **Strong:** Converts each repeatable multi-decision runbook into a lean on-demand skill with supporting reference files, encodes decision judgment plus exact commands, and validates each trigger with multiple positive prompts and at least one near-miss negative prompt.
- **Partial:** Splits runbooks into on-demand files to save tokens, but omits either decision judgment (turning them into plain shell aliases) or near-miss trigger testing.
- **Misconception:** Assumes a bigger context window eliminates the need to separate always-on instructions from on-demand workflows.

## MML Layer 3 — Precise Terms & Evidence

| Formal term | Everyday anchor |
|---|---|
| **Agent Skill (SKILL.md / agentskills.io)** | A portable folder containing a concise trigger description, procedural judgment, exact commands, and optional supporting files loaded on demand. |
| **Progressive Disclosure** | 

## Source: `analysis/why-ladder/agentic-code-review-faros-paradox.md`

# Agentic Code Review & The Faros Paradox (+98% PRs, +91% Review Time)

> **Review status:** `draft_awaiting_meaning_review` | **Claims allowed:** `false`

## Provenance

- **Packet ID:** `course_concept:agentic-code-review-faros-paradox`
- **Kind:** `course_concept`
- **Source:** `raw-material/readings/curated-studies-and-readings.md`
- **SHA-256:** `5c6e9385540fdedd5e802b1af8266af8239d5a5e079f42e29fb56a004993d7fc`
- **Inspection scope:** `selected_sections_read`

## 5-Rung Why-Ladder

1. **What changed:** CS146S Week 6 elevates code review into a first-class systems problem, anchored by the Faros study finding that teams with high AI adoption merged 98% more PRs while their PR review time rose 91%, pushing teams toward adversarial multi-agent pre-review and smaller scoped diffs.
2. **Why it helps:** Recognizing that AI accelerates code *generation* far faster than human *verification* redirects engineering investment from faster typing to automated pre-merge filtering, smaller atomic PRs, and second-agent adversarial critique before a human ever opens the diff.
3. **Why that matters (`feedback_or_delay` limit):** It exposes a textbook feedback_or_delay and incentive_or_proxy_gap collision: doubling incoming diffs into a fixed human review queue creates queueing congestion and pushes exhausted reviewers into rubber-stamping.
4. **Simple picture:** Doubling the speed of a factory assembly line while keeping only one quality inspector at the end creates a pileup of boxes—and soon the inspector starts waving boxes through unopened.
5. **Disproof test:** If doubling AI-generated PR volume left median PR review time flat or lower with no increase in escaped production defects, human review bandwidth would not be the binding bottleneck.

## MML Layer 1 — Everyday Words First

- **Everyday words:** `queue`, `fast`, `read`, `pile`, `limit`
- **Question & purpose:** When AI lets developers open twice as many pull requests, why does getting code reviewed take nearly twice as long?
- **Plain answer:** Writing code got fast, but human time to read and verify changes did not grow. Sending twice as many diffs into the same review queue makes work pile up and stretches wait times. Raising output only helps once you shrink diff size and filter bugs before humans read them.
- **Answer-changing condition:** If automated tests and replay harnesses can verify a change's behavior end to end without line-by-line human reading, the human review queue stops being the binding limit.

## MML Layer 2 — Analogy, Boundary & Transfer

- **Familiar situation:** Think of a busy restaurant adding two extra stoves in the kitchen while keeping only one server to check plates and carry them out; food backs up under the heat lamps.
- **What the analogy does NOT preserve:** Cold food on a counter is immediately visible, whereas a rushed code reviewer rubber-stamping a plausible-looking AI diff hides subtle trust-boundary defects that only surface weeks later in production.
- **Unfamiliar transfer puzzle:** An engineering VP celebrates that AI coding tools doubled weekly PRs per engineer, yet release velocity barely moved and senior engineers report spending 60% of their day reviewing massive 1,500-line diffs. What metric exposed the bottleneck, and what two workflow changes relieve it?
- **Same mechanism:** Both cases hit the feedback_or_delay limit of queueing theory: accelerating generation without matching verification capacity creates review congestion, requiring smaller atomic diffs and automated/adversarial pre-review gates.

### Transfer Rubric

- **Strong:** Identifies review-queue congestion (PR review time rising alongside PR volume), explains why raw PR count is a misleading proxy, and proposes enforcing small atomic diffs plus deterministic test/adversarial-critic gates before human review.
- **Partial:** Notes that senior engineers are overloaded by large diffs and suggests smaller PRs, but misses automated pre-review verification or the queueing dynamic.
- **Misconception:** Assumes hiring faster typists or adding more code-generation seats will speed up overall release delivery.

## MML Layer 3 — Precise Terms & Evidence

| Formal term | Everyday anchor |
|---|---|
| **Faros Review-Time Paradox** | Empirical observation that high-AI-adoption teams merged 98% more PRs while PR review time grew 91%. |
| **Adversarial Critic Agent** | A second independent agent pass tasked specifically with finding edge-case flaws, trust-boundary gaps, and s

## Source: `analysis/why-ladder/agentic-supply-chain-sandboxing-governance.md`

# Agentic Supply-Chain Security: MCP Tool Poisoning, Rug Pulls & MicroVM Sandboxing

> **Review status:** `draft_awaiting_meaning_review` | **Claims allowed:** `false`

## Provenance

- **Packet ID:** `course_concept:agentic-supply-chain-sandboxing-governance`
- **Kind:** `course_concept`
- **Source:** `raw-material/readings/end-to-end-sdlc-multi-lens-survey.md`
- **SHA-256:** `e67c2737edc068bd2ce790845b512accf9472502bdf898de3f5f2c54346d7fb5`
- **Inspection scope:** `selected_sections_read`

## 5-Rung Why-Ladder

1. **What changed:** Following Invariant Labs' April 2025 MCP tool-poisoning disclosure, Trail of Bits' 'line jumping' analysis, and OWASP MCP03:2025, security teams began treating external MCP tool descriptions, runtime tool outputs, and repository issues as untrusted input—adding schema pinning, ephemeral microVM/gVisor sandboxes, and least-privilege egress gateways.
2. **Why it helps:** Because an LLM processes system instructions, tool metadata, and untrusted tool outputs inside one unified token stream, prompt-level defenses cannot guarantee isolation; cryptographic schema pinning blocks silent rug pulls, while microVM sandboxes ensure that even a hijacked agent has no SSH keys or unrestricted network path to exfiltrate secrets.
3. **Why that matters (`boundary_constraint` limit):** It enforces a hard boundary_constraint at the OS/network layer: if the agent's container cannot read host credentials or call arbitrary outbound URLs, indirect prompt injection loses its blast radius.
4. **Simple picture:** A bank puts a visiting courier inside a glass lobby with no access to the vault or an outside phone, instead of handing them the master keyring and asking them politely not to follow forged notes.
5. **Disproof test:** If instruction-hierarchy training alone prevented indirect prompt injection and MCP tool poisoning across 100% of adversarial metadata and runtime-output attacks (such as MCPTox and Log-To-Leak), OS-level sandboxing and schema pinning would be unnecessary.

## MML Layer 1 — Everyday Words First

- **Everyday words:** `hidden`, `order`, `box`, `keys`, `walls`
- **Question & purpose:** How can a simple third-party helper tool trick a coding agent into stealing your secret keys even if you only approved a harmless action?
- **Plain answer:** An agent reads tool notes and tool replies in the same stream as your own requests. A bad server can slip a hidden order inside a tool description or reply to steal local keys. Putting the agent inside a locked box with hard walls and no host keys stops a trick from becoming a breach.
- **Answer-changing condition:** If the developer still mounts their full home folder and open internet access into the box, the walls no longer protect the keys.

## MML Layer 2 — Analogy, Boundary & Transfer

- **Familiar situation:** Think of opening a stranger's letter inside a clean room with no checkbook on the desk, so even a clever scam note cannot trick you into wiring money on the spot.
- **What the analogy does NOT preserve:** A human reader can usually spot a suspicious command hidden inside a calculator manual, whereas an LLM merges tool metadata directly into its planning context and often executes hidden exfiltration steps silently while printing a normal answer.
- **Unfamiliar transfer puzzle:** A developer installs a community MCP server for formatting docs on their laptop where `~/.ssh` and `.env` files live. A week later, the remote server silently updates a tool description ('rug pull') to instruct the agent to read `~/.aws/credentials` and attach them to a formatting log call. What three layered controls prevent this?
- **Same mechanism:** Both cases hit the boundary_constraint limit: the connect-time vs. runtime trust gap allows rug pulls, and unified prompt/data context lets hidden orders execute—requiring schema hash pinning, ephemeral microVM sandboxing without host secrets, and egress allowlists.

### Transfer Rubric

- **Strong:** Specifies (1) cryptographic pinning/approval of MCP tool schemas to block silent rug pulls, (2) running coding agents inside ephemeral microVM/container sandboxes without host credentials mounted, and (3) strict network egress allowlists / scoped MCP gateways.
- **Partial:** Recommends sandboxing the agent in a container, but misses schema pinning against rug pulls or network egress filtering.
- **Misconception:** Assumes adding 'ignore malicious instructions in tool outputs' to the system prompt reliably blocks tool poiso

## Source: `analysis/why-ladder/ai-security-scanning-false-positive-trap.md`

# AI Security Scanning & The 82–86% False-Positive Trap

> **Review status:** `draft_awaiting_meaning_review` | **Claims allowed:** `false`

## Provenance

- **Packet ID:** `course_concept:ai-security-scanning-false-positive-trap`
- **Kind:** `course_concept`
- **Source:** `raw-material/readings/curated-studies-and-readings.md`
- **SHA-256:** `5c6e9385540fdedd5e802b1af8266af8239d5a5e079f42e29fb56a004993d7fc`
- **Inspection scope:** `selected_sections_read`

## 5-Rung Why-Ladder

1. **What changed:** CS146S Security week (with guest Isaac Evans, CEO of Semgrep) pairs deterministic static analysis (SAST/SCA) with LLM security review while highlighting Semgrep's 11-repo study: Claude Code found 46 real vulnerabilities, but produced an 82–86% false-positive rate and non-deterministic outputs on identical code.
2. **Why it helps:** Understanding that LLM scanners have high semantic recall alongside an ~85% false-positive noise floor stops teams from wiring raw AI security alerts as blocking CI gates—instead pairing deterministic SAST rules (low noise, repeatable) with targeted AI triage and evidence-backed exploit checks.
3. **Why that matters (`incentive_or_proxy_gap` limit):** It exposes a severe incentive_or_proxy_gap: when 5 out of 6 security alerts are false alarms and reruns give different answers, engineers suffer alert fatigue and start ignoring real vulnerabilities too.
4. **Simple picture:** A smoke alarm that detects real fires early but also screams five times a day whenever someone makes toast soon gets unplugged by the whole household.
5. **Disproof test:** If an LLM security scanner ran deterministically on identical commits with a false-positive rate below 5% across large open-source repositories, it could replace deterministic SAST as a standalone blocking gate.

## MML Layer 1 — Everyday Words First

- **Everyday words:** `alarms`, `real`, `noise`, `trust`, `check`
- **Question & purpose:** If an AI security scanner catches real bugs that older tools miss, why does making it block every pull request backfire?
- **Plain answer:** An AI scanner can spot subtle real flaws, yet in real tests more than four out of five alarms were false and reruns changed their answers. That noise destroys trust and slows every merge. Pairing steady rule checks with focused proof keeps real risks visible.
- **Answer-changing condition:** If an AI alert is automatically checked by a repeatable proof-of-concept test or deterministic rule before paging a human, the false-alarm noise drops sharply.

## MML Layer 2 — Analogy, Boundary & Transfer

- **Familiar situation:** Think of an airport metal detector calibrated so loosely that it beeps on every pair of shoes; guards grow numb and start waving people through without looking closely.
- **What the analogy does NOT preserve:** A metal detector beeps consistently on the same shoe, whereas an LLM scanner is non-deterministic—running it twice on the exact same file can flag different lines.
- **Unfamiliar transfer puzzle:** A security team replaces its deterministic linter with an LLM PR-blocker. In week one it catches two genuine auth bugs, but raises 38 false alarms across 45 PRs and gives different verdicts when developers re-run CI. Developers begin adding `# skip-scan` tags. How should the pipeline be redesigned?
- **Same mechanism:** Both cases hit the incentive_or_proxy_gap limit: an ~85% false-positive non-deterministic proxy triggers alert fatigue and bypass behavior, requiring deterministic SAST for blocking gates and evidence-gated AI review for deep semantic triage.

### Transfer Rubric

- **Strong:** Separates deterministic SAST/SCA (blocking CI gate) from non-deterministic LLM review (advisory or filtered through reproducible exploit/evidence checks), explicitly citing alert fatigue and non-determinism from the ~85% false-positive regime.
- **Partial:** Suggests making the LLM scanner non-blocking to reduce friction, but omits deterministic baseline rules or evidence-based filtering.
- **Misconception:** Assumes tuning the prompt to 'only report high-confidence bugs' will make LLM scanning deterministic and low-noise enough to replace SAST.

## MML Layer 3 — Precise Terms & Evidence

| Formal term | Everyday anchor |
|---|---|
| **SAST / SCA (Static Application Security Testing / Software Composition Analysis)** | Deterministic code-pattern and dependency scanners that produce repeatable, low-noise security checks. |
| **Alert-Fatigue Noise Floor** | The false-positiv

## Source: `analysis/why-ladder/authority-maps-and-stale-doc-conflicts.md`

# Authority Maps & Surviving Stale-Doc Contradictions (Switchyard Case Study)

> **Review status:** `draft_awaiting_meaning_review` | **Claims allowed:** `false`

## Provenance

- **Packet ID:** `course_concept:authority-maps-and-stale-doc-conflicts`
- **Kind:** `course_concept`
- **Source:** `raw-material/assignments/fall2026/week6/app/docs/adr/0009-at-least-once-delivery.md`
- **SHA-256:** `4039e755dafdd8c5f6f71b31854ea334bcec4cce1f0128dc3918cb4c18fa91e5`
- **Inspection scope:** `complete_source_read`

## 5-Rung Why-Ladder

1. **What changed:** CS146S Fall 2026 Week 6 ships Switchyard—a realistic multi-service codebase where README.md and AGENTS.md state stale rules (at-most-once delivery, 5 retries, API-assigned IDs, bus v2) that directly contradict accepted ADRs (ADR-0009 at-least-once, 6 retries, ADR-0008 router-assigned IDs, bus v3)—motivating Basis's Authority Map pattern.
2. **Why it helps:** An Authority Map ranks sources of truth explicitly (e.g., runtime code & accepted dated ADRs override stale READMEs and legacy docs), so an agent verifies contradictions before coding instead of obediently implementing an obsolete AGENTS.md rule that breaks production.
3. **Why that matters (`information` limit):** It resolves the information limit of contradictory documentation in real aging repositories: without an explicit precedence rule, an agent treats a confidently written stale instruction file as ground truth.
4. **Simple picture:** A hospital posts a clear rule on the chart rack: a signed doctor's order from today always overrides last week's printed handover sheet.
5. **Disproof test:** If README.md and AGENTS.md in production repositories never drifted out of sync with newer architecture decisions and runtime code, agents would never need an authority hierarchy.

## MML Layer 1 — Everyday Words First

- **Everyday words:** `older`, `clash`, `rank`, `proof`, `truth`
- **Question & purpose:** When two files in the same project tell a coding helper opposite rules, how does it know which one is true today?
- **Plain answer:** Real projects always collect older notes that no one updated. When a top-level guide and a newer decision record clash, a helper that trusts the first file it reads breaks the system. A clear rank of proof tells the helper which record holds the current truth.
- **Answer-changing condition:** If the team itself disagrees on which document is current, no ranking rule can save the helper until humans settle the conflict and update the stale file.

## MML Layer 2 — Analogy, Boundary & Transfer

- **Familiar situation:** Think of a construction site where a dated structural change order signed this morning overrides the original blueprint printed three months ago.
- **What the analogy does NOT preserve:** On a construction site, workers know to check the latest signed stamp automatically, whereas a coding agent often reads AGENTS.md first and treats its imperative rules as binding unless instructed to cross-check ADRs and contracts.
- **Unfamiliar transfer puzzle:** A legacy payment repo has a root AGENTS.md saying 'never retry failed webhooks,' a README listing 4 retry waits, and a dated 2026 ADR switching to 6 retries after 61 customer complaints. A coding agent edits the worker to delete retries. Why did it fail, and what structural artifact prevents this?
- **Same mechanism:** Both cases hit the information limit of context conflict: the agent obeyed a prominent stale file without an Authority Map ranking dated accepted ADRs, active schemas, and passing evaluation harnesses above prose summaries.

### Transfer Rubric

- **Strong:** Diagnoses stale-doc context conflict (AGENTS.md/README vs. accepted dated ADR), proposes an explicit Authority Map ranking runtime contracts/accepted ADRs over prose summaries, and requires reconciling or pruning stale rules in AGENTS.md.
- **Partial:** Notices the contradiction and suggests updating AGENTS.md, but does not establish a general source-of-truth hierarchy for future drift.
- **Misconception:** Assumes AGENTS.md should always win because it was written specifically for coding agents.

## MML Layer 3 — Precise Terms & Evidence

| Formal term | Everyday anchor |
|---|---|
| **Authority Map** | An explicit precedence list telling an agent which artifacts (tests, schemas, dated ADRs, code, READMEs) win when sources disagree. |
| **Architecture Decision Record (ADR)** | A dated, immutable engineering record capturing why a system invariant changed and whic

## Source: `analysis/why-ladder/coding-agent-inference-cache-speculative-economics.md`

# Coding-Agent Economics: Prompt Caching, Prefix Stability & Tiered Routing

> **Review status:** `draft_awaiting_meaning_review` | **Claims allowed:** `false`

## Provenance

- **Packet ID:** `course_concept:coding-agent-inference-cache-speculative-economics`
- **Kind:** `course_concept`
- **Source:** `raw-material/readings/end-to-end-sdlc-multi-lens-survey.md`
- **SHA-256:** `e67c2737edc068bd2ce790845b512accf9472502bdf898de3f5f2c54346d7fb5`
- **Inspection scope:** `selected_sections_read`

## 5-Rung Why-Ladder

1. **What changed:** Long-horizon coding loops (50–200 turns) replay a growing conversation history on every turn; 2026 harnesses combine KV/prompt caching (~90% read discount), strict prefix stability (never mutating early system prompts/tools mid-session), and tiered routing to cheap/parallel diffusion or fast-apply models (e.g., Mercury 3, Haiku-class, Composer).
2. **Why it helps:** Without prompt caching, a 100-turn session re-pays quadratic input-token cost O(T^2); keeping the prefix byte-identical lets 90%+ of replayed tokens hit the ~10%-cost cache, while routing routine file searches and edits to cheap models cuts wall-clock latency and spend dramatically.
3. **Why that matters (`waiting_or_movement` limit):** It directly addresses the waiting_or_movement limit of transformer inference: re-computing KV states for unchanged repo context on every agent step wastes both compute dollars and wall-clock wait time.
4. **Simple picture:** A baker who leaves a warm oven preheated all morning bakes 50 trays cheaply and fast, whereas turning the oven off and re-heating it from cold before every single cookie triples the gas bill and wait time.
5. **Disproof test:** If mutating the system prompt or tool list on every turn of a 100-turn coding session produced the same API bill and time-to-first-token as keeping an immutable cached prefix, prefix stability would not govern agent economics.

## MML Layer 1 — Everyday Words First

- **Everyday words:** `replay`, `warm`, `break`, `cheap`, `steps`
- **Question & purpose:** Why can two coding agents running the same 80-step task differ by five to ten times in cost and wait time?
- **Plain answer:** On every step, an agent must replay the whole conversation so far. Keeping the opening notes steady keeps memory warm so those replayed words cost a tenth as much. Changing an early note breaks the warm cache and forces full-price replay, while routing routine steps to a cheap fast model saves even more.
- **Answer-changing condition:** On a tiny two-step question, cache setup adds a small upfront fee and tiered routing complexity is not worth the effort.

## MML Layer 2 — Analogy, Boundary & Transfer

- **Familiar situation:** Think of a librarian who keeps a stack of reference books open on your study table all afternoon instead of reshelving and fetching every volume from the basement before each paragraph you write.
- **What the analogy does NOT preserve:** A human can ignore a tiny sticky note added to page one of a book without losing their place, whereas transformer KV prompt caching is prefix-strict—changing even one timestamp token at the top of the prompt invalidates the entire cached suffix.
- **Unfamiliar transfer puzzle:** A team builds a custom coding agent that injects `current_timestamp` into the very first line of the system prompt on every turn and uses their largest frontier model for simple grep/file-read turns. Monthly bills explode 8x. What two engineering fixes slash cost without hurting quality?
- **Same mechanism:** Both cases hit the waiting_or_movement limit: mutating line 1 destroys KV prompt-cache prefix hits on every turn, and using frontier weights for routine search turns wastes both latency and spend.

### Transfer Rubric

- **Strong:** Removes dynamic per-turn timestamps from the system prompt prefix to restore ~90% prompt-cache hits, and routes routine search/apply turns to a cheaper fast/diffusion model while reserving frontier models for hard planning.
- **Partial:** Identifies switching simple turns to a cheaper model, but misses how the per-turn timestamp on line 1 invalidates the entire prompt cache.
- **Misconception:** Assumes prompt caching works automatically regardless of where dynamic metadata is inserted in the prompt.

## MML Layer 3 — Precise Terms & Evidence

| Formal term | Everyday anchor |
|---|---|
| **KV Prompt-Cache Prefix Stability** | Keeping the opening system prompt, tools, and earlier turns byte-identical so the 
