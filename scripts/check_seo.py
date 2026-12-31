#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Bamidele Aly
# SPDX-License-Identifier: MIT
"""SEO gate for bamidelealy.com aligned with Google Search Console, Bing, Ahrefs, and WAVE."""

from __future__ import annotations

import html
import itertools
import json
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

BASE_URL = "https://bamidelealy.com"
REQUIRED_META = ("og:site_name", "og:locale", "og:image:alt", "twitter:image:alt")
DIAGRAM_RULE_ADOPTED = "2026-12-01"
MERMAID_REQUIRED_TOKENS = (
    '<figure class="mermaid-figure',
    '<pre class="mermaid">',
    '<figcaption class="mermaid-caption">',
    'class="mermaid-legend"',
    'class="mermaid-glossary"',
)


def meta_values(page: str, key: str) -> list[str]:
    """Return all content values for a meta name or property."""
    pattern = (
        rf'<meta\b[^>]*\b(?:name|property)="{re.escape(key)}"[^>]*\bcontent="([^"]*)"'
    )
    return [html.unescape(v) for v in re.findall(pattern, page)]


def meta_one(page: str, key: str) -> str | None:
    """Return single meta value or None."""
    vals = meta_values(page, key)
    return vals[0] if len(vals) == 1 else None


def url_for_rel(rel: str) -> str:
    """Convert relative HTML path under public/ to canonical URL."""
    if rel == "index.html":
        return f"{BASE_URL}/"
    if rel.endswith("/index.html"):
        return f"{BASE_URL}/{rel[: -len('index.html')]}"
    return f"{BASE_URL}/{rel}"


def check_title_description_robots(
    url: str, page: str, is_noindex: bool, errs: list[str]
) -> tuple[str, str]:
    """Validate robots tag count plus title and description lengths."""
    if len(meta_values(page, "robots")) != 1:
        errs.append(f"{url}: expected exactly 1 robots meta tag")
    title_m = re.search(r"<title>(.*?)</title>", page, re.DOTALL)
    title = html.unescape(title_m.group(1)).strip() if title_m else ""
    desc = meta_one(page, "description") or ""
    if not is_noindex and not (30 <= len(title) <= 60):
        errs.append(f"{url}: title length {len(title)} outside 30..60 ({title!r})")
    if not is_noindex and not (110 <= len(desc) <= 160):
        errs.append(f"{url}: description length {len(desc)} outside 110..160")
    return title, desc


def check_canonical_and_social(
    url: str, rel: str, page: str, title: str, desc: str, pub: Path, errs: list[str]
) -> None:
    """Validate canonical link, Open Graph tags, Twitter Card tags, and social image."""
    canonicals = re.findall(r'<link\b[^>]*\brel="canonical"[^>]*\bhref="([^"]+)"', page)
    if rel.endswith("404.html"):
        if canonicals:
            errs.append(f"{url}: 404 page must not have canonical link")
        return
    if canonicals != [url]:
        errs.append(f"{url}: canonical {canonicals} != [{url!r}]")
    _check_og_and_twitter_text(url, page, title, desc, errs)
    _check_social_image_and_req(url, page, pub, errs)


def _check_og_and_twitter_text(
    url: str, page: str, title: str, desc: str, errs: list[str]
) -> None:
    expected_type = "article" if '"@type": "Article"' in page else "website"
    checks = (
        (meta_one(page, "og:url") == url, "og:url mismatch"),
        (meta_one(page, "og:title") == title, "og:title mismatch"),
        (meta_one(page, "twitter:title") == title, "twitter:title mismatch"),
        (meta_one(page, "og:description") == desc, "og:description mismatch"),
        (meta_one(page, "twitter:description") == desc, "twitter:description mismatch"),
        (meta_one(page, "og:type") == expected_type, f"og:type != {expected_type!r}"),
        (
            meta_one(page, "twitter:card") == "summary_large_image",
            "twitter:card mismatch",
        ),
    )
    errs.extend(f"{url}: {msg}" for ok, msg in checks if not ok)


