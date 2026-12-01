# When two files in a repo contradict each other, how does an agent know which rule is true? — Clean Companion Writeup

> **Domain:** `stanford-cs146s-modern-software-dev-concepts-research` · **Fundamental Limit:** `information` · **Status:** `draft_awaiting_meaning_review`

## 1. Plain-Language Takeaway
**Puzzle:** When a project's top guide and a newer decision record clash, why does a coding helper obey the wrong one?

Aging projects always keep stale notes that no one updated. When a prominent guide and a newer decision record clash, a helper trusts whichever file sits first in view. Setting a clear rank of truth and a short plan up front stops edits built on old rules.

## 2. 5-Rung Why-Ladder
1. **What changed:** CS146S Weeks 2 and 6 introduce spec-driven development (RePPIT) and Basis's Authority Map, directly tested by Switchyard where AGENTS.md/README contradict accepted ADR-0009.
2. **Why it helps:** An explicit precedence hierarchy tells the agent that active contracts, tests, and dated accepted ADRs override stale prose summaries, while a 1-page spec locks constraints before multi-file edits begin.
3. **Why that matters:** It resolves the information limit of contradictory context: without an authority rank, an agent faithfully implements obsolete rules from prominent root files.
4. **Simple picture:** A hospital posts one clear rule on every chart rack: a signed doctor's order from today always overrides last week's printed handover sheet.
5. **What would disprove it:** If coding agents reliably ignored stale root AGENTS.md rules in favor of newer ADRs without an Authority Map, authority rankings would not change accuracy.

## 3. Analogy & Where It Breaks
- **Familiar example:** A construction crew checks the dated structural change order signed this morning before cutting beams instead of trusting a three-month-old blueprint.
- **Where it breaks:** Experienced builders check dated change orders instinctively, whereas a coding agent auto-loads AGENTS.md first and treats its imperative rules as binding unless instructed to cross-check ADRs.

## 4. Active-Recall Transfer Check
- **Scenario:** A payments repo has a root AGENTS.md forbidding retries, a README listing four retry waits, and a dated accepted ADR switching to six retries after 61 customer complaints. An agent deletes retry code.
- **Question:** *Why did the agent fail, and what structural artifact prevents future stale-doc regressions?*
- **Strong answer:** Diagnoses stale-doc context conflict, establishes an Authority Map ranking contracts/tests and dated accepted ADRs above root prose, and prunes the stale AGENTS.md rule.
- **Common misconception:** Assumes AGENTS.md should always take precedence over ADRs.
