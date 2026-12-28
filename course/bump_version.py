#!/usr/bin/env python3
"""Raise the course version by one step and record why.

    python course/bump_version.py patch "Fixed the link to the Timeline in Module 2"
    python course/bump_version.py minor "Added a chapter on images and figures"

minor: a new feature (a chapter, a page, something new in the dashboard).
patch: a fix or a change to what is already there.
major: the course is restructured (modules added, removed or reordered).

It updates VERSION, the title line of README.md and CHANGELOG.md, then rebuilds
the dashboard. Several changes that belong together can share one version: run
it once and add the other lines to the new changelog section by hand.
"""
from __future__ import annotations

import argparse
import re
import subprocess
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LEVELS = ("major", "minor", "patch")


def next_version(current: str, level: str) -> str:
    major, minor, patch = (int(part) for part in current.strip().split("."))
    if level == "major":
        return f"{major + 1}.0.0"
    if level == "minor":
        return f"{major}.{minor + 1}.0"
    if level == "patch":
        return f"{major}.{minor}.{patch + 1}"
    raise ValueError(f"unknown level {level!r}; use one of {', '.join(LEVELS)}")


def add_changelog_section(changelog: str, version: str, summary: str, today: str) -> str:
    """Put a new section above the newest one."""
    section = f"## [{version}] - {today}\n\n- {summary.strip()}\n\n"
    first = re.search(r"(?m)^## \[", changelog)
    if first is None:
        return changelog.rstrip() + "\n\n" + section
    return changelog[:first.start()] + section + changelog[first.start():]


def main() -> None:
    parser = argparse.ArgumentParser(description="Raise the course version and record why.")
    parser.add_argument("level", choices=LEVELS)
    parser.add_argument("summary", help="One line for the changelog: what changed, in plain words")
    parser.add_argument("--no-build", action="store_true", help="Do not rebuild the dashboard")
    args = parser.parse_args()

    version_file, readme, changelog = ROOT / "VERSION", ROOT / "README.md", ROOT / "CHANGELOG.md"
    old = version_file.read_text(encoding="utf-8").strip()
    new = next_version(old, args.level)

    version_file.write_text(new + "\n", encoding="utf-8")
    text = readme.read_text(encoding="utf-8")
    readme.write_text(re.sub(r"\A# Decoding AI · v[0-9.]+", f"# Decoding AI · v{new}", text, count=1), encoding="utf-8")
    changelog.write_text(add_changelog_section(changelog.read_text(encoding="utf-8"), new, args.summary,
                                               date.today().isoformat()), encoding="utf-8")
    print(f"{old} -> {new}")
    if not args.no_build:
        sys.exit(subprocess.call([sys.executable, str(ROOT / "course" / "build_dashboard.py")]))


if __name__ == "__main__":
    main()
