# Large-Scale Legacy Migrations: Hybrid AST Discovery + LLM Transformation

> **Review status:** `draft_awaiting_meaning_review` | **Claims allowed:** `false`

## Provenance

- **Packet ID:** `course_concept:large-scale-legacy-migration-codebase-indexing`
- **Kind:** `course_concept`
- **Source:** `raw-material/readings/end-to-end-sdlc-multi-lens-survey.md`
- **SHA-256:** `e67c2737edc068bd2ce790845b512accf9472502bdf898de3f5f2c54346d7fb5`
- **Inspection scope:** `selected_sections_read`

## 5-Rung Why-Ladder

1. **What changed:** Production migration systems at Google (ACM FSE 2025: 39 migrations, 595 CLs, 93,574 edits across a 500M+ LOC Ads codebase), Stripe, and Uber combine deterministic AST/call-graph change-location discovery with LLM code edits and compiler/test validation instead of running pure end-to-end LLM agents.
2. **Why it helps:** Deterministic static analysis finds every affected call site across millions of lines with 100% recall and zero context-window overflow, while the LLM handles the messy, idiomatic local rewrites that brittle regex/AST codemods cannot express cleanly.
3. **Why that matters (`information` limit):** It solves the information and boundary_constraint limits of giant legacy codebases: no LLM context window can reliably hold 500M lines, and pure probabilistic search misses subtle cross-repo callers.
4. **Simple picture:** A city upgrading 10,000 old water meters uses an exact GIS utility map to locate every buried pipe, then sends skilled plumbers to adapt each quirky basement fitting.
5. **Disproof test:** If a pure long-context LLM without deterministic AST/call-graph discovery achieved equal recall, build-pass rate, and migration speedup on a 100M+ LOC codebase, hybrid static+LLM migration pipelines would be unnecessary.

## MML Layer 1 — Everyday Words First

- **Everyday words:** `map`, `find`, `local`, `check`, `half`
- **Question & purpose:** Why do giant code migrations fail when you hand an entire legacy codebase to an AI alone, yet finish twice as fast with a hybrid tool?
- **Plain answer:** An AI alone cannot reliably find every hidden reference across millions of lines of old code. Using a strict code map to find each exact spot, letting the helper rewrite that local piece, and running the build check cuts total migration time roughly in half.
- **Answer-changing condition:** If the legacy language lacks reliable static analysis or working automated tests, deterministic discovery and validation break down and humans must inspect far more sites by hand.

## MML Layer 2 — Analogy, Boundary & Transfer

- **Familiar situation:** Think of updating a legal clause across 5,000 contracts by using exact database search to pull every matching paragraph before asking a junior lawyer to reword each one cleanly.
- **What the analogy does NOT preserve:** Contracts do not have a compiler that immediately flags broken cross-file types, whereas software migrations rely heavily on build and test validation after each LLM-generated changelist.
- **Unfamiliar transfer puzzle:** An enterprise needs to migrate 1,200 microservices from an old logging library to OpenTelemetry. An engineer points a coding agent at the monorepo root with a broad prompt; the agent misses 30% of callers and breaks several builds. How should they architect the migration?
- **Same mechanism:** Both cases hit the information limit at repo scale: replace open-ended LLM search with deterministic AST/call-graph location discovery, feed minimal localized slices to the LLM for idiomatic rewrites, and gate each changelist with automated builds and tests.

### Transfer Rubric

- **Strong:** Designs a hybrid pipeline: deterministic AST/static analysis to enumerate all call sites, localized LLM transformation per file/changelist, and automated build/test verification with human review on edge cases.
- **Partial:** Suggests breaking the migration into smaller chunks per service, but still relies on the LLM to search for callers instead of deterministic static discovery.
- **Misconception:** Assumes a 1M-token context window lets the LLM safely scan and rewrite all 1,200 microservices in one pass.

## MML Layer 3 — Precise Terms & Evidence

| Formal term | Everyday anchor |
|---|---|
| **Hybrid AST + LLM Migration Pipeline** | Using deterministic syntax-tree/call-graph tools to find exact targets and LLMs to perform flexible local rewrites. |
| **Change-Location Discovery** | Static program analysis that enumerates every symbol, type, or API call requiring migration across a monorepo. |

### Evidence Boundaries

- **Boundaries:** Google's 50% time reduction was measured on 39 structured ID-widening migrations inside Google's strongly tested monorepo; poorly tested dynamic codebases see higher human review overhead.
- **Verification script:** `none`
- **Source spans:**
  - end-to-end-sdlc-multi-lens-survey.md section 3: Google ACM FSE 2025 (arXiv:2504.09691) across 39 migrations (595 CLs, 93,574 edits): 74.45% of code changes and 69.46% of edits generated by LLM, ~50% total migration time reduction.
  - end-to-end-sdlc-multi-lens-survey.md section 3: Industry consensus across Google, Stripe (10k-LOC Scala-to-Java in 4 days), and Uber (Java-to-Kotlin) confirms pure LLM migration fails without deterministic AST discovery and validation.
