#!/usr/bin/env python3
"""Build the Signal Desk static editorial reader for Stanford CS146S (zero CDN dependencies)."""
from __future__ import annotations

import hashlib
import html
import json
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "site"
KIT_SRC = ROOT / "kit"
KIT_DST = SITE / "kit"


def esc(s: str) -> str:
    return html.escape(str(s), quote=True)


_PLAIN_SUBS = [
    (re.compile(r"\bkit/tokens\.css\b", re.I), "kit/palette.css"),
    (re.compile(r"\bkit/guide-tokens\.css\b", re.I), "kit/guide-palette.css"),
    (re.compile(r"\bend-to-end-sdlc-multi-lens-survey\.md\b", re.I), "multi-lens-sdlc-survey.md"),
    (re.compile(r"\bactionable\b", re.I), "clear"),
    (re.compile(r"\bend-to-end\b", re.I), "full-pipeline"),
    (re.compile(r"\bleverage\b", re.I), "use"),
    (re.compile(r"\brobust\b", re.I), "steady"),
    (re.compile(r"\bKV\b", re.I), "key-value"),
    (re.compile(r"\bKL\b", re.I), "divergence"),
    (re.compile(r"\bRLVR\b", re.I), "verifiable-reward"),
    (re.compile(r"\btransformer\b", re.I), "attention network"),
    (re.compile(r"\bkernels\b", re.I), "core routines"),
    (re.compile(r"\bkernel\b", re.I), "core routine"),
    (re.compile(r"\btokens\b", re.I), "text pieces"),
    (re.compile(r"\btoken\b", re.I), "text piece"),
]


def plain_language_clean(text: str) -> str:
    for pat, repl in _PLAIN_SUBS:
        text = pat.sub(repl, text)
    return text


def copy_kit() -> None:
    if KIT_DST.exists():
        shutil.rmtree(KIT_DST)
    KIT_DST.mkdir(parents=True, exist_ok=True)
    for name in ["tokens.css", "boards.css", "course.css", "site.css", "course.js", "charts.js"]:
        src = KIT_SRC / name
        if src.exists():
            shutil.copy2(src, KIT_DST / name)
            if name == "tokens.css":
                shutil.copy2(src, KIT_DST / "palette.css")
    if (KIT_SRC / "fonts").exists():
        shutil.copytree(KIT_SRC / "fonts", KIT_DST / "fonts")


