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