def _check_social_image_and_req(
    url: str, page: str, pub: Path, errs: list[str]
) -> None:
    missing = [req for req in REQUIRED_META if not meta_one(page, req)]
    if missing:
        errs.append(f"{url}: missing meta {', '.join(missing)}")
    dims = (meta_one(page, "og:image:width"), meta_one(page, "og:image:height"))
    if dims != ("1200", "630"):
        errs.append(f"{url}: og:image dimensions must be 1200x630")
    og_img = meta_one(page, "og:image") or ""
    prefix = f"{BASE_URL}/assets/social/"
    if (
        not og_img.startswith(prefix)
        or not (pub / og_img[len(BASE_URL) + 1 :]).is_file()
    ):
        errs.append(f"{url}: invalid or missing og:image {og_img!r}")


def _check_article_node(url: str, node: dict[str, object], errs: list[str]) -> None:
    headline = str(node.get("headline", ""))
    if not (1 <= len(headline) <= 110):
        errs.append(f"{url}: JSON-LD Article.headline length {len(headline)} > 110")
    for field in ("datePublished", "dateModified"):
        stamp = str(node.get(field, ""))
        if not stamp.endswith("Z") or "T" not in stamp:
            errs.append(f"{url}: JSON-LD {field} missing UTC timezone ({stamp!r})")
    image = node.get("image")
    if not isinstance(image, dict) or image.get("@type") != "ImageObject":
        errs.append(f"{url}: JSON-LD Article.image must be an ImageObject")
    elif (image.get("width"), image.get("height")) != (1200, 630):
        errs.append(f"{url}: JSON-LD Article.image dimensions must be 1200x630")


def _check_jsonld_blocks(url: str, page: str, errs: list[str]) -> None:
    for block in re.findall(
        r'<script type="application/ld\+json">(.*?)</script>', page, re.DOTALL
    ):
        try:
            payload = json.loads(block)
        except ValueError as exc:
            errs.append(f"{url}: invalid JSON-LD ({exc})")
            continue
        graph = payload.get("@graph", []) if isinstance(payload, dict) else []
        for node in graph:
            if isinstance(node, dict) and node.get("@type") == "Article":
                _check_article_node(url, node, errs)


def check_headings_and_jsonld(url: str, page: str, errs: list[str]) -> None:
    """Validate single h1, heading hierarchy, no nested pictures, and valid JSON-LD."""
    body = page.split("<footer", 1)[0]
    levels = [int(h) for h in re.findall(r"<h([1-6])[\s>]", body)]
    if levels.count(1) != 1:
        errs.append(f"{url}: expected 1 h1, found {levels.count(1)}")
    skipped = next(
        (f"h{p}->h{c}" for p, c in itertools.pairwise(levels) if c > p + 1), ""
    )
    if skipped:
        errs.append(f"{url}: skipped heading level {skipped}")
    if re.search(r"<picture>\s*(?:<source[^>]*>\s*)*<picture>", page):
        errs.append(f"{url}: invalid nested <picture> element")
    _check_jsonld_blocks(url, page, errs)
    check_article_diagram_rule(url, page, errs)


def check_article_diagram_rule(url: str, page: str, errs: list[str]) -> None:
    """Enforce WEBSITE-STANDARD.md section 4 Mermaid diagram rule on new articles."""
    if '"@type": "Article"' not in page:
        return
    published = meta_one(page, "article:published_time") or ""
    if not published.endswith("Z") or "T" not in published:
        errs.append(
            f"{url}: article:published_time missing UTC timezone ({published!r})"
        )
    if published[:10] < DIAGRAM_RULE_ADOPTED:
        return
    missing = [tok for tok in MERMAID_REQUIRED_TOKENS if tok not in page]
    if missing:
        errs.append(
            f"{url}: article dated {published} >= {DIAGRAM_RULE_ADOPTED} missing Mermaid diagram ({missing[0]})"
        )


