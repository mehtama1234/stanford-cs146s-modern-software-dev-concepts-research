# stanford-cs146s-modern-software-dev-concepts-research — Why do lazy-loaded skills and hard hooks beat pasting every rule into every chat?

# Load Less Context Upfront and Enforce Hard Rules Outside the Model

- **review_status:** draft_awaiting_meaning_review
- **claims_allowed:** false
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

> **Why do coding agents slow down and still violate explicit rules as teams add more tools and instructions?** Stuffing every workflow manual into the initial prompt forces the system to read and move tens of thousands of irrelevant text pieces on every turn, while attention dilution causes written rules to fail probabilistically unless enforced outside the model.

## 1. Executive Synthesis: Load Less Upfront, Enforce Hard Rules Outside the Model

As engineering organizations scale coding agents from personal experiments to team-wide workflows, they hit two colliding failure modes:
1. **Context Overhead Explosion (`waiting_or_movement`):** Every MCP tool server and workflow manual stuffed into the initial system prompt must be split into text pieces, moved across memory bandwidth, and attended to on *every single turn*—even when 95% of those capabilities are irrelevant to the current task.
2. **Probabilistic Safety Drift:** Teams try to enforce non-negotiable engineering rules—formatting, secret redaction, migration guards, or forbidden shell commands—by adding `NEVER do X` lines to `CLAUDE.md` or `AGENTS.md`. Under long multi-turn trajectories, prompt-only rules degrade probabilistically because attention is diluted across thousands of text pieces of tool output.

CS146S Weeks 3 and 4 resolve these two failure modes by separating **lazy procedural knowledge** (Agent Skills via progressive disclosure) from **hard execution invariants** (deterministic lifecycle hooks).

---

## 2. Progressive Disclosure & Agent Skills (`agentskills.io`, Week 3)

### 2.1 Always-On MCP vs. Lazy `SKILL.md`
An always-on MCP server registers its full JSON schemas into the model's context on turn 0. That is appropriate when an agent needs live, authenticated access to an external stateful API (like OAuth-backed issue trackers or databases). It is wasteful when the capability is a reusable *engineering workflow* over local files, git, build tools, or CLIs.

The **Agent Skill** pattern (`SKILL.md`, standardized at `agentskills.io`) applies progressive disclosure in three tiers:
1. **Tier 1 — Lightweight Routing Header (~tens of text pieces):** Only the skill's `name` and concise trigger `description` sit in the always-on catalog.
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

### 3.1 Why Prompts Cannot Enforce Hard Invariants
A language model computes a probability distribution over next word pieces. Even a 99% reliable prompt rule ("Never edit production migrations without running the schema linter") fails roughly once every 100 actions—or far more often once context grows noisy. Worse, every extra rule added to `CLAUDE.md` competes for the same attention budget as the actual coding task.

Drawing directly from Anthropic's Claude Code architecture (highlighted in CS146S Week 4 via Boris Cherny's harness design principles), deterministic **lifecycle hooks** move invariant enforcement out of the probabilistic model and into the deterministic harness runtime:

| Enforcement Mechanism | Where It Runs | Failure Mode | Appropriate Use Case |
| :--- | :--- | :--- | :--- |
| **Prompt Rule (`CLAUDE.md` / `AGENTS.md`)** | Inside LLM context window | Attention dilution; probabilistic non-compliance under long traces | Soft conventions, architectural preferences, naming style, domain orientation |
| **Pre-Tool / Post-Tool Hook** | Deterministic shell/script in harness before or after tool execution | Binary pass/fail (exit code blocks action or injects immediate feedback) | Blocking dangerous commands (`rm -rf`, force-push), auto-formatting edited files, running targeted typecheck/lint gates, enforcing read-only paths |
| **Stop / Completion Hook** | Deterministic gate before agent declares `end_turn` | Prevents premature "done" claims when tests or builds are red | Requiring green test suite or clean git status before handoff |

