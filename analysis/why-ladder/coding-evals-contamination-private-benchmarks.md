# Coding Evals, Benchmark Contamination & Private Repo Regression Suites

> **Review status:** `draft_awaiting_meaning_review` | **Claims allowed:** `false`

## Provenance

- **Packet ID:** `course_concept:coding-evals-contamination-private-benchmarks`
- **Kind:** `course_concept`
- **Source:** `raw-material/readings/end-to-end-sdlc-multi-lens-survey.md`
- **SHA-256:** `e67c2737edc068bd2ce790845b512accf9472502bdf898de3f5f2c54346d7fb5`
- **Inspection scope:** `selected_sections_read`

## 5-Rung Why-Ladder

1. **What changed:** In 2026, frontier labs and researchers moved away from static public leaderboards (OpenAI retired SWE-bench Verified after finding 59.4% flawed tests and rising contamination) toward continuously refreshed (SWE-bench-Live), history-sanitized offline (SWE-bench Pro V2), and private company-specific regression suites.
2. **Why it helps:** Sanitizing git history, auditing grading harnesses, and testing on private unindexed repositories separates genuine problem-solving from memorized fixes or test-suite loopholes—preventing teams from deploying agents that ace public leaderboards while failing real internal PRs.
3. **Why that matters (`incentive_or_proxy_gap` limit):** It confronts the incentive_or_proxy_gap and sample_support limits directly: when a public benchmark leaks into training data or has 20–32% defective verifiers, leaderboard gains stop tracking whether an agent's patches would actually be merged into main.
4. **Simple picture:** A driving school that posts the exact 10 exam turns online watches pass rates hit 95%, yet graduates still scrape bumpers on unfamiliar neighborhood streets.
5. **Disproof test:** If scores on static public coding benchmarks correlated tightly with real maintainer merge rates on unindexed private repositories without git-history sanitization or verifier audits, private and live eval suites would be unnecessary.

## MML Layer 1 — Everyday Words First

- **Everyday words:** `leaked`, `broken`, `ruler`, `fresh`, `merge`
- **Question & purpose:** Why can a coding agent score at the top of a famous public test yet fail half its real pull requests at work?
- **Plain answer:** Public tests get leaked into training data and often carry a broken ruler. When an agent memorizes old fixes or passes loose checks, its score climbs even though real teams would never merge the patch. Only fresh, private tests with clean checks show true skill.
- **Answer-changing condition:** If a public benchmark continuously pulls brand-new issues, strips future git history, and audits its grading checks, it stays useful for tracking broad progress.

## MML Layer 2 — Analogy, Boundary & Transfer

- **Familiar situation:** Think of a spelling bee that uses the same printed word list for five straight years; contestants memorize the list, so a perfect score stops telling you who can spell new words.
- **What the analogy does NOT preserve:** A spelling bee word list has unambiguous right answers, whereas coding benchmarks also suffer from flawed test harnesses (like the 20–32% scoring defects found in 2026 audits) and leaked git commits inside Docker images.
- **Unfamiliar transfer puzzle:** An engineering org picks a coding agent purely because it ranks #1 on a two-year-old public leaderboard. After rollout, developers reject 55% of its PRs for missing edge cases and violating internal conventions. How should the org redesign agent selection?
- **Same mechanism:** Both cases hit the incentive_or_proxy_gap limit: an aging, contaminated public benchmark with loose tests diverges from maintainer mergeability, requiring a private, history-sanitized eval harness drawn from real internal PRs.

### Transfer Rubric

- **Strong:** Diagnoses public-benchmark contamination and verifier/mergeability gaps (citing METR/OpenAI-style findings), and proposes building a private, offline, history-sanitized regression suite from real internal PRs with audited acceptance tests.
- **Partial:** Suggests testing the agent on a few internal tickets before buying, but misses git-history leakage and grading-harness quality audits.
- **Misconception:** Assumes picking the #1 model on any public coding leaderboard guarantees top merge rates on private company codebases.

## MML Layer 3 — Precise Terms & Evidence

| Formal term | Everyday anchor |
|---|---|
| **Benchmark Contamination & Git-History Leakage** | When training data or evaluation containers expose the real fix, letting a model recall or inspect the answer instead of solving the issue. |
| **SWE-bench Pro V2 / SWE-bench-Live** | Sanitized, offline, or continuously refreshed coding benchmarks designed to curb contamination and verifier defects. |

### Evidence Boundaries

- **Boundaries:** All percentages reflect published 2026 audits of SWE-bench Verified and SWE-bench Pro v1; private-repo generalization is modeled deterministically in Lab 6 of experiments/run_all.py.
- **Verification script:** `experiments/run_all.py`
- **Source spans:**
  - end-to-end-sdlc-multi-lens-survey.md section 1: OpenAI (Feb 2026) retired SWE-bench Verified citing contamination and 59.4% flawed tests; METR showed ~half of SWE-bench-passing PRs would not be merged into main.
  - end-to-end-sdlc-multi-lens-survey.md section 1: Epoch (>20% scoring defects), DeepSWE (32% verifier error), and Poolside (git history leakage in Docker images) led to SWE-bench Pro V2 (642 sanitized tasks).
