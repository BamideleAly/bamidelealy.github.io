#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Bamidele Aly
# SPDX-License-Identifier: MIT
"""Export a page to PDF with headless Chrome for print-regression checks."""

from __future__ import annotations

import argparse
import shutil
import subprocess
from pathlib import Path

CHROME_CANDIDATES = (
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "google-chrome",
    "chromium",
    "chromium-browser",
)


def find_chrome() -> str:
    """Locate an installed Chrome or Chromium executable."""
    for candidate in CHROME_CANDIDATES:
        path = Path(candidate)
        if path.exists():
            return str(path)
        resolved = shutil.which(candidate)
        if resolved:
            return resolved
    raise SystemExit("Chrome or Chromium is required for PDF export.")


def main(argv: list[str] | None = None) -> int:
    """Render `url` to a tagged PDF at `output` and verify `/StructTreeRoot`."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("url")
    parser.add_argument("output")
    args = parser.parse_args(argv)
    chrome = find_chrome()
    subprocess.run(
        [
            chrome,
            "--headless",
            "--no-sandbox",
            "--disable-gpu",
            "--no-pdf-header-footer",
            "--force-renderer-accessibility",
            "--export-tagged-pdf",
            "--enable-features=AccessibilityPDFExport",
            f"--print-to-pdf={args.output}",
            args.url,
        ],
        check=True,
    )
    output = Path(args.output)
    if not output.exists() or output.stat().st_size < 10_000:
        raise SystemExit(
            f"PDF export failed or produced a suspiciously small file: {output}"
        )
    if b"/StructTreeRoot" not in output.read_bytes():
        raise SystemExit(
            "PDF was exported, but Chrome did not include a structure tree. "
            "Tagged PDF output is required for a PDF/UA remediation workflow."
        )
    print(f"Wrote {output} ({output.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
