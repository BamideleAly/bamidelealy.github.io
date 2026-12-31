#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Bamidele Aly
# SPDX-License-Identifier: MIT
"""Generate a machine-readable site inventory for release reviews."""

from __future__ import annotations

import json
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKIP_PARTS = {
    ".git",
    ".github",
    ".lighthouseci",
    "build",
    "dist",
    "docs",
    "fuzz",
    "node_modules",
    "scripts",
    "tests",
    "tools",
}


class InventoryParser(HTMLParser):
    """Extract language, title, description, canonical link, and counts from HTML."""

    def __init__(self) -> None:
        super().__init__()
        self.title = ""
        self._in_title = False
        self.description = ""
        self.lang = ""
        self.canonical = ""
        self.h1_count = 0
        self.images = 0
        self.reader_content = False
        self.article = False

    def _handle_meta_or_link(self, tag: str, data: dict[str, str]) -> None:
        if tag == "meta" and data.get("name") == "description":
            self.description = data.get("content", "")
        elif tag == "link" and data.get("rel") == "canonical":
            self.canonical = data.get("href", "")

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        data = {key: value or "" for key, value in attrs}
        classes = set(data.get("class", "").split())
        if tag == "html":
            self.lang = data.get("lang", "")
        elif tag == "title":
            self._in_title = True
        self.h1_count += int(tag == "h1")
        self.images += int(tag == "img")
        self.reader_content = self.reader_content or ("reader-content" in classes)
        self.article = self.article or (
            tag == "article" and data.get("role") == "article"
        )
        self._handle_meta_or_link(tag, data)

    def handle_endtag(self, tag: str) -> None:
        if tag == "title":
            self._in_title = False

    def feed(self, data: str) -> None:
        """Feed HTML text while guarding CPython 3.11 _markupbase marked-section assertions."""
        try:
            super().feed(data)
        except AssertionError:
            self.reset()

    def handle_data(self, data: str) -> None:
        if self._in_title:
            self.title += data.strip()


def page_inventory(path: Path) -> dict[str, object]:
    """Summarize metadata for one public HTML page."""
    parser = InventoryParser()
    parser.feed(path.read_text(encoding="utf-8", errors="replace"))
    return {
        "path": path.relative_to(ROOT).as_posix(),
        "lang": parser.lang,
        "title": parser.title,
        "description": parser.description,
        "canonical": parser.canonical,
        "h1_count": parser.h1_count,
        "image_count": parser.images,
        "reader_content": parser.reader_content,
        "article": parser.article,
    }


def main() -> int:
    """Print JSON inventory for all public HTML pages."""
    public_dir = ROOT / "public"
    pages = [
        page_inventory(path)
        for path in sorted(public_dir.rglob("*.html"))
        if not SKIP_PARTS.intersection(path.parts)
    ]
    inventory = {
        "html_pages": len(pages),
        "languages": sorted({str(page["lang"]) for page in pages if page["lang"]}),
        "pages": pages,
    }
    print(json.dumps(inventory, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
