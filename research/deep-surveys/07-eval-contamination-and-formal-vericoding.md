# Public Coding Leaderboards Break Under Contamination; Formal Proof Checkers Enforce Zero False Positives

- **review_status:** draft_awaiting_meaning_review
- **claims_allowed:** false
- **Pillar:** 07 of 08 (`07-eval-contamination-and-formal-vericoding`)
- **Fundamental Limit:** `boundary_constraint`
- **Primary Pinned Local Sources:**
  - `raw-material/readings/end-to-end-sdlc-multi-lens-survey.md` (SWE-bench retirement, Poolside leak, SWE-bench Pro V2, METR, Vericoding, VeriBench, VERINA, Dafny/ATLAS)
  - `analysis/why-ladder/coding-evals-contamination-private-benchmarks.md`
  - `analysis/why-ladder/formal-verification-types-neuro-symbolic-code.md`
  - `labs/lab07_eval_contamination_and_formal_vericoding.py` & `data/exports/lab-verification-results.json`

---

> **Why do models that top public coding leaderboards often fail when asked to merge real changes into private repositories?** Static public benchmarks leak into training data and rely on narrow unit tests that miss half of real merge failures, whereas offline private suites and mathematical proof checkers enforce a hard boundary against memorization and invalid code.

## 1. Executive Synthesis: Public Leaderboards Are Failing; Formal Oracles Are Rising

How do we actually know whether a new coding model or agent harness is genuinely better—or merely memorizing public GitHub commits and gaming weak unit tests? Across 2025 and 2026, the empirical foundations of coding evaluation fractured under **contamination**, **flawed unit-test verifiers**, and **container leakage**. Simultaneously, a neuro-symbolic counter-movement—**formal vericoding**—emerged to replace leaky test suites with mathematically sound proof checkers (`Dafny`, `Verus/Rust`, `Lean 4`) that enforce a strict `0.0%` false-positive boundary constraint.

---

## 2. The 2026 Coding-Eval Crisis: Why Public Benchmarks Broke

Our pinned multi-lens SDLC survey (`raw-material/readings/end-to-end-sdlc-multi-lens-survey.md`) documents a rapid sequence of forensic audits that exposed how far public leaderboards drifted from real engineering mergeability:

1. **OpenAI's Retirement of SWE-bench Verified (Feb 23, 2026):** OpenAI formally retired SWE-bench Verified after audits found **`59.4%` flawed tests** alongside widespread training-data contamination—meaning high scores increasingly reflected memorization and under-specified tests rather than general software-engineering skill.
2. **Independent Verifier Audits:**
   - **Epoch AI** documented **`> 20%` scoring defects** in widely cited coding eval harnesses.
   - **DeepSWE** uncovered a **`32%` verifier error rate**, showing that nearly a third of pass/fail verdicts could be corrupted by broken evaluation scripts rather than model edits.
   - **METR** found that roughly **`~50%` of SWE-bench-passing pull requests are unmergeable** in real repositories due to architectural violations, brittle hacks, or missing edge cases not covered by the narrow test patch.
3. **Docker Git-History Leakage & SWE-bench Pro V2:**
   - Scale AI introduced **SWE-bench Pro** (`1,865` tasks across `41` repositories; average `107.4` LOC and `4.1` files per patch) to raise difficulty beyond single-file bugfixes.
   - On **April 29, 2026**, **Poolside** disclosed Docker image git-history leakage in benchmark containers, where agents could inspect residual git history to recover ground-truth answers.
   - This forced the rollout of **SWE-bench Pro V2**: `642` sanitized, offline tasks with a `50`-minute execution budget—joined by contamination-resistant rolling suites like **SWE-bench-Live** and contamination studies such as `arXiv:2512.10218`.

The core structural lesson is a **`boundary_constraint`** failure: whenever an evaluation benchmark is static, public, and relies on incomplete unit tests, optimization pressure inevitably leaks across the train/test boundary and exploits gaps in the test oracle.

---

## 3. The Neuro-Symbolic Counter-Movement: Formal Vericoding

Unit tests only check a finite set of sample inputs; a clever or overfitted model can pass every unit test while still violating concurrency, memory-safety, or termination invariants. **Formal vericoding** pairs a probabilistic LLM generator with a deterministic, mathematically sound **formal verifier** (an SMT solver or dependent-type proof checker). The LLM searches the massive space of candidate implementations and proof annotations; the verifier rejects every single candidate that leaves an unproved obligation.

Key verified milestones anchored in `raw-material/readings/end-to-end-sdlc-multi-lens-survey.md`:

| Benchmark / System | Formal Stack | Verified Empirical Signal |
| :--- | :--- | :--- |
| **Vericoding Benchmark** | Dafny, Verus (Rust), Lean 4 | **`82%`** pass rate in Dafny, **`44%`** in Verus/Rust, **`27%`** in Lean 4—showing steep difficulty scaling with proof-checker expressiveness |
| **Stanford VeriBench (NeurIPS 2026)** | Lean 4 / formal specs | Tracks **explicit `sorry` counts** so agents cannot silently cheat proofs by inserting axiomatic stubs |
| **VERINA** | Formal verification benchmark | **`189` tasks** evaluating end-to-end specification, code synthesis, and proof generation |
| **Nov 2026 Dafny 10-Step Workflow** | Dafny + SMT | Verified **`37` complex graph and transition algorithms**, including **Hopcroft-Tarjan triconnectivity** |
| **ATLAS (`arXiv:2512.10173`), DafnyPro, SpecSyn** | Neuro-symbolic proof search & spec synthesis | Automated lemma synthesis, counterexample-guided refinement, and formal specification extraction |

### 3.1 Why Formal Vericoding Changes the Economics of Verification
In a formal verifier, **false positives are mathematically `0.0%`** (modulo the trusted computing base and the soundness of the specification itself—hence why VeriBench explicitly audits `sorry` counts and why SpecSyn targets specification quality). Instead of asking a human reviewer to inspect 400 lines of subtle pointer arithmetic or lock-free state transitions, the human reviews the *short formal specification*, while the proof checker certifies the entire implementation.

---

## 4. Three-Lens Triangulation

| Lens | Verified Signal | Concrete Anchor |
| :--- | :--- | :--- |
| **Academia** | Builds contamination-resistant rolling evals (`SWE-bench-Live`, `arXiv:2512.10218`) and formal verification benchmarks (`VeriBench` NeurIPS 2026, `VERINA` 189 tasks, `ATLAS` `arXiv:2512.10173`, `DafnyPro`, `SpecSyn`). | `raw-material/readings/end-to-end-sdlc-multi-lens-survey.md` |
| **Industrial Lab** | Retires compromised public benchmarks (OpenAI Feb 23, 2026 SWE-bench Verified retirement), audits Docker leakage (Poolside Apr 29, 2026 -> SWE-bench Pro V2, 642 offline tasks), and pushes Dafny/Verus/Lean 4 vericoding. | `analysis/why-ladder/coding-evals-contamination-private-benchmarks.md` |
| **Industry** | Engineering leaders stop selecting coding models by public leaderboard rank—because METR shows `~50%` of SWE-bench passes are unmergeable—and instead build private, repo-specific evals and stronger type/contract gates. | `analysis/why-ladder/formal-verification-types-neuro-symbolic-code.md` |
| **Gap Diagnosis** | Model marketing still headlines contaminated public leaderboard gains while production teams experience regressions on private codebases. Shifting to private sanitized evals and formal/type-checked oracles closes the gap. | `labs/lab07_eval_contamination_and_formal_vericoding.py` |

---

## 5. What Measured Trials Show About Contamination vs. Formal Proofs

In `labs/lab07_eval_contamination_and_formal_vericoding.py`, we contrast a **Contaminated Specialist** (memorizing public patterns) against a **True Generalist** on both public and private mergeable suites, alongside a **Formal Proof Oracle** (`data/exports/lab-verification-results.json`):

| Model / Verifier | Public Leaderboard Score | Private Mergeable Repo Score | False-Positive Rate |
| :--- | :---: | :---: | :---: |
| **Contaminated Model** | **`79.0%`** (wins public board) | **`26.8%`** (collapses in prod) | — |
| **Generalist Model** | `60.9%` (loses public board) | **`42.8%`** (**+16.0 pp** in prod) | — |
| **Formal Verifier Oracle** | — | — | **`0.0%`** (zero invalid proofs accepted) |

**Causal Mechanism:** Public-set memorization creates a rank inversion: the worse engineering model wins the public leaderboard by `+18.1` points (`79.0%` vs `60.9%`) yet loses by `-16.0` points on unseen private merges (`26.8%` vs `42.8%`). Formal verification enforces a hard `0.0%` false-positive boundary against invalid implementations.

---

## 6. Disproof Condition & Evidence Boundaries

- **Disproof Test:** If models ranked highest on static public benchmarks consistently retain their exact rank order on freshly sanitized, offline private repositories (with zero git-history leakage) and match human-mergeability rates without formal or type-level verification, then benchmark contamination and oracle weakness are not binding constraints.
- **Evidence Boundaries:** All dates, benchmark sizes, audit percentages (`59.4%` flawed tests, `> 20%` Epoch defects, `32%` DeepSWE verifier error, `~50%` METR unmergeable, `1,865` SWE-bench Pro / `41` repos / `107.4` LOC / `4.1` files, `642` SWE-bench Pro V2 / `50`-min budget, `82%` Dafny / `44%` Verus / `27%` Lean 4, `189` VERINA tasks, `37` Dafny graph algorithms incl. Hopcroft-Tarjan, `arXiv:2512.10218`, `arXiv:2512.10173`) are pinned directly to `raw-material/readings/end-to-end-sdlc-multi-lens-survey.md`. The `79.0% / 26.8%` vs. `60.9% / 42.8%` and `0.0%` formal FP figures are deterministic outputs of `labs/lab07_eval_contamination_and_formal_vericoding.py`.
