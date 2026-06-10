#!/usr/bin/env python3
"""Full render pipeline: concatenate draft, render Mermaid, copy images."""

import re
import shutil
import subprocess
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
DRAFT = BASE / "draft"
RENDER = BASE / "render"
PHOTO = RENDER / "photo"
COMBINED_DRAFT = BASE / "combined_draft.md"
COMBINED_OUT = RENDER / "combined_manual.md"

ORDER = [
    "chapter_1.md",
    "chapter_2.md",
    "chapter_3.md",
    "chapter_4.md",
    "chapter_5.md",
    "bibliography.md",
    "appendix_a.md",
]


def strip_frontmatter(text: str) -> str:
    return re.sub(r"\A---\n.*?\n---\n\n?", "", text, count=1, flags=re.DOTALL)


RENDER.mkdir(exist_ok=True)
PHOTO.mkdir(parents=True, exist_ok=True)

parts = []
for filename in ORDER:
    path = DRAFT / filename
    if path.exists():
        parts.append(strip_frontmatter(path.read_text(encoding="utf-8")).rstrip())

COMBINED_DRAFT.write_text("\n\n---\n\n".join(parts) + "\n", encoding="utf-8")

result = subprocess.run(
    [sys.executable, str(BASE / "tools" / "render_mermaid.py"), str(COMBINED_DRAFT), str(COMBINED_OUT), str(PHOTO)],
    check=False,
)
if result.returncode != 0:
    print("ERROR: render_mermaid.py failed", file=sys.stderr)
    sys.exit(result.returncode)

text = COMBINED_OUT.read_text(encoding="utf-8")
text = text.replace("../assets/images/", "./photo/")
COMBINED_OUT.write_text(text, encoding="utf-8")

assets = BASE / "assets" / "images"
if assets.exists():
    for src in assets.glob("*"):
        if src.is_file():
            shutil.copy2(src, PHOTO / src.name)

COMBINED_DRAFT.unlink(missing_ok=True)

print(f"render/combined_manual.md {len(text.splitlines())} lines")
print(f"render/photo {len(list(PHOTO.glob('*')))} file(s)")

