# SPDX-FileCopyrightText: 2026 Bamidele Aly
# SPDX-License-Identifier: MIT
"""Replay committed parser seed corpus and deterministic boundary mutations (AGENTS.md section 6.1)."""

from __future__ import annotations

import importlib.util
import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CORPUS = ROOT / "fuzz" / "corpus"


def _load_module(name: str, rel_path: str):
    parent = str((ROOT / rel_path).parent)
    if parent not in sys.path:
        sys.path.insert(0, parent)
    spec = importlib.util.spec_from_file_location(name, ROOT / rel_path)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


quality_check = _load_module("quality_check_fuzz", "tools/quality-check.py")
site_inventory = _load_module("site_inventory_fuzz", "tools/site-inventory.py")
build_report = _load_module("build_report_fuzz", "tools/build-conference-report.py")


class CorpusReplayTests(unittest.TestCase):
    """Ensure HTML, image, and JSON validators handle adversarial inputs without unhandled crashes."""

    def test_html_parser_corpus_replay(self) -> None:
        samples = [
            path.read_text(encoding="utf-8", errors="replace")
            for path in sorted(CORPUS.glob("*.html"))
        ]
        self.assertGreaterEqual(len(samples), 2)
        for sample in samples:
            page_parser = quality_check.PageParser()
            page_parser.feed(sample)
            inv_parser = site_inventory.InventoryParser()
            inv_parser.feed(sample)

    def test_malformed_binary_headers_fail_cleanly(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            bad_jpg = Path(tmp) / "truncated.jpg"
            bad_webp = Path(tmp) / "corrupt.webp"
            for payload in (b"", b"not-a-jpeg", b"\xff\xd8\xff\xd9"):
                bad_jpg.write_bytes(payload)
                with self.assertRaises((SystemExit, ValueError)):
                    quality_check.jpeg_dimensions(bad_jpg)
            for payload in (b"", b"RIFF0000WAVE", b"RIFF\x10\x00\x00\x00WEBPZZZZ0000"):
                bad_webp.write_bytes(payload)
                with self.assertRaises((SystemExit, ValueError)):
                    quality_check.webp_dimensions(bad_webp)

    def test_conference_json_corpus_replay(self) -> None:
        for path in sorted(CORPUS.glob("*.json")):
            data = json.loads(path.read_text(encoding="utf-8"))
            if data.get("_expect_valid"):
                build_report.validate(data)
                rendered = build_report.render(data)
                self.assertNotIn("<script>alert(1)</script>", rendered)
            else:
                with self.assertRaises(SystemExit):
                    build_report.validate(data)


if __name__ == "__main__":
    unittest.main()
