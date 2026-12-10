#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Bamidele Aly
# SPDX-License-Identifier: MIT
"""Sync shared and locale-specific brand keys from brand.toml into content/**/*.md."""

from __future__ import annotations

import json
import sys
import tomllib
from pathlib import Path

MARKER = "# --- brand keys (scripts/brand_sync.py) ---"


def split_front_matter(text: str) -> tuple[list[str], str] | None:
    """Split Markdown text into front-matter lines above MARKER and body."""
    if not text.startswith("---\n"):
        return None
    end = text.find("\n---\n", 4)
    if end == -1:
        return None
    lines = text[4:end].split("\n")
    if MARKER in lines:
        lines = lines[: lines.index(MARKER)]
    return lines, text[end + 5 :]


def page_keys(lines: list[str]) -> set[str]:
    """Return front-matter keys defined above MARKER."""
    keys: set[str] = set()
    for line in lines:
        key, sep, _ = line.partition(":")
        if sep and key and not key.startswith((" ", "#")):
            keys.add(key.strip())
    return keys


def locale_for_page(page: Path, root: Path) -> str:
    """Resolve page locale ('en', 'fr', or 'de') from its path under root."""
    parts = page.relative_to(root).parts
    if parts and parts[0] in ("fr", "de"):
        return parts[0]
    return "en"


def render_page(lines: list[str], body: str, brand: dict[str, str]) -> str:
    """Render front matter with synced brand keys appended below MARKER."""
    own = page_keys(lines)
    block = [MARKER] + [
        f"{key}: {json.dumps(value, ensure_ascii=False)}"
        for key, value in brand.items()
        if key not in own
    ]
    return "---\n" + "\n".join(lines + block) + "\n---\n" + body


def load_brand_tables(path: Path) -> dict[str, dict[str, str]]:
    """Load [common], [en], [fr], [de] string tables from brand.toml."""
    raw = tomllib.loads(path.read_text(encoding="utf-8"))
    common = raw.get("common", {})
    if not isinstance(common, dict):
        raise TypeError("[common] in brand.toml must be a table")
    tables: dict[str, dict[str, str]] = {}
    for locale in ("en", "fr", "de"):
        sec = raw.get(locale, {})
        if not isinstance(sec, dict):
            raise TypeError(f"[{locale}] in brand.toml must be a table")
        merged = {**common, **sec}
        bad = [k for k, v in merged.items() if not isinstance(v, str)]
        if bad:
            raise ValueError(f"non-string brand keys in [{locale}]: {', '.join(bad)}")
        tables[locale] = {k: str(v) for k, v in merged.items()}
    return tables


def sync_pages(
    tables: dict[str, dict[str, str]], root: Path, check: bool
) -> list[Path]:
    """Sync brand keys across all Markdown files under root."""
    stale: list[Path] = []
    for page in sorted(root.rglob("*.md")):
        text = page.read_text(encoding="utf-8")
        parts = split_front_matter(text)
        if parts is None:
            continue
        locale = locale_for_page(page, root)
        updated = render_page(parts[0], parts[1], tables[locale])
        if updated != text:
            stale.append(page)
            if not check:
                page.write_text(updated, encoding="utf-8")
    return stale


def main(argv: list[str] | None = None) -> int:
    """CLI entrypoint for brand_sync.py."""
    args = argv if argv is not None else sys.argv[1:]
    if len(args) < 2:
        print("Usage: brand_sync.py BRAND.toml CONTENT_DIR [--check]", file=sys.stderr)
        return 2
    tables = load_brand_tables(Path(args[0]))
    check = "--check" in args[2:]
    stale = sync_pages(tables, Path(args[1]), check)
    if check and stale:
        for page in stale:
            print(f"brand keys out of date: {page}", file=sys.stderr)
        print("run: make brand", file=sys.stderr)
        return 1
    verb = "verified" if check else "updated"
    print(f"brand_sync: {verb} ({len(stale)} changed)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
