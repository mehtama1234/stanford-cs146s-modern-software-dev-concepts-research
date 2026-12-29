#!/usr/bin/env python3
"""Harvest and SHA-256 pin inspectable primary sources for Stanford CS146S (Fall 2026 + Fall 2025)."""
from __future__ import annotations

import base64
import hashlib
import json
import subprocess
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "raw-material"

UPSTREAM_REPO = "mihail911/modern-software-dev-assignments"

FALL2026_FILES = [
    "README.md",
    "week1/assignment.md",
    "week1/writeup.md",
    "week2/assignment.md",
    "week2/writeup.md",
    "week3/assignment.md",
    "week3/writeup.md",
    "week4/assignment.md",
    "week4/writeup.md",
    "week5/assignment.md",
    "week5/writeup.md",
    "week6/assignment.md",
    "week6/task.md",
    "week6/writeup.md",
    "week6/rate_card.json",
    "week6/app/README.md",
    "week6/app/AGENTS.md",
    "week6/app/CLAUDE.md",
    "week6/app/contracts/delivery.md",
    "week6/app/contracts/harness.md",
    "week6/app/contracts/evidence.md",
    "week6/app/docs/adr/0001-single-process-dispatcher.md",
    "week6/app/docs/adr/0003-at-most-once-delivery.md",
    "week6/app/docs/adr/0004-split-into-services.md",
    "week6/app/docs/adr/0006-api-assigns-delivery-ids.md",
    "week6/app/docs/adr/0008-router-owns-delivery-identity.md",
    "week6/app/docs/adr/0009-at-least-once-delivery.md",
    "week6/app/docs/adr/0010-standard-webhooks-signing.md",
    "week6/app/docs/adr/0011-derived-attempt-ids.md",
    "week6/app/docs/adr/0013-idempotency-keys-in-memory.md",
    "week6/app/docs/postmortems/2026-03-INC-1907-missing-deliveries-after-restart.md",
    "week6/app/docs/postmortems/2026-08-INC-2188-duplicate-deliveries-after-endpoint-change.md",
    "week6/app/docs/runbooks/attempt-lookup.md",
    "week6/app/docs/runbooks/dead-letters.md",
    "week6/app/docs/runbooks/endpoint-changes.md",
    "week6/app/docs/runbooks/log-collection.md",
    "week6/app/docs/runbooks/worker-restart.md",
]

FALL2026_TRANSCRIPTS = [
    ("9-24-26-transcript.txt", "https://themodernsoftware.dev/materials/9-24-26-transcript.txt"),
    ("9-29-26-transcript.txt", "https://themodernsoftware.dev/materials/9-29-26-transcript.txt"),
    ("10-1-26-transcript.txt", "https://themodernsoftware.dev/materials/10-1-26-transcript.txt"),
]

FALL2025_FILES = [
    "README.md",
    "week1/README.md",
    "week2/README.md",
    "week3/README.md",
    "week4/README.md",
    "week5/README.md",
    "week6/README.md",
    "week7/README.md",
    "week8/README.md",
]


def gh_json(endpoint: str) -> dict | list | None:
    res = subprocess.run(
        ["gh", "api", endpoint],
        capture_output=True,
        text=True,
        check=False,
    )
    if res.returncode != 0:
        return None
    return json.loads(res.stdout)


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def fetch_branch_files(branch: str, paths: list[str], dest_dir: Path) -> list[dict]:
    records = []
    commit_info = gh_json(f"repos/{UPSTREAM_REPO}/commits/{branch}")
    commit_sha = commit_info.get("sha", "unknown") if isinstance(commit_info, dict) else "unknown"
    for rel in paths:
        payload = gh_json(f"repos/{UPSTREAM_REPO}/contents/{rel}?ref={branch}")
        if not isinstance(payload, dict) or "content" not in payload:
            continue
        raw_bytes = base64.b64decode(payload["content"])
        out_path = dest_dir / rel
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_bytes(raw_bytes)
        records.append({
            "local_path": str(out_path.relative_to(ROOT)),
            "source_url": f"https://github.com/{UPSTREAM_REPO}/blob/{commit_sha}/{rel}",
            "upstream_repo": UPSTREAM_REPO,
            "branch": branch,
            "commit_sha": commit_sha,
            "sha256": sha256_bytes(raw_bytes),
            "bytes": len(raw_bytes),
            "inspection_scope": "complete_source_read",
        })
    return records


def fetch_transcripts(dest_dir: Path) -> list[dict]:
    records = []
    dest_dir.mkdir(parents=True, exist_ok=True)
    for filename, url in FALL2026_TRANSCRIPTS:
        res = subprocess.run(
            ["curl", "-fsSL", url],
            capture_output=True,
            check=False,
        )
        if res.returncode != 0 or not res.stdout:
            continue
        out_path = dest_dir / filename
        out_path.write_bytes(res.stdout)
        records.append({
            "local_path": str(out_path.relative_to(ROOT)),
            "source_url": url,
            "sha256": sha256_bytes(res.stdout),
            "bytes": len(res.stdout),
            "inspection_scope": "complete_source_read",
        })
    return records


def main() -> int:
    all_records = []
    print("Fetching Fall 2026 assignments (master)...")
    all_records.extend(fetch_branch_files("master", FALL2026_FILES, RAW / "assignments" / "fall2026"))
    print("Fetching Fall 2025 assignments (fall2025)...")
    all_records.extend(fetch_branch_files("fall2025", FALL2025_FILES, RAW / "assignments" / "fall2025"))
    print("Fetching Fall 2026 public lecture transcripts (themodernsoftware.dev)...")
    all_records.extend(fetch_transcripts(RAW / "transcripts"))

    # Also hash any locally curated syllabus/reading reference files if present
    for subdir in ["syllabus", "readings"]:
        d = RAW / subdir
        if not d.exists():
            continue
        for p in sorted(d.rglob("*")):
            if p.is_file():
                b = p.read_bytes()
                all_records.append({
                    "local_path": str(p.relative_to(ROOT)),
                    "source_url": "https://themodernsoftware.dev/",
                    "sha256": sha256_bytes(b),
                    "bytes": len(b),
                    "inspection_scope": "selected_sections_read",
                })

    manifest = {
        "course": "Stanford CS146S: The Modern Software Developer",
        "site_url": "https://themodernsoftware.dev/",
        "assignments_repo": f"https://github.com/{UPSTREAM_REPO}",
        "harvested_at_utc": datetime.now(timezone.utc).isoformat(),
        "total_pinned_files": len(all_records),
        "files": all_records,
    }
    manifest_path = RAW / "source-manifest.json"
    manifest_path.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    print(f"Pinned {len(all_records)} source files -> {manifest_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
