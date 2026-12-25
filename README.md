# Stanford CS146S: The Modern Software Developer — First-Principles Research

A coding agent does not read your codebase the way a human engineer does: on every turn, the harness re-sends standing instructions, every tool schema, and the full conversation history over the wire. When agents fail, the root cause is usually missing repository structure—conflicting documentation, noisy tool errors, slow verification loops, or unguarded edit permissions—rather than raw model capability.

This source-pinned research workspace studies **Stanford CS146S: The Modern Software Developer** ([themodernsoftware.dev](https://themodernsoftware.dev/), Instructor: Mihail Eric), covering the **Fall 2026** syllabus, the **Fall 2025 → Fall 2026 evolution**, the public assignments repository ([`mihail911/modern-software-dev-assignments`](https://github.com/mihail911/modern-software-dev-assignments)), and curated empirical studies.

## What Is Inside

- **Master SOTA Landscape Map ([`analysis/survey/SOTA-LANDSCAPE-MAP.md`](analysis/survey/SOTA-LANDSCAPE-MAP.md)):** End-to-end map linking open research problems, fundamental limits, competing solution approaches (Academia · Industrial Lab · Industry), verified lab proofs, and ForgeOS architecture specs (`Products A–D`).
- **Pinned Primary Sources (`raw-material/` & `papers/`):** Upstream assignment files from `mihail911/modern-software-dev-assignments` (including Switchyard's conflicting-authority codebase) paired with SHA-256 pinned empirical studies in [`papers/findings-ledger.json`](papers/findings-ledger.json) and [`papers/CATALOG.md`](papers/CATALOG.md).
- **Deep Surveys & Why-Ladder Briefs:** Canonical deep surveys (`research/deep-surveys/`), validated 5-Rung Why-Ladder + 3-Layer MML packets (`mml/`), and fine-grained concept briefs (`analysis/why-ladder/`) — all held at `review_status: "draft_awaiting_meaning_review"` and `claims_allowed: false` until human Meaning Review.
- **Deterministic Zero-GPU Verification Labs (`labs/run_all_labs.py`):** Pure-Python simulations verifying tool ergonomics, lazy skills & hooks, Switchyard authority maps, immutable verification cages, review queue saturation, parallel background sandboxes, eval contamination & formal oracles, and `O(T²)` KV cache economics (`data/exports/lab-verification-results.json`).
- **ForgeOS Platform Vision (`vision/`):** [`NORTH-STAR-VISION.md`](vision/NORTH-STAR-VISION.md), [`PRODUCTS-A-B-C-D-SPECS.md`](vision/PRODUCTS-A-B-C-D-SPECS.md) (`AuthorityFabric`, `CageRunner`, `ExplainGate`, `PinGate`), [`SYSTEM-DESIGN-ARCHITECTURE.md`](vision/SYSTEM-DESIGN-ARCHITECTURE.md), and fail-closed [`verify_claims_gate.py`](vision/verify_claims_gate.py).
- **Illustrated `signal-desk-ui` Website & Interactive Course Studio (`site/`):** Illustrated editorial reader (`site/index.html`, `site/unit-1.html`..`unit-8.html`, `site/sources.html`) plus the interactive Course Studio (`site/studio.html` with live browser sliders, `⌘K`, Traceability Drawer, Meaning Review queue, and Executive Deck).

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
