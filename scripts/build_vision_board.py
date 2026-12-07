#!/usr/bin/env python3
"""Build interactive signal-desk-ui Papers & ForgeOS Platform Visionary board -> site/vision.html."""

from __future__ import annotations

import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LEDGER_PATH = ROOT / "papers" / "findings-ledger.json"
LABS_PATH = ROOT / "data" / "exports" / "lab-verification-results.json"
MML_DIR = ROOT / "mml"
OUT_PATH = ROOT / "site" / "vision.html"

PRODUCTS = [
    {
        "id": "A-AuthorityFabric",
        "code": "Product A",
        "name": "AuthorityFabric",
        "subtitle": "Conflict-Free Context & Repo-Readiness Compiler",
        "target_user": "Staff & Platform DevEx Engineers",
        "limits": "information × waiting_or_movement",
        "mechanism": "Compiles contracts, accepted ADRs, and postmortems above stale README/AGENTS docs, packages lazy SKILL.md bundles, and emits byte-identical sorted KV prefixes.",
        "proof": "Lab 02: -83.4% tokens (22,800 -> 3,780) · Lab 03: 12.6% -> 89.7% ADR-0009 accuracy · Lab 08: -89.7% cost",
        "north_star": "> 89% invariant accuracy under 30+ stale files × > 85% KV prefix cache hit rate",
        "kill_criteria": "Kill if frontier long-context models resolve Switchyard README vs. ADR-0009 conflicts at >= 90% with zero precedence hints.",
    },
    {
        "id": "B-CageRunner",
        "code": "Product B",
        "name": "CageRunner",
        "subtitle": "Immutable Verification & Fault-Injection Sandbox",
        "target_user": "Agent Infra & Legacy Migration Teams",
        "limits": "feedback_or_delay × boundary_constraint",
        "mechanism": "Ephemeral microVMs per task with Switchyard virtual clocks (/__admin/clock), crash points (exit 86), read-only bin/evaluate mounts, and Dafny/Verus/Lean 4 proof oracles.",
        "proof": "Lab 04: 19.8% -> 100.0% (vs 9.3% tamperable false-green) · Lab 06: 16.8% -> 78.2% merge · Lab 07: 0.0% formal FP",
        "north_star": "> 75% parallel maintainer PR merge rate with 0.0% assertion-tampering / formal-oracle false positives",
        "kill_criteria": "Kill if isolated immutable cages fail to lift parallel merge rate by +30 pp over shared-env runners.",
    },
    {
        "id": "C-ExplainGate",
        "code": "Product C",
        "name": "ExplainGate",
        "subtitle": "Semantic Diff Comprehension & Hybrid SAST Review Desk",
        "target_user": "Senior Reviewers & Security Leads",
        "limits": "incentive_or_proxy_gap × information",
        "mechanism": "Deterministic SAST/SCA pre-filter (0% non-determinism) + isolated adversarial second-agent critic + Geoffrey Litt explain-diff semantic invariant summaries.",
        "proof": "Faros: +98% PRs / +91% review time · Semgrep: 82-86% raw FP · Lab 05: 150.9% saturated -> 67.6% restored",
        "north_star": "Hold reviewer queue utilization < 75% at 2x AI PR volume with < 5% security false positives",
        "kill_criteria": "Kill if semantic summaries take as long to verify as raw unified diffs or mask escaped production bugs.",
    },
    {
        "id": "D-PinGate",
        "code": "Product D",
        "name": "PinGate",
        "subtitle": "Cryptographically Pinned MCP Portal, LLM Gateway & AI SRE",
        "target_user": "Enterprise Security, FinOps & SRE Teams",
        "limits": "boundary_constraint × waiting_or_movement",
        "mechanism": "SHA-256 MCP schema hash pinning (blocking OWASP MCP03:2025 rug pulls), dry_run write brakes, silent OAuth 2.0, 60% tiered KV-cached routing, and post-alert AI SRE.",
        "proof": "Lab 01: 53.4% -> 89.8% (4,200 -> 380 tokens) · Lab 02: 41/500 -> 0/500 hooks · Lab 08: $22.88 -> $2.36",
        "north_star": "0 runtime schema-mutation escapes × > 80% multi-turn cost cut × 0/500 deterministic hook violations",
        "kill_criteria": "Kill if schema hash pinning causes unmanageable ops friction or tiered routing degrades task completion.",
    },
]


