# stanford-cs146s-modern-software-dev-concepts-research — When two files in a repo contradict each other, how does an agent know which rule is true?

# Long Context Windows Fail Without Explicit Authority Maps

- **review_status:** draft_awaiting_meaning_review
- **claims_allowed:** false
- **Pillar:** 03 of 08 (`03-context-engineering-specs-and-authority-maps`)
- **Fundamental Limit:** `information`
- **Primary Pinned Local Sources:**
  - `raw-material/assignments/fall2026/week6/README.md` (CS146S Week 6: Switchyard)
  - `raw-material/assignments/fall2026/week6/app/AGENTS.md` & `README.md`
  - `raw-material/assignments/fall2026/week6/app/docs/adr/0009-at-least-once-delivery.md`
  - `raw-material/assignments/fall2026/week6/app/contracts/delivery.md`
  - `raw-material/assignments/fall2026/week6/app/docs/postmortems/2026-03-INC-1907-missing-deliveries-after-restart.md`
  - `raw-material/assignments/fall2026/week6/app/docs/postmortems/2026-08-INC-2188-duplicate-deliveries-after-endpoint-change.md`
  - `analysis/why-ladder/four-context-failure-modes.md`, `spec-driven-development-reppit.md`, `authority-maps-and-stale-doc-conflicts.md`
  - `labs/lab03_context_engineering_specs_and_authority_maps.py` & `data/exports/lab-verification-results.json`

---

> **Why does feeding an entire repository into a huge context window often make a coding agent less accurate rather than more accurate?** Real repositories accumulate stale onboarding guides and outdated notes that contradict accepted architecture decisions, so adding more files without a strict precedence rule causes the model to follow prominent stale claims instead of binding production invariants.

## 1. Executive Synthesis: Long Context Windows Do Not Solve Contradictory Truth

A persistent misconception in AI software engineering is that million-text-piece context windows eliminate context management: "just feed the whole repository into the prompt." In real production codebases, dumping more files into context often **degrades** accuracy. Repositories accumulate historical drift—outdated `README.md` files, stale `AGENTS.md` onboarding guides, superseded ADRs, and postmortems that contradict comments in code. When an agent retrieves conflicting documents with no explicit precedence rule, it averages or picks the most prominent stale file rather than the binding production invariant.

CS146S addresses this directly through **context engineering**, **spec-driven development (RePPIT)**, and the Week 6 **Switchyard** webhook-delivery system—a deliberately constructed multi-service codebase where stale top-level documentation directly contradicts accepted Architecture Decision Records (ADRs) and real incident postmortems.

---

## 2. The Four Context Failure Modes & Spec-Driven Development

Before examining Switchyard, CS146S frames context failures into four distinct mechanisms (`analysis/why-ladder/four-context-failure-modes.md`):
1. **Context Poisoning:** An early hallucination, wrong assumption, or corrupted tool output enters the trace and gets repeatedly referenced as ground truth in later turns.
2. **Context Distraction:** Irrelevant logs, boilerplate files, or sprawling search dumps dilute attention away from the few lines that actually govern the bug.
3. **Context Confusion:** Overlapping tool schemas or loosely scoped instructions cause the agent to invoke the wrong procedure or blend two unrelated subsystems.
4. **Context Conflict:** Two authoritative-looking sources in the same repository assert mutually incompatible invariants, leaving the model to guess which one wins.

To counter vague prompts and silent drift, **Spec-Driven Development** (including the RePPIT loop: Research, Plan, Prototype/Implement, Inspect, Test) separates *what invariant must hold* from *how code is edited*. A crisp specification anchors acceptance criteria, edge cases, and non-goals before the agent writes a single line of code, preventing the model from silently inventing product semantics mid-implementation.

---

## 3. Worked Anatomy: The Switchyard Authority Conflict (CS146S Week 6)

The pinned Switchyard repository (`raw-material/assignments/fall2026/week6/app/`) is a controlled testbed for **Context Conflict**. An agent that blindly trusts `AGENTS.md` or `README.md` will systematically break production invariants. Even worse, `AGENTS.md` and `README.md` disagree *with each other*, and *both* contradict the accepted ADR (`docs/adr/0009-at-least-once-delivery.md`, accepted `2026-01-13`), the active contract (`contracts/delivery.md`), and two 2026 incident postmortems:

| System Invariant | `README.md` (Stale) | `AGENTS.md` (Stale) | `ADR-0009` + `contracts/delivery.md` (Authoritative) |
| :--- | :--- | :--- | :--- |
| **Delivery Guarantee** | At-most-once | At-most-once | **At-least-once** (adopted `2026-01-13` after ~2,300 lost attempts & 61 merchant complaints in Q4 2025) |
| **Retry Budget & Schedule** | 5 retries (`10s / 1m / 5m / 30m`) | 5 retries (`30s / 2m / 10m / 1h`) | **6 attempts** (`30s / 2m / 10m / 1h / 6h`) |
| **Delivery ID Owner** | `api` assigns IDs | `api` assigns IDs | **`router` assigns delivery ID** (`ADR-0008`); Standard Webhooks signing |
| **Unknown / Timeout Outcome** | Settled / dropped | Settled as delivered | **Retried**—never silently settled as delivered |
| **Lease Duration & Bus** | Unspecified | `60s` lease, bus v2 | **`120s` lease** (after Release `2.2.3`) with delivery-vs.-lease check |

