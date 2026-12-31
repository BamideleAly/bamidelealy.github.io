#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Bamidele Aly
# SPDX-License-Identifier: MIT
"""Idempotent post-build normalizer for bamidelealy.com (ssg 0.0.77 + Counsel)."""

from __future__ import annotations

import html
import json
import re
import shutil
import uuid
from datetime import UTC, datetime
from email.utils import format_datetime
from pathlib import Path

from mermaid_diagrams import normalize_article_jsonld, wire_mermaid_diagrams

BASE_URL = "https://bamidelealy.com"
FIXED_TS = "2026-12-31T00:00:00Z"
DEV_HOSTS = re.compile(r"https?://(?:127\.0\.0\.1|localhost)(?::\d+)?")
NOINDEX_RELS = frozenset(
    [
        "404.html",
        "fr/404.html",
        "de/404.html",
        "thanks/index.html",
        "fr/merci/index.html",
        "de/danke/index.html",
    ]
)
PRUNE_DIRS = [
    "404",
    "fr/404",
    "de/404",
    "tags",
    "fr/tags",
    "de/tags",
    "optimized",
    ".meta",
    ".ssg",
    ".ssg-cache",
]
PRUNE_ROOT_FILES = [
    ".ssg-plugin-cache.json",
    "CNAME",
    "_headers",
    "news-sitemap.xml",
    "accessibility-report.json",
    "wcag-compliance.json",
    "quality-gate-report.json",
    "sitemap-en.xml",
    "sitemap-fr.xml",
    "sitemap-de.xml",
]
NESTED_STRAYS = [
    "manifest.json",
    "robots.txt",
    "sitemap.xml",
    "news-sitemap.xml",
    "rss.xml",
]
STRIP_HEAD_RE = re.compile(
    r'\s*(?:<meta[^>]*\bname="(?:robots|author)"[^>]*>'
    r'|<link[^>]*\brel="canonical"[^>]*>'
    r"|<link[^>]*\bhreflang=[^>]*>"
    r'|<meta[^>]*\b(?:property|name)="(?:og:title|og:description|og:type|og:url|og:locale'
    r"|og:locale:alternate|article:published_time|article:modified_time|article:author"
    r'|twitter:card|twitter:title|twitter:description)"[^>]*>)'
)
ROBOT_AGENTS = [
    "*",
    "Googlebot",
    "Bingbot",
    "GPTBot",
    "OAI-SearchBot",
    "ChatGPT-User",
    "ClaudeBot",
    "PerplexityBot",
    "Google-Extended",
    "Applebot-Extended",
]


def copy_static_files(root: Path, pub: Path) -> None:
    """Copy non-fingerprinted static assets and edge configuration into public/."""
    for subdir in ("fonts", "assets/css", "assets/pdfs", "assets/qr", "assets/icons"):
        if (root / subdir).is_dir():
            shutil.copytree(root / subdir, pub / subdir, dirs_exist_ok=True)
    plain_rels = (
        "assets/bamidele-aly-studio.webp",
        "assets/bamidele-studio.webp",
        "favicon.ico",
        "favicon.svg",
        "_redirects",
        "ai.txt",
        "security.txt",
        ".well-known/security.txt",
    )
    sources = [root / rel for rel in plain_rels] + sorted(
        (root / "assets" / "reports").rglob("*-760.webp")
    )
    for src in sources:
        if src.is_file():
            dst = pub / src.relative_to(root)
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, dst)


def publish_404_and_prune(pub: Path) -> None:
    """Publish localized 404.html files and prune unpublished generator artefacts."""
    for src_rel, dst_rel in (
        ("404/index.html", "404.html"),
        ("fr/404/index.html", "fr/404.html"),
        ("de/404/index.html", "de/404.html"),
    ):
        src = pub / src_rel
        if src.is_file():
            shutil.copy2(src, pub / dst_rel)
    for rel_dir in PRUNE_DIRS:
        shutil.rmtree(pub / rel_dir, ignore_errors=True)
    for rel_file in PRUNE_ROOT_FILES:
        (pub / rel_file).unlink(missing_ok=True)
    for name in NESTED_STRAYS:
        for stray in list(pub.rglob(name)):
            if stray.parent != pub:
                stray.unlink(missing_ok=True)


