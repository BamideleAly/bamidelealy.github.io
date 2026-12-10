#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Bamidele Aly
# SPDX-License-Identifier: MIT
"""Audit generated PDFs for structure and veraPDF PDF/UA/PDF/A targets."""

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PDF_DIR = ROOT / "assets" / "pdfs"
REPORT = ROOT / "docs" / "PDF_UA_AUDIT.json"


def structural_status(path: Path) -> dict[str, object]:
    """Inspect PDF container header, structure tree, language, and XMP fields."""
    data = path.read_bytes()
    first_line = data.splitlines()[0].decode("ascii", errors="replace") if data else ""
    has_xmp_title = b"<dc:title>" in data and b"</dc:title>" in data
    has_xmp_creator = b"<dc:creator>" in data and b"Bamidele Aly" in data
    return {
        "file": path.relative_to(ROOT).as_posix(),
        "bytes": len(data),
        "pdf_header": first_line,
        "is_pdf_2": first_line.startswith("%PDF-2."),
        "has_structure_tree": b"/StructTreeRoot" in data,
        "has_lang": b"/Lang" in data,
        "has_title": b"/Title" in data or has_xmp_title,
        "has_author": b"/Author" in data or has_xmp_creator,
    }


def _failed_rule_summaries(details: dict[str, object]) -> list[dict[str, object]]:
    raw_rules = details.get("ruleSummaries", [])
    if not isinstance(raw_rules, list):
        return []
    return [
        {
            "specification": item.get("specification", ""),
            "clause": item.get("clause", ""),
            "test_number": item.get("testNumber", ""),
            "failed_checks": item.get("failedChecks", 0),
            "description": item.get("description", ""),
        }
        for item in raw_rules
        if isinstance(item, dict)
        and (item.get("ruleStatus") == "FAILED" or item.get("status") == "failed")
    ]


def verapdf_status(path: Path, verapdf: str, flavour: str) -> dict[str, object]:
    """Run veraPDF against `path` for one profile flavour and summarize results."""
    result = subprocess.run(
        [verapdf, "--format", "json", "--flavour", flavour, str(path)],
        check=False,
        capture_output=True,
        text=True,
    )
    try:
        data = json.loads(result.stdout)
        validation = data["report"]["jobs"][0]["validationResult"][0]
        details = validation.get("details", {})
        return {
            f"verapdf_{flavour}_exit_code": result.returncode,
            f"{flavour}_compliant": bool(
                validation.get("isCompliant", validation.get("compliant"))
            ),
            f"{flavour}_failed_rules": details.get("failedRules", 0),
            f"{flavour}_failed_checks": details.get("failedChecks", 0),
            f"{flavour}_failed_summaries": _failed_rule_summaries(details),
        }
    except (json.JSONDecodeError, KeyError, IndexError, TypeError):
        return {
            f"verapdf_{flavour}_exit_code": result.returncode,
            f"{flavour}_compliant": False,
            f"verapdf_{flavour}_error": result.stderr.strip()[:1000],
        }


def _collect_entries(
    verapdf: str | None, flavours: list[str]
) -> list[dict[str, object]]:
    entries: list[dict[str, object]] = []
    for pdf in sorted(PDF_DIR.glob("*.pdf")):
        entry = structural_status(pdf)
        if verapdf:
            for flavour in flavours:
                entry.update(verapdf_status(pdf, verapdf, flavour))
        entries.append(entry)
    return entries


def _enforce_audit_gates(
    entries: list[dict[str, object]], flavours: list[str], *, strict: bool
) -> None:
    if any(not entry["has_structure_tree"] for entry in entries):
        raise SystemExit("One or more PDFs lack /StructTreeRoot")
    if any(not entry["is_pdf_2"] for entry in entries):
        raise SystemExit("One or more PDFs are not PDF 2.0 containers")
    if strict:
        failures = [
            e
            for e in entries
            for flv in flavours
            if e.get(f"{flv}_compliant") is not True
        ]
        if failures:
            raise SystemExit(
                f"PDF/UA failures: {len(failures)}; see {REPORT.relative_to(ROOT)}"
            )


def main() -> int:
    """Audit committed article PDFs and write docs/PDF_UA_AUDIT.json."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--strict",
        action="store_true",
        help="Fail when selected veraPDF targets report non-compliance.",
    )
    parser.add_argument(
        "--verapdf",
        action="store_true",
        help="Run veraPDF profile checks in addition to structural checks.",
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="Verify PDFs without overwriting docs/PDF_UA_AUDIT.json.",
    )
    parser.add_argument(
        "--flavours", default="ua1,ua2,4f", help="Comma-separated veraPDF flavours."
    )
    args = parser.parse_args()
    verapdf = shutil.which("verapdf") if args.verapdf or args.strict else None
    flavours = [item.strip() for item in args.flavours.split(",") if item.strip()]
    entries = _collect_entries(verapdf, flavours)
    if not args.check:
        REPORT.write_text(
            json.dumps(
                {
                    "verapdf_available": bool(verapdf),
                    "flavours": flavours,
                    "pdfs": entries,
                },
                indent=2,
            )
            + "\n",
            encoding="utf-8",
        )
    _enforce_audit_gates(entries, flavours, strict=args.strict)
    print(f"Audited {len(entries)} PDFs; veraPDF available: {bool(verapdf)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
