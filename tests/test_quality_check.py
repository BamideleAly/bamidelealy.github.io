# SPDX-FileCopyrightText: 2026 Bamidele Aly
# SPDX-License-Identifier: MIT
"""Unit tests for static quality-check, site-inventory, and conference-report helpers."""

from __future__ import annotations

import importlib.util
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"


def _load_module(name: str, rel_path: str):
    parent = str((ROOT / rel_path).parent)
    if parent not in sys.path:
        sys.path.insert(0, parent)
    spec = importlib.util.spec_from_file_location(name, ROOT / rel_path)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


quality_check = _load_module("quality_check", "tools/quality-check.py")
site_inventory = _load_module("site_inventory", "tools/site-inventory.py")
build_report = _load_module("build_report", "tools/build-conference-report.py")


class QualityCheckTests(unittest.TestCase):
    """Verify contrast math, local path resolution, image headers, and parsers."""

    def test_contrast_ratio_aaa_black_on_white(self) -> None:
        self.assertGreaterEqual(quality_check.contrast_ratio("#000000", "#fff"), 21)

    def test_local_target_resolves_root_and_external(self) -> None:
        target = quality_check.local_target(
            PUBLIC / "notes" / "index.html", "/privacy/"
        )
        self.assertEqual(target, PUBLIC / "privacy" / "index.html")
        self.assertIsNone(
            quality_check.local_target(
                PUBLIC / "index.html", "https://bamidelealy.com/"
            )
        )
        self.assertIsNone(quality_check.local_target(PUBLIC / "index.html", "#main"))

    def test_local_target_resolves_directory_index(self) -> None:
        target = quality_check.local_target(PUBLIC / "index.html", "notes/")
        self.assertEqual(target, PUBLIC / "notes" / "index.html")

    def test_report_image_dimension_expectations(self) -> None:
        base = ROOT / "assets" / "reports" / "commercialising-quantum-global-2026"
        self.assertEqual(
            quality_check.expected_report_dimensions(base / "uk-quantum-strategy.jpg"),
            (2048, 1365),
        )
        self.assertEqual(
            quality_check.expected_report_dimensions(
                base / "uk-quantum-strategy-760.webp"
            ),
            (760, 507),
        )
        self.assertEqual(
            quality_check.expected_report_dimensions(
                base / "uk-quantum-strategy-600.jpg"
            ),
            (600, 400),
        )

    def test_jpeg_and_webp_dimensions(self) -> None:
        base = ROOT / "assets" / "reports" / "commercialising-quantum-global-2026"
        self.assertEqual(
            quality_check.jpeg_dimensions(base / "uk-quantum-strategy-600.jpg"),
            (600, 400),
        )
        self.assertEqual(
            quality_check.webp_dimensions(base / "uk-quantum-strategy-600.webp"),
            (600, 400),
        )

    def test_public_html_pages_excludes_templates(self) -> None:
        pages = quality_check.public_html_pages()
        self.assertEqual(len(pages), 54)
        self.assertTrue(all("tools" not in p.parts for p in pages))

    def test_site_inventory_parses_index(self) -> None:
        summary = site_inventory.page_inventory(PUBLIC / "index.html")
        self.assertEqual(summary["lang"], "en-GB")
        self.assertEqual(summary["h1_count"], 1)
        self.assertTrue(summary["reader_content"])

    def test_conference_report_compiler_validates_example(self) -> None:
        example_path = ROOT / "data" / "conference-reports" / "example.json"
        example = json.loads(example_path.read_text(encoding="utf-8"))
        build_report.validate(example)
        rendered = build_report.render(example)
        self.assertIn("<!DOCTYPE html>", rendered)
        self.assertIn('role="article"', rendered)
        self.assertEqual(build_report.main([str(example_path), "--check"]), 0)
        for report_json in sorted(
            (ROOT / "data" / "conference-reports").glob("*.json")
        ):
            self.assertEqual(build_report.main([str(report_json), "--check"]), 0)
        bad_path = {**example, "canonical_path": "notes/legacy.html"}
        with self.assertRaises(SystemExit):
            build_report.validate(bad_path)
        bad_locales = {**example, "locales": {"en-GB": "content/notes/missing.md"}}
        with self.assertRaises(SystemExit):
            build_report.validate(bad_locales)

    def test_full_static_quality_and_inventory_entrypoints(self) -> None:
        self.assertEqual(quality_check.main(), 0)
        self.assertEqual(site_inventory.main(), 0)


if __name__ == "__main__":
    unittest.main()