def _canonical_url_for_rel(rel: str) -> str:
    if rel == "index.html":
        return f"{BASE_URL}/"
    if rel.endswith("/index.html"):
        return f"{BASE_URL}/{rel[: -len('index.html')]}"
    return f"{BASE_URL}/{rel}"


def _extract_lang_alternates(text: str) -> dict[str, str]:
    pairs = re.findall(r'<a role="menuitem" hreflang="([^"]+)" href="([^"]+)"', text)
    alts = {
        hlang: f"{BASE_URL}{href}"
        for hlang, href in pairs
        if hlang in {"en-GB", "fr-FR", "de-DE"}
    }
    for hlang, href in re.findall(
        r'<link rel="alternate" hreflang="(en-GB|fr-FR|de-DE)" href="([^"]+)"',
        text,
    ):
        alts[hlang] = href if href.startswith("http") else f"{BASE_URL}{href}"
    return alts


def _build_robots_and_links(url: str, rel: str, alts: dict[str, str]) -> list[str]:
    is_404 = rel.endswith("404.html")
    is_noindex = rel in NOINDEX_RELS
    robots = (
        "noindex, follow"
        if is_noindex
        else "index, follow, max-snippet:-1, max-image-preview:large, max-video-preview:-1"
    )
    tags = [
        f'<meta name="robots" content="{robots}" />',
        '<meta name="author" content="Bamidele Aly" />',
    ]
    if not is_404:
        tags.append(f'<link rel="canonical" href="{url}" />')
    if not is_noindex and {"en-GB", "fr-FR", "de-DE"} <= alts.keys():
        tags.extend(
            [
                f'<link rel="alternate" hreflang="en-GB" href="{alts["en-GB"]}" />',
                f'<link rel="alternate" hreflang="fr-FR" href="{alts["fr-FR"]}" />',
                f'<link rel="alternate" hreflang="de-DE" href="{alts["de-DE"]}" />',
                f'<link rel="alternate" hreflang="x-default" href="{alts["en-GB"]}" />',
            ]
        )
    return tags


def _build_social_tags(
    url: str, rel: str, meta: tuple[str, str, str, str], is_article: bool
) -> list[str]:
    title_esc, desc_esc, lang_tag, pub_date = meta
    og_locale = lang_tag.replace("-", "_")
    og_type = "article" if is_article else "website"
    tags = [
        f'<meta property="og:type" content="{og_type}" />',
        f'<meta property="og:title" content="{title_esc}" />',
        f'<meta property="og:description" content="{desc_esc}" />',
        f'<meta property="og:locale" content="{og_locale}" />',
    ]
    if not rel.endswith("404.html"):
        tags.append(f'<meta property="og:url" content="{url}" />')
    tags.extend(
        f'<meta property="og:locale:alternate" content="{loc}" />'
        for loc in ("en_GB", "fr_FR", "de_DE")
        if loc != og_locale
    )
    if is_article and pub_date:
        iso_date = f"{pub_date}T00:00:00Z"
        tags.extend(
            (
                f'<meta property="article:published_time" content="{iso_date}" />',
                f'<meta property="article:modified_time" content="{iso_date}" />',
                '<meta property="article:author" content="Bamidele Aly" />',
            )
        )
    tags.extend(
        (
            '<meta name="twitter:card" content="summary_large_image" />',
            f'<meta name="twitter:title" content="{title_esc}" />',
            f'<meta name="twitter:description" content="{desc_esc}" />',
        )
    )
    return tags


