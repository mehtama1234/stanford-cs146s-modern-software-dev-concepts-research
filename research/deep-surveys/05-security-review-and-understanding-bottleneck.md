# Deep Survey 05: AI Security False-Positive Traps, Faros Review Paradox & Understanding Bottleneck

## Verified Local Sources
- `raw-material/readings/curated-studies-and-readings.md` (Sections 1–3: Semgrep, Faros, Geoffrey Litt)
- `raw-material/syllabus/cs146s-syllabus-2025-2026.json` (Fall 2026 Weeks 6–7, Cognition & Semgrep guests)
- `analysis/why-ladder/ai-security-scanning-false-positive-trap.json`
- `analysis/why-ladder/agentic-code-review-faros-paradox.json`
- `analysis/why-ladder/understanding-bottleneck-explain-diff.json`
- `experiments/results/summary.json` (`lab_3_security_review_queue`)

## Evidence-Pinned Findings
1. **Semgrep 11-Repo AI Security Study (`curated-studies-and-readings.md`):** Claude Code found **46 real vulnerabilities**, but with an **82–86% false-positive rate** and **non-deterministic outputs on identical code**—making raw AI scanners unusable as standalone blocking CI gates.
2. **Faros Study (`curated-studies-and-readings.md`):** High-AI-adoption teams merged **98% more PRs** while **PR review time rose 91%**—showing human comprehension and review capacity is the new constraint.
3. **Understanding Bottleneck (`explain-diff`):** AI diffs look locally neat while hiding cross-module or trust-boundary flaws; turning diffs into behavioral walkthroughs + active quizzes verifies human ownership before merge.
4. **Measured Queue Saturation (`lab_3_security_review_queue`):** 2× PR volume + 85% FP scanner pushes human review utilization to **151%** (congested); deterministic SAST + smaller scoped diffs restore utilization to **68%**.

## Evidence Boundaries
Verified from CS146S Weeks 6–7 study citations in `curated-studies-and-readings.md` and deterministic `lab_3_security_review_queue`.
