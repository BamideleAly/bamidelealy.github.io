#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Bamidele Aly
# SPDX-License-Identifier: MIT
"""Post-build DIAGRAM-STANDARD.md figure, legend, and glossary wiring."""

from __future__ import annotations

import base64
import hashlib
import html
import json
import re
import tomllib
from html.parser import HTMLParser
from pathlib import Path
from typing import NamedTuple

ROOT = Path(__file__).resolve().parents[1]
MERMAID_CODE_RE = re.compile(
    r'<pre[^>]*>\s*<code[^>]*class="[^"]*\blanguage-mermaid\b[^"]*"[^>]*>([\s\S]*?)</code>\s*</pre>',
    re.IGNORECASE,
)
META_LINE_RE = re.compile(r"^\s*%%\s*(tint|title|swatch|line|glossary)\s*:\s*(.+?)\s*$")
VALID_TINTS = frozenset(
    {
        "mermaid-warm",
        "mermaid-blue",
        "mermaid-green",
        "mermaid-purple",
        "mermaid-slate",
    }
)


class DiagramSpec(NamedTuple):
    """Extracted Mermaid body plus inline figure caption metadata."""

    source: str
    tint: str
    title: str
    swatches: tuple[tuple[str, str], ...]
    connectors: tuple[tuple[str, str], ...]
    glossary: str


def load_locale_labels() -> dict[str, tuple[str, str, str]]:
    """Read localized figure, legend, and glossary labels from brand.toml."""
    brand = tomllib.loads((ROOT / "brand.toml").read_text(encoding="utf-8"))
    labels: dict[str, tuple[str, str, str]] = {}
    for section_key in ("en", "fr", "de"):
        block = brand.get(section_key, {})
        lang = str(block.get("language", "en-GB"))
        labels[lang] = (
            str(block.get("label_figure", "Figure")),
            str(
                block.get("label_diagram_legend", "Diagram colour and connector legend")
            ),
            str(block.get("label_terms_units", "Terms & units:")),
        )
    return labels


def _split_pair(raw_value: str, fallback_class: str) -> tuple[str, str]:
    if "|" not in raw_value:
        return fallback_class, raw_value.strip()
    css_class, text = raw_value.split("|", 1)
    return css_class.strip() or fallback_class, text.strip()


def parse_diagram_spec(raw_source: str) -> DiagramSpec:
    """Separate `%% key: value` caption metadata lines from Mermaid syntax."""
    tint = "mermaid-slate"
    title = "Architecture Diagram"
    swatches: list[tuple[str, str]] = []
    connectors: list[tuple[str, str]] = []
    glossary = ""
    kept_lines: list[str] = []
    for line in raw_source.splitlines():
        matched = META_LINE_RE.match(line)
        if not matched:
            kept_lines.append(line)
            continue
        key, value = matched.group(1), matched.group(2)
        if key == "tint" and value in VALID_TINTS:
            tint = value
        elif key == "title":
            title = value
        elif key == "swatch":
            swatches.append(_split_pair(value, "sw-blue"))
        elif key == "line":
            connectors.append(_split_pair(value, "ml-solid"))
        elif key == "glossary":
            glossary = value
    return DiagramSpec(
        "\n".join(kept_lines).strip(),
        tint,
        title,
        tuple(swatches),
        tuple(connectors),
        glossary,
    )


def render_figcaption(
    figure_number: int,
    spec: DiagramSpec,
    chrome: tuple[str, str, str],
) -> str:
    """Render semantic WCAG AAA <figcaption> with legend swatches and glossary."""
    figure_word, legend_aria, glossary_label = chrome
    items = [
        f'<li><span class="ml-swatch {html.escape(cls)}" aria-hidden="true"></span>'
        f"{html.escape(label)}</li>"
        for cls, label in spec.swatches
    ] + [
        f'<li><span class="ml-line {html.escape(cls)}" aria-hidden="true"></span>'
        f"{html.escape(label)}</li>"
        for cls, label in spec.connectors
    ]
    return (
        '<figcaption class="mermaid-caption">'
        f'<div class="mermaid-cap-title"><strong>{html.escape(figure_word)} {figure_number}.</strong> '
        f"{html.escape(spec.title)}</div>"
        f'<ul class="mermaid-legend" aria-label="{html.escape(legend_aria)}">'
        f"{''.join(items)}</ul>"
        f'<p class="mermaid-glossary"><strong>{html.escape(glossary_label)}</strong> '
        f"{html.escape(spec.glossary)}</p>"
        "</figcaption>"
    )


def transform_mermaid_blocks(
    page_html: str, chrome: tuple[str, str, str]
) -> tuple[str, int]:
    """Convert <pre><code class='language-mermaid'> blocks into <figure class='mermaid-figure'>."""
    if "language-mermaid" not in page_html:
        return page_html, 0
    figure_index = 0

    def replace_code(match: re.Match[str]) -> str:
        nonlocal figure_index
        figure_index += 1
        stripped = re.sub(r"<[^>]+>", "", match.group(1))
        spec = parse_diagram_spec(html.unescape(stripped).strip())
        safe = spec.source.replace("&", "&amp;").replace("<", "&lt;")
        caption = render_figcaption(figure_index, spec, chrome)
        return (
            f'<figure class="mermaid-figure {spec.tint}">'
            f'<pre class="mermaid">{safe}</pre>{caption}</figure>'
        )

    return MERMAID_CODE_RE.sub(replace_code, page_html), figure_index