def normalize_html_file(html_path: Path, pub: Path) -> dict[str, object] | None:
    """Normalize SEO, Open Graph, Twitter, robots, and hreflang tags on one HTML file."""
    rel = html_path.relative_to(pub).as_posix()
    text = DEV_HOSTS.sub(BASE_URL, html_path.read_text(encoding="utf-8"))
    text = re.sub(
        r"<picture>\s*(?:<source[^>]*>\s*)*(<img\b[^>]*>)\s*</picture>", r"\1", text
    )
    text = re.sub(
        r'<script src="(/_csp/[0-9a-f]+\.js)"', r'<script defer src="\1"', text
    )
    if '"@type": "Article"' in text:
        text = text.replace('fetchpriority="high"', 'fetchpriority="low"').replace(
            'loading="eager"', 'loading="lazy"'
        )
    url = _canonical_url_for_rel(rel)
    title_m = re.search(r"<title>(.*?)</title>", text, re.DOTALL)
    desc_m = re.search(r'<meta name="description" content="([^"]*)"', text)
    lang_m = re.search(r'<html lang="([^"]+)"', text)
    date_m = re.search(r'"datePublished":\s*"([^"]+)"', text)
    title_raw = html.unescape(title_m.group(1)).strip() if title_m else "Bamidele Aly"
    desc_raw = html.unescape(desc_m.group(1)).strip() if desc_m else ""
    lang_tag = lang_m.group(1) if lang_m else "en-GB"
    pub_date = date_m.group(1)[:10] if date_m else "2026-11-24"
    is_article = '"@type": "Article"' in text
    text = normalize_article_jsonld(text)
    alts = _extract_lang_alternates(text)

    head_end = text.find("</head>")
    if head_end != -1:
        head_clean = STRIP_HEAD_RE.sub("", text[:head_end]).rstrip()
        meta = (
            html.escape(title_raw, quote=True),
            html.escape(desc_raw, quote=True),
            lang_tag,
            pub_date,
        )
        tags = _build_robots_and_links(url, rel, alts) + _build_social_tags(
            url, rel, meta, is_article
        )
        text = head_clean + "".join(tags) + text[head_end:]
    html_path.write_text(text, encoding="utf-8")

    meta_out = (rel, url, lang_tag, title_raw, desc_raw, pub_date, is_article, alts)
    keys = (
        "rel",
        "url",
        "lang",
        "title",
        "description",
        "date",
        "is_article",
        "alternates",
    )
    return None if rel in NOINDEX_RELS else dict(zip(keys, meta_out, strict=True))


def write_sitemap(pub: Path, pages: list[dict[str, object]]) -> None:
    """Write canonical sitemap.xml with reciprocal xhtml:link hreflang alternates."""
    entries: list[str] = []
    for item in sorted(pages, key=lambda x: str(x["url"])):
        url = str(item["url"])
        date = str(item["date"])
        alts = item.get("alternates", {})
        alt_xml = ""
        if isinstance(alts, dict) and {"en-GB", "fr-FR", "de-DE"} <= alts.keys():
            alt_xml = (
                f'    <xhtml:link rel="alternate" hreflang="en-GB" href="{alts["en-GB"]}"/>\n'
                f'    <xhtml:link rel="alternate" hreflang="fr-FR" href="{alts["fr-FR"]}"/>\n'
                f'    <xhtml:link rel="alternate" hreflang="de-DE" href="{alts["de-DE"]}"/>\n'
                f'    <xhtml:link rel="alternate" hreflang="x-default" href="{alts["en-GB"]}"/>\n'
            )
        entries.append(
            f"  <url>\n    <loc>{url}</loc>\n    <lastmod>{date}</lastmod>\n{alt_xml}  </url>\n"
        )
    xml = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"\n'
        '        xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
        + "".join(entries)
        + "</urlset>\n"
    )
    (pub / "sitemap.xml").write_text(xml, encoding="utf-8")


def _rfc2822(iso_date: str) -> str:
    dt = datetime.strptime(iso_date, "%Y-%m-%d").replace(tzinfo=UTC)
    return format_datetime(dt)


