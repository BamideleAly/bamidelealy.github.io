#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Bamidele Aly
# SPDX-License-Identifier: MIT
"""Build a conference report page from structured JSON content."""

from __future__ import annotations

import argparse
import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def esc(value: object) -> str:
    """HTML-escape a value including quotes."""
    return html.escape(str(value), quote=True)


def _render_blocks(data: dict[str, object]) -> tuple[str, str, str]:
    raw_sessions = data.get("sessions", [])
    raw_chapters = data.get("chapters", [])
    raw_faqs = data.get("faqs", [])
    assert (
        isinstance(raw_sessions, list)
        and isinstance(raw_chapters, list)
        and isinstance(raw_faqs, list)
    )
    sessions = "\n".join(
        f"<article><h3>{esc(item['title'])}</h3><p>{esc(item.get('speakers', ''))}</p></article>"
        for item in raw_sessions
    )
    chapters = "\n".join(
        f'<section class="essay-chapter" id="{esc(item["id"])}"><h2>{esc(item["heading"])}</h2>'
        + "".join(
            f"<p>{esc(paragraph)}</p>" for paragraph in item.get("paragraphs", [])
        )
        + "</section>"
        for item in raw_chapters
    )
    faqs = "\n".join(
        f"<details><summary>{esc(item['question'])}</summary><p>{esc(item['answer'])}</p></details>"
        for item in raw_faqs
    )
    return sessions, chapters, faqs


def render(data: dict[str, object]) -> str:
    """Render structured conference report JSON into a complete HTML document."""
    sessions, chapters, faqs = _render_blocks(data)
    ver = esc(data.get("version", "2026071909"))
    slug = esc(data["slug"])
    return f"""<!DOCTYPE html>
<html lang="{esc(data.get("lang", "en-GB"))}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(data["title"])} | Bamidele Aly</title>
<meta name="description" content="{esc(data["description"])}">
<meta name="author" content="Bamidele Aly">
<meta name="robots" content="index, follow, max-image-preview:large">
<link rel="canonical" href="https://bamidelealy.com/{esc(data["canonical_path"])}">
<meta property="og:type" content="article">
<meta property="og:site_name" content="Bamidele Aly">
<meta property="og:title" content="{esc(data["title"])}">
<meta property="og:description" content="{esc(data["description"])}">
<meta property="og:image" content="https://bamidelealy.com/assets/social/{slug}.jpg?v={ver}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="https://bamidelealy.com/assets/social/{slug}.jpg?v={ver}">
<link rel="stylesheet" href="../styles.min.css?v={ver}">
</head>
<body class="essay-snap">
<a class="skip-link" href="#main">Skip to main content</a>
<main id="main" class="reader-content"><article class="reader-content" role="article">
<section class="essay-hero"><div class="container"><span class="essay-eyebrow">{esc(data.get("eyebrow", "Field Report"))}</span><h1 class="essay-title">{esc(data["title"])}</h1><p class="essay-dek">{esc(data["dek"])}</p><p class="essay-meta"><span>By Bamidele Aly</span><span class="dot" aria-hidden="true"></span><span>{esc(data.get("reading_time", "10 min read"))}</span><span class="dot" aria-hidden="true"></span><time datetime="{esc(data["date"])}">{esc(data["date"])}</time></p></div></section>
<section class="essay-body"><div class="container">
<section class="essay-chapter programme-map no-drop" id="agenda-index"><h2>Programme map</h2><p>{esc(data.get("agenda_intro", "Talks, panels and interviews are listed before the analysis."))}</p><details class="programme-details"><summary>View the full session and speaker roster</summary><div class="session-index" aria-label="Named agenda">{sessions}</div></details></section>
{chapters}
<section class="essay-chapter no-drop apple-faq" id="faq"><h2><span>Questions?</span> <span>Answers.</span></h2><div class="faq-list">{faqs}</div></section>
</div></section></article></main>
<script src="../script.min.js?v={ver}" defer></script>
</body></html>
"""


def _validate_locale_sources(locales: object) -> None:
    if locales is None:
        return
    if not isinstance(locales, dict) or set(locales.keys()) != {
        "en-GB",
        "fr-FR",
        "de-DE",
    }:
        raise SystemExit(
            "Conference report locales must declare en-GB, fr-FR, and de-DE"
        )
    for lang, rel_path in locales.items():
        md_path = ROOT / str(rel_path)
        if not md_path.is_file():
            raise SystemExit(
                f"Missing localized conference report Markdown ({lang}): {rel_path}"
            )
        text = md_path.read_text(encoding="utf-8")
        if 'is_article: "true"' not in text or "pdf_stem:" not in text:
            raise SystemExit(
                f"Localized conference report missing article/pdf metadata: {rel_path}"
            )
        if text.count("<details") < 3:
            raise SystemExit(
                f"Localized conference report requires >= 3 disclosure blocks: {rel_path}"
            )


def validate(data: dict[str, object]) -> None:
    """Assert required fields, canonical /x/ path, FAQ floor, and trilingual Markdown parity."""
    required = (
        "slug",
        "title",
        "description",
        "canonical_path",
        "dek",
        "date",
        "sessions",
        "chapters",
        "faqs",
    )
    missing = [key for key in required if not data.get(key)]
    if missing:
        raise SystemExit(f"Missing required fields: {', '.join(missing)}")
    if not str(data["canonical_path"]).endswith("/"):
        raise SystemExit(
            "Conference report canonical_path must use canonical /x/ directory form"
        )
    faqs = data["faqs"]
    sessions = data["sessions"]
    if not isinstance(faqs, list) or len(faqs) < 3:
        raise SystemExit("Conference reports require at least three FAQs")
    if not isinstance(sessions, list) or len(sessions) < 1:
        raise SystemExit("Conference reports require at least one session")
    _validate_locale_sources(data.get("locales"))


def main(argv: list[str] | None = None) -> int:
    """Validate and optionally render or write a conference report HTML page."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args(argv)
    data = json.loads(args.source.read_text(encoding="utf-8"))
    validate(data)
    html_text = render(data)
    if args.check:
        print(f"Valid conference report source: {args.source}")
    elif args.write:
        output = ROOT / str(data["canonical_path"])
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(html_text, encoding="utf-8")
        print(output.relative_to(ROOT))
    else:
        print(html_text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
