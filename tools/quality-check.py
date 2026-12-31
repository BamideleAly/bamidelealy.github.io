#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Bamidele Aly
# SPDX-License-Identifier: MIT
"""Static quality checks for bamidelealy.github.io (SSG 0.0.77 + Atlas output in public/)."""

from __future__ import annotations

import json
import re
import sys
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlparse

from quality_media import (
    check_article_assets,
    check_contrast_tokens,
    check_print_styles,
    check_report_images,
    contrast_ratio,
    expected_report_dimensions,
    fail,
    jpeg_dimensions,
    webp_dimensions,
)

ROOT = Path(__file__).resolve().parents[1]
PUBLIC_DIR = ROOT / "public"

__all__ = [
    "PageParser",
    "contrast_ratio",
    "expected_report_dimensions",
    "jpeg_dimensions",
    "local_target",
    "main",
    "public_html_pages",
    "webp_dimensions",
]

EXPECTED_HREFLANG = {"en-GB", "fr-FR", "de-DE", "x-default"}
NOINDEX_RELS = {
    "404.html",
    "fr/404.html",
    "de/404.html",
    "thanks/index.html",
    "fr/merci/index.html",
    "de/danke/index.html",
}
TRUST_URLS = (
    "/accessibility/",
    "/privacy/",
    "/fr/accessibilite/",
    "/fr/confidentialite/",
    "/de/barrierefreiheit/",
    "/de/datenschutz/",
)
FOOTER_GOVERNANCE = {
    "en": {"/accessibility/", "/privacy/"},
    "fr": {"/fr/accessibilite/", "/fr/confidentialite/"},
    "de": {"/de/barrierefreiheit/", "/de/datenschutz/"},
}
FORBIDDEN_SITEMAP_FRAGMENTS = (
    "/404",
    "/thanks/",
    "/fr/merci/",
    "/de/danke/",
    ".html",
)


class PageParser(HTMLParser):
    """Collect structural, accessibility, and navigation metadata from one HTML page."""

    def __init__(self) -> None:
        super().__init__()
        self.lang: str | None = None
        self.refs: list[tuple[str, str, str]] = []
        self.meta_description = 0
        self.viewport = 0
        self.csp = 0
        self.canonical: list[str] = []
        self.alternates: list[tuple[str, str]] = []
        self.images: list[dict[str, str]] = []
        self.summaries = 0
        self.nav_links: list[dict[str, str]] = []
        self.footer_links: list[dict[str, str]] = []
        self.main_count = 0
        self.reader_content = 0
        self.language_switchers = 0
        self._in_footer = False

    def _record_meta_or_link(self, tag: str, data: dict[str, str]) -> None:
        if tag == "meta":
            name = data.get("name", "")
            self.meta_description += int(name == "description")
            self.viewport += int(name == "viewport")
            self.csp += int(
                data.get("http-equiv", "").lower() == "content-security-policy"
            )
        elif tag == "link":
            rel = data.get("rel", "")
            if rel == "canonical":
                self.canonical.append(data.get("href", ""))
            elif rel == "alternate" and data.get("hreflang"):
                self.alternates.append((data["hreflang"], data.get("href", "")))

    def _record_landmarks(
        self, tag: str, data: dict[str, str], classes: set[str]
    ) -> None:
        self.main_count += int(tag == "main")
        is_reader_container = tag == "main" or (
            tag == "article" and data.get("role") == "article"
        )
        self.reader_content += int(is_reader_container and "reader-content" in classes)
        if tag == "footer" and "site-footer" in classes:
            self._in_footer = True
        elif tag == "a":
            if "nav-link" in classes:
                self.nav_links.append(data)
            if self._in_footer:
                self.footer_links.append(data)

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        data = {key: value or "" for key, value in attrs}
        classes = set(data.get("class", "").split())
        if tag == "html":
            self.lang = data.get("lang")
        elif tag == "img":
            self.images.append(data)
        elif tag == "summary":
            self.summaries += 1
        self.language_switchers += int(
            ("ap-lang" in classes or "lang-switch" in classes)
            and "data-lang-switch" in data
        )
        self._record_meta_or_link(tag, data)
        self._record_landmarks(tag, data, classes)
        self.refs.extend(
            (tag, attr, data[attr])
            for attr in ("href", "src", "action")
            if attr in data
        )

    def handle_startendtag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        self.handle_starttag(tag, attrs)

    def handle_endtag(self, tag: str) -> None:
        if tag == "footer":
            self._in_footer = False

    def feed(self, data: str) -> None:
        """Feed HTML text while guarding CPython 3.11 _markupbase marked-section assertions."""
        try:
            super().feed(data)
        except AssertionError:
            self.reset()


