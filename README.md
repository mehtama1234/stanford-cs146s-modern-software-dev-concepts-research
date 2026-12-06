# Stanford CS146S: The Modern Software Developer — First-Principles Research

Evidence-pinned, plain-language & first-principles concept research for **Stanford CS146S: The Modern Software Developer** ([themodernsoftware.dev](https://themodernsoftware.dev/), Instructor: Mihail Eric), covering the **Fall 2026** syllabus, the **Fall 2025 → Fall 2026 evolution**, the public assignments repository ([`mihail911/modern-software-dev-assignments`](https://github.com/mihail911/modern-software-dev-assignments)), and curated empirical studies.

## What Is Inside

- **Pinned Primary Sources (`raw-material/`):** 29 upstream files from `mihail911/modern-software-dev-assignments` (`master` Fall 2026 `week1`–`week6` including Switchyard's conflicting-authority codebase, plus `fall2025` `week1`–`week8`) and structured syllabus/reading references, SHA-256 indexed in `raw-material/source-manifest.json`.
- **Course Survey & Taxonomy (`analysis/survey/`):**
  - `syllabus-evolution-2025-vs-2026.md`: Week-by-week diff separating durable engineering mechanisms from fast-aging tools, plus companion-course comparison (Stanford CS329A, CS329Z, CMU 11-768).
  - `theme-subtheme-taxonomy.json`: 5 durable themes × 15 subthemes mapped to the 6 fundamental limits.
- **15 First-Principles Concept Packets (`analysis/why-ladder/`):** Strict 5-Rung Why-Ladder + 3-Layer MML plain-language packets validated by `scripts/why_ladder.py` (`review_status: "draft_awaiting_meaning_review"`, `claims_allowed: false` until human Meaning Review).
- **4 Zero-GPU Deterministic Verification Labs (`experiments/run_all.py`):** Pure-Python simulations measuring authority-conflict decay, MCP tool-surface vs. lazy skill token overhead, high-false-positive security/review queues, and loop-engineering verifier cages (`experiments/results/summary.json`).
- **Signal Desk Editorial Reader (`site/`):** Static HTML site built on the vendored board kit (`kit/`) with automated Playwright desktop + mobile (light & dark) layout checks.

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
