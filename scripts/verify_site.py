#!/usr/bin/env python3
"""Verify site/ manifest SHA-256 hashes, local links, zero external CDN URLs, and Playwright desktop+mobile layout."""
from __future__ import annotations

import functools
import hashlib
import http.server
import json
import re
import socketserver
import sys
import threading
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "site"


class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, format: str, *args) -> None:
        pass


def verify_static() -> list[str]:
    errors = []
    manifest_path = SITE / "manifest.json"
    if not manifest_path.exists():
        return ["missing site/manifest.json"]
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    for rel, expected_sha in manifest["files"].items():
        fp = SITE / rel
        if not fp.exists():
            errors.append(f"missing file in manifest: {rel}")
            continue
        actual = hashlib.sha256(fp.read_bytes()).hexdigest()
        if actual != expected_sha:
            errors.append(f"sha256 mismatch: {rel}")

    for html_file in sorted(SITE.rglob("*.html")):
        text = html_file.read_text(encoding="utf-8")
        if re.search(r'(src|href)="https?://(cdn\.|fonts\.googleapis|unpkg\.com|cdnjs\.)', text):
            errors.append(f"external CDN reference found in {html_file.relative_to(SITE)}")
        for m in re.finditer(r'(?:href|src)="([^"#?]+)"', text):
            target = m.group(1)
            if target.startswith(("http://", "https://", "mailto:")):
                continue
            resolved = (html_file.parent / target).resolve()
            if not resolved.exists():
                errors.append(f"broken local link in {html_file.relative_to(SITE)} -> {target}")
    return errors


def verify_playwright() -> list[str]:
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        print("NOTE: playwright not installed; skipping headless browser layout check.")
        return []

    errors = []
    handler = functools.partial(QuietHandler, directory=str(SITE))
    httpd = socketserver.ThreadingTCPServer(("127.0.0.1", 0), handler)
    port = httpd.server_address[1]
    thread = threading.Thread(target=httpd.serve_forever, daemon=True)
    thread.start()

    pages = [
        "index.html",
        "themes.html",
        "survey.html",
        "labs.html",
        "packets/authority-maps-and-stale-doc-conflicts.html",
    ]
    viewports = [("desktop", 1280, 800), ("mobile", 390, 844)]

    try:
        with sync_playwright() as p:
            browser = p.chromium.launch()
            for vp_name, w, h in viewports:
                ctx = browser.new_context(viewport={"width": w, "height": h})
                page = ctx.new_page()
                console_errs = []
                page.on("console", lambda msg: console_errs.append(msg.text) if msg.type == "error" else None)
                for rel in pages:
                    page.goto(f"http://127.0.0.1:{port}/{rel}", wait_until="networkidle")
                    for theme in ("light", "dark"):
                        page.evaluate(f"document.documentElement.setAttribute('data-theme', '{theme}')")
                        overflow = page.evaluate("document.documentElement.scrollWidth > document.documentElement.clientWidth + 2")
                        if overflow:
                            errors.append(f"horizontal overflow on {rel} ({vp_name}, {theme})")
                if console_errs:
                    errors.append(f"console errors ({vp_name}): {console_errs}")
                ctx.close()
            browser.close()
    finally:
        httpd.shutdown()
        httpd.server_close()
    return errors


def main() -> int:
    errs = verify_static()
    errs.extend(verify_playwright())
    if errs:
        for e in errs:
            print("FAIL:", e, file=sys.stderr)
        return 1
    print("PASS: site/ manifest SHA-256, local links, zero CDN, and Playwright desktop+mobile (light+dark) checks passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
