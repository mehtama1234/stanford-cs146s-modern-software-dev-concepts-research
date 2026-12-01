# stanford-cs146s-modern-software-dev-concepts-research — Why do lazy-loaded skills and hard hooks beat pasting every rule into every chat?

# Deep Survey 02: Agent Skills, Progressive Disclosure & Deterministic Hooks

## Verified Local Sources
- `raw-material/assignments/fall2026/week3/assignment.md` (Author a Skill)
- `raw-material/syllabus/cs146s-syllabus-2025-2026.json` (Fall 2026 Weeks 3–4, Cursor & Anthropic guests)
- `analysis/why-ladder/agent-skills-vs-mcp-progressive-disclosure.json`
- `analysis/why-ladder/deterministic-hooks-and-harness-boundaries.json`
- `experiments/results/summary.json` (`lab_2_mcp_vs_skills`)

## Evidence-Pinned Findings
1. **Progressive-Disclosure Skills (`week3/assignment.md`):** A skill (`SKILL.md`, `agentskills.io`) encodes a repeatable procedure with at least one real decision point (not a single shell alias). Only a short trigger description stays in baseline context; the lean body and supporting files load on demand. Trigger accuracy is tested with 3 positive prompts plus 1 near-miss negative prompt.
2. **Measured Token Reduction (`experiments/results/summary.json`):** At 120 capabilities (matching multi-MCP production traces), progressive-disclosure skills cut per-turn prompt overhead by **83.4%** (`22,800 -> 3,780` tokens) and reduce wrong-tool selection crowding.
3. **Deterministic Hooks (`cs146s-syllabus-2025-2026.json`, Week 4):** Soft prompt rules decay over long multi-turn sessions; lifecycle hooks execute deterministic code outside the model before/after tool calls to enforce invariants unconditionally.

## Evidence Boundaries
Verified from Fall 2026 Week 3 assignment, Week 4 syllabus metadata, and deterministic `lab_2_mcp_vs_skills`; live guest lecture recordings are Canvas-only.

---

# Why do lazy-loaded skills and hard hooks beat pasting every rule into every chat?

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** space, trigger, guard, crowded, slip

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** Why is loading a short checklist on demand with hard outside guards better than pasting every rule up front?

Every rule and tool pasted up front fills limited working space on every turn. When space gets crowded, the helper slows down and makes wrong choices. A short trigger loads full steps only when needed, while a hard outside guard enforces critical rules even if the helper slips.

## 5-Rung Why-Ladder (Fundamental Limit: `waiting_or_movement`)
1. **What changed:** CS146S Weeks 3–4 pair portable progressive-disclosure Agent Skills (SKILL.md with positive + near-miss trigger tests) with deterministic lifecycle hooks running outside the model.
2. **Why it helps:** Keeping unused procedures out of default turns cuts baseline token overhead by 83.4% at 120 capabilities, while deterministic hooks enforce safety and lint invariants 100% of the time without relying on probabilistic prompt recall.
3. **Why that matters:** It relieves the waiting_or_movement limit of finite context windows while enforcing hard boundary constraints where advisory text fails.
4. **Simple picture:** A paramedic carries a tiny pocket index card to open one trauma binder page only when needed, while a factory press uses a physical light curtain instead of a wall poster.
5. **What would disprove it:** If loading 120 full tool schemas and runbooks into every turn never raised latency, cost, or wrong-tool selection and prompt-only rules never broke in long sessions, lazy skills and hooks would add pure overhead.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** A cockpit keeps emergency checklists in a tabbed binder rather than taping every page across the windshield, and uses mechanical interlocks on critical switches.
- **Where the analogy breaks:** A human pilot pulls a tab deliberately by hand, whereas an agent matches natural-language prompts against a short skill description, requiring explicit near-miss negative tests.
- **Boundary / counterexample:** Overly slow hooks on every minor edit stall workflow and push developers to disable them; vague skill descriptions either never fire or misfire.
- **Transfer puzzle:** An ops team pastes 25 runbooks (40 pages) into its support bot's permanent prompt and adds a text warning never to drop production tables. Replies slow down and after 40 turns the bot drops a table anyway. *How should they separate procedures from hard safety rules, and how should they test the triggers?*
  - *Strong answer:* Converts runbooks into lazy-loaded skills with decision judgment and positive + near-miss trigger tests, and moves the table-drop ban into a deterministic pre-tool hook.
  - *Common misconception:* Assumes repeating the warning in bold at the top of the prompt guarantees zero violations.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **Progressive Disclosure (SKILL.md / agentskills.io)** (short trigger visible up front, full steps loaded on demand), **Deterministic Lifecycle Hook** (hard outside guard running code before or after tool actions)
- **Source:** `research/deep-surveys/02-skills-hooks-and-progressive-disclosure.md` (SHA-256: `50e66494898c2e60…`)
- **What proof does not establish:** Synthesizes inspected local course assignments, syllabus metadata, and pinned 2025-2026 empirical citations; does not claim live proprietary telemetry beyond cited sources.