def write_rss_feeds(pub: Path, articles: list[dict[str, object]]) -> None:
    """Write localized RSS 2.0 feeds for EN, FR, and DE."""
    rss_specs = (
        ("en-GB", "rss.xml", "Research notes by Bamidele Aly."),
        ("fr-FR", "fr/rss.xml", "Notes de recherche par Bamidele Aly."),
        ("de-DE", "de/rss.xml", "Forschungsnotizen von Bamidele Aly."),
    )
    for lang, rel_out, channel_desc in rss_specs:
        home_url = f"{BASE_URL}/{rel_out.removesuffix('rss.xml')}"
        loc_items = [a for a in articles if a["lang"] == lang]
        self_url = f"{BASE_URL}/{rel_out}"
        items_xml = "".join(
            "    <item>\n"
            f"      <title>{html.escape(str(a['title']))}</title>\n"
            f"      <link>{a['url']}</link>\n"
            f'      <guid isPermaLink="true">{a["url"]}</guid>\n'
            f"      <pubDate>{_rfc2822(str(a['date']))}</pubDate>\n"
            f"      <description>{html.escape(str(a['description']))}</description>\n"
            "    </item>\n"
            for a in loc_items
        )
        rss_xml = (
            '<?xml version="1.0" encoding="UTF-8"?>\n'
            '<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom">\n'
            "  <channel>\n"
            "    <title>Bamidele Aly</title>\n"
            f"    <link>{home_url}</link>\n"
            f"    <description>{html.escape(channel_desc)}</description>\n"
            f"    <language>{lang}</language>\n"
            f'    <atom:link href="{self_url}" rel="self" type="application/rss+xml"/>\n'
            f"{items_xml}  </channel>\n</rss>\n"
        )
        out = pub / rel_out
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(rss_xml, encoding="utf-8")


