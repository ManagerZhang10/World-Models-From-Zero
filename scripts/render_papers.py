#!/usr/bin/env python3
"""Render the paper index as a Markdown table."""

from __future__ import annotations

import pathlib

from check_repo import parse_simple_papers_yaml


ROOT = pathlib.Path(__file__).resolve().parents[1]


def main() -> int:
    text = (ROOT / "data" / "papers.yaml").read_text(encoding="utf-8")
    papers = parse_simple_papers_yaml(text)
    print("| Year | Paper | Track | Difficulty | Note |")
    print("| --- | --- | --- | --- | --- |")
    for paper in papers:
        title = paper["title"]
        note = paper["note_path"]
        print(
            f"| {paper['year']} | [{title}]({paper['paper_url']}) | "
            f"{paper['track']} | {paper['difficulty']} | [{note}]({note}) |"
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