def _check_redundant_and_http_links(url: str, page: str, errs: list[str]) -> None:
    if 'href="http://' in page.split("</head>", 1)[-1]:
        errs.append(f"{url}: insecure http:// link in page body")
    links = list(
        re.finditer(r'<a\b[^>]*\bhref="([^"]+)"[^>]*>.*?</a>', page, re.DOTALL)
    )
    for prev_m, cur_m in itertools.pairwise(links):
        between = re.sub(r"<[^>]+>|[\s.,;:]", "", page[prev_m.end() : cur_m.start()])
        if prev_m.group(1) == cur_m.group(1) and not between:
            errs.append(f"{url}: adjacent redundant links to {cur_m.group(1)}")
            break


def check_images_and_redundant_links(
    url: str, page: str, pub: Path, errs: list[str]
) -> None:
    """Validate img alt/width/height, local asset existence, and WAVE redundant links."""
    for img in re.findall(r"<img\b[^>]*>", page):
        missing = [a[:-1] for a in ("alt=", "width=", "height=") if a not in img]
        if missing:
            errs.append(f"{url}: <img> missing {','.join(missing)}: {img[:70]}")
        src_m = re.search(r'\bsrc="(/[^"?#]+)', img)
        if src_m and not (pub / src_m.group(1).lstrip("/")).is_file():
            errs.append(f"{url}: missing image asset {src_m.group(1)}")
    _check_redundant_and_http_links(url, page, errs)


def _check_one_hreflang(
    url: str, page: str, indexable: dict[str, str], errs: list[str]
) -> dict[str, str] | None:
    hre_pat = (
        r'<link\b[^>]*\brel="alternate"[^>]*\bhreflang="([^"]+)"[^>]*\bhref="([^"]+)"'
    )
    pairs = dict(re.findall(hre_pat, page))
    if set(pairs) != {"en-GB", "fr-FR", "de-DE", "x-default"}:
        errs.append(f"{url}: hreflang set is {sorted(pairs)}")
        return None
    if pairs["x-default"] != pairs["en-GB"]:
        errs.append(f"{url}: x-default must equal en-GB")
    bad = [t for t in pairs.values() if t not in indexable]
    if bad:
        errs.append(f"{url}: hreflang points to non-indexable {bad}")
    return pairs


def check_hreflang_graph(
    indexable: dict[str, str], noindex: dict[str, str], errs: list[str]
) -> None:
    """Verify zero hreflang on noindex pages and reciprocal quartets on indexable pages."""
    for url, page in noindex.items():
        if 'hreflang="' in page.split("</head>", 1)[0]:
            errs.append(f"{url}: noindex page must not emit hreflang")
    maps = {
        url: pairs
        for url, page in indexable.items()
        if (pairs := _check_one_hreflang(url, page, indexable, errs)) is not None
    }
    for url, pairs in maps.items():
        if any(maps.get(t, pairs) != pairs for t in pairs.values()):
            errs.append(f"{url}: non-reciprocal hreflang cluster")


def _check_internal_href(
    url: str, href: str, pub: Path, all_pages: dict[str, str], errs: list[str]
) -> str | None:
    if href.startswith(("http://", "https://")) and not href.startswith(BASE_URL):
        return None
    full = f"{BASE_URL}{href}" if href.startswith("/") else href
    if not full.startswith(BASE_URL):
        return None
    if full.endswith(".html"):
        errs.append(f"{url}: internal link uses legacy .html suffix ({href})")
    elif full.endswith("/") and full not in all_pages:
        errs.append(f"{url}: broken internal page link {href}")
    elif not full.endswith("/") and not (pub / full[len(BASE_URL) + 1 :]).is_file():
        errs.append(f"{url}: broken internal file link {href}")
    return full