def _mermaid_stylesheet_tag(public_dir: Path) -> str:
    css_file = public_dir / "assets" / "css" / "mermaid.css"
    if not css_file.is_file():
        return ""
    digest = base64.b64encode(hashlib.sha384(css_file.read_bytes()).digest()).decode(
        "ascii"
    )
    return (
        '<link rel="stylesheet" href="/assets/css/mermaid.css" '
        f'integrity="sha384-{digest}" />'
    )


def _inject_mermaid_stylesheet(page_html: str, link_tag: str) -> str:
    if not link_tag or "/assets/css/mermaid.css" in page_html:
        return page_html
    return page_html.replace("</head>", f"    {link_tag}\n</head>", 1)


def wire_mermaid_diagrams(public_dir: Path) -> int:
    """Wrap all fenced Mermaid blocks across public/**/*.html idempotently."""
    labels = load_locale_labels()
    default_chrome = labels.get(
        "en-GB", ("Figure", "Diagram colour and connector legend", "Terms & units:")
    )
    link_tag = _mermaid_stylesheet_tag(public_dir)
    wired = 0
    for html_path in sorted(public_dir.rglob("*.html")):
        content = html_path.read_text(encoding="utf-8")
        has_raw = "language-mermaid" in content
        has_wired = 'class="mermaid-figure' in content
        if not has_raw and not has_wired:
            continue
        lang_match = re.search(r'<html\s+lang="([^"]+)"', content)
        locale = lang_match.group(1) if lang_match else "en-GB"
        updated, count = transform_mermaid_blocks(
            content, labels.get(locale, default_chrome)
        )
        updated = _inject_mermaid_stylesheet(updated, link_tag)
        if updated != content:
            html_path.write_text(updated, encoding="utf-8")
            wired += count
    return wired


def bound_headline(headline: str, limit: int = 110) -> str:
    """Bound JSON-LD Article.headline to Google Search Console's 110-char ceiling."""
    cleaned = headline.strip()
    if len(cleaned) <= limit:
        return cleaned
    cut = cleaned[: limit - 1].rsplit(" ", 1)[0].rstrip(" ,;:-")
    return f"{cut}…"


class _MainTextExtractor(HTMLParser):
    """Extract visible text tokens inside <main> without regex tag filtering."""

    def __init__(self) -> None:
        super().__init__()
        self.main_depth = 0
        self.skip_depth = 0
        self.chunks: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        lowered = tag.lower()
        if lowered == "main":
            self.main_depth += 1
        elif lowered in {"script", "style"} and self.main_depth > 0:
            self.skip_depth += 1

    def handle_endtag(self, tag: str) -> None:
        lowered = tag.lower()
        if lowered == "main" and self.main_depth > 0:
            self.main_depth -= 1
        elif lowered in {"script", "style"} and self.skip_depth > 0:
            self.skip_depth -= 1

    def handle_data(self, data: str) -> None:
        if self.main_depth > 0 and self.skip_depth == 0:
            self.chunks.append(data)

    def feed(self, data: str) -> None:
        try:
            super().feed(data)
        except AssertionError:
            self.reset()


def _measure_main_words(page_html: str) -> int:
    extractor = _MainTextExtractor()
    extractor.feed(page_html)
    return len(" ".join(extractor.chunks).split())


def _normalize_graph_node(node: dict[str, object], word_count: int) -> None:
    for field in ("datePublished", "dateModified"):
        value = str(node.get(field, ""))
        if len(value) == 10 and value[4] == "-" and value[7] == "-":
            node[field] = f"{value}T00:00:00Z"
    if node.get("@type") != "Article":
        return
    full_headline = str(node.get("name") or node.get("headline") or "")
    node["name"] = full_headline
    node["headline"] = bound_headline(full_headline)
    node["isAccessibleForFree"] = True
    if word_count > 0:
        node["wordCount"] = word_count


def normalize_article_jsonld(page_html: str) -> str:
    """Normalize JSON-LD Article headline bounds, ISO timestamps, and wordCount."""
    script_re = re.compile(
        r'(<script type="application/ld\+json">\s*)([\s\S]*?)(\s*</script>)'
    )
    word_count = _measure_main_words(page_html)

    def _rewrite_block(match: re.Match[str]) -> str:
        try:
            payload = json.loads(match.group(2))
        except ValueError:
            return match.group(0)
        graph = payload.get("@graph") if isinstance(payload, dict) else None
        if not isinstance(graph, list):
            return match.group(0)
        for node in graph:
            if isinstance(node, dict):
                _normalize_graph_node(node, word_count)
        rendered = json.dumps(payload, ensure_ascii=False, indent=2)
        return f"{match.group(1)}{rendered}{match.group(3)}"

    return script_re.sub(_rewrite_block, page_html, count=1)