def load_data() -> dict:
    ledger = json.loads(LEDGER_PATH.read_text(encoding="utf-8"))
    labs_raw = json.loads(LABS_PATH.read_text(encoding="utf-8"))
    labs_by_id = {lab["lab_id"]: lab for lab in labs_raw.get("labs", [])}
    mml_by_slug = {}
    for jp in sorted(MML_DIR.glob("*.json")):
        mml_by_slug[jp.stem] = json.loads(jp.read_text(encoding="utf-8"))
    return {
        "ledger": ledger,
        "labs_by_id": labs_by_id,
        "mml_by_slug": mml_by_slug,
        "products": PRODUCTS,
    }


def render_html(bundle: dict) -> str:
    papers = bundle["ledger"]["papers"]
    lens_counts = {"academia": 0, "industrial_lab": 0, "industry": 0}
    for p in papers:
        lens_counts[p["institution_type"]] = lens_counts.get(p["institution_type"], 0) + 1

    payload_json = json.dumps(bundle, ensure_ascii=False).replace("</", "<\\/")

    squares_html = "".join(
        f'<span class="sd-sq sd-sq--{html.escape(p["institution_type"])}" '
        f'title="{html.escape(p["title"])} ({html.escape(p["institution_type"])})"></span>'
        for p in papers
    )

    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>Stanford CS146S · Papers Ledger &amp; ForgeOS Platform Visionary</title>
  <link rel="stylesheet" href="sd-kit/site.css" />
  <style>
    :root {{
      --fv-ink: var(--ink, #17181c);
      --fv-muted: var(--ink-2, #525660);
      --fv-paper: var(--paper, #f8f6f1);
      --fv-card: var(--surface, #ffffff);
      --fv-line: var(--rule, #dcd7cc);
      --fv-accent: #1d4ed8;
      --fv-acad: #0f766e;
      --fv-lab: #b45309;
      --fv-ind: #4338ca;
      --fv-warn: #991b1b;
    }}
    body {{
      margin: 0;
      background: var(--fv-paper);
      color: var(--fv-ink);
      font-family: "Source Serif 4", Georgia, serif;
      line-height: 1.55;
    }}
    .fv-topbar {{
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      justify-content: space-between;
      gap: 12px;
      padding: 14px 28px;
      background: #14161a;
      color: #f4f1ea;
      font-family: "IBM Plex Sans Condensed", system-ui, sans-serif;
      border-bottom: 1px solid #2b2f38;
    }}
    .fv-topbar a {{
      color: #e2ddd2;
      text-decoration: none;
      margin-right: 16px;
      font-size: 0.92rem;
    }}
    .fv-topbar a:hover {{ color: #ffffff; text-decoration: underline; }}
    .fv-badge {{
      display: inline-block;
      padding: 2px 9px;
      border-radius: 999px;
      font-family: "IBM Plex Mono", monospace;
      font-size: 0.75rem;
      letter-spacing: 0.02em;
      background: #fef3c7;
      color: #92400e;
      border: 1px solid #f59e0b;
    }}
    .fv-band {{
      background: #14161a;
      color: #f8f6f1;
      padding: 40px 28px 32px;
    }}
    .fv-wrap {{
      max-width: 1180px;
      margin: 0 auto;
    }}
    .fv-band-grid {{
      display: grid;
      grid-template-columns: 1.7fr 1fr;
      gap: 28px;
      align-items: end;
    }}
    @media (max-width: 820px) {{
      .fv-band-grid {{ grid-template-columns: 1fr; }}
    }}
    .fv-kicker {{
      font-family: "IBM Plex Sans Condensed", system-ui, sans-serif;
      text-transform: uppercase;
      letter-spacing: 0.09em;
      font-size: 0.82rem;
      color: #c8c1b4;
      margin-bottom: 8px;
    }}
    .fv-band h1 {{
      font-family: "Fraunces", Georgia, serif;
      font-size: clamp(1.9rem, 3.3vw, 2.75rem);
      font-weight: 500;
      line-height: 1.12;
      margin: 0 0 12px;
    }}
    .fv-band h1 em {{ font-style: italic; color: #f6d38b; }}
    .fv-dek {{ color: #d5cfc3; margin: 0; max-width: 64ch; font-size: 1.03rem; }}
    .fv-figure {{
      background: rgba(255,255,255,0.05);
      border: 1px solid rgba(255,255,255,0.14);
      border-radius: 10px;
      padding: 16px;
    }}
    .fv-figure-num {{
      font-family: "Fraunces", Georgia, serif;
      font-size: 2.2rem;
      line-height: 1;
      margin-bottom: 6px;
    }}
    .fv-squares {{
      display: grid;
      grid-template-columns: repeat(8, 1fr);
      gap: 6px;
      margin: 10px 0 8px;
    }}
    .sd-sq {{
      height: 18px;
      border-radius: 3px;
      display: block;
    }}
    .sd-sq--academia {{ background: #2dd4bf; }}
    .sd-sq--industrial_lab {{ background: #fbbf24; }}
    .sd-sq--industry {{ background: #818cf8; }}
    .fv-legend {{
      display: flex;
      flex-wrap: wrap;
      gap: 10px;
      font-family: "IBM Plex Mono", monospace;
      font-size: 0.74rem;
      color: #d5cfc3;
    }}
    .fv-boundary {{
      background: #fffbeb;
      border-top: 1px solid #f59e0b;
      border-bottom: 1px solid #e5d8b8;
      padding: 12px 28px;
      font-family: "IBM Plex Sans Condensed", system-ui, sans-serif;
      font-size: 0.94rem;
      color: #5c4308;
    }}
    main {{ padding: 28px; }}
    .fv-section {{ margin-bottom: 44px; }}
    .fv-section h2 {{
      font-family: "Fraunces", Georgia, serif;
      font-size: 1.65rem;
      margin: 0 0 6px;
    }}
    .fv-sub {{ color: var(--fv-muted); margin: 0 0 18px; }}
    .fv-controls {{
      display: flex;
      flex-wrap: wrap;
      gap: 10px;
      margin-bottom: 18px;
      font-family: "IBM Plex Sans Condensed", system-ui, sans-serif;
    }}
    .fv-controls select, .fv-controls button {{
      padding: 7px 12px;
      border-radius: 6px;
      border: 1px solid var(--fv-line);
      background: var(--fv-card);
      color: var(--fv-ink);
      font-family: inherit;
      font-size: 0.9rem;
      cursor: pointer;
    }}
    .fv-controls button.active {{
      background: #14161a;
      color: #fff;
      border-color: #14161a;
    }}
    .fv-grid-4 {{
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(260px, 1fr));
      gap: 16px;
    }}
    .fv-card {{
      background: var(--fv-card);
      border: 1px solid var(--fv-line);
      border-radius: 10px;
      padding: 18px;
      display: flex;
      flex-direction: column;
      gap: 10px;
    }}
    .fv-card--clickable {{ cursor: pointer; transition: border-color 0.15s, transform 0.15s; }}
    .fv-card--clickable:hover {{ border-color: #14161a; transform: translateY(-1px); }}
    .fv-pill-row {{ display: flex; flex-wrap: wrap; gap: 6px; }}
    .fv-pill {{
      font-family: "IBM Plex Mono", monospace;
      font-size: 0.72rem;
      padding: 2px 8px;
      border-radius: 999px;
      background: #f1eee7;
      color: #2f333a;
      border: 1px solid #dfd9cc;
    }}
    .fv-pill--academia {{ background: #ccfbf1; color: #115e59; border-color: #99f6e4; }}
    .fv-pill--industrial_lab {{ background: #fef3c7; color: #92400e; border-color: #fde68a; }}
    .fv-pill--industry {{ background: #e0e7ff; color: #3730a3; border-color: #c7d2fe; }}
    .fv-card h3 {{
      font-family: "Fraunces", Georgia, serif;
      font-size: 1.1rem;
      margin: 0;
      line-height: 1.25;
    }}
    .fv-meta {{
      font-family: "IBM Plex Mono", monospace;
      font-size: 0.75rem;
      color: var(--fv-muted);
    }}
    .fv-kill {{
      font-size: 0.86rem;
      background: #fef2f2;
      border-left: 3px solid #dc2626;
      padding: 8px 10px;
      border-radius: 4px;
      color: #7f1d1d;
    }}
    .fv-arch {{
      background: #14161a;
      color: #e6e2d8;
      padding: 20px;
      border-radius: 10px;
      font-family: "IBM Plex Mono", monospace;
      font-size: 0.8rem;
      overflow-x: auto;
      line-height: 1.45;
    }}
    .fv-table {{
      width: 100%;
      border-collapse: collapse;
      background: var(--fv-card);
      border: 1px solid var(--fv-line);
      border-radius: 10px;
      overflow: hidden;
      font-size: 0.9rem;
    }}
    .fv-table th, .fv-table td {{
      padding: 10px 12px;
      border-bottom: 1px solid var(--fv-line);
      text-align: left;
      vertical-align: top;
    }}
    .fv-table th {{
      background: #f1eee7;
      font-family: "IBM Plex Sans Condensed", system-ui, sans-serif;
      text-transform: uppercase;
      font-size: 0.78rem;
      letter-spacing: 0.05em;
    }}
    .fv-drawer-backdrop {{
      position: fixed;
      inset: 0;
      background: rgba(15, 17, 21, 0.55);
      display: none;
      justify-content: flex-end;
      z-index: 999;
    }}
    .fv-drawer-backdrop.open {{ display: flex; }}
    .fv-drawer {{
      width: min(620px, 94vw);
      height: 100%;
      background: var(--fv-paper);
      overflow-y: auto;
      padding: 24px;
      box-shadow: -8px 0 30px rgba(0,0,0,0.22);
    }}
    .fv-drawer-head {{
      display: flex;
      justify-content: space-between;
      align-items: start;
      gap: 12px;
      border-bottom: 1px solid var(--fv-line);
      padding-bottom: 12px;
      margin-bottom: 16px;
    }}
    .fv-drawer-block {{
      background: var(--fv-card);
      border: 1px solid var(--fv-line);
      border-radius: 8px;
      padding: 14px;
      margin-bottom: 12px;
    }}
    .fv-drawer-block h4 {{
      font-family: "IBM Plex Sans Condensed", system-ui, sans-serif;
      text-transform: uppercase;
      font-size: 0.78rem;
      letter-spacing: 0.06em;
      color: var(--fv-muted);
      margin: 0 0 6px;
    }}
  </style>
</head>
<body>
  <nav class="fv-topbar" aria-label="Primary">
    <div>
      <a href="index.html">← CS146S Home</a>
      <a href="learn.html">Active Learning Workbench</a>
      <a href="sources.html">Primary Sources</a>
      <a href="labs.html">Zero-GPU Labs</a>
    </div>
    <span class="fv-badge">review_status: draft_awaiting_meaning_review · claims_allowed: false</span>
  </nav>

  <header class="fv-band">
    <div class="fv-wrap fv-band-grid">
      <div>
        <div class="fv-kicker">Stanford CS146S · Signal-Desk UI Board · Course #1 Visionary</div>
        <h1>Papers Ledger &amp; <em>ForgeOS</em> Platform Visionary</h1>
        <p class="fv-dek">16 SHA-256 pinned empirical findings from Academia, Industrial Labs, and Industry wired directly to 8 validated 5-Rung Why-Ladders, 8 Zero-GPU labs, and 4 interlocking Product North Stars.</p>
      </div>
      <div class="fv-figure" aria-label="16 pinned findings by lens">
        <div class="fv-figure-num">{len(papers)}</div>
        <div class="fv-meta">SHA-256 pinned findings (1 square = 1 source)</div>
        <div class="fv-squares">{squares_html}</div>
        <div class="fv-legend">
          <span>■ Academia: {lens_counts.get('academia', 0)}</span>
          <span>■ Industrial Lab: {lens_counts.get('industrial_lab', 0)}</span>
          <span>■ Industry: {lens_counts.get('industry', 0)}</span>
        </div>
      </div>
    </div>
  </header>

  <div class="fv-boundary">
    <div class="fv-wrap">
      <strong>Evidence &amp; Claims Boundary:</strong> Every finding below is SHA-256 pinned to a local file in <code>raw-material/</code> and verified by <code>vision/verify_claims_gate.py</code>. Lab deltas are deterministic pure-Python simulations illustrating causal mechanisms, not third-party benchmark claims. Click any finding card to open its full <strong>5-Rung Traceability Drawer</strong>.
    </div>
  </div>

  <main class="fv-wrap">
    <section class="fv-section" id="portfolio">
      <h2>1. ForgeOS Platform Visionary — Four Interlocking Products (AbPortfolio)</h2>
      <p class="fv-sub">All four products ride one shared software-factory kernel, each targeting a colliding pair of the 6 fundamental limits with explicit kill criteria.</p>
      <div class="fv-grid-4" id="product-grid"></div>
    </section>

    <section class="fv-section" id="architecture">
      <h2>2. Shared Kernel &amp; Closed-Loop Flywheel (AbFlywheel · Flow Architecture)</h2>
      <pre class="fv-arch">[1. AuthorityFabric (Product A)]                 [2. CageRunner (Product B)]
  Authority Map (contracts &gt; ADR &gt; postmortem)     Ephemeral microVM per task
  ~1-page AGENTS.md + lazy SKILL.md bundles        Virtual clock (/__admin/clock) + crash_at (exit 86)
  Byte-identical sorted KV prompt prefix           Read-only bin/evaluate + Dafny / Verus / Lean 4
                  │                                                │
                  ▼                                                ▼
          AuthorityPack  ───────────────────────────────►  CageVerdict (0.0% formal FP)
                                                                   │
                                                                   ▼
[4. PinGate (Product D)]                         [3. ExplainGate (Product C)]
  SHA-256 MCP schema hash pinning (MCP03:2025)     Deterministic SAST/SCA + typecheck pre-filter
  dry_run write brakes + silent OAuth 2.0          Adversarial second-agent critic
  Prefix-stable KV cache + 60% tiered routing      Semantic explain-diff invariant summary
  Post-alert AI SRE (AIOpsLab / ITBench)           Reviewer queue utilization guard (&lt; 75%)
                  ▲                                                │
                  └──────── Merged Code &amp; Incident Postmortem ◄────┘</pre>
    </section>

    <section class="fv-section" id="papers">
      <h2>3. Pinned Papers &amp; Empirical Findings Ledger (Click Any Card for Traceability Drawer)</h2>
      <p class="fv-sub">Filter across Academia, Industrial Lab, and Industry lenses, fundamental limits, or unlocked ForgeOS products.</p>
      <div class="fv-controls">
        <button type="button" class="active" data-lens="all">All Lenses ({len(papers)})</button>
        <button type="button" data-lens="academia">Academia ({lens_counts.get('academia', 0)})</button>
        <button type="button" data-lens="industrial_lab">Industrial Lab ({lens_counts.get('industrial_lab', 0)})</button>
        <button type="button" data-lens="industry">Industry ({lens_counts.get('industry', 0)})</button>
        <select id="limit-filter" aria-label="Filter by fundamental limit">
          <option value="all">All Fundamental Limits</option>
          <option value="information">information</option>
          <option value="waiting_or_movement">waiting_or_movement</option>
          <option value="feedback_or_delay">feedback_or_delay</option>
          <option value="boundary_constraint">boundary_constraint</option>
          <option value="incentive_or_proxy_gap">incentive_or_proxy_gap</option>
          <option value="sample_support">sample_support</option>
        </select>
        <select id="product-filter" aria-label="Filter by ForgeOS product">
          <option value="all">All ForgeOS Products</option>
          <option value="A-AuthorityFabric">Product A · AuthorityFabric</option>
          <option value="B-CageRunner">Product B · CageRunner</option>
          <option value="C-ExplainGate">Product C · ExplainGate</option>
          <option value="D-PinGate">Product D · PinGate</option>
        </select>
      </div>
      <div class="fv-grid-4" id="papers-grid"></div>
    </section>

    <section class="fv-section" id="economics">
      <h2>4. Verified Zero-GPU Lab &amp; Kill-Switch Matrix (EvalGateMatrix · AbEconomics)</h2>
      <table class="fv-table">
        <thead>
          <tr>
            <th>Lab</th>
            <th>Fundamental Limit</th>
            <th>Verified Simulation Takeaway</th>
          </tr>
        </thead>
        <tbody id="labs-tbody"></tbody>
      </table>
    </section>
  </main>

  <div class="fv-drawer-backdrop" id="drawer-backdrop" role="dialog" aria-modal="true" aria-labelledby="drawer-title">
    <div class="fv-drawer">
      <div class="fv-drawer-head">
        <div>
          <div class="fv-meta" id="drawer-kicker"></div>
          <h3 id="drawer-title" style="font-family: Fraunces, Georgia, serif; margin: 4px 0 0;"></h3>
        </div>
        <button type="button" id="drawer-close" style="padding: 6px 12px; cursor: pointer;">Close ✕</button>
      </div>
      <div id="drawer-body"></div>
    </div>
  </div>

  <script id="cs146s-vision-data" type="application/json">{payload_json}</script>
  <script>
    const DATA = JSON.parse(document.getElementById('cs146s-vision-data').textContent);
    let activeLens = 'all';

    function esc(s) {{
      return String(s ?? '').replace(/[&<>"']/g, c => ({{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}}[c]));
    }}

    function renderProducts() {{
      const el = document.getElementById('product-grid');
      el.innerHTML = DATA.products.map(p => `
        <article class="fv-card">
          <div class="fv-pill-row">
            <span class="fv-pill">${{esc(p.code)}}</span>
            <span class="fv-pill">${{esc(p.limits)}}</span>
          </div>
          <h3>${{esc(p.name)}} — ${{esc(p.subtitle)}}</h3>
          <div class="fv-meta">Target: ${{esc(p.target_user)}}</div>
          <p style="margin:0; font-size:0.93rem;">${{esc(p.mechanism)}}</p>
          <div class="fv-meta"><strong>Lab Proof:</strong> ${{esc(p.proof)}}</div>
          <div class="fv-meta"><strong>North Star:</strong> ${{esc(p.north_star)}}</div>
          <div class="fv-kill"><strong>Kill Criteria:</strong> ${{esc(p.kill_criteria)}}</div>
        </article>
      `).join('');
    }}

    function renderPapers() {{
      const limitVal = document.getElementById('limit-filter').value;
      const prodVal = document.getElementById('product-filter').value;
      const list = DATA.ledger.papers.filter(p => {{
        if (activeLens !== 'all' && p.institution_type !== activeLens) return false;
        if (limitVal !== 'all' && p.fundamental_limit !== limitVal) return false;
        if (prodVal !== 'all' && !(p.unlocks_products || []).includes(prodVal)) return false;
        return true;
      }});
      const el = document.getElementById('papers-grid');
      if (!list.length) {{
        el.innerHTML = '<div class="fv-card">No findings match the active filters.</div>';
        return;
      }}
      el.innerHTML = list.map(p => `
        <article class="fv-card fv-card--clickable" data-paper-id="${{esc(p.paper_id)}}" tabindex="0">
          <div class="fv-pill-row">
            <span class="fv-pill fv-pill--${{esc(p.institution_type)}}">${{esc(p.institution_type)}}</span>
            <span class="fv-pill">${{esc(p.year)}}</span>
            <span class="fv-pill">${{esc(p.fundamental_limit)}}</span>
          </div>
          <h3>${{esc(p.title)}}</h3>
          <div class="fv-meta">${{esc(p.theme)}} · ${{esc(p.subtheme)}}</div>
          <p style="margin:0; font-size:0.9rem;">${{esc(p.measured_delta)}}</p>
          <div class="fv-pill-row">
            ${{(p.unlocks_products || []).map(pr => `<span class="fv-pill">${{esc(pr)}}</span>`).join('')}}
          </div>
        </article>
      `).join('');
      el.querySelectorAll('[data-paper-id]').forEach(card => {{
        card.addEventListener('click', () => openDrawer(card.dataset.paperId));
        card.addEventListener('keydown', e => {{ if (e.key === 'Enter' || e.key === ' ') {{ e.preventDefault(); openDrawer(card.dataset.paperId); }} }});
      }});
    }}

    function openDrawer(paperId) {{
      const p = DATA.ledger.papers.find(x => x.paper_id === paperId);
      if (!p) return;
      const mml = DATA.mml_by_slug[p.linked_mml_slug] || null;
      const lab = DATA.labs_by_id[p.linked_lab_id] || null;
      document.getElementById('drawer-kicker').textContent = `${{p.institution_type.toUpperCase()}} · ${{p.year}} · ${{p.fundamental_limit}}`;
      document.getElementById('drawer-title').textContent = p.title;
      const wl = mml && mml.why_ladder ? mml.why_ladder : null;
      const mmlHtml = wl ? `
        <div class="fv-drawer-block">
          <h4>Linked 5-Rung Why-Ladder (${{esc(p.linked_mml_slug)}})</h4>
          <p style="margin:0 0 6px;"><strong>Plain Answer:</strong> ${{esc(mml.layer_1_plain_answer)}}</p>
          <p style="margin:0 0 6px;"><strong>Everyday Words:</strong> ${{esc((mml.everyday_words || []).join(', '))}}</p>
          <p style="margin:0 0 6px;"><strong>Why It Helps:</strong> ${{esc(wl.why_it_helps)}}</p>
          <p style="margin:0 0 6px;"><strong>Simple Picture:</strong> ${{esc(wl.simple_picture)}}</p>
          <p style="margin:0;"><strong>Disproof Test:</strong> ${{esc(wl.disproof_test)}}</p>
        </div>` : '';
      const labHtml = lab ? `
        <div class="fv-drawer-block">
          <h4>Pinned Zero-GPU Lab Verification (${{esc(lab.lab_id)}})</h4>
          <p style="margin:0 0 6px;">${{esc(lab.takeaway)}}</p>
          <div class="fv-meta">${{esc(JSON.stringify(lab.metrics))}}</div>
        </div>` : '';
      document.getElementById('drawer-body').innerHTML = `
        <div class="fv-drawer-block">
          <h4>What Changed</h4>
          <p style="margin:0;">${{esc(p.what_changed)}}</p>
        </div>
        <div class="fv-drawer-block">
          <h4>Measured Delta</h4>
          <p style="margin:0;">${{esc(p.measured_delta)}}</p>
        </div>
        <div class="fv-drawer-block">
          <h4>Scope Limit / Where It Breaks</h4>
          <p style="margin:0;">${{esc(p.where_it_breaks)}}</p>
        </div>
        <div class="fv-drawer-block">
          <h4>Evidence Provenance (SHA-256 Pinned)</h4>
          <div class="fv-meta">Source: ${{esc(p.source_path)}}</div>
          <div class="fv-meta">SHA-256: ${{esc(p.source_sha256)}}</div>
          <div class="fv-meta">Unlocks: ${{esc((p.unlocks_products || []).join(', '))}}</div>
        </div>
        ${{mmlHtml}}
        ${{labHtml}}
      `;
      document.getElementById('drawer-backdrop').classList.add('open');
    }}

    function renderLabs() {{
      const tbody = document.getElementById('labs-tbody');
      tbody.innerHTML = Object.values(DATA.labs_by_id).map(l => `
        <tr>
          <td><code>${{esc(l.lab_id)}}</code></td>
          <td><span class="fv-pill">${{esc(l.fundamental_limit)}}</span></td>
          <td>${{esc(l.takeaway)}}</td>
        </tr>
      `).join('');
    }}

    document.querySelectorAll('[data-lens]').forEach(btn => {{
      btn.addEventListener('click', () => {{
        document.querySelectorAll('[data-lens]').forEach(b => b.classList.remove('active'));
        btn.classList.add('active');
        activeLens = btn.dataset.lens;
        renderPapers();
      }});
    }});
    document.getElementById('limit-filter').addEventListener('change', renderPapers);
    document.getElementById('product-filter').addEventListener('change', renderPapers);
    document.getElementById('drawer-close').addEventListener('click', () => document.getElementById('drawer-backdrop').classList.remove('open'));
    document.getElementById('drawer-backdrop').addEventListener('click', e => {{
      if (e.target.id === 'drawer-backdrop') e.target.classList.remove('open');
    }});

    renderProducts();
    renderPapers();
    renderLabs();
  </script>
</body>
</html>
"""


def main() -> int:
    bundle = load_data()
    OUT_PATH.write_text(render_html(bundle), encoding="utf-8")
    print(f"Built {OUT_PATH} ({OUT_PATH.stat().st_size:,} bytes) from {len(bundle['ledger']['papers'])} pinned papers + {len(bundle['products'])} products.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
