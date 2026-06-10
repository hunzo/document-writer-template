#!/usr/bin/env python3
"""Rebuild render/combined_manual.md from draft/*.md."""

import re
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
DRAFT = BASE / "draft"
RENDER = BASE / "render"
RENDER.mkdir(exist_ok=True)

ORDER = [
    "chapter_1.md",
    "chapter_2.md",
    "chapter_3.md",
    "chapter_4.md",
    "chapter_5.md",
    "bibliography.md",
    "appendix_a.md",
]

diagram_counter = 0


def strip_frontmatter(text: str) -> str:
    return re.sub(r"\A---\n.*?\n---\n\n?", "", text, count=1, flags=re.DOTALL)


def replace_mermaid(text: str) -> str:
    global diagram_counter

    def _replace(_match):
        global diagram_counter
        diagram_counter += 1
        return f"![Diagram](./photo/diagram_{diagram_counter}.png)"

    return re.sub(r"```mermaid\n.*?```", _replace, text, flags=re.DOTALL)


parts = []
for filename in ORDER:
    path = DRAFT / filename
    if not path.exists():
        continue
    content = strip_frontmatter(path.read_text(encoding="utf-8"))
    content = replace_mermaid(content)
    content = content.replace("../assets/images/", "./photo/")
    parts.append(content.rstrip())

output = "\n\n---\n\n".join(parts) + "\n"
(RENDER / "combined_manual.md").write_text(output, encoding="utf-8")

print(f"Done - {diagram_counter} Mermaid diagrams replaced")
print(f"Output: {RENDER / 'combined_manual.md'} ({len(output.splitlines())} lines)")