def public_html_pages() -> list[Path]:
    """Return compiled HTML files belonging to public/."""
    return sorted(PUBLIC_DIR.rglob("*.html"))


def local_target(page: Path, ref: str) -> Path | None:
    """Resolve a local HTML reference to a filesystem Path inside public/."""
    if ref.startswith(("http://", "https://", "mailto:", "tel:", "data:", "#", "//")):
        return None
    path = unquote(urlparse(ref).path)
    if not path:
        return None
    base = PUBLIC_DIR if PUBLIC_DIR in page.parents or page == PUBLIC_DIR else ROOT
    target = base / path.lstrip("/") if path.startswith("/") else page.parent / path
    return target / "index.html" if path.endswith("/") else target


def check_structured_files() -> None:
    """Ensure JSON and XML discovery files in public/ parse cleanly."""
    for rel in ("search-index.json", "manifest.json", "feed.json", "sbom.cdx.json"):
        json.loads((PUBLIC_DIR / rel).read_text(encoding="utf-8"))
    for rel in ("sitemap.xml", "atom.xml", "rss.xml", "fr/rss.xml", "de/rss.xml"):
        ET.parse(PUBLIC_DIR / rel)


def _check_page_head_and_landmarks(page: Path, text: str, parser: PageParser) -> None:
    rel = page.relative_to(PUBLIC_DIR).as_posix()
    is_404 = page.name == "404.html"
    is_noindex = rel in NOINDEX_RELS
    expected_canonical = 0 if is_404 else 1
    has_maker_credit = any(
        urlparse(ref).hostname == "sebastienrousseau.com" for _, _, ref in parser.refs
    )
    checks = (
        (bool(parser.lang), f"{rel} missing html lang"),
        ("<title>" in text, f"{rel} missing title"),
        (has_maker_credit, f"{rel} missing maker footer credit"),
        (
            len(parser.canonical) == expected_canonical,
            f"{rel} has {len(parser.canonical)} canonical links",
        ),
        (
            parser.meta_description == 1,
            f"{rel} has {parser.meta_description} descriptions",
        ),
        (parser.viewport == 1, f"{rel} has {parser.viewport} viewport tags"),
        (parser.csp == 1, f"{rel} has {parser.csp} CSP tags"),
        (parser.main_count == 1, f"{rel} has {parser.main_count} main elements"),
        (parser.reader_content >= 1, f"{rel} missing reader-content hook"),
    )
    for ok, msg in checks:
        if not ok:
            fail(msg)
    if len(re.findall(r"<h1\b", text, re.IGNORECASE)) != 1:
        fail(f"{rel} does not have exactly 1 h1 element")
    alt_langs = {lang for lang, _ in parser.alternates}
    if not is_noindex and not (EXPECTED_HREFLANG <= alt_langs):
        fail(f"{rel} missing hreflang set")


def _check_page_nav_and_footer(page: Path, text: str, parser: PageParser) -> None:
    rel_path = page.relative_to(PUBLIC_DIR)
    rel = rel_path.as_posix()
    is_404 = page.name == "404.html"
    if parser.nav_links:
        if 'id="navToggle"' not in text:
            fail(f"{rel} navigation toggle missing navToggle id")
        if parser.language_switchers != 1:
            fail(f"{rel} has {parser.language_switchers} language switchers")
    if not is_404:
        locale = rel_path.parts[0] if rel_path.parts[0] in ("fr", "de") else "en"
        footer_hrefs = {link.get("href", "") for link in parser.footer_links}
        if not (FOOTER_GOVERNANCE[locale] <= footer_hrefs):
            fail(f"{rel} missing governance footer links")


def _check_page_media_and_controls(page: Path, text: str, parser: PageParser) -> None:
    rel = page.relative_to(PUBLIC_DIR).as_posix()
    for image in parser.images:
        if "alt" not in image or not image.get("width") or not image.get("height"):
            fail(f"{rel} image missing alt or dimensions: {image.get('src', '')}")
    for attrs, body in re.findall(
        r"<button\b([^>]*)>(.*?)</button>", text, re.IGNORECASE | re.DOTALL
    ):
        named = re.search(
            r"\b(aria-label|aria-labelledby|title)\s*=", attrs, re.IGNORECASE
        )
        visible = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", body)).strip()
        if not named and not visible:
            fail(f"{rel} button missing accessible name")
    if "<details" in text and parser.summaries != len(
        re.findall(r"<details\b", text, re.IGNORECASE)
    ):
        fail(f"{rel} details element missing summary")


