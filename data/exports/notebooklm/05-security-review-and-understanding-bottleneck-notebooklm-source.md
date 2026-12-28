# stanford-cs146s-modern-software-dev-concepts-research — Why does doubling AI pull requests double review time while noisy AI scanners get ignored?

# Human Comprehension and False-Positive Noise Are the Real AI Code Bottleneck

- **review_status:** draft_awaiting_meaning_review
- **claims_allowed:** false
- **Pillar:** 05 of 08 (`05-security-review-and-understanding-bottleneck`)
- **Fundamental Limit:** `incentive_or_proxy_gap`
- **Primary Pinned Local Sources:**
  - `raw-material/readings/curated-studies-and-readings.md` (Semgrep 11-repo study, Faros AI Productivity Paradox, Geoffrey Litt `explain-diff`)
  - `raw-material/readings/` (the multi-lens SDLC survey)
  - `raw-material/syllabus/cs146s-syllabus-2025-2026.json`
  - `analysis/why-ladder/ai-security-scanning-false-positive-trap.md`
  - `analysis/why-ladder/agentic-code-review-faros-paradox.md`
  - `analysis/why-ladder/understanding-bottleneck-explain-diff.md`
  - `labs/lab05_security_review_and_understanding_bottleneck.py` & `data/exports/lab-verification-results.json`

---

> **Why does doubling code-generation speed with AI often slow down or break software delivery?** Teams measure lines written instead of human comprehension and verified security, flooding senior reviewers with oversized pull requests and 82%–86% false-positive security alerts until review queues saturate.

## 1. Executive Synthesis: Generating Code Is Cheap; Trusting and Reviewing It Is the Bottleneck

When engineering organizations adopt coding agents, code-generation throughput surges immediately—yet full-pipeline delivery speed often stalls or degrades. The reason is an **`incentive_or_proxy_gap`**: teams optimize the easy-to-measure local proxy (*lines of code or pull requests generated per developer*) while ignoring the downstream conserved resource (*human reviewer comprehension and verified security*).

Three empirical pillars anchored in CS146S expose this bottleneck from complementary angles:
1. **The Faros AI Productivity Paradox:** High AI adoption lifts merged PR volume by **`+98%`**, but drives PR review time up by **`+91%`**—creating a queueing pileup at human review.
2. **The Semgrep AI Security False-Positive Trap:** Across an 11-repository security benchmark (`46` real vulnerabilities), raw LLM-only security scanners suffer an **`82%–86%` false-positive rate** and behave **non-deterministically on identical code**, flooding reviewers with fake alerts until they stop reading alerts altogether.
3. **The Understanding Bottleneck (`explain-diff`):** As Geoffrey Litt highlights, once agents can write 600-line diffs in 30 seconds, *comprehension*—not typing—becomes the binding constraint. If humans rubber-stamp diffs they do not understand, architectural coherence erodes and subtle bugs ship to production.

---

## 2. Empirical Anatomy of the Review & Security Collapse

### 2.1 Why Naive LLM Security Scanners Fail (Semgrep 11-Repo Study)
Security scanning looks like an ideal LLM task on paper: read a diff and spot SQL injection, auth bypasses, or unsafe deserialization. In practice, Semgrep's 11-repository evaluation (`46` ground-truth flaws) reveals two structural failure modes when LLMs scan raw code without deterministic grounding:
- **82%–86% False-Positive Flood:** For every real vulnerability surfaced, an ungrounded LLM scanner emits roughly 5 to 6 plausible-sounding false alarms. In a high-volume PR queue, alert fatigue sets in within days; engineers begin blindly dismissing *all* security comments—including the real ones.
- **Non-Determinism on Identical Code:** Running the exact same LLM scanner twice on the exact same commit produces different finding sets. Security gates that cannot reproduce their own findings fail auditability and cannot be wired into blocking CI checks.

### 2.2 The Faros Paradox & Queue Saturation
In queueing theory, pushing arrival rate $\lambda$ near or above service capacity $\mu$ causes wait times to explode non-linearly. When coding agents double PR volume (`+98%` merged PRs in the Faros dataset) while also increasing diff size and introducing noisy AI-scanner comments, reviewer utilization crosses `100%`. PR review time spikes (`+91%`), context switching fragments senior engineers' focus, and teams respond by rubber-stamping—trading short-term velocity for long-term outage debt.

### 2.3 The Understanding Bottleneck (Geoffrey Litt's `explain-diff`)
Traditional line-by-line git diffs were designed under the assumption that a human author carefully hand-crafted each hunk and carries the mental model in their head. When an agent generates a sprawling refactor across 12 files, a raw unified diff forces the reviewer to reverse-engineer intent from low-level syntax mutations.

