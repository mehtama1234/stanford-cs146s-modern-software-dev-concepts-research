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
