#!/usr/bin/env python3
"""Check rendered Markdown image paths and missing files."""

import re
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
RENDER = BASE / "render"
COMBINED = RENDER / "combined_manual.md"

if not COMBINED.exists():
    print(f"ERROR: missing {COMBINED}", file=sys.stderr)
    sys.exit(1)

text = COMBINED.read_text(encoding="utf-8")
forbidden = ["../assets/", "../manual/", "../manual-san-switch/"]
hits = [p for p in forbidden if p in text]
if hits:
    print("ERROR: forbidden paths found: " + ", ".join(hits), file=sys.stderr)
    sys.exit(1)

images = re.findall(r"!\[[^\]]*\]\(([^)]+)\)", text)
missing = []
for image in images:
    if image.startswith("./photo/") and not (RENDER / image[2:]).exists():
        missing.append(image)

print(f"image_refs={len(images)} missing={len(missing)}")
for item in missing:
    print(item)

sys.exit(1 if missing else 0)

