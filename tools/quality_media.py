#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Bamidele Aly
# SPDX-License-Identifier: MIT
"""Contrast, image-dimension, print-stylesheet, and article-asset checks."""

from __future__ import annotations

import json
import re
import struct
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
REPORT_ASSETS = ROOT / "assets" / "reports"
REPORT_DIRECTORY_COUNTS = (
    ("commercialising-quantum-global-2026", 6),
    ("africa-ai-digital-sovereignty", 2),
    ("governing-autonomous-finance", 3),
    ("east-london-ai-summit-2026", 4),
    ("rethinking-oyo-empire-colloquium-2026", 1),
)
REPORT_IMAGE_DIMENSIONS = {"master": (2048, 1365), "760": (760, 507), "600": (600, 400)}
SOCIAL_IMAGE_DIMENSIONS = (1200, 630)
JPEG_SOF_MARKERS = {
    0xC0,
    0xC1,
    0xC2,
    0xC3,
    0xC5,
    0xC6,
    0xC7,
    0xC9,
    0xCA,
    0xCB,
    0xCD,
    0xCE,
    0xCF,
}
CONTRAST_PAIRS = (
    ("ink", "bg"),
    ("ink-soft", "bg"),
    ("ink-muted", "bg"),
    ("accent", "bg"),
    ("ink", "surface"),
    ("ink-soft", "surface"),
    ("ink-muted", "surface"),
    ("accent", "surface"),
)
PRINT_CSS_TOKENS = (
    "size: A4",
    "margin: 22mm 20mm 23mm 20mm",
    "@bottom-left",
    "@bottom-right",
    '"SF Pro Text"',
    '"SF Pro Display"',
    ".site-header",
    ".site-footer",
    "display: none !important",
    "print-color-adjust: exact",
    ".print-source",
)


def fail(message: str) -> None:
    """Print failure diagnostic and terminate with exit status 1."""
    print(f"FAIL: {message}")
    raise SystemExit(1)


def hex_to_rgb(value: str) -> tuple[float, float, float]:
    """Convert a 3- or 6-digit hex colour string into normalized RGB floats."""
    raw = value.strip().lstrip("#")
    if len(raw) == 3:
        raw = "".join(ch * 2 for ch in raw)
    return (int(raw[0:2], 16) / 255, int(raw[2:4], 16) / 255, int(raw[4:6], 16) / 255)


def linearize(channel: float) -> float:
    """Apply sRGB gamma linearization to one colour channel."""
    return channel / 12.92 if channel <= 0.04045 else ((channel + 0.055) / 1.055) ** 2.4


