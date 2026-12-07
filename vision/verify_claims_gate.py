"""Fail closed unless every vision document and findings ledger entry passes Meaning Review and SHA-256 pinning gates."""

import hashlib
import json
import re
import sys
from pathlib import Path


EXPECTED_REVIEW_STATUS = "draft_awaiting_meaning_review"
REPOSITORY_ROOT = Path(__file__).resolve().parents[1]
FINDINGS_LEDGER = REPOSITORY_ROOT / "papers" / "findings-ledger.json"
VALID_LIMITS = {
    "information",
    "waiting_or_movement",
    "feedback_or_delay",
    "sample_support",
    "boundary_constraint",
    "incentive_or_proxy_gap",
}
VALID_LENSES = {"academia", "industrial_lab", "industry"}


def _unique_json_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate JSON object key {key!r}")
        result[key] = value
    return result


def violations(document: Path) -> list[str]:
    header = "\n".join(document.read_text(encoding="utf-8").splitlines()[:12])
    review_statuses = re.findall(r"(?m)^review_status:\s*(.*?)\s*$", header)
    claims_flags = re.findall(r"(?m)^claims_allowed:\s*(.*?)\s*$", header)
    errors = []

    normalized_statuses = [value.strip().strip("\"'") for value in review_statuses]
    if normalized_statuses != [EXPECTED_REVIEW_STATUS]:
        errors.append(
            f"expected one review_status={EXPECTED_REVIEW_STATUS!r}, "
            f"found {normalized_statuses!r}"
        )
    normalized_claims = [value.strip().lower() for value in claims_flags]
    if normalized_claims != ["false"]:
        errors.append(f"expected one claims_allowed=false, found {normalized_claims!r}")
    return errors


def findings_ledger_violations(ledger: Path) -> list[str]:
    try:
        data = json.loads(
            ledger.read_text(encoding="utf-8"), object_pairs_hook=_unique_json_object
        )
    except (OSError, ValueError) as exc:
        return [f"cannot read valid unambiguous JSON: {exc}"]
    if not isinstance(data, dict):
        return ["expected a JSON object"]

    errors = []
    if data.get("review_status") != EXPECTED_REVIEW_STATUS:
        errors.append(
            f"expected review_status={EXPECTED_REVIEW_STATUS!r}, "
            f"found {data.get('review_status')!r}"
        )
    if data.get("claims_allowed") is not False:
        errors.append(f"expected claims_allowed=false, found {data.get('claims_allowed')!r}")
    papers = data.get("papers")
    if not isinstance(papers, list) or not papers:
        return errors + ["expected a non-empty papers list"]

    seen_ids = set()
    for idx, entry in enumerate(papers):
        pid = entry.get("paper_id", f"index-{idx}")
        if pid in seen_ids:
            errors.append(f"duplicate paper_id {pid!r}")
        seen_ids.add(pid)
        if entry.get("fundamental_limit") not in VALID_LIMITS:
            errors.append(f"{pid}: invalid fundamental_limit {entry.get('fundamental_limit')!r}")
        if entry.get("institution_type") not in VALID_LENSES:
            errors.append(f"{pid}: invalid institution_type {entry.get('institution_type')!r}")
        src_rel = entry.get("source_path")
        expected_sha = entry.get("source_sha256")
        if not src_rel or not expected_sha:
            errors.append(f"{pid}: missing source_path or source_sha256")
            continue
        src_path = REPOSITORY_ROOT / src_rel
        if not src_path.is_file():
            errors.append(f"{pid}: source_path does not exist: {src_rel}")
            continue
        actual_sha = hashlib.sha256(src_path.read_bytes()).hexdigest()
        if actual_sha != expected_sha:
            errors.append(
                f"{pid}: SHA-256 mismatch for {src_rel} (expected {expected_sha[:12]}, got {actual_sha[:12]})"
            )
    return errors


def main() -> int:
    documents = sorted(Path(__file__).parent.glob("*.md")) + [
        REPOSITORY_ROOT / "papers" / "CATALOG.md"
    ]
    documents = [d for d in documents if d.exists()]
    if not documents:
        print("No vision Markdown documents found.", file=sys.stderr)
        return 1

    failures = 0
    for document in documents:
        errors = violations(document)
        if errors:
            failures += 1
            print(f"FAIL {document}: {'; '.join(errors)}", file=sys.stderr)

    ledger_errors = findings_ledger_violations(FINDINGS_LEDGER)
    if ledger_errors:
        failures += 1
        print(f"FAIL {FINDINGS_LEDGER}: {'; '.join(ledger_errors)}", file=sys.stderr)

    if failures:
        print(f"{failures} document or ledger entries violate the draft/SHA-256 gate.", file=sys.stderr)
        return 1

    paper_count = len(json.loads(FINDINGS_LEDGER.read_text(encoding="utf-8"))["papers"])
    print(
        f"OK: verified {paper_count} SHA-256 pinned papers in findings-ledger.json and "
        f"all {len(documents)} Markdown docs set review_status={EXPECTED_REVIEW_STATUS} and claims_allowed=false"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
