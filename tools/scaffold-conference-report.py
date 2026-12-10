#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Bamidele Aly
# SPDX-License-Identifier: MIT
"""Create a starter conference-report page from the maintained template."""

from __future__ import annotations

import argparse
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TEMPLATE = ROOT / "tools" / "templates" / "conference-report.html"


def template_replacements(
    slug: str, title: str, description: str, date: str, lang: str
) -> dict[str, str]:
    """Build placeholder replacement mapping for a new conference report page."""
    return {
        "{{LANG}}": lang,
        "{{TITLE}}": title,
        "{{DESCRIPTION}}": description,
        "{{CANONICAL_PATH}}": f"notes/{slug}.html",
        "{{SLUG}}": slug,
        "{{VERSION}}": "2026071909",
        "{{SOCIAL_ALT}}": title,
        "{{DATE}}": date,
        "{{KEYWORDS}}": title,
        "{{EYEBROW}}": "Field Report",
        "{{DEK}}": description,
        "{{READING_TIME}}": "10 min read",
        "{{DISPLAY_DATE}}": date,
        "{{AGENDA_HEADING}}": "Programme map",
        "{{AGENDA_INTRO}}": "List the talks, panels, interviews and moderators before the analysis.",
        "{{AGENDA_SUMMARY}}": "View the full session and speaker roster",
        "{{AGENDA_ARIA}}": "Named agenda",
        "{{SESSION_TITLE}}": "Panel. Session title",
        "{{SESSION_SPEAKERS}}": "Speaker names with verified profile links.",
        "{{THESIS_HEADING}}": "The thesis",
        "{{THESIS}}": "Write the central interpretation here.",
        "{{ANALYSIS_HEADING}}": "What matters operationally",
        "{{ANALYSIS}}": "Write the practical analysis here.",
        "{{FAQ_Q}}": "What should readers take away?",
        "{{FAQ_A}}": "Replace this with a specific answer grounded in the report.",
    }


def main(argv: list[str] | None = None) -> int:
    """Scaffold a starter conference report HTML file under notes/."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("slug", help="Article slug, for example my-conference-2026")
    parser.add_argument("--title", required=True)
    parser.add_argument("--description", required=True)
    parser.add_argument("--date", required=True, help="YYYY-MM-DD")
    parser.add_argument("--lang", default="en-GB")
    args = parser.parse_args(argv)
    output = ROOT / "notes" / f"{args.slug}.html"
    if output.exists():
        raise SystemExit(f"Refusing to overwrite {output.relative_to(ROOT)}")
    text = TEMPLATE.read_text(encoding="utf-8")
    for key, value in template_replacements(
        args.slug, args.title, args.description, args.date, args.lang
    ).items():
        text = text.replace(key, value)
    output.write_text(text, encoding="utf-8")
    print(output.relative_to(ROOT))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
