#!/usr/bin/env python3
"""Lightweight repository checks without external dependencies."""

from __future__ import annotations

import pathlib
import re
import sys


ROOT = pathlib.Path(__file__).resolve().parents[1]
PAPERS = ROOT / "data" / "papers.yaml"


REQUIRED_KEYS = {
    "id",
    "title",
    "year",
    "venue",
    "track",
    "difficulty",
    "why_it_matters",
    "paper_url",
    "note_path",
    "status",
}


def parse_simple_papers_yaml(text: str) -> list[dict[str, str]]:
    papers: list[dict[str, str]] = []
    current: dict[str, str] | None = None
    for raw_line in text.splitlines():
        line = raw_line.rstrip()
        if line.startswith("  - id:"):
            if current:
                papers.append(current)
            current = {"id": line.split(":", 1)[1].strip().strip('"')}
            continue
        if current is None or not line.startswith("    "):
            continue
        if ":" not in line:
            continue
        key, value = line.strip().split(":", 1)
        value = value.strip()
        if value.startswith("["):
            current[key] = value
        else:
            current[key] = value.strip('"')
    if current:
        papers.append(current)
    return papers


def check_papers() -> list[str]:
    errors: list[str] = []
    if not PAPERS.exists():
        return [f"missing {PAPERS}"]
    papers = parse_simple_papers_yaml(PAPERS.read_text(encoding="utf-8"))
    if len(papers) < 12:
        errors.append(f"expected at least 12 papers, found {len(papers)}")
    seen: set[str] = set()
    for paper in papers:
        pid = paper.get("id", "<missing>")
        if pid in seen:
            errors.append(f"duplicate paper id: {pid}")
        seen.add(pid)
        missing = REQUIRED_KEYS - set(paper)
        if missing:
            errors.append(f"{pid}: missing keys {sorted(missing)}")
        note_path = paper.get("note_path")
        if note_path and not (ROOT / note_path).exists():
            errors.append(f"{pid}: missing note_path {note_path}")
        url = paper.get("paper_url", "")
        if url and not re.match(r"https?://", url):
            errors.append(f"{pid}: paper_url is not http(s): {url}")
    return errors


def main() -> int:
    errors = check_papers()
    if errors:
        print("Repo check failed:")
        for error in errors:
            print(f"- {error}")
        return 1
    print("Repo check passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

