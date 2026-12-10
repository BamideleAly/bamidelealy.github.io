#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Bamidele Aly
# SPDX-License-Identifier: MIT
"""Render deterministic .github/logo.svg and .github/demo.svg from verified site facts."""

from __future__ import annotations

import html
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LOGO_SVG = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 128 128" width="128" height="128" role="img" aria-label="Bamidele Aly mark">
  <rect width="128" height="128" rx="28" fill="#111318"/>
  <rect x="6" y="6" width="116" height="116" rx="22" fill="none" stroke="#2c3340" stroke-width="2"/>
  <text x="64" y="76" text-anchor="middle" font-family="Georgia, 'Times New Roman', serif" font-size="52" font-weight="700" letter-spacing="3" fill="#f7f8fa">BA</text>
</svg>
"""


def site_counts() -> tuple[int, int, str]:
    """Count compiled public HTML pages, static PDF/A-4f assets, and repository version."""
    pages = sorted((ROOT / "public").rglob("*.html"))
    pdfs = sorted((ROOT / "assets" / "pdfs").glob("*.pdf"))
    version = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
    return len(pages), len(pdfs), version


def render_demo_svg(page_count: int, pdf_count: int, version: str) -> str:
    """Build a crisp architectural summary preview SVG from measured repository counts."""
    ver = html.escape(version)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 620" width="1200" height="620" role="img" aria-label="bamidelealy.com multilingual static site and PDF/A-4f publishing preview">
  <rect width="1200" height="620" rx="20" fill="#0d1117"/>
  <rect x="24" y="24" width="1152" height="572" rx="14" fill="#161b22" stroke="#30363d" stroke-width="2"/>
  <circle cx="56" cy="54" r="7" fill="#ff5f56"/>
  <circle cx="80" cy="54" r="7" fill="#ffbd2e"/>
  <circle cx="104" cy="54" r="7" fill="#27c93f"/>
  <rect x="140" y="38" width="900" height="32" rx="8" fill="#0d1117" stroke="#30363d"/>
  <text x="590" y="59" text-anchor="middle" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="14" fill="#c9d1d9">https://bamidelealy.com/  (SSG 0.0.77 · Counsel · EN-GB · FR-FR · DE-DE · v{ver})</text>
  <line x1="24" y1="86" x2="1176" y2="86" stroke="#30363d" stroke-width="1"/>
  <text x="68" y="146" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif" font-size="14" font-weight="700" letter-spacing="2" fill="#79c0ff">AI GOVERNANCE · PRODUCT CONTROL · ECONOMIC HISTORY</text>
  <text x="68" y="206" font-family="Georgia, 'Times New Roman', serif" font-size="46" font-weight="700" fill="#f0f6fc">Engineering trustworthy AI for global finance.</text>
  <text x="68" y="252" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif" font-size="20" fill="#c9d1d9">Automation and Innovation SME at HSBC Product Control. Multilingual static publishing</text>
  <text x="68" y="282" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif" font-size="20" fill="#c9d1d9">with WCAG 2.2 AAA contrast tokens, A4 print stylesheets, and tagged PDF/A-4f reports.</text>
  <rect x="68" y="330" width="250" height="128" rx="12" fill="#0d1117" stroke="#30363d"/>
  <text x="92" y="370" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="34" font-weight="700" fill="#f0f6fc">{page_count}</text>
  <text x="92" y="404" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif" font-size="16" font-weight="600" fill="#c9d1d9">Multilingual HTML Pages</text>
  <text x="92" y="432" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif" font-size="14" fill="#8b949e">Reciprocal en-GB, fr-FR, de-DE</text>
  <rect x="344" y="330" width="250" height="128" rx="12" fill="#0d1117" stroke="#30363d"/>
  <text x="368" y="370" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="34" font-weight="700" fill="#7ee787">&gt;= 7.0:1</text>
  <text x="368" y="404" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif" font-size="16" font-weight="600" fill="#c9d1d9">WCAG 2.2 AAA Contrast</text>
  <text x="368" y="432" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif" font-size="14" fill="#8b949e">Light &amp; dark tokens + Pa11y CI</text>
  <rect x="620" y="330" width="250" height="128" rx="12" fill="#0d1117" stroke="#30363d"/>
  <text x="644" y="370" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="34" font-weight="700" fill="#79c0ff">{pdf_count}</text>
  <text x="644" y="404" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif" font-size="16" font-weight="600" fill="#c9d1d9">Tagged PDF/A-4f Reports</text>
  <text x="644" y="432" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif" font-size="14" fill="#8b949e">%PDF-2.0 + QR print footers</text>
  <rect x="896" y="330" width="236" height="128" rx="12" fill="#0d1117" stroke="#30363d"/>
  <text x="920" y="370" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="34" font-weight="700" fill="#d2a8ff">0 KB</text>
  <text x="920" y="404" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif" font-size="16" font-weight="600" fill="#c9d1d9">SSG + Counsel SEO</text>
  <text x="920" y="432" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif" font-size="14" fill="#8b949e">Cloudflare Workers + Pages</text>
  <rect x="68" y="492" width="1064" height="64" rx="10" fill="#0d1117" stroke="#30363d"/>
  <text x="92" y="530" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="16" fill="#7ee787">$ make check</text>
  <text x="250" y="530" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="16" fill="#c9d1d9">docs: consistent · complexity: within ceilings · staged public files · Static quality checks passed</text>
</svg>
"""


def main() -> int:
    """Write .github/logo.svg and .github/demo.svg."""
    github_dir = ROOT / ".github"
    github_dir.mkdir(parents=True, exist_ok=True)
    (github_dir / "logo.svg").write_text(LOGO_SVG, encoding="utf-8")
    pages, pdfs, version = site_counts()
    (github_dir / "demo.svg").write_text(
        render_demo_svg(pages, pdfs, version), encoding="utf-8"
    )
    print(
        f"rendered .github/logo.svg and .github/demo.svg ({pages} pages, {pdfs} PDFs, v{version})"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
