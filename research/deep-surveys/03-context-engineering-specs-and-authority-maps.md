# Deep Survey 03: Context Failure Modes, Spec-Driven Dev & Switchyard Authority Maps

## Verified Local Sources
- `raw-material/assignments/fall2026/week6/app/AGENTS.md`
- `raw-material/assignments/fall2026/week6/app/README.md`
- `raw-material/assignments/fall2026/week6/app/docs/adr/0009-at-least-once-delivery.md`
- `raw-material/readings/curated-studies-and-readings.md` (Sections 4–5)
- `experiments/results/summary.json` (`lab_1_authority_conflict`)

## Evidence-Pinned Findings
1. **Four Context Failure Modes (`curated-studies-and-readings.md`):** Poisoning (wrong assumption stays in history), Distraction (long irrelevant logs dilute focus), Confusion (superfluous tools/files trigger wrong calls), and Conflict (contradictory instructions).
2. **Direct Switchyard Proof (`week6/app/`):**
   - `AGENTS.md` (lines 18–22) and `README.md` claim **"At most once"** delivery, 5 retries, `api` assigns IDs, and bus version 2.
   - Accepted `docs/adr/0009-at-least-once-delivery.md` (dated `2026-01-13`) supersedes ADR-0003 with **at-least-once** delivery, **6 attempts** (up to 6h), and **`router`-assigned delivery IDs** (ADR-0008) after ~2,300 lost attempts and 61 merchant complaints.
3. **Measured Authority-Map Lift (`lab_1_authority_conflict`):** At 30 distracting files, accuracy on the true ADR invariant jumps from **13.6% -> 90.8%** when an explicit Authority Map ranks dated accepted ADRs and schemas above root prose summaries.

## Evidence Boundaries
Directly inspected from pinned Switchyard files (`week6/app/`) and deterministic `lab_1_authority_conflict`.
