#!/usr/bin/env python3
"""Export render/combined_manual.md to render/output.docx using pandoc."""

import shutil
import subprocess
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
RENDER = BASE / "render"
INPUT = RENDER / "combined_manual.md"
OUTPUT = RENDER / "output.docx"

if not INPUT.exists():
    print(f"ERROR: missing {INPUT}", file=sys.stderr)
    sys.exit(1)

if not shutil.which("pandoc"):
    print("ERROR: pandoc not found", file=sys.stderr)
    sys.exit(1)

subprocess.run(
    [
        "pandoc",
        str(INPUT.name),
        "--from",
        "markdown",
        "--to",
        "docx",
        "--output",
        str(OUTPUT.name),
        "--resource-path=.",
    ],
    cwd=RENDER,
    check=True,
)

print(f"Exported {OUTPUT}")