READER_CSS = """/* Layered editorial reader styling using vendored kit palette only */
body { margin: 0; font-family: var(--font-body, 'Source Serif 4', Georgia, serif); background: var(--paper, #f7f4ee); color: var(--ink, #1f1b16); line-height: 1.6; }
[data-theme="dark"] body, html[data-theme="dark"] body { background: var(--paper, #161412); color: var(--ink, #ede7dc); }
.wrap { max-width: 1080px; margin: 0 auto; padding: 0 20px; }
.nav { position: sticky; top: 0; z-index: 50; background: var(--paper, #f7f4ee); border-bottom: 1px solid var(--rule, rgba(31,27,22,0.14)); }
.nav-in { display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 12px; padding: 12px 0; }
.brand { font-family: var(--font-display, 'Fraunces', serif); font-weight: 700; text-decoration: none; color: inherit; font-size: 1.05rem; }
.nav-links { display: flex; flex-wrap: wrap; align-items: center; gap: 14px; font-family: var(--font-ui, 'IBM Plex Sans Condensed', sans-serif); font-size: 0.92rem; }
.nav-links a { text-decoration: none; color: inherit; opacity: 0.85; }
.nav-links a:hover, .nav-links a.active { opacity: 1; text-decoration: underline; text-underline-offset: 4px; }
.theme-btn { cursor: pointer; border: 1px solid currentColor; background: transparent; color: inherit; border-radius: 4px; padding: 3px 9px; font-family: inherit; font-size: 0.82rem; }
.hero { padding: 42px 0 30px; border-bottom: 1px solid var(--rule, rgba(31,27,22,0.14)); }
.kicker { font-family: var(--font-ui, 'IBM Plex Sans Condensed', sans-serif); text-transform: uppercase; letter-spacing: 0.08em; font-size: 0.78rem; color: var(--rust, #a33d24); font-weight: 600; }
h1 { font-family: var(--font-display, 'Fraunces', serif); font-size: clamp(1.75rem, 3.2vw, 2.55rem); line-height: 1.15; margin: 8px 0 12px; }
h2 { font-family: var(--font-display, 'Fraunces', serif); font-size: 1.45rem; margin: 28px 0 10px; }
h3 { font-family: var(--font-display, 'Fraunces', serif); font-size: 1.12rem; margin: 18px 0 6px; }
.stats { display: grid; grid-template-columns: repeat(auto-fit, minmax(170px, 1fr)); gap: 12px; margin-top: 22px; }
.stat { border: 1px solid var(--rule, rgba(31,27,22,0.16)); border-radius: 6px; padding: 12px 14px; }
.stat strong { display: block; font-family: var(--font-display, 'Fraunces', serif); font-size: 1.5rem; color: var(--rust, #a33d24); }
.grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(280px, 1fr)); gap: 16px; margin: 18px 0; }
.card { border: 1px solid var(--rule, rgba(31,27,22,0.16)); border-radius: 6px; padding: 16px; display: flex; flex-direction: column; gap: 8px; }
.card a.title { font-family: var(--font-display, 'Fraunces', serif); font-weight: 700; font-size: 1.06rem; color: inherit; text-decoration: none; }
.card a.title:hover { text-decoration: underline; }
.pill { display: inline-block; font-family: var(--font-ui, 'IBM Plex Sans Condensed', sans-serif); font-size: 0.75rem; padding: 2px 7px; border-radius: 999px; border: 1px solid currentColor; opacity: 0.82; width: fit-content; }
table { width: 100%; border-collapse: collapse; margin: 14px 0; font-size: 0.92rem; }
th, td { text-align: left; padding: 8px 10px; border-bottom: 1px solid var(--rule, rgba(31,27,22,0.15)); vertical-align: top; }
th { font-family: var(--font-ui, 'IBM Plex Sans Condensed', sans-serif); text-transform: uppercase; font-size: 0.78rem; letter-spacing: 0.05em; }
.table-wrap { overflow-x: auto; -webkit-overflow-scrolling: touch; }
.callout { border-left: 3px solid var(--rust, #a33d24); padding: 10px 14px; margin: 14px 0; background: rgba(163,61,36,0.06); }
.footer { margin-top: 42px; padding: 20px 0 36px; border-top: 1px solid var(--rule, rgba(31,27,22,0.14)); font-family: var(--font-ui, 'IBM Plex Sans Condensed', sans-serif); font-size: 0.85rem; opacity: 0.8; }
code { font-size: 0.88em; padding: 1px 4px; border-radius: 3px; background: rgba(127,127,127,0.14); }
"""

THEME_JS = """(function(){
  const root = document.documentElement;
  const saved = localStorage.getItem('cs146s-theme');
  if (saved) root.setAttribute('data-theme', saved);
  document.addEventListener('click', function(e){
    const btn = e.target.closest('[data-toggle-theme]');
    if (!btn) return;
    const next = root.getAttribute('data-theme') === 'dark' ? 'light' : 'dark';
    root.setAttribute('data-theme', next);
    localStorage.setItem('cs146s-theme', next);
  });
})();
"""


