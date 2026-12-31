# SPDX-FileCopyrightText: 2026 Bamidele Aly
# SPDX-License-Identifier: MIT
"""Unit tests for staging, brand sync, post-build, SEO gate, complexity, and demo scripts."""

from __future__ import annotations

import importlib.util
import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def _load_module(name: str, rel_path: str):
    parent = str((ROOT / rel_path).parent)
    if parent not in sys.path:
        sys.path.insert(0, parent)
    spec = importlib.util.spec_from_file_location(name, ROOT / rel_path)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


stage_site = _load_module("stage_site", "scripts/stage-site.py")
brand_sync = _load_module("brand_sync", "scripts/brand_sync.py")
post_build = _load_module("post_build", "scripts/post_build.py")
check_seo = _load_module("check_seo", "scripts/check_seo.py")
check_docs = _load_module("check_docs", "scripts/check_docs.py")
check_complexity = _load_module("check_complexity", "scripts/check_complexity.py")
check_lock = _load_module("check_lock", "scripts/check_lock.py")
release_notes = _load_module("release_notes", "scripts/release_notes.py")
render_demo = _load_module("render_demo", "scripts/render_demo.py")


class StandardsScriptsTests(unittest.TestCase):
    """Exercise staging determinism, brand sync, SEO gate, and compliance checks."""

    def test_stage_site_is_idempotent_and_excludes_repo_files(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            out_dir = Path(tmp) / "site"
            files_a = stage_site.stage_site(out_dir)
            digest_a = stage_site.verify_staged_tree(out_dir, files_a)
            files_b = stage_site.stage_site(out_dir)
            digest_b = stage_site.verify_staged_tree(out_dir, files_b)
            self.assertEqual(digest_a, digest_b)
            self.assertFalse((out_dir / "_headers").exists())
            self.assertFalse((out_dir / "CNAME").exists())
            self.assertTrue((out_dir / ".well-known" / "security.txt").is_file())
            archive_a = Path(tmp) / "a.tar.gz"
            archive_b = Path(tmp) / "b.tar.gz"
            sha_a = stage_site.write_deterministic_archive(
                out_dir, files_a, archive_a, 1_700_000_000
            )
            sha_b = stage_site.write_deterministic_archive(
                out_dir, files_b, archive_b, 1_700_000_000
            )
            self.assertEqual(sha_a, sha_b)

    def test_brand_sync_and_seo_gate_and_post_build_idempotence(self) -> None:
        self.assertEqual(
            brand_sync.main(
                [str(ROOT / "brand.toml"), str(ROOT / "content"), "--check"]
            ),
            0,
        )
        with tempfile.TemporaryDirectory() as tmp:
            pub = Path(tmp)
            sample = pub / "404.html"
            sample.write_text(
                '<!DOCTYPE html><html lang="en-GB"><head><title>404</title>'
                '<link rel="sbom" href="/sbom.cdx.json">\n</head><body></body></html>',
                encoding="utf-8",
            )
            post_build.normalize_html_file(sample, pub)
            pass_one = sample.read_text(encoding="utf-8")
            post_build.normalize_html_file(sample, pub)
            pass_two = sample.read_text(encoding="utf-8")
            self.assertEqual(pass_one, pass_two)
        self.assertEqual(post_build.main(), 0)
        self.assertEqual(check_seo.main([str(ROOT / "public")]), 0)

    def test_version_and_workflow_pins_and_security_txt(self) -> None:
        self.assertEqual(check_docs.version_errors(), [])
        self.assertEqual(check_docs.pr_template_errors(), [])
        self.assertEqual(check_docs.security_txt_errors(), [])
        self.assertEqual(check_docs.workflow_pin_errors(), [])

    def test_dependency_lock_matches_baseline(self) -> None:
        self.assertEqual(check_lock.check_dependencies(), [])

    def test_complexity_passes_with_empty_baseline(self) -> None:
        self.assertEqual(check_complexity.main(), 0)
        stdlib_metrics = check_complexity._measure_stdlib(
            "def f(x):\n    if x:\n        return 1\n    elif x == 0:\n        return 0\n    return -1\n"
        )
        self.assertIn("f", stdlib_metrics)

    def test_release_title_and_notes_follow_invariants(self) -> None:
        title = release_notes.release_title("v0.0.4")
        self.assertEqual(title, "bamidelealy.github.io 0.0.4")
        self.assertFalse(title.startswith("v"))
        notes = release_notes.render_notes(
            "v0.0.4", f"{'a' * 64}  bamidelealy-site-v0.0.4.tar.gz"
        )
        self.assertIn("## Highlights ⭐️", notes)
        self.assertIn("## What's Changed", notes)
        self.assertIn("## Checksums", notes)
        self.assertIn("**Full Changelog**:", notes)
        self.assertNotIn("\u2014", notes)

    def test_demo_svg_reflects_measured_counts(self) -> None:
        pages, pdfs, version = render_demo.site_counts()
        self.assertEqual(pages, 66)
        self.assertEqual(pdfs, 36)
        svg = render_demo.render_demo_svg(pages, pdfs, version)
        self.assertIn(">66<", svg)
        self.assertIn(">36<", svg)

    def test_cli_entrypoints_and_sbom(self) -> None:
        self.assertEqual(check_docs.main(), 0)
        self.assertEqual(check_lock.main(), 0)
        self.assertEqual(release_notes.main(["--check"]), 0)
        self.assertEqual(release_notes.main(["--title"]), 0)
        with tempfile.TemporaryDirectory() as tmp:
            out_site = Path(tmp) / "site"
            archive = Path(tmp) / "site.tar.gz"
            sbom = Path(tmp) / "site.cdx.json"
            rc = stage_site.main(
                [
                    "--out",
                    str(out_site),
                    "--verify-idempotent",
                    "--archive",
                    str(archive),
                    "--sbom",
                    str(sbom),
                ]
            )
            self.assertEqual(rc, 0)
            self.assertTrue(archive.is_file())
            self.assertTrue(sbom.is_file())
            sbom_data = json.loads(sbom.read_text(encoding="utf-8"))
            self.assertEqual(sbom_data.get("bomFormat"), "CycloneDX")
            self.assertEqual(sbom_data.get("specVersion"), "1.5")
            self.assertTrue(
                str(sbom_data.get("serialNumber", "")).startswith("urn:uuid:")
            )


if __name__ == "__main__":
    unittest.main()