def _check_page_refs(page: Path, parser: PageParser) -> None:
    rel = page.relative_to(PUBLIC_DIR).as_posix()
    for _, _, ref in parser.refs:
        target = local_target(page, ref)
        if target and not target.exists():
            fail(f"{rel} broken local ref {ref} -> {target.relative_to(ROOT)}")


def check_html_pages() -> None:
    """Validate structure, accessibility, navigation, and references on every HTML page."""
    pages = public_html_pages()
    if len(pages) != 66:
        fail(f"expected 66 compiled HTML pages in public/, found {len(pages)}")
    for page in pages:
        text = page.read_text(encoding="utf-8", errors="replace")
        parser = PageParser()
        parser.feed(text)
        _check_page_head_and_landmarks(page, text, parser)
        _check_page_nav_and_footer(page, text, parser)
        _check_page_media_and_controls(page, text, parser)
        _check_page_refs(page, parser)


def _check_sitemap_index() -> None:
    sitemap = ET.parse(PUBLIC_DIR / "sitemap.xml")
    ns = {"sm": "http://www.sitemaps.org/schemas/sitemap/0.9"}
    urls = {loc.text for loc in sitemap.findall(".//sm:loc", ns) if loc.text}
    expected_urls = {f"https://bamidelealy.com{path}" for path in TRUST_URLS}
    if not (expected_urls <= urls):
        fail("sitemap.xml missing localized trust pages")
    for url in urls:
        if any(frag in url for frag in FORBIDDEN_SITEMAP_FRAGMENTS):
            fail(f"sitemap.xml contains noindex or legacy URL: {url}")


def _check_search_index() -> None:
    search_file = PUBLIC_DIR / "search-index.json"
    raw = json.loads(search_file.read_text(encoding="utf-8"))
    entries = raw.get("entries", []) if isinstance(raw, dict) else raw
    indexed_urls = {str(entry.get("url", "")) for entry in entries}
    for entry_url in sorted(indexed_urls):
        target = local_target(search_file, entry_url)
        if target and not target.exists():
            fail(f"search-index.json broken target {entry_url}")
    if not (set(TRUST_URLS) <= indexed_urls):
        fail("search-index.json missing one or more localized trust pages")


def check_discovery_indexes() -> None:
    """Ensure sitemap.xml and search-index.json cover trust pages and omit noindex routes."""
    _check_sitemap_index()
    _check_search_index()


def check_documentation() -> None:
    """Confirm README.md, llms.txt, and ai.txt accurately list page counts and trust pages."""
    public_count = len(public_html_pages())
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    if f"{public_count} HTML pages" not in readme:
        fail(
            f"README.md does not report current public HTML page count: {public_count}"
        )
    for path in TRUST_URLS:
        if path not in readme:
            fail(f"README.md missing {path}")
    for rel in ("llms.txt", "ai.txt"):
        text = (PUBLIC_DIR / rel).read_text(encoding="utf-8")
        for url in (
            "https://bamidelealy.com/accessibility/",
            "https://bamidelealy.com/privacy/",
        ):
            if url not in text:
                fail(f"{rel} missing {url}")


def check_conference_sources() -> None:
    """Validate structured JSON conference-report definitions."""
    source_dir = ROOT / "data" / "conference-reports"
    required_files = (
        "commercialising-quantum-global-2026.json",
        "commercialising-quantum-global-2026-day-1.json",
        "commercialising-quantum-global-2026-day-2.json",
    )
    required_keys = (
        "slug",
        "title",
        "description",
        "canonical_path",
        "sessions",
        "chapters",
        "faqs",
    )
    for filename in required_files:
        path = source_dir / filename
        if not path.exists():
            fail(f"missing structured conference source {path.relative_to(ROOT)}")
        data = json.loads(path.read_text(encoding="utf-8"))
        for key in required_keys:
            if not data.get(key):
                fail(f"{path.relative_to(ROOT)} missing {key}")


def main() -> int:
    """Run all static quality gates."""
    for check in (
        check_structured_files,
        check_contrast_tokens,
        check_html_pages,
        check_report_images,
        check_print_styles,
        check_article_assets,
        check_discovery_indexes,
        check_documentation,
        check_conference_sources,
    ):
        check()
    print("Static quality checks passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