def write_atom_and_json_feeds(pub: Path, articles: list[dict[str, object]]) -> None:
    """Write Atom 1.0 feed and JSON Feed 1.1 containing only published articles."""
    atom_entries = "".join(
        "  <entry>\n"
        f"    <title>{html.escape(str(a['title']))}</title>\n"
        f'    <link href="{a["url"]}"/>\n'
        f"    <id>{a['url']}</id>\n"
        f"    <updated>{a['date']}T00:00:00Z</updated>\n"
        f"    <published>{a['date']}T00:00:00Z</published>\n"
        f"    <summary>{html.escape(str(a['description']))}</summary>\n"
        "    <author><name>Bamidele Aly</name></author>\n"
        "  </entry>\n"
        for a in articles
    )
    (pub / "atom.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<feed xmlns="http://www.w3.org/2005/Atom">\n'
        "  <title>Bamidele Aly</title>\n"
        f'  <link href="{BASE_URL}/atom.xml" rel="self" type="application/atom+xml"/>\n'
        f'  <link href="{BASE_URL}/"/>\n'
        f"  <id>{BASE_URL}/</id>\n"
        f"  <updated>{FIXED_TS}</updated>\n"
        f"{atom_entries}</feed>\n",
        encoding="utf-8",
    )
    feed_obj = {
        "version": "https://jsonfeed.org/version/1.1",
        "title": "Bamidele Aly",
        "home_page_url": f"{BASE_URL}/",
        "feed_url": f"{BASE_URL}/feed.json",
        "items": [
            {
                "id": a["url"],
                "url": a["url"],
                "title": a["title"],
                "summary": a["description"],
                "content_text": a["description"],
                "date_published": f"{a['date']}T00:00:00Z",
                "date_modified": f"{a['date']}T00:00:00Z",
                "language": a["lang"],
                "authors": [{"name": "Bamidele Aly", "url": f"{BASE_URL}/"}],
            }
            for a in articles
        ],
    }
    (pub / "feed.json").write_text(
        json.dumps(feed_obj, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )


def _write_manifest_and_sbom(pub: Path) -> None:
    icons = [
        {"src": f"/assets/icons/icon-{s}.png", "sizes": f"{s}x{s}", "type": "image/png"}
        for s in ("192", "512")
    ]
    manifest = {
        "name": "Bamidele Aly",
        "short_name": "BA",
        "description": "AI model risk governance, Product Control, applied AI and West African economic history.",
        "start_url": "/",
        "scope": "/",
        "display": "standalone",
        "background_color": "#fbfbfd",
        "theme_color": "#00458f",
        "icons": icons,
    }
    (pub / "manifest.json").write_text(
        json.dumps(manifest, indent=2) + "\n", encoding="utf-8"
    )
    sbom_path = pub / "sbom.cdx.json"
    if sbom_path.is_file():
        sbom = json.loads(sbom_path.read_text(encoding="utf-8"))
        sbom["serialNumber"] = f"urn:uuid:{uuid.uuid5(uuid.NAMESPACE_URL, BASE_URL)}"
        if isinstance(sbom.get("metadata"), dict):
            sbom["metadata"]["timestamp"] = FIXED_TS
        sbom_path.write_text(
            json.dumps(sbom, indent=2, sort_keys=True) + "\n", encoding="utf-8"
        )


def _clean_search_index(pub: Path) -> None:
    sidx_path = pub / "search-index.json"
    if not sidx_path.is_file():
        return
    sidx = json.loads(sidx_path.read_text(encoding="utf-8"))
    if not isinstance(sidx, dict) or not isinstance(sidx.get("entries"), list):
        return
    bad = ("/404", "/fr/404", "/de/404", "/thanks", "/fr/merci", "/de/danke")
    clean = [
        {**e, "url": str(e.get("url", "")).removesuffix("index.html") or "/"}
        for e in sidx["entries"]
        if not (str(e.get("url", "")).removesuffix("index.html") or "/").startswith(bad)
    ]
    sidx_path.write_text(
        json.dumps({**sidx, "entries": clean}, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )


def normalize_json_and_text(
    root: Path, pub: Path, pages: list[dict[str, object]]
) -> None:
    """Normalize manifest.json, sbom.cdx.json, search-index.json, robots.txt, and llms.txt."""
    _write_manifest_and_sbom(pub)
    _clean_search_index(pub)
    robots = "\n".join(f"User-agent: {agent}\nAllow: /\n" for agent in ROBOT_AGENTS)
    (pub / "robots.txt").write_text(
        f"{robots}\nSitemap: {BASE_URL}/sitemap.xml\n", encoding="utf-8"
    )
    en_pages = sorted(
        [p for p in pages if p["lang"] == "en-GB"], key=lambda x: str(x["url"])
    )
    fr_count = sum(1 for p in pages if p["lang"] == "fr-FR")
    de_count = sum(1 for p in pages if p["lang"] == "de-DE")
    llms_lines = [
        "# Bamidele Aly",
        "",
        "> Automation and Innovation SME in Product Control at HSBC, working on AI model risk governance, applied financial AI, West African economic history and creative studio practice.",
        "",
        "## Canonical English Pages & Research Notes",
        *[f"- [{p['title']}]({p['url']}): {p['description']}" for p in en_pages],
        "",
        "## Multilingual Editions",
        f"- [Français]({BASE_URL}/fr/): Édition française complète ({fr_count} pages et articles).",
        f"- [Deutsch]({BASE_URL}/de/): Vollständige deutsche Ausgabe ({de_count} Seiten und Artikel).",
    ]
    llms_text = "\n".join(llms_lines) + "\n"
    for dest in (pub / "llms.txt", pub / "llms-full.txt", root / "llms.txt"):
        dest.write_text(llms_text, encoding="utf-8")


def main() -> int:
    """Execute idempotent post-build normalization on public/."""
    root = Path(__file__).resolve().parents[1]
    pub = root / "public"
    publish_404_and_prune(pub)
    copy_static_files(root, pub)
    wire_mermaid_diagrams(pub)
    indexable_pages: list[dict[str, object]] = []
    for html_path in sorted(pub.rglob("*.html")):
        meta = normalize_html_file(html_path, pub)
        if meta is not None:
            indexable_pages.append(meta)
    articles = sorted(
        [p for p in indexable_pages if p["is_article"]],
        key=lambda x: (str(x["date"]), str(x["url"])),
        reverse=True,
    )
    write_sitemap(pub, indexable_pages)
    write_rss_feeds(pub, articles)
    write_atom_and_json_feeds(pub, articles)
    normalize_json_and_text(root, pub, indexable_pages)
    print(f"post_build: normalized {len(indexable_pages)} indexable page(s) in {pub}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