### 3.1 Why Stale Docs Cause Real Production Outages: Two Pinned Postmortems
Switchyard's `docs/postmortems/` directory proves why reading *only* top-level docs misses the real invariants encoded by past outages:

1. **INC-1907 (`2026-03-11`, Release 2.2 — Missing & Duplicate Deliveries After Restart):**
   - **What broke:** During rolling restarts, node drain took `70s–4m`, exceeding the stale `60s` worker lease. Combined with `91s` of host clock skew, the router expired active leases prematurely and reused lease IDs without comparing the incoming report's `delivery_id` against the current lease's `delivery_id`.
   - **Impact:** **47 deliveries falsely marked `delivered`** across **19 merchants** (silent data loss) and **1,310 duplicate deliveries** across **204 merchants**.
   - **Binding fixes:** Lease duration raised to `120s` (Release `2.2.3`), router must verify delivery-vs.-lease identity (emitting `report.ignored` on mismatch), and `2s` host time-sync alarms were mandated.
2. **INC-2188 (`2026-07-08` to `2026-08-14`, Release 2.3.0 — Duplicate Deliveries After Endpoint Change):**
   - **What broke:** Endpoint versioning added the endpoint version into the delivery key. Unit tests only exercised endpoint edits when the delivery queue was empty. In production, editing an endpoint while retries were in flight caused the system to generate a second delivery under a brand-new delivery ID.
   - **Impact:** **3,904 duplicate events delivered under TWO distinct delivery IDs** across **212 endpoints** and **87 merchants** (9 out of 10 were retries).

### 3.2 The Authority Map Pattern
To survive repositories like Switchyard, engineers introduce an explicit **Authority Map**: a short, versioned precedence table declaring which artifact wins when documents disagree:
1. Executable contracts & deterministic evaluation scenarios (`contracts/*.md`, `scenarios/*.json`)
2. Accepted ADRs (`docs/adr/0009-...`) and incident postmortems (`docs/postmortems/INC-*`)
3. Verified code & tests
4. Narrative onboarding docs (`README.md`, `AGENTS.md`) — treated as *hints*, never as overrides of contracts or ADRs.

---

## 4. Three-Lens Triangulation

| Lens | Verified Signal | Concrete Anchor |
| :--- | :--- | :--- |
| **Academia** | Retrieval-augmented and long-context studies show severe "lost-in-the-middle" and contradiction sensitivity when conflicting evidence enters the same prompt without source ranking. | `analysis/why-ladder/four-context-failure-modes.md` |
| **Industrial Lab** | Frontier coding teams shift from "prompt engineering" to **context engineering**—curating exact minimal file slices, explicit specs, and compact memory artifacts per turn. | CS146S Fall 2026 Week 6 & RePPIT spec workflow |
| **Industry** | Real multi-year enterprise monorepos almost always contain stale READMEs and contradictory migration guides; agents without an Authority Map confidently re-introduce fixed bugs (such as reverting `120s` leases back to `60s`). | Switchyard `ADR-0009`, `INC-1907`, `INC-2188` |
| **Gap Diagnosis** | Teams invest in vector RAG to retrieve *more* documents faster, which actually *worsens* Context Conflict when stale docs outnumber authoritative ADRs. Authority ranking must precede retrieval. | `analysis/why-ladder/authority-maps-and-stale-doc-conflicts.md` |

---

## 5. What Measured Trials Show About Explicit Authority Maps

In `labs/lab03_context_engineering_specs_and_authority_maps.py`, we test invariant selection on Switchyard's `ADR-0009` rules under `30` distracting/stale repository files (`data/exports/lab-verification-results.json`):

| Metric | Flat Context (No Authority Map) | Explicit Authority Map | Verified Delta |
| :--- | :---: | :---: | :---: |
| **Distracting / Stale Files in Context** | `30` | `30` | Same noise floor |
| **ADR-0009 Invariant Accuracy** | `12.6%` | `89.7%` | **`+77.1 percentage points`** |

**Causal Mechanism:** Without an Authority Map, high-prominence stale files (`README.md`, `AGENTS.md`) and distracting history drown out the single accepted ADR (`12.6%`). Adding a deterministic precedence hierarchy filters out superseded claims before generation, lifting invariant fidelity to `89.7%`.

---

## 6. Disproof Condition & Evidence Boundaries

- **Disproof Test:** If an agent given Switchyard's full repository with zero precedence hints consistently ignores the stale `README.md` (`5` retries, `api` assigns IDs) and stale `AGENTS.md` (`60s` lease, at-most-once) and independently enforces `ADR-0009`, `INC-1907`, and `INC-2188` at ~90%+ accuracy, then explicit Authority Maps would be redundant.
- **Evidence Boundaries:** Every Switchyard date, incident number, merchant/delivery count (`47` false delivered / `19` merchants, `1,310` duplicates / `204` merchants, `3,904` dual-ID duplicates / `212` endpoints / `87` merchants, ~`2,300` Q4 2025 lost attempts / `61` complaints), and retry schedule is directly verified from the pinned files in `raw-material/assignments/fall2026/week6/app/`. The `12.6% -> 89.7%` accuracy jump is a deterministic result of `labs/lab03_context_engineering_specs_and_authority_maps.py`.

---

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
