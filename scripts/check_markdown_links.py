#!/usr/bin/env python3
"""Check relative links and in-page heading anchors in this course.

Heading slugs follow GitHub's rule: lowercase, drop punctuation, then turn
each remaining whitespace character into a hyphen. Repeated headings get
-1, -2, and so on. External URLs are left alone.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LINK = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
HEADING = re.compile(r"^(#{1,6})\s+(.+?)\s*#*\s*$")
SKIP_DIRS = {".git", ".github"}


def github_slug(text: str) -> str:
    text = text.strip().lower()
    text = re.sub(r"<[^>]+>", "", text)
    text = text.replace("`", "")
    text = re.sub(r"[^\w\s-]", "", text, flags=re.UNICODE)
    return re.sub(r"\s", "-", text)


def heading_slugs(path: Path) -> set[str]:
    seen: dict[str, int] = {}
    slugs: set[str] = set()
    for line in path.read_text(encoding="utf-8").splitlines():
        match = HEADING.match(line)
        if not match:
            continue
        slug = github_slug(match.group(2))
        if not slug:
            continue
        count = seen.get(slug, 0)
        seen[slug] = count + 1
        slugs.add(slug if count == 0 else f"{slug}-{count}")
    return slugs


def markdown_files() -> list[Path]:
    files: list[Path] = []
    for path in ROOT.rglob("*.md"):
        if any(part in SKIP_DIRS for part in path.relative_to(ROOT).parts):
            continue
        files.append(path)
    return sorted(files)


def destination(raw: str) -> str | None:
    target = raw.strip()
    if not target or target.startswith(("#",)):
        return target
    if re.match(r"^[a-z][a-z0-9+.-]*:", target, flags=re.IGNORECASE):
        return None
    return target.split()[0]


def main() -> int:
    files = markdown_files()
    slugs = {path: heading_slugs(path) for path in files}
    errors: list[str] = []

    for path in files:
        text = path.read_text(encoding="utf-8")
        for lineno, line in enumerate(text.splitlines(), start=1):
            for match in LINK.finditer(line):
                if match.group(0).startswith("!"):
                    continue
                target = destination(match.group(1))
                if target is None:
                    continue
                file_part, _, anchor = target.partition("#")
                if file_part:
                    resolved = (path.parent / file_part).resolve()
                    try:
                        resolved.relative_to(ROOT)
                    except ValueError:
                        errors.append(f"{path.relative_to(ROOT)}:{lineno}: link leaves the repo: {target}")
                        continue
                    if not resolved.is_file():
                        errors.append(f"{path.relative_to(ROOT)}:{lineno}: missing file: {target}")
                        continue
                    if anchor and anchor not in slugs.get(resolved, set()):
                        errors.append(f"{path.relative_to(ROOT)}:{lineno}: missing anchor #{anchor} in {resolved.relative_to(ROOT)}")
                elif anchor and anchor not in slugs[path]:
                    errors.append(f"{path.relative_to(ROOT)}:{lineno}: missing anchor #{anchor}")

    if errors:
        print("\n".join(errors))
        print(f"\n{len(errors)} link problem(s).")
        return 1

    print(f"Checked {len(files)} markdown files. Relative links and heading anchors resolve.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
