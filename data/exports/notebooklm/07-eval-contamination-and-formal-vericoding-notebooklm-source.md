# stanford-cs146s-modern-software-dev-concepts-research — Why do contaminated leaderboards mislead teams while formal verifiers give zero false alarms?

# Deep Survey 07: Coding Eval Contamination, Private Repo Benchmarks & Formal Vericoding

## Verified Local Sources
- `raw-material/readings/end-to-end-sdlc-multi-lens-survey.md` (Sections 1–2)
- `analysis/why-ladder/coding-evals-contamination-private-benchmarks.json`
- `analysis/why-ladder/formal-verification-types-neuro-symbolic-code.json`
- `experiments/results/summary.json` (`lab_6_eval_contamination`)

## Evidence-Pinned Findings
1. **2026 Coding Benchmark Reckoning (`end-to-end-sdlc-multi-lens-survey.md`):**
   - **OpenAI (Feb 2026)** retired SWE-bench Verified citing rising contamination and **59.4%** flawed tests.
   - **Epoch AI (>20% scoring defects)**, **DeepSWE (32% combined verifier error)**, and **Poolside (git-history leakage in Docker images)** prompted sanitized offline **SWE-bench Pro V2 (642 tasks)**.
   - **METR (2026)** found roughly **half of SWE-bench-passing PRs** would not be merged into main.
   - Deterministic `lab_6_eval_contamination`: a contaminated specialist scores **77.9%** publicly (beating a generalist's **64.2%**) yet trails **22.4% vs. 38.2%** on private maintainer merges.
2. **Neuro-Symbolic Formal Verification ("Vericoding"):**
   - **A Benchmark for Vericoding (2025–2026):** Off-the-shelf LLM proof synthesis hit **82% in Dafny**, **44% in Verus/Rust**, and **27% in Lean 4**.
   - **Nov 2026 Dafny Study:** Verified **37 complex graph/transition algorithms** (including Hopcroft-Tarjan triconnectivity) in hours to days with human specification oversight; **Stanford VeriBench (NeurIPS 2026)** explicitly audits remaining `sorry` placeholders.

## Evidence Boundaries
Verified from pinned 2025–2026 audits in `end-to-end-sdlc-multi-lens-survey.md` and `lab_6_eval_contamination`.

---

# Why do contaminated leaderboards mislead teams while formal verifiers give zero false alarms?

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** leaked, ruler, strict, proof, fresh

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** Why can an agent top a public coding test yet fail real merges, and how do strict proof checkers fix the grading gap?

Public coding tests get leaked into training data and often use a loose ruler that accepts patches teams would never merge. Fresh private tests measure real work, while strict proof checkers reject every invalid step with zero false alarms and shift humans to checking the rules.

## 5-Rung Why-Ladder (Fundamental Limit: `boundary_constraint`)
1. **What changed:** Evaluation and verification split toward history-sanitized private regression suites (SWE-bench Pro V2 / internal PR evals) and neuro-symbolic formal verifiers (Dafny, Verus/Rust, Lean 4) paired with LLM retry loops.
2. **Why it helps:** Sanitized private tests eliminate memorization and git-history leakage, while formal SMT/proof verifiers mathematically reject invalid code over all inputs with zero false-positive alert fatigue.
3. **Why that matters:** It enforces a hard boundary_constraint against both leaderboard proxy illusions and sampled-test blind spots in critical code.
4. **Simple picture:** Replacing a leaked multiple-choice driving sheet with a closed-course road test—and checking bridge blueprints with a physics solver that refuses sign-off until every load equation balances.
5. **What would disprove it:** If static public leaderboards predicted private maintainer merge rates cleanly and sampled unit tests caught 100% of edge-case bugs without formal invariants, private evals and vericoding would be unnecessary.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** A strict accounting ledger that refuses to close unless debits and credits balance to the exact cent, paired with surprise fresh audits instead of reused sample exams.
- **Where the analogy breaks:** Accounting sums are automatic, whereas writing non-vacuous formal software specifications still requires skilled human review—explaining 82% LLM success in auto-active Dafny vs. 27% in interactive Lean 4.
- **Boundary / counterexample:** Whole-program formal proofs remain expensive outside core invariants, and a weak specification can still be proved vacuously.
- **Transfer puzzle:** A fintech picks the #1 public-leaderboard agent to rewrite its settlement ledger; unit tests pass, yet 55% of PRs are rejected and reviewers worry about integer-overflow corner cases. *How should they fix both agent evaluation and ledger verification?*
  - *Strong answer:* Builds a private history-sanitized internal PR eval suite to replace the leaky public leaderboard, and adds machine-checked invariants (Verus/Dafny/property oracle) with human spec auditing on the settlement ledger.
  - *Common misconception:* Assumes picking the top public leaderboard model and adding more unit tests solves both issues.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **Benchmark Contamination & Maintainer Mergeability Gap** (leaked public tests and loose rulers failing real team merges), **Vericoding (Dafny / Verus / Lean 4)** (generating code together with a strict machine-checked proof)
- **Source:** `research/deep-surveys/07-eval-contamination-and-formal-vericoding.md` (SHA-256: `ddda287982bef941…`)
- **What proof does not establish:** Synthesizes inspected local course assignments, syllabus metadata, and pinned 2025-2026 empirical citations; does not claim live proprietary telemetry beyond cited sources.
