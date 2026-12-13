# Stanford CS146S: The Modern Software Developer — First-Principles Research

Evidence-pinned, plain-language & first-principles concept research for **Stanford CS146S: The Modern Software Developer** ([themodernsoftware.dev](https://themodernsoftware.dev/), Instructor: Mihail Eric), covering the **Fall 2026** syllabus, the **Fall 2025 → Fall 2026 evolution**, the public assignments repository ([`mihail911/modern-software-dev-assignments`](https://github.com/mihail911/modern-software-dev-assignments)), and curated empirical studies.

## What Is Inside

- **Master SOTA Landscape Map ([`analysis/survey/SOTA-LANDSCAPE-MAP.md`](analysis/survey/SOTA-LANDSCAPE-MAP.md)):** End-to-end map of **6 themes × 21 subtopics → open research problems → 6 fundamental limits → SOTA solution approaches (Academia · Industrial Lab · Industry) → verified lab proofs → ForgeOS Products A–D**.
- **Pinned Primary Sources (`raw-material/` & `papers/`):** 29 upstream files from `mihail911/modern-software-dev-assignments` (including Switchyard's conflicting-authority codebase) + **16 SHA-256 pinned empirical papers & studies** in [`papers/findings-ledger.json`](papers/findings-ledger.json) and [`papers/CATALOG.md`](papers/CATALOG.md).
- **8 Expanded Deep Surveys & 21 Why-Ladder Briefs:** `research/deep-surveys/` (9,826 words across 8 canonical pillars), `mml/` (8 validated 5-Rung Why-Ladder + 3-Layer MML packets), and `analysis/why-ladder/` (21 fine-grained briefs, 15,884 words) — all held at `review_status: "draft_awaiting_meaning_review"` and `claims_allowed: false` until human Meaning Review.
- **8 Deterministic Zero-GPU Verification Labs (`labs/run_all_labs.py`):** Pure-Python simulations verifying tool ergonomics, lazy skills & hooks, Switchyard authority maps, immutable verification cages, review queue saturation, parallel background sandboxes, eval contamination & formal oracles, and `O(T²)` KV cache economics (`data/exports/lab-verification-results.json`, 8/8 PASS).
- **ForgeOS Platform Visionary (`vision/`):** [`NORTH-STAR-VISION.md`](vision/NORTH-STAR-VISION.md), [`PRODUCTS-A-B-C-D-SPECS.md`](vision/PRODUCTS-A-B-C-D-SPECS.md) (`AuthorityFabric`, `CageRunner`, `ExplainGate`, `PinGate`), [`SYSTEM-DESIGN-ARCHITECTURE.md`](vision/SYSTEM-DESIGN-ARCHITECTURE.md), and fail-closed [`verify_claims_gate.py`](vision/verify_claims_gate.py).
- **8-Unit Illustrated `signal-desk-ui` Website & 5-Tab Course Studio (`site/`):** Zero-strict-error illustrated editorial reader (`site/index.html`, `site/unit-1.html`..`unit-8.html`, `site/sources.html`) + interactive 5-Tab Course Studio (`site/studio.html` with live browser sliders, `⌘K`, Traceability Drawer, Meaning Review queue, and 6-slide Executive Deck).

## Repeatable Workflow

```bash
python3 scripts/harvest_sources.py                    # Refresh pinned upstream sources + SHA-256 manifest
python3 scripts/why_ladder.py validate-all analysis/why-ladder
python3 scripts/why_ladder.py audit analysis/why-ladder
python3 scripts/why_ladder.py index analysis/why-ladder
python3 experiments/run_all.py                        # Run 4 zero-GPU deterministic labs
python3 scripts/build_site.py                         # Build Signal Desk static reader (site/)
python3 scripts/verify_site.py                        # Verify manifest hashes, links, and Playwright layout
```

## Website

`site/index.html` is the course's start page, built from the signal-desk-ui kit: one page for each unit, a sources page
with every number, its source and where in it, and the kit's own CSS, one script and fonts in `site/sd-kit/`. It makes
no network request. The older pages stay in `site/`; the start page lists `earlier-index.html` and the pages its menu links to under "Earlier notes".

To rebuild it, with a signal-desk-ui checkout beside this one (run `npm ci` there once):

```bash
scripts/build_site_from_kit.sh ../signal-desk-ui
```

Open `site/index.html` in a browser; the folder also works from any static host. `site/site.json` records the kit
commit and the export date.
