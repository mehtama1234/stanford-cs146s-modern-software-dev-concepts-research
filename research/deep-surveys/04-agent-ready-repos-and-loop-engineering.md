# Deep Survey 04: Agent-Ready Repositories, 8-Pillar Audits & Loop Engineering

## Verified Local Sources
- `raw-material/assignments/fall2026/week4/assignment.md` (Make a Messy Repo Agent-Ready)
- `raw-material/assignments/fall2026/week5/assignment.md` (Agent-Readiness Report across 3 OSS Repos)
- `raw-material/assignments/fall2026/week6/app/README.md` (`bin/up`, `bin/down`, `bin/evaluate`)
- `experiments/results/summary.json` (`lab_4_loop_engineering_cage`)

## Evidence-Pinned Findings
1. **High-Signal Root Config (`week4/assignment.md`):** Root `AGENTS.md`/`CLAUDE.md` loads on every turn, so length is a recurring cost. Keep it ~1 page covering domain, architecture entry points, exact copy-pasteable build/test/lint commands, tacit conventions, and off-limits guardrails—then test it on 2 real tasks.
2. **Eight-Pillar Readiness & Framework Critique (`week5/assignment.md`):** Factory's 60+ criterion audit covers Style & Validation, Build System, Testing, Documentation, Dev Environment, Code Quality, Observability, and Security & Governance. Students must identify the **cheapest high-leverage fix** per repo and critique where generic checklist weights fall short.
3. **Immutable Feedback Cages (`lab_4_loop_engineering_cage`):** At 15% per-step fault rate over 10 steps, open-loop generation collapses to **18.5%** success while an immutable deterministic verifier cage converges at **99.5%**—yet allowing the agent to edit tests yields **9.8%** false-green runs.

## Evidence Boundaries
Verified from Fall 2026 Weeks 4–6 assignments and deterministic `lab_4_loop_engineering_cage`.
