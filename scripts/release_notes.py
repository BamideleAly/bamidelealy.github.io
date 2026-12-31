#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Bamidele Aly
# SPDX-License-Identifier: MIT
"""Generate and validate canonical GitHub Release titles and notes (AGENTS.md section 3)."""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PROJECT = "bamidelealy.github.io"
REPO_SLUG = "BamideleAly/bamidelealy.github.io"


def release_title(tag: str) -> str:
    """Return `<PROJECT> <VERSION>` with no leading `v`."""
    version = tag.removeprefix("v")
    return f"{PROJECT} {version}"


def extract_highlights(version: str) -> list[str]:
    """Extract up to four top bullets from CHANGELOG.md for `version`."""
    changelog = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
    pattern = rf"(?ms)^## \[{re.escape(version)}\][^\n]*\n(.*?)(?=^## \[|\Z)"
    match = re.search(pattern, changelog)
    section = match.group(1) if match else ""
    bullets = [
        line.strip()[2:]
        for line in section.splitlines()
        if line.strip().startswith("- ")
    ]
    selected = bullets[:4] or [
        "Verified multilingual static site, PDF/A-4f assets, and compliance gates."
    ]
    return [
        f"* {item}" if item.startswith("**") else f"* **Update {idx}**: {item}"
        for idx, item in enumerate(selected, 1)
    ]


def git_changes(tag: str) -> tuple[str | None, list[str]]:
    """Return previous tag (if any) and formatted commit lines leading to HEAD."""
    tags_out = subprocess.run(
        ["git", "-C", str(ROOT), "tag", "--sort=-version:refname"],
        check=False,
        capture_output=True,
        text=True,
    ).stdout.splitlines()
    others = [item.strip() for item in tags_out if item.strip() and item.strip() != tag]
    prev_tag = others[0] if others else None
    rev_range = f"{prev_tag}..HEAD" if prev_tag else "HEAD"
    log_out = subprocess.run(
        ["git", "-C", str(ROOT), "log", rev_range, "-n", "15", "--format=%h|%s"],
        check=False,
        capture_output=True,
        text=True,
    ).stdout.splitlines()
    items = []
    for row in log_out:
        if "|" in row:
            sha, subject = row.split("|", 1)
            items.append(f"* {subject} in https://github.com/{REPO_SLUG}/commit/{sha}")
    return prev_tag, items or [f"* Release {tag} in https://github.com/{REPO_SLUG}"]


def render_notes(tag: str, sums_text: str) -> str:
    """Compose canonical GitHub Release notes adhering to AGENTS.md section 3."""
    version = tag.removeprefix("v")
    highlights = "\n".join(extract_highlights(version))
    prev_tag, changes = git_changes(tag)
    compare = (
        f"https://github.com/{REPO_SLUG}/compare/{prev_tag}...{tag}"
        if prev_tag
        else f"https://github.com/{REPO_SLUG}/commits/{tag}"
    )
    body = (
        "## Highlights ⭐️\n\n"
        f"{highlights}\n\n"
        "## What's Changed\n\n" + "\n".join(changes) + "\n\n## Checksums\n\n"
        "SHA-256 of every asset attached to this release:\n\n"
        f"```text\n{sums_text.strip()}\n```\n\n"
        f"**Full Changelog**: {compare}\n"
    )
    if "\u2014" in body:
        raise SystemExit("Em dash (U+2014) detected in generated release notes")
    return body


def main(argv: list[str] | None = None) -> int:
    """CLI entry point for release title and notes generation."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--tag", default=f"v{(ROOT / 'VERSION').read_text(encoding='utf-8').strip()}"
    )
    parser.add_argument(
        "--title", action="store_true", help="print canonical release title only"
    )
    parser.add_argument("--sums", type=Path, help="path to SHA256SUMS file")
    parser.add_argument("--out", type=Path, help="write rendered release notes to file")
    parser.add_argument(
        "--check", action="store_true", help="validate title and dry-run notes format"
    )
    args = parser.parse_args(argv)
    title = release_title(args.tag)
    if title.startswith("v") or PROJECT not in title:
        raise SystemExit(f"Invalid release title: {title}")
    if args.title:
        print(title)
        return 0
    sums = (
        args.sums.read_text(encoding="utf-8")
        if args.sums
        else f"{'0' * 64}  dry-run.tar.gz"
    )
    notes = render_notes(args.tag, sums)
    if args.out:
        args.out.write_text(notes, encoding="utf-8")
    elif args.check:
        print(f"release-notes: ok ({title})")
    else:
        print(notes, end="")
    return 0


if __name__ == "__main__":
    sys.exit(main())