### 3.2 How Hooks Actually Help the Model
Deterministic hooks do not merely protect the repository from the agent—they actively reduce wasted agent turns. When a post-edit hook immediately runs a fast formatter or typechecker and returns the exact compiler error in the tool response, the agent repairs the fault on the very next turn instead of building five more files on top of a broken import.

---

## 4. Three-Lens Triangulation

| Lens | Verified Signal | Concrete Anchor |
| :--- | :--- | :--- |
| **Academia** | Modular skill libraries and hierarchical control separate high-level routing from low-level execution policies, avoiding combinatorial context scaling as task repertoires grow. | CS146S Weeks 3–4 (`cs146s-syllabus-2025-2026.json`) |
| **Industrial Lab** | Frontier coding harnesses (Claude Code / `agentskills.io`) pair progressive-disclosure `SKILL.md` bundles with deterministic lifecycle hooks (`PreToolUse`, `PostToolUse`, `Stop`) to decouple capability scaling from context bloat. | Boris Cherny (Anthropic) guest insights & Week 3–4 specs |
| **Industry** | Enterprise teams connecting 50–150 internal tools via always-on MCP hit rapid text-piece cost and routing degradation; migrating procedural runbooks to lazy skills and moving security/lint gates to hooks restores speed and compliance. | `analysis/why-ladder/agent-skills-vs-mcp-progressive-disclosure.md` |
| **Gap Diagnosis** | Organizations still treat `CLAUDE.md` as a dumping ground for both giant runbooks and hard security policies—paying a text-piece tax on every turn while still suffering silent policy violations. | `analysis/why-ladder/deterministic-hooks-and-harness-boundaries.md` |

---

## 5. What Measured Trials Show About Lazy Skills and Hook Boundaries

In `labs/lab02_skills_hooks_and_progressive_disclosure.py`, we model a repository environment scaled to `120` capabilities over `500` safety-sensitive turns (`data/exports/lab-verification-results.json`):

| Metric | Always-On MCP + Prompt-Only Rules | Lazy `SKILL.md` + Deterministic Hooks | Verified Delta |
| :--- | :---: | :---: | :---: |
| **Per-Turn Capability Overhead (120 capabilities)** | `22,800 text pieces` | `3,780 text pieces` | **`-83.4%` text-piece overhead** |
| **Safety / Policy Violations (per 500 runs)** | `41 / 500` (`8.2%`) | `0 / 500` (`0.0%`) | **`-100%` violations** |

**Causal Mechanism:** Progressive disclosure keeps 118+ inactive workflow bodies out of the prompt until triggered, directly reducing text-piece movement and prefill latency (`waiting_or_movement`). Deterministic hooks evaluate invariants outside the neural network, collapsing probabilistic drift (`41/500`) to `0/500`.

---

## 6. Disproof Condition & Evidence Boundaries

- **Disproof Test:** If loading all 120 full workflow descriptions on turn 0 incurs zero latency/cost penalty and zero routing degradation—and if prompt-only `NEVER` rules achieve `0/500` violations across long, noisy multi-turn traces—then progressive disclosure and deterministic hooks would be unnecessary complexity.
- **Evidence Boundaries:** The nine target OSS repositories (`htmx`, `dayjs`, `slidev`, `pixijs`, `yt-dlp`, `stable-diffusion-webui`, `TheAlgorithms/Python`, `vue`, `react`), the manual-first requirement, and the 3-positive + 1-near-miss-negative trigger test come directly from `raw-material/assignments/fall2026/week3/README.md`. The `22,800 -> 3,780` text-piece and `41/500 -> 0/500` violation figures are deterministic outputs of `labs/lab02_skills_hooks_and_progressive_disclosure.py`.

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
- **Source:** `research/deep-surveys/02-skills-hooks-and-progressive-disclosure.md` (SHA-256: `cbd9b1e02e55d337…`)
- **What proof does not establish:** Synthesizes inspected local course assignments, syllabus metadata, and pinned 2025-2026 empirical citations; does not claim live proprietary telemetry beyond cited sources.