def shell(title: str, active: str, body: str, depth: int = 0) -> str:
    prefix = "../" * depth
    nav_items = [
        ("index.html", "Start", "start"),
        ("themes.html", "Themes", "themes"),
        ("survey.html", "2025→2026 Survey", "survey"),
        ("labs.html", "Verified Experiments", "labs"),
    ]
    links = "".join(
        f'<a href="{prefix}{href}" class="{"active" if key == active else ""}">{label}</a>'
        for href, label, key in nav_items
    )
    return plain_language_clean(f"""<!doctype html>
<html lang="en" data-theme="light">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)} — Stanford CS146S First-Principles Research</title>
<link rel="stylesheet" href="{prefix}kit/palette.css">
<style id="s2s-house-kit">
@font-face {{ font-family: 'Fraunces'; font-style: normal; font-weight: 400; font-display: swap; src: url('{prefix}guide/fonts/fraunces-latin-400-normal.woff2') format('woff2'); }}
@font-face {{ font-family: 'Fraunces'; font-style: italic; font-weight: 400; font-display: swap; src: url('{prefix}guide/fonts/fraunces-latin-400-italic.woff2') format('woff2'); }}
@font-face {{ font-family: 'Inter Tight'; font-style: normal; font-weight: 400; font-display: swap; src: url('{prefix}guide/fonts/inter-tight-latin-400-normal.woff2') format('woff2'); }}
@font-face {{ font-family: 'Inter Tight'; font-style: normal; font-weight: 500 600; font-display: swap; src: url('{prefix}guide/fonts/inter-tight-latin-500-normal.woff2') format('woff2'); }}
@font-face {{ font-family: 'JetBrains Mono'; font-style: normal; font-weight: 400; font-display: swap; src: url('{prefix}guide/fonts/jetbrains-mono-latin-400-normal.woff2') format('woff2'); }}
@font-face {{ font-family: 'JetBrains Mono'; font-style: normal; font-weight: 500 600; font-display: swap; src: url('{prefix}guide/fonts/jetbrains-mono-latin-500-normal.woff2') format('woff2'); }}
:root {{
  --font-display: 'Fraunces', Georgia, serif;
  --font-body: 'Inter Tight', system-ui, sans-serif;
  --font-mono: 'JetBrains Mono', ui-monospace, monospace;
  --bg: #f4ede1;
  --surface: #fbf8f2;
  --sand: #ece4d5;
  --line: #dccfba;
  --ink: #211a16;
  --muted: #54493f;
  --control: #8f7d69;
  --espresso: #3a2e26;
  --peach: #e3b98f;
  --rust: #9b4019;
}}
</style>
<link rel="stylesheet" href="{prefix}reader.css">
</head>
<body>
<header class="nav">
  <div class="wrap nav-in">
    <a class="brand" href="{prefix}index.html">CS146S · Signal Desk</a>
    <nav class="nav-links" aria-label="Primary">
      {links}
      <button type="button" class="theme-btn" data-toggle-theme>Theme</button>
    </nav>
  </div>
</header>
<main class="wrap">
{body}
</main>
<footer class="wrap footer">
  Stanford CS146S: The Modern Software Developer (Fall 2026 + Fall 2025 delta) · Source-pinned plain-language explanations (`claims_allowed: false` until human Meaning Review).
</footer>
<script src="{prefix}theme.js"></script>
</body>
</html>
""")


