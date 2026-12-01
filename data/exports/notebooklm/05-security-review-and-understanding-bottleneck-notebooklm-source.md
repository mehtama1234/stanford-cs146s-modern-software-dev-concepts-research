# stanford-cs146s-modern-software-dev-concepts-research — Why does doubling AI pull requests double review time while noisy AI scanners get ignored?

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

---

# Why does doubling AI pull requests double review time while noisy AI scanners get ignored?

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** queue, alarms, skim, proof, trust

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** When AI writes clean-looking code twice as fast, why do reviews stall and security alarms lose trust?

Sending twice as many diffs into the same human review queue makes work pile up. Noisy AI security tools raise four false alarms for every real flaw, which breaks trust and pushes tired people to skim neat diffs. Steady rule checks, smaller diffs, and short proof quizzes protect quality.

## 5-Rung Why-Ladder (Fundamental Limit: `incentive_or_proxy_gap`)
1. **What changed:** CS146S Weeks 6–7 pair deterministic SAST/SCA blocking gates with evidence-filtered adversarial AI review, smaller scoped PRs, and active comprehension checks (explain-diff).
2. **Why it helps:** Moving deterministic low-noise checks to the blocking gate removes 82–86% false-alarm triage, shrinking diffs relieves queueing congestion, and behavioral quizzes expose uncomprehended side effects before merge.
3. **Why that matters:** It directly confronts the incentive_or_proxy_gap: neat AI syntax and noisy proxy scanners create false confidence and rubber-stamping unless anchored by deterministic checks and real human understanding.
4. **Simple picture:** A smoke alarm that screams five times a day over burnt toast gets unplugged, and doubling assembly-line speed with one inspector creates a pile of unchecked boxes.
5. **What would disprove it:** If uncalibrated LLM security scanners ran deterministically below 5% false positives and doubling AI PR volume never raised human review wait times or escaped defects, review and security noise would not bottleneck delivery.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** An airport checkpoint doubles incoming bags while setting the metal detector so loosely that four in five bags beep falsely; lines stall and guards wave bags through.
- **Where the analogy breaks:** A metal detector beeps consistently on the same object, whereas an LLM scanner is non-deterministic and can flag different lines across reruns of identical code.
- **Boundary / counterexample:** Purely mechanical changes behind complete formal contracts (like auto-formatting) do not require deep line-by-line human quizzes.
- **Transfer puzzle:** A team adds coding agents (PRs double) and a blocking LLM security bot. Review time doubles, 80% of alerts are false positives, and developers start adding bypass tags. *How should they redesign the CI and review pipeline?*
  - *Strong answer:* Uses deterministic SAST/SCA + locked tests as blocking gates, moves LLM review to evidence-gated advisory triage, enforces small atomic diffs, and adds explain-diff comprehension checks.
  - *Common misconception:* Assumes stricter prompt instructions make LLM security scanning deterministic.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **Faros Review-Time Paradox (+98% PRs / +91% Review Time)** (doubled diff volume jamming a fixed human review queue), **Semgrep 82–86% AI False-Positive Floor & Explain-Diff** (noisy security alarms vs. steady rule checks and proof quizzes)
- **Source:** `research/deep-surveys/05-security-review-and-understanding-bottleneck.md` (SHA-256: `ead6754e838b66a9…`)
- **What proof does not establish:** Synthesizes inspected local course assignments, syllabus metadata, and pinned 2025-2026 empirical citations; does not claim live proprietary telemetry beyond cited sources.
