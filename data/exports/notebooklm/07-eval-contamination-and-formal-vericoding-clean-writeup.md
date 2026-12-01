# Why do contaminated leaderboards mislead teams while formal verifiers give zero false alarms? — Clean Companion Writeup

> **Domain:** `stanford-cs146s-modern-software-dev-concepts-research` · **Fundamental Limit:** `boundary_constraint` · **Status:** `draft_awaiting_meaning_review`

## 1. Plain-Language Takeaway
**Puzzle:** Why can an agent top a public coding test yet fail real merges, and how do strict proof checkers fix the grading gap?

Public coding tests get leaked into training data and often use a loose ruler that accepts patches teams would never merge. Fresh private tests measure real work, while strict proof checkers reject every invalid step with zero false alarms and shift humans to checking the rules.

## 2. 5-Rung Why-Ladder
1. **What changed:** Evaluation and verification split toward history-sanitized private regression suites (SWE-bench Pro V2 / internal PR evals) and neuro-symbolic formal verifiers (Dafny, Verus/Rust, Lean 4) paired with LLM retry loops.
2. **Why it helps:** Sanitized private tests eliminate memorization and git-history leakage, while formal SMT/proof verifiers mathematically reject invalid code over all inputs with zero false-positive alert fatigue.
3. **Why that matters:** It enforces a hard boundary_constraint against both leaderboard proxy illusions and sampled-test blind spots in critical code.
4. **Simple picture:** Replacing a leaked multiple-choice driving sheet with a closed-course road test—and checking bridge blueprints with a physics solver that refuses sign-off until every load equation balances.
5. **What would disprove it:** If static public leaderboards predicted private maintainer merge rates cleanly and sampled unit tests caught 100% of edge-case bugs without formal invariants, private evals and vericoding would be unnecessary.

## 3. Analogy & Where It Breaks
- **Familiar example:** A strict accounting ledger that refuses to close unless debits and credits balance to the exact cent, paired with surprise fresh audits instead of reused sample exams.
- **Where it breaks:** Accounting sums are automatic, whereas writing non-vacuous formal software specifications still requires skilled human review—explaining 82% LLM success in auto-active Dafny vs. 27% in interactive Lean 4.

## 4. Active-Recall Transfer Check
- **Scenario:** A fintech picks the #1 public-leaderboard agent to rewrite its settlement ledger; unit tests pass, yet 55% of PRs are rejected and reviewers worry about integer-overflow corner cases.
- **Question:** *How should they fix both agent evaluation and ledger verification?*
- **Strong answer:** Builds a private history-sanitized internal PR eval suite to replace the leaky public leaderboard, and adds machine-checked invariants (Verus/Dafny/property oracle) with human spec auditing on the settlement ledger.
- **Common misconception:** Assumes picking the top public leaderboard model and adding more unit tests solves both issues.
