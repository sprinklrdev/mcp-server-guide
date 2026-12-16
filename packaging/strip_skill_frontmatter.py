#!/usr/bin/env python3
"""Remove directory-disallowed SKILL.md frontmatter keys (in-place)."""
from __future__ import annotations

import re
import sys
from pathlib import Path

DISALLOWED_TOP = frozenset({"skill_version", "when_to_use", "metadata"})


def strip_frontmatter(text: str) -> str:
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n", text, re.DOTALL)
    if not m:
        return text
    body = text[m.end() :]
    kept: list[str] = []
    for line in m.group(1).splitlines():
        key = line.split(":", 1)[0].strip()
        if key in DISALLOWED_TOP:
            continue
        if key == "metadata":
            continue
        kept.append(line)
    # Drop orphaned metadata block lines (indented skill_version / when_to_use)
    filtered: list[str] = []
    skip_metadata = False
    for line in kept:
        if line.strip() == "metadata:":
            skip_metadata = True
            continue
        if skip_metadata:
            if line.startswith("  ") or line.startswith("\t"):
                continue
            skip_metadata = False
        key = line.split(":", 1)[0].strip()
        if key in {"skill_version", "when_to_use"}:
            continue
        filtered.append(line)
    return "---\n" + "\n".join(filtered) + "\n---\n" + body


def main() -> None:
    root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[1] / "skills"
    for path in sorted(root.rglob("SKILL.md")):
        original = path.read_text(encoding="utf-8")
        updated = strip_frontmatter(original)
        if updated != original:
            path.write_text(updated, encoding="utf-8")


if __name__ == "__main__":
    main()