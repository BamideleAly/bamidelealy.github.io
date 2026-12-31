#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Bamidele Aly
# SPDX-License-Identifier: MIT
"""Atheris coverage-guided fuzz target for HTML and conference JSON parsers."""

from __future__ import annotations

import importlib.util
import json
import sys
from pathlib import Path


def _resolve_root() -> Path:
    bundled = getattr(sys, "_MEIPASS", None)
    if bundled and (Path(bundled) / "tools" / "quality-check.py").is_file():
        return Path(bundled)
    source_root = Path("/src/bamidelealy")
    if (source_root / "tools" / "quality-check.py").is_file():
        return source_root
    return Path(__file__).resolve().parents[1]


ROOT = _resolve_root()


def load_target_module(module_name: str, relative_path: str) -> object:
    """Load a repository tool module by relative path."""
    parent = str((ROOT / relative_path).parent)
    if parent not in sys.path:
        sys.path.insert(0, parent)
    spec = importlib.util.spec_from_file_location(module_name, ROOT / relative_path)
    assert spec and spec.loader
    loaded = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(loaded)
    return loaded


QUALITY_CHECK = load_target_module("quality_check_atheris", "tools/quality-check.py")
SITE_INVENTORY = load_target_module("site_inventory_atheris", "tools/site-inventory.py")
BUILD_REPORT = load_target_module(
    "build_report_atheris", "tools/build-conference-report.py"
)


def test_one_input(payload: bytes) -> None:
    """Exercise HTML and conference-report JSON parsers on arbitrary bytes."""
    text = payload.decode("utf-8", errors="replace")
    QUALITY_CHECK.PageParser().feed(text)  # type: ignore[attr-defined]
    SITE_INVENTORY.InventoryParser().feed(text)  # type: ignore[attr-defined]
    try:
        parsed = json.loads(text)
    except (ValueError, RecursionError):
        return
    if not isinstance(parsed, dict):
        return
    try:
        BUILD_REPORT.validate(parsed)  # type: ignore[attr-defined]
    except SystemExit:
        return


def main() -> int:
    """Run Atheris when installed, or exit cleanly during dry inspection."""
    try:
        import atheris  # type: ignore[import-not-found]
    except ImportError:
        return 0
    atheris.Setup(sys.argv, test_one_input)
    atheris.Fuzz()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
