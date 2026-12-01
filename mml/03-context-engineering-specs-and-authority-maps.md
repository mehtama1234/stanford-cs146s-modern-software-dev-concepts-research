# When two files in a repo contradict each other, how does an agent know which rule is true?

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** stale, clash, rank, plan, truth

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** When a project's top guide and a newer decision record clash, why does a coding helper obey the wrong one?

Aging projects always keep stale notes that no one updated. When a prominent guide and a newer decision record clash, a helper trusts whichever file sits first in view. Setting a clear rank of truth and a short plan up front stops edits built on old rules.

## 5-Rung Why-Ladder (Fundamental Limit: `information`)
1. **What changed:** CS146S Weeks 2 and 6 introduce spec-driven development (RePPIT) and Basis's Authority Map, directly tested by Switchyard where AGENTS.md/README contradict accepted ADR-0009.
2. **Why it helps:** An explicit precedence hierarchy tells the agent that active contracts, tests, and dated accepted ADRs override stale prose summaries, while a 1-page spec locks constraints before multi-file edits begin.
3. **Why that matters:** It resolves the information limit of contradictory context: without an authority rank, an agent faithfully implements obsolete rules from prominent root files.
4. **Simple picture:** A hospital posts one clear rule on every chart rack: a signed doctor's order from today always overrides last week's printed handover sheet.
5. **What would disprove it:** If coding agents reliably ignored stale root AGENTS.md rules in favor of newer ADRs without an Authority Map, authority rankings would not change accuracy.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** A construction crew checks the dated structural change order signed this morning before cutting beams instead of trusting a three-month-old blueprint.
- **Where the analogy breaks:** Experienced builders check dated change orders instinctively, whereas a coding agent auto-loads AGENTS.md first and treats its imperative rules as binding unless instructed to cross-check ADRs.
- **Boundary / counterexample:** If the human team itself has not decided which conflicting rule is current, no ranking map can resolve the ambiguity until humans settle and prune the stale file.
- **Transfer puzzle:** A payments repo has a root AGENTS.md forbidding retries, a README listing four retry waits, and a dated accepted ADR switching to six retries after 61 customer complaints. An agent deletes retry code. *Why did the agent fail, and what structural artifact prevents future stale-doc regressions?*
  - *Strong answer:* Diagnoses stale-doc context conflict, establishes an Authority Map ranking contracts/tests and dated accepted ADRs above root prose, and prunes the stale AGENTS.md rule.
  - *Common misconception:* Assumes AGENTS.md should always take precedence over ADRs.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **Authority Map** (explicit rank telling the helper which file holds current truth), **Four Context Failure Modes (Poisoning, Distraction, Confusion, Conflict)** (stale, noisy, crowded, or clashing notes degrading working memory)
- **Source:** `research/deep-surveys/03-context-engineering-specs-and-authority-maps.md` (SHA-256: `60ae2c76b2416e5b…`)
- **What proof does not establish:** Synthesizes inspected local course assignments, syllabus metadata, and pinned 2025-2026 empirical citations; does not claim live proprietary telemetry beyond cited sources.
