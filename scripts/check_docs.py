#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Bamidele Aly
# SPDX-License-Identifier: MIT
"""Validate README template conformance, version parity, PR template, and workflows."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PROJECT = "bamidelealy.github.io"
EXPECTED_HEADINGS = [
    "Contents",
    "Install",
    "Requirements",
    "Quick Start",
    f"The {PROJECT} ecosystem",
    "Capabilities at a glance",
    "Ecosystem comparison",
    "Benchmarks",
    "Features",
    "Configuration",
    "Examples",
    f"When not to use {PROJECT}",
    "Development",
    "Security",
    "Documentation",
    "Stability guarantees",
    "License",
]
REQUIRED_README_SNIPPETS = (
    "<!-- SPDX-License-" + "Identifier: MIT -->",
    '<p align="center">',
    f'<h1 align="center">{PROJECT}</h1>',
    "ossf-scorecard",
)
PR_TEMPLATE_SNIPPETS = (
    "## Highlights ⭐️",
    "## What's Changed",
    "## Validation",
    "## Checksums",
    "**Full Changelog**:",
)
SECURITY_TXT_FIELDS = (
    "Contact:",
    "Expires:",
    "Preferred-Languages:",
    "Canonical:",
    "Policy:",
)
HEADING_RE = re.compile(r"^## (.+?)\s*$", re.MULTILINE)
TOKEN_RE = re.compile(r"\{\{[A-Z0-9_]+\}\}")
GH_TITLE_RE = re.compile(r"gh release view[^`\n]*--json[^`\n]*\btitle\b")
USES_RE = re.compile(r"^\s*-?\s*uses:\s*([^\s#]+)", re.MULTILINE)
SHA_PIN_RE = re.compile(r"^[^@]+@[0-9a-f]{40}$")


def _read(rel: str) -> str:
    return (ROOT / rel).read_text(encoding="utf-8")


def readme_errors() -> list[str]:
    """Ensure README.md matches README-TEMPLATE.md heading order and tokens."""
    readme = _read("README.md")
    actual = HEADING_RE.findall(readme)
    errors = []
    if actual != EXPECTED_HEADINGS:
        errors.append(
            f"README.md headings {actual} differ from template {EXPECTED_HEADINGS}"
        )
    errors.extend(
        f"README.md: unresolved token {tok}"
        for tok in sorted(set(TOKEN_RE.findall(readme)))
    )
    errors.extend(
        f"README.md: missing {snip}"
        for snip in REQUIRED_README_SNIPPETS
        if snip not in readme
    )
    return errors


def version_errors() -> list[str]:
    """Ensure VERSION, package.json, package-lock.json, CITATION.cff, and CHANGELOG agree."""
    pkg = json.loads(_read("package.json"))
    lock = json.loads(_read("package-lock.json"))
    citation_match = re.search(r"(?m)^version:\s*(\S+)", _read("CITATION.cff"))
    changelog_match = re.search(r"(?m)^## \[(\d+\.\d+\.\d+)\]", _read("CHANGELOG.md"))
    found = {
        "VERSION": _read("VERSION").strip(),
        "package.json": pkg.get("version"),
        "package-lock.json": lock.get("version"),
        "package-lock.root": lock.get("packages", {}).get("", {}).get("version"),
        "CITATION.cff": citation_match.group(1) if citation_match else None,
        "CHANGELOG.md": changelog_match.group(1) if changelog_match else None,
    }
    if len(set(found.values())) != 1:
        return [f"version carriers disagree: {found}"]
    return []


def pr_template_errors() -> list[str]:
    """Ensure .github/pull_request_template.md matches PR-TEMPLATE.md."""
    pr_path = ROOT / ".github" / "pull_request_template.md"
    if not pr_path.is_file():
        return [".github/pull_request_template.md is missing"]
    text = pr_path.read_text(encoding="utf-8")
    canonical = Path.home() / "Code" / "PR-TEMPLATE.md"
    if canonical.is_file() and text != canonical.read_text(encoding="utf-8"):
        return [".github/pull_request_template.md differs from ~/Code/PR-TEMPLATE.md"]
    return [
        f"PR template missing {snip}"
        for snip in PR_TEMPLATE_SNIPPETS
        if snip not in text
    ]


def markdown_hygiene_errors() -> list[str]:
    """Reject em dashes and invalid gh --json title fields across Markdown docs."""
    errors = []
    md_files = sorted(ROOT.glob("*.md")) + sorted((ROOT / "docs").rglob("*.md"))
    for path in md_files:
        rel = path.relative_to(ROOT).as_posix()
        for lineno, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            if "\u2014" in line:
                errors.append(f"{rel}:{lineno}: em dash (U+2014) is prohibited")
            if GH_TITLE_RE.search(line):
                errors.append(
                    f"{rel}:{lineno}: gh release view has no `title` field; use `name`"
                )
    return errors


def security_txt_errors() -> list[str]:
    """Ensure root security.txt and .well-known/security.txt match RFC 9116."""
    root_sec = ROOT / "security.txt"
    well_known = ROOT / ".well-known" / "security.txt"
    if not root_sec.is_file() or not well_known.is_file():
        return ["security.txt or .well-known/security.txt is missing"]
    text = well_known.read_text(encoding="utf-8")
    errors = []
    if root_sec.read_text(encoding="utf-8") != text:
        errors.append("security.txt differs from .well-known/security.txt")
    errors.extend(
        f"security.txt missing {field}"
        for field in SECURITY_TXT_FIELDS
        if field not in text
    )
    return errors


def workflow_pin_errors() -> list[str]:
    """Ensure every GitHub Action in .github/workflows is pinned by 40-char commit SHA."""
    errors = []
    for path in sorted((ROOT / ".github" / "workflows").glob("*.yml")):
        rel = path.relative_to(ROOT).as_posix()
        for target in USES_RE.findall(path.read_text(encoding="utf-8")):
            if not target.startswith("./") and not SHA_PIN_RE.match(target):
                errors.append(f"{rel}: unpinned action reference {target}")
    return errors


def main() -> int:
    """Run all repository documentation and hygiene checks."""
    checks = (
        readme_errors,
        version_errors,
        pr_template_errors,
        markdown_hygiene_errors,
        security_txt_errors,
        workflow_pin_errors,
    )
    errors = [err for check in checks for err in check()]
    for err in errors:
        print(err)
    if not errors:
        print("docs: consistent")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