def _check_sitemap_entries(
    pub: Path, indexable: dict[str, str], errs: list[str]
) -> None:
    root_el = ET.fromstring((pub / "sitemap.xml").read_text(encoding="utf-8"))
    ns = {"sm": "http://www.sitemaps.org/schemas/sitemap/0.9"}
    listed = {loc.text or "" for loc in root_el.findall("sm:url/sm:loc", ns)}
    errs.extend(f"sitemap.xml: missing {u}" for u in sorted(set(indexable) - listed))
    errs.extend(
        f"sitemap.xml: non-indexable {u}" for u in sorted(listed - set(indexable))
    )


def check_links_and_sitemap(
    pub: Path, indexable: dict[str, str], all_pages: dict[str, str], errs: list[str]
) -> None:
    """Validate internal link targets, zero .html links, >=2 incoming links, and sitemap parity."""
    incoming: dict[str, set[str]] = {u: set() for u in indexable}
    for url, page in all_pages.items():
        body = re.sub(r"<link\b[^>]*>", "", page)
        for href in re.findall(r'\bhref="([^"#?]+)', body):
            target = _check_internal_href(url, href, pub, all_pages, errs)
            if target and target in incoming and target != url:
                incoming[target].add(url)

    for target_url, sources in sorted(incoming.items()):
        if not sources:
            errs.append(f"{target_url}: orphan indexable page")
        elif len(sources) < 2:
            errs.append(f"{target_url}: only 1 incoming internal link (Ahrefs rule)")
    _check_sitemap_entries(pub, indexable, errs)


def _extract_h1_text(page: str) -> str:
    found = re.search(r"<h1\b[^>]*>(.*?)</h1>", page, re.DOTALL)
    return (
        html.unescape(re.sub(r"<[^>]+>", "", found.group(1))).strip() if found else ""
    )


def run_seo_audit(pub: Path) -> list[str]:
    """Run all SEO, social, hreflang, heading, link, and sitemap checks on pub."""
    errs: list[str] = []
    all_pages: dict[str, str] = {}
    indexable: dict[str, str] = {}
    noindex: dict[str, str] = {}
    titles: dict[str, list[str]] = {}
    descs: dict[str, list[str]] = {}
    headings: dict[str, list[str]] = {}

    for path in sorted(pub.rglob("*.html")):
        rel = path.relative_to(pub).as_posix()
        url = url_for_rel(rel)
        page = path.read_text(encoding="utf-8")
        all_pages[url] = page
        is_ni = 'content="noindex' in page
        (noindex if is_ni else indexable)[url] = page
        title, desc = check_title_description_robots(url, page, is_ni, errs)
        check_canonical_and_social(url, rel, page, title, desc, pub, errs)
        check_headings_and_jsonld(url, page, errs)
        check_images_and_redundant_links(url, page, pub, errs)
        if not is_ni:
            titles.setdefault(title, []).append(url)
            descs.setdefault(desc, []).append(url)
            headings.setdefault(_extract_h1_text(page), []).append(url)

    errs.extend(f"duplicate title {k!r}: {v}" for k, v in titles.items() if len(v) > 1)
    errs.extend(
        f"duplicate desc {k[:40]!r}: {v}" for k, v in descs.items() if len(v) > 1
    )
    errs.extend(f"duplicate h1 {k!r}: {v}" for k, v in headings.items() if len(v) > 1)
    check_hreflang_graph(indexable, noindex, errs)
    check_links_and_sitemap(pub, indexable, all_pages, errs)
    return errs


def main(argv: list[str] | None = None) -> int:
    """CLI entrypoint for check_seo.py."""
    args = argv if argv is not None else sys.argv[1:]
    pub = Path(args[0]) if args else Path(__file__).resolve().parents[1] / "public"
    errs = run_seo_audit(pub)
    for err in errs:
        print(f"SEO ERROR: {err}", file=sys.stderr)
    total = len(list(pub.rglob("*.html")))
    print(f"check_seo: audited {total} HTML pages in {pub} ({len(errs)} error(s))")
    return 1 if errs else 0


if __name__ == "__main__":
    raise SystemExit(main())