def luminance(rgb: tuple[float, float, float]) -> float:
    """Compute WCAG relative luminance from an RGB tuple."""
    r, g, b = (linearize(channel) for channel in rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast_ratio(foreground: str, background: str) -> float:
    """Compute WCAG 2.2 contrast ratio between two hex colours."""
    lum_a = luminance(hex_to_rgb(foreground))
    lum_b = luminance(hex_to_rgb(background))
    lighter, darker = (lum_a, lum_b) if lum_a >= lum_b else (lum_b, lum_a)
    return (lighter + 0.05) / (darker + 0.05)


def css_vars(block: str) -> dict[str, str]:
    """Extract hex CSS custom properties from a rule block."""
    return dict(re.findall(r"--([a-z-]+):\s*(#[0-9a-fA-F]{3,6})\s*;", block))


def check_contrast_tokens() -> None:
    """Verify light and dark theme CSS tokens achieve >= 7.0:1 WCAG AAA contrast."""
    css = (ROOT / "_layouts" / "styles.css").read_text(encoding="utf-8")
    light = re.search(
        r':root,\s*:root\[data-theme="light"\]\s*\{(?P<body>.*?)\n\s*\}', css, re.DOTALL
    )
    dark = re.search(
        r':root\[data-theme="dark"\]\s*\{(?P<body>.*?)\n\s*\}', css, re.DOTALL
    )
    if not light or not dark:
        fail("_layouts/styles.css missing light/dark theme variable blocks")
    assert light and dark
    for theme, values in (
        ("light", css_vars(light.group("body"))),
        ("dark", css_vars(dark.group("body"))),
    ):
        for fg, bg in CONTRAST_PAIRS:
            ratio = contrast_ratio(values[fg], values[bg])
            if ratio < 7:
                fail(
                    f"{theme} contrast {fg}/{bg} is {ratio:.2f}:1, below WCAG AAA normal text"
                )


def jpeg_dimensions(path: Path) -> tuple[int, int]:
    """Read pixel width and height from a JPEG header."""
    data = path.read_bytes()
    if not data.startswith(b"\xff\xd8"):
        fail(f"{path.relative_to(ROOT)} is not a JPEG file")
    offset = 2
    while offset < len(data):
        if data[offset] != 0xFF:
            offset += 1
            continue
        marker = data[offset + 1]
        offset += 2
        if marker in {0xD8, 0xD9}:
            continue
        length = struct.unpack(">H", data[offset : offset + 2])[0]
        if marker in JPEG_SOF_MARKERS:
            height, width = struct.unpack(">HH", data[offset + 3 : offset + 7])
            return width, height
        offset += length
    fail(f"{path.relative_to(ROOT)} missing JPEG size marker")
    return (0, 0)


def webp_dimensions(path: Path) -> tuple[int, int]:
    """Read pixel width and height from a WebP container header."""
    data = path.read_bytes()
    if data[:4] != b"RIFF" or data[8:12] != b"WEBP":
        fail(f"{path.relative_to(ROOT)} is not a WebP file")
    chunk = data[12:16]
    if chunk == b"VP8X":
        return int.from_bytes(data[24:27], "little") + 1, int.from_bytes(
            data[27:30], "little"
        ) + 1
    if chunk == b"VP8 ":
        width, height = struct.unpack("<HH", data[26:30])
        return width & 0x3FFF, height & 0x3FFF
    if chunk == b"VP8L":
        bits = int.from_bytes(data[21:25], "little")
        return (bits & 0x3FFF) + 1, ((bits >> 14) & 0x3FFF) + 1
    fail(f"{path.relative_to(ROOT)} uses unsupported WebP chunk {chunk!r}")
    return (0, 0)


def expected_report_dimensions(path: Path) -> tuple[int, int]:
    """Return expected pixel dimensions for a report image variant."""
    if path.stem.endswith("-760"):
        return REPORT_IMAGE_DIMENSIONS["760"]
    if path.stem.endswith("-600"):
        return REPORT_IMAGE_DIMENSIONS["600"]
    return REPORT_IMAGE_DIMENSIONS["master"]


def _verify_single_report_image(image: Path) -> tuple[str, str]:
    suffix = image.suffix.lower()
    size = jpeg_dimensions(image) if suffix == ".jpg" else webp_dimensions(image)
    expected = expected_report_dimensions(image)
    if size != expected:
        fail(
            f"{image.relative_to(ROOT)} is {size[0]}x{size[1]}, expected {expected[0]}x{expected[1]}"
        )
    return re.sub(r"-(600|760)$", "", image.stem), suffix


def _verify_report_directory(slug: str, expected_stems: int) -> None:
    folder = REPORT_ASSETS / slug
    if not folder.exists():
        fail(f"report asset directory is missing: {folder.relative_to(ROOT)}")
    images = sorted(
        p for p in folder.iterdir() if p.suffix.lower() in {".jpg", ".webp"}
    )
    expected_total = expected_stems * 6
    if len(images) != expected_total:
        fail(f"expected {expected_total} image variants in {slug}, found {len(images)}")
    base_names: dict[str, set[str]] = {}
    for image in images:
        stem, suffix = _verify_single_report_image(image)
        base_names.setdefault(stem, set()).add(suffix)
    if len(base_names) != expected_stems or any(
        suffixes != {".jpg", ".webp"} for suffixes in base_names.values()
    ):
        fail(f"{slug} image sets incomplete or missing JPEG/WebP pairs")


def check_report_images() -> None:
    """Verify responsive JPEG and WebP pairs and dimensions for report photography."""
    for slug, expected_stems in REPORT_DIRECTORY_COUNTS:
        _verify_report_directory(slug, expected_stems)


def _check_print_js(script: str) -> None:
    required_js = (
        "openDetailsForPrint",
        "restoreDetailsAfterPrint",
        "beforeprint",
        "article_pdf_download",
        "article_print_start",
    )
    for token in required_js:
        if token not in script:
            fail(f"_layouts/main.js missing required print/article token: {token}")


def check_print_styles() -> None:
    """Verify A4 print stylesheet rules and print JS hooks in Counsel layouts."""
    css = (ROOT / "_layouts" / "styles.css").read_text(encoding="utf-8")
    if "@media print" not in css or "@page" not in css:
        fail("_layouts/styles.css missing dedicated print stylesheet")
    for token in PRINT_CSS_TOKENS:
        if token not in css:
            fail(f"_layouts/styles.css print stylesheet missing {token}")
    _check_print_js((ROOT / "_layouts" / "main.js").read_text(encoding="utf-8"))


def _extract_og_dimensions(text: str) -> dict[str, str]:
    pattern = (
        r"<meta\s+[^>]*(?:property=[\"'](og:image:(?:width|height))[\"'][^>]*content=[\"']([^\"']+)[\"']"
        r"|content=[\"']([^\"']+)[\"'][^>]*property=[\"'](og:image:(?:width|height))[\"'])"
    )
    return {
        k1 or k2: v1 or v2
        for k1, v1, v2, k2 in re.findall(pattern, text, re.IGNORECASE)
    }


def _verify_article_pdf_and_qr(
    entry: dict[str, object], pdf_entries: dict[str, dict[str, object]]
) -> None:
    pdf = ROOT / str(entry["pdf"])
    qr = ROOT / str(entry["qr"])
    if (
        not pdf.exists()
        or pdf.stat().st_size < 10_000
        or b"/StructTreeRoot" not in pdf.read_bytes()
    ):
        fail(f"missing, undersized, or untagged static PDF {entry['pdf']}")
    audit_entry = pdf_entries.get(str(entry["pdf"]))
    if not audit_entry or audit_entry.get("has_structure_tree") is not True:
        fail(f"PDF audit missing structure tree for {entry['pdf']}")
    if not qr.exists() or "<svg" not in qr.read_text(
        encoding="utf-8", errors="replace"
    ):
        fail(f"missing QR SVG {entry['qr']}")


def _verify_article_social(entry: dict[str, object], page: Path) -> None:
    image_url = str(entry.get("og_image", ""))
    if not entry.get("social_preview_ok") or "/assets/social/" not in image_url:
        fail(f"social preview QA failed for {entry['page']}")
    image_path = ROOT / urlparse(image_url).path.lstrip("/")
    if (
        not image_path.exists()
        or jpeg_dimensions(image_path) != SOCIAL_IMAGE_DIMENSIONS
    ):
        fail(f"social image missing or not 1200x630 for {entry['page']}")
    dims = _extract_og_dimensions(page.read_text(encoding="utf-8", errors="replace"))
    if dims.get("og:image:width") != "1200" or dims.get("og:image:height") != "630":
        fail(f"{entry['page']} missing 1200x630 social metadata")


def check_article_assets() -> None:
    """Validate static tagged PDFs, QR SVGs, and 1200x630 social preview cards."""
    qa_path = ROOT / "docs" / "SOCIAL_PREVIEW_QA.json"
    pdf_audit_path = ROOT / "docs" / "PDF_UA_AUDIT.json"
    if not qa_path.exists() or not pdf_audit_path.exists():
        fail("docs/SOCIAL_PREVIEW_QA.json or docs/PDF_UA_AUDIT.json is missing")
    articles = json.loads(qa_path.read_text(encoding="utf-8")).get("articles", [])
    pdf_entries = {
        e["file"]: e
        for e in json.loads(pdf_audit_path.read_text(encoding="utf-8")).get("pdfs", [])
    }
    pub = ROOT / "public"
    html_articles = [
        p
        for folder in (pub / "notes", pub / "fr" / "notes", pub / "de" / "notizen")
        for p in folder.glob("*/index.html")
    ]
    if len(articles) != len(html_articles):
        fail(
            f"social preview QA has {len(articles)} articles, expected {len(html_articles)}"
        )
    for entry in articles:
        page = ROOT / str(entry["page"])
        if not page.exists():
            fail(f"social preview QA references missing page {entry['page']}")
        _verify_article_pdf_and_qr(entry, pdf_entries)
        _verify_article_social(entry, page)
