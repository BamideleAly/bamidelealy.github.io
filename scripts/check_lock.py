#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Bamidele Aly
# SPDX-License-Identifier: MIT
"""Enforce AGENTS.md section 11 dependency baseline across npm and pip manifests."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASELINE_PATH = ROOT / "dependency-baseline.json"
REQ_NAME_RE = re.compile(r"^([A-Za-z0-9_.-]+(?:\[[A-Za-z0-9_,.-]+\])?)==([^\s#]+)$")


def npm_count() -> int:
    """Count third-party packages in package-lock.json."""
    lock = json.loads((ROOT / "package-lock.json").read_text(encoding="utf-8"))
    packages = lock.get("packages", {})
    return sum(1 for key in packages if key != "")


def pip_packages() -> list[str]:
    """Return pinned package names in requirements-dev.txt, requiring exact == pins."""
    names: list[str] = []
    for raw in (ROOT / "requirements-dev.txt").read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        match = REQ_NAME_RE.match(line)
        if not match:
            raise ValueError(f"Unpinned requirement in requirements-dev.txt: {line}")
        names.append(match.group(1))
    return names


def check_dependencies() -> list[str]:
    """Compare discovered npm and pip packages against dependency-baseline.json."""
    baseline = json.loads(BASELINE_PATH.read_text(encoding="utf-8"))
    errors: list[str] = []
    actual_npm = npm_count()
    expected_npm = baseline["npm"]
    if actual_npm > expected_npm:
        errors.append(
            f"package-lock.json has {actual_npm} packages, exceeding baseline {expected_npm}"
        )
    elif actual_npm < expected_npm:
        errors.append(
            f"package-lock.json dropped to {actual_npm}; lower baseline from {expected_npm}"
        )
    try:
        pip_list = pip_packages()
    except ValueError as exc:
        return [*errors, str(exc)]
    expected_pip = baseline["pip"]
    if len(pip_list) > expected_pip:
        errors.append(
            f"requirements-dev.txt has {len(pip_list)} packages, exceeding baseline {expected_pip}"
        )
    elif len(pip_list) < expected_pip:
        errors.append(
            f"requirements-dev.txt dropped to {len(pip_list)}; lower baseline from {expected_pip}"
        )
    inventory = baseline.get("inventory", {})
    errors.extend(
        f"undocumented dependency in requirements-dev.txt: {pkg}"
        for pkg in pip_list
        if pkg not in inventory
    )
    return errors


def main() -> int:
    """Run dependency baseline checks."""
    errors = check_dependencies()
    for err in errors:
        print(err)
    if not errors:
        print("dependencies: within baseline (npm=0, pip=2)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