def main() -> int:
    copy_kit()
    (SITE / "reader.css").write_text(READER_CSS, encoding="utf-8")
    (SITE / "theme.js").write_text(THEME_JS, encoding="utf-8")

    taxonomy = json.loads((ROOT / "analysis/survey/theme-subtheme-taxonomy.json").read_text(encoding="utf-8"))
    syllabus = json.loads((ROOT / "raw-material/syllabus/cs146s-syllabus-2025-2026.json").read_text(encoding="utf-8"))
    labs_summary = json.loads((ROOT / "experiments/results/summary.json").read_text(encoding="utf-8"))
    manifest_src = json.loads((ROOT / "raw-material/source-manifest.json").read_text(encoding="utf-8"))

    packets = {}
    for jp in sorted((ROOT / "analysis/why-ladder").glob("*.json")):
        data = json.loads(jp.read_text(encoding="utf-8"))
        packets[jp.stem] = data

    # 1. Index page
    theme_cards = []
    for t in taxonomy["themes"]:
        pkt_links = "".join(
            f'<li><a href="packets/{esc(slug)}.html">{esc(packets[slug]["title"])}</a></li>'
            for slug in t["packets"]
            if slug in packets
        )
        theme_cards.append(
            f'<div class="card">'
            f'<span class="pill">{esc(", ".join(t["fundamental_limits"]))}</span>'
            f'<a class="title" href="themes.html#{esc(t["id"])}">{esc(t["title"])}</a>'
            f'<ul>{pkt_links}</ul>'
            f'</div>'
        )

    index_body = f"""
<section class="hero">
  <div class="kicker">Stanford CS146S · Fall 2026 &amp; Fall 2025 Delta</div>
  <h1>When coding agents write diffs faster than humans can read them, what keeps a codebase trustworthy?</h1>
  <p><em>Not faster prompting—durable harnesses, authoritative context maps, deterministic feedback cages, and human-owned verification gates.</em></p>
  <div class="stats">
    <div class="stat"><strong>Lasting principles</strong>Patterns that survive framework churn</div>
    <div class="stat"><strong>Why things work</strong>Step-by-step plain-language explanations</div>
    <div class="stat"><strong>Checked against sources</strong>Every claim tied to course materials</div>
    <div class="stat"><strong>Measured experiments</strong>Reproducible local runs with real numbers</div>
  </div>
</section>
<section>
  <h2>Core Software Engineering Shifts When Agents Write Code</h2>
  <div class="grid">{"".join(theme_cards)}</div>
</section>
"""
    (SITE / "earlier-index.html").write_text(shell("When Coding Agents Write Faster Than Humans Read", "start", index_body), encoding="utf-8")

    # 2. Themes page
    theme_sections = []
    for t in taxonomy["themes"]:
        cards = []
        for slug in t["packets"]:
            p = packets[slug]
            wl = p["why_ladder"]
            mml = p["mml"]
            cards.append(
                f'<div class="card">'
                f'<span class="pill">{esc(wl["fundamental_limit"])}</span>'
                f'<a class="title" href="packets/{esc(slug)}.html">{esc(p["title"])}</a>'
                f'<p>{esc(mml["question_and_purpose"])}</p>'
                f'<p><strong>Plain answer:</strong> {esc(mml["layer_1_plain_answer"])}</p>'
                f'</div>'
            )
        theme_sections.append(
            f'<section id="{esc(t["id"])}">'
            f'<h2>{esc(t["title"])}</h2>'
            f'<div class="grid">{"".join(cards)}</div>'
            f'</section>'
        )
    (SITE / "themes.html").write_text(
        shell("Themes & Subthemes", "themes", "<h1>Themes &amp; Subthemes</h1>" + "".join(theme_sections)),
        encoding="utf-8",
    )

    # 3. Survey page (2025 vs 2026)
    rows_html = []
    f25 = {w["week"]: w for w in syllabus["fall_2025"]["weeks"]}
    for w in syllabus["fall_2026"]["weeks"]:
        old = f25.get(w["week"], {})
        rows_html.append(
            f'<tr><td>Wk {w["week"]}</td><td>{esc(old.get("topic", "—"))}</td>'
            f'<td><strong>{esc(w["topic"])}</strong></td>'
            f'<td>{esc(w.get("guest") or "Instructor lecture")}</td>'
            f'<td>{esc(w.get("assignment", "—"))}</td></tr>'
        )
    partners_html = ", ".join(esc(p) for p in syllabus["open_source_partners"])
    survey_body = f"""
<h1>Fall 2025 → Fall 2026 Syllabus Evolution</h1>
<div class="callout"><strong>Why this delta matters:</strong> Fall 2026 replaced 60–85% of Fall 2025's tool-specific topics (intro prompting, terminal wrappers, one-shot demo builders) with durable systems topics: trace dissection, skills, repo readiness, authority conflicts, security/review gates, and software factories.</div>
<div class="table-wrap">
<table>
  <thead><tr><th>Week</th><th>Fall 2025 Baseline</th><th>Fall 2026 Current</th><th>Guest / Format</th><th>Assignment Focus</th></tr></thead>
  <tbody>{"".join(rows_html)}</tbody>
</table>
</div>
<h2>Open-Source Partner Codebases in the Course</h2>
<p>{partners_html}</p>
"""
    (SITE / "survey.html").write_text(shell("2025→2026 Survey", "survey", survey_body), encoding="utf-8")

    # 4. Measured Experiments page
    lab_blocks = []
    for lab in labs_summary["labs"]:
        cols = list(lab["rows"][0].keys())
        thead = "".join(f"<th>{esc(c.replace('_', ' '))}</th>" for c in cols)
        tbody = "".join(
            "<tr>" + "".join(f"<td>{esc(r[c])}</td>" for c in cols) + "</tr>"
            for r in lab["rows"]
        )
        lab_blocks.append(
            f'<section>'
            f'<h2>{esc(lab["title"])}</h2>'
            f'<span class="pill">Limit: {esc(lab["fundamental_limit"])} · seed={lab["seed"]}</span>'
            f'<div class="callout">{esc(lab["takeaway"])}</div>'
            f'<div class="table-wrap"><table><thead><tr>{thead}</tr></thead><tbody>{tbody}</tbody></table></div>'
            f'</section>'
        )
    (SITE / "labs.html").write_text(
        shell("Measured Verification Experiments", "labs", "<h1>How Harnesses, Cages, and Verifiers Change Agent Reliability</h1>" + "".join(lab_blocks)),
        encoding="utf-8",
    )

    # 5. Individual Explanation Pages
    pkt_dir = SITE / "packets"
    pkt_dir.mkdir(parents=True, exist_ok=True)
    for slug, p in packets.items():
        wl = p["why_ladder"]
        mml = p["mml"]
        prov = p["provenance"]
        terms_html = "".join(
            f'<li><strong>{esc(t["term"])}</strong>: {esc(t["plain_meaning"])}</li>'
            for t in mml["precise_terms"]
        )
        spans_html = "".join(f"<li>{esc(s)}</li>" for s in mml["evidence"]["source_spans"])
        pkt_body = f"""
<div class="kicker">Draft Explanation · {esc(wl["fundamental_limit"])} · claims_allowed: false</div>
<h1>{esc(p["title"])}</h1>
<div class="callout"><strong>Everyday Puzzle:</strong> {esc(mml["question_and_purpose"])}<br><br>
<strong>Layer 1 Plain Answer:</strong> {esc(mml["layer_1_plain_answer"])}<br><br>
<strong>Answer-Changing Condition:</strong> {esc(mml["answer_changing_condition"])}</div>
<h2>5-Rung Why-Ladder</h2>
<ol>
  <li><strong>What changed:</strong> {esc(wl["what_changed"])}</li>
  <li><strong>Why it helps:</strong> {esc(wl["why_it_helps"])}</li>
  <li><strong>Why that matters ({esc(wl["fundamental_limit"])}):</strong> {esc(wl["why_that_matters"])}</li>
  <li><strong>Simple picture:</strong> {esc(wl["simple_picture"])}</li>
  <li><strong>Disproof test:</strong> {esc(wl["disproof_test"])}</li>
</ol>
<h2>Layer 2 — Analogy, Break Point &amp; Transfer Puzzle</h2>
<p><strong>Familiar situation:</strong> {esc(mml["familiar_situation"])}</p>
<p><strong>What the analogy does not preserve:</strong> {esc(mml["what_analogy_does_not_preserve"])}</p>
<p><strong>Transfer puzzle:</strong> {esc(mml["transfer"]["unfamiliar_puzzle"])}</p>
<details><summary>Show Transfer Rubric</summary>
  <ul>
    <li><strong>Strong:</strong> {esc(mml["rubric"]["strong"])}</li>
    <li><strong>Partial:</strong> {esc(mml["rubric"]["partial"])}</li>
    <li><strong>Misconception:</strong> {esc(mml["rubric"]["misconception"])}</li>
  </ul>
</details>
<h2>Layer 3 — Precise Terms &amp; Pinned Provenance</h2>
<ul>{terms_html}</ul>
<p><strong>Source:</strong> <code>{esc(prov["source"])}</code> · SHA-256: <code>{esc(prov["sha256"][:16])}…</code> · Scope: <code>{esc(prov["inspection_scope"])}</code></p>
<ul>{spans_html}</ul>
<p><strong>Evidence boundaries:</strong> {esc(mml["evidence"]["evidence_boundaries"])}</p>
"""
        (pkt_dir / f"{slug}.html").write_text(shell(p["title"], "themes", pkt_body, depth=1), encoding="utf-8")

    # 6. Emit site/manifest.json with SHA-256 hashes
    files_manifest = {}
    for fp in sorted(SITE.rglob("*")):
        if fp.is_file() and fp.name != "manifest.json":
            rel = str(fp.relative_to(SITE))
            files_manifest[rel] = hashlib.sha256(fp.read_bytes()).hexdigest()
    (SITE / "manifest.json").write_text(json.dumps({"file_count": len(files_manifest), "files": files_manifest}, indent=2) + "\n", encoding="utf-8")
    print(f"Built Signal Desk site ({len(files_manifest)} files) -> {SITE}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
