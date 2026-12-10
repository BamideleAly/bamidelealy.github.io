#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Bamidele Aly
# SPDX-License-Identifier: MIT
"""Enforce AGENTS.md section 0.4 complexity ceilings across Python sources."""

from __future__ import annotations

import ast
import json
import sys
from pathlib import Path

try:
    import complexipy
    from radon.complexity import cc_visit
    from radon.metrics import h_visit
except ImportError:  # pragma: no cover - stdlib AST fallback used when radon is absent
    complexipy = None
    cc_visit = None
    h_visit = None

ROOT = Path(__file__).resolve().parents[1]
BASELINE = ROOT / "complexity-baseline.json"
SOURCES = ("tools", "scripts", "tests", "fuzz")
CEILINGS = {"cyclomatic": 10, "cognitive": 15, "halstead": 30.0, "lines": 60}
FILE_LINES = 500
BRANCH_NODES = (
    ast.If,
    ast.For,
    ast.AsyncFor,
    ast.While,
    ast.ExceptHandler,
    ast.IfExp,
    ast.comprehension,
)


def _ast_cyclomatic(func: ast.AST) -> int:
    score = 1
    for node in ast.walk(func):
        if isinstance(node, BRANCH_NODES):
            score += 1
        elif isinstance(node, ast.BoolOp):
            score += len(node.values) - 1
    return score


def _ast_cognitive(node: ast.AST, depth: int = 0) -> int:
    total = 0
    for child in ast.iter_child_nodes(node):
        if (
            isinstance(child, ast.If)
            and isinstance(node, ast.If)
            and child in node.orelse
        ):
            total += 1 + _ast_cognitive(child, depth)
        elif isinstance(child, BRANCH_NODES):
            total += 1 + depth + _ast_cognitive(child, depth + 1)
        elif isinstance(child, ast.BoolOp):
            total += 1 + _ast_cognitive(child, depth)
        else:
            total += _ast_cognitive(child, depth)
    return total


def _measure_stdlib(code: str) -> dict[str, dict[str, float]]:
    tree = ast.parse(code)
    metrics: dict[str, dict[str, float]] = {}
    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            span = (node.end_lineno or node.lineno) - node.lineno + 1
            metrics[node.name] = {
                "cyclomatic": _ast_cyclomatic(node),
                "cognitive": _ast_cognitive(node),
                "lines": span,
            }
    return metrics


def _apply_halstead_and_cognitive(
    path: Path, code: str, metrics: dict[str, dict[str, float]]
) -> None:
    for name, report in h_visit(code).functions:
        for key, entry in metrics.items():
            if key.split(".")[-1] == name:
                entry["halstead"] = round(report.difficulty, 2)
    for func in complexipy.file_complexity(str(path)).functions:
        for key, entry in metrics.items():
            if key.split(".")[-1] == func.name.split("::")[-1]:
                entry["cognitive"] = func.complexity


def measure_file(path: Path) -> dict[str, dict[str, float]]:
    """Measure per-function complexity metrics for one Python source file."""
    code = path.read_text(encoding="utf-8")
    if cc_visit is None or h_visit is None or complexipy is None:
        return _measure_stdlib(code)
    metrics: dict[str, dict[str, float]] = {}
    for block in cc_visit(code):
        if block.__class__.__name__ == "Class":
            continue
        name = getattr(block, "fullname", block.name)
        metrics[name] = {
            "cyclomatic": block.complexity,
            "lines": block.endline - block.lineno + 1,
        }
    _apply_halstead_and_cognitive(path, code, metrics)
    return metrics


def find_offences(
    rel: str, metrics: dict[str, dict[str, float]]
) -> dict[str, dict[str, float]]:
    """Return functions whose metrics exceed CEILINGS."""
    found: dict[str, dict[str, float]] = {}
    for name, values in metrics.items():
        over = {metric: val for metric, val in values.items() if val > CEILINGS[metric]}
        if over:
            found[f"{rel}::{name}"] = over
    return found


def compare_baseline(
    found: dict[str, dict[str, float]], baseline: dict[str, dict[str, float]]
) -> list[str]:
    """Report regressions above baseline and stale baseline entries that must shrink."""
    errors = []
    for key, over in found.items():
        for metric, val in over.items():
            allowed = baseline.get(key, {}).get(metric)
            if allowed is None or val > allowed:
                errors.append(
                    f"{key}: {metric} {val} exceeds {CEILINGS[metric]} (baseline {allowed})"
                )
    for key, recorded in baseline.items():
        for metric in recorded:
            if metric not in found.get(key, {}):
                errors.append(
                    f"{key}: {metric} now meets ceiling; shrink {BASELINE.name}"
                )
    return errors


def main() -> int:
    """Check every Python source file against file-length and function complexity ceilings."""
    baseline = json.loads(BASELINE.read_text(encoding="utf-8"))
    found: dict[str, dict[str, float]] = {}
    errors: list[str] = []
    for directory in SOURCES:
        folder = ROOT / directory
        if not folder.is_dir():
            continue
        for path in sorted(folder.rglob("*.py")):
            rel = path.relative_to(ROOT).as_posix()
            line_count = len(path.read_text(encoding="utf-8").splitlines())
            if line_count > FILE_LINES:
                errors.append(f"{rel}: {line_count} lines exceeds {FILE_LINES}")
            found.update(find_offences(rel, measure_file(path)))
    errors.extend(compare_baseline(found, baseline))
    for err in errors:
        print(err)
    if not errors:
        print(f"complexity: every function within {CEILINGS}")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