Tools and workflows like Geoffrey Litt's **`explain-diff`** invert the review interface: instead of dumping 800 raw lines, the workflow groups edits by *semantic concept*, traces *invariant changes*, surfaces *why* each touchpoint was needed, and highlights *behavioral edge cases* so the reviewer reconstructs a verified mental model before approving.

---

## 3. The Hybrid Architecture That Restores Flow

Rather than choosing between "no AI review" and "unbounded LLM noise," production engineering teams combine three complementary layers:

| Layer | Role in the Pipeline | Why It Fixes the Proxy Gap |
| :--- | :--- | :--- |
| **1. Deterministic SAST / SCA / Typechecks** | Fast, reproducible static analysis, dependency checks, taint tracking, and compiler gates | Guarantees `0%` non-determinism on known vulnerability classes and strips trivial style/type bugs before a human ever opens the PR |
| **2. Adversarial Second-Agent Critic** | An independent model pass (separated from the author agent's context) focused strictly on invariant breaks, missing edge cases, and triaging SAST alerts | Breaks self-confirmation bias without flooding humans with `82%–86%` raw LLM false positives |
| **3. Scoped Diffs + Semantic Explanations (`explain-diff`)** | Enforces small, single-concern PRs paired with structured behavioral summaries and executable test evidence | Restores human comprehension speed so reviewer utilization stays safely below saturation (`< 75%`) |

---

## 4. Three-Lens Triangulation

| Lens | Verified Signal | Concrete Anchor |
| :--- | :--- | :--- |
| **Academia** | Empirical software engineering and queueing studies show that local code-generation gains do not automatically translate to system-level delivery gains when downstream verification and comprehension remain serial. | `analysis/why-ladder/agentic-code-review-faros-paradox.md` |
| **Industrial Lab** | Frontier teams explore adversarial critic agents, automated test-impact analysis, and structured diff-explanation interfaces (`explain-diff`) to compress human review time per unit of semantic risk. | Geoffrey Litt `explain-diff` (`raw-material/readings/curated-studies-and-readings.md`) |
| **Industry** | Large-scale telemetry (Faros: `+98%` PRs, `+91%` review time; Semgrep: `46` real flaws, `82%–86%` FP, non-deterministic runs) proves that naive AI scanners + unbounded PR volume saturate senior reviewers. | `raw-material/readings/curated-studies-and-readings.md` |
| **Gap Diagnosis** | Leadership measures AI ROI by "percent of code written by AI" rather than "time to verified, understood, incident-free merge." That misaligned proxy incentivizes giant unreviewed PRs and noisy LLM-only linters. | `analysis/why-ladder/understanding-bottleneck-explain-diff.md` |

---

## 5. What Measured Trials Show About Reviewer Load and False Positives

In `labs/lab05_security_review_and_understanding_bottleneck.py`, we model a senior engineering review queue under three regimes (`data/exports/lab-verification-results.json`):

| Regime | Reviewer Queue Utilization | Queue State |
| :--- | :---: | :--- |
| **Baseline (1× PR volume, deterministic checks)** | `60.6%` | Healthy, bounded wait time |
| **2× AI PR Volume + Raw 85% FP AI Scanner** | **`150.9%`** | **Saturated / Unbounded backlog** (alert fatigue & rubber-stamping) |
| **2× AI PR Volume + Deterministic SAST + Scoped Diffs** | **`67.6%`** | **Restored stability** (`-83.3` percentage points vs. raw AI scanner) |

**Causal Mechanism:** Doubling PR arrivals while injecting an `85%` false-positive alert stream pushes reviewer load past the `100%` stability boundary (`150.9%`). Replacing raw LLM alerts with deterministic SAST/SCA pre-filtering plus scoped, semantically explained diffs absorbs the 2× PR throughput at `67.6%` utilization.

---

## 6. Disproof Condition & Evidence Boundaries

- **Disproof Test:** If an ungrounded LLM security scanner achieves deterministic, repeatable findings with `< 5%` false positives on real multi-repo vulnerability suites—and if doubling PR volume causes zero rise in review latency or escaped defects without diff scoping—then the understanding and false-positive bottleneck is resolved.
- **Evidence Boundaries:** The Semgrep 11-repository figures (`46` real flaws, `82%–86%` FP rate, non-determinism on identical code), Faros telemetry (`+98%` merged PRs, `+91%` PR review time), and Geoffrey Litt's `explain-diff` thesis are pinned directly to `raw-material/readings/curated-studies-and-readings.md`. The `60.6% -> 150.9% -> 67.6%` queue utilization figures are deterministic outputs of `labs/lab05_security_review_and_understanding_bottleneck.py`.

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
- **Source:** `research/deep-surveys/05-security-review-and-understanding-bottleneck.md` (SHA-256: `6cd3a943032fe2a1…`)
- **What proof does not establish:** Synthesizes inspected local course assignments, syllabus metadata, and pinned 2025-2026 empirical citations; does not claim live proprietary telemetry beyond cited sources.
