#!/usr/bin/env python3
"""Render Mermaid blocks in Markdown with local Mermaid CLI."""

import argparse
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
DEFAULT_CONFIG = BASE / "mermaid-config.json"
DEFAULT_PUPPETEER_CONFIG = BASE / "puppeteer-config.json"


def find_mmdc_command():
    if shutil.which("mmdc"):
        return ["mmdc"]
    if shutil.which("npx"):
        return ["npx", "--no-install", "mmdc"]
    return None


def render_diagram(command, mermaid_code, output_path):
    with tempfile.NamedTemporaryFile("w", suffix=".mmd", encoding="utf-8", delete=False) as tmp:
        tmp.write(mermaid_code.strip() + "\n")
        tmp_path = Path(tmp.name)

    try:
        args = [*command, "-i", str(tmp_path), "-o", str(output_path), "-b", "white"]
        if DEFAULT_CONFIG.exists():
            args.extend(["-c", str(DEFAULT_CONFIG)])
        if DEFAULT_PUPPETEER_CONFIG.exists():
            args.extend(["-p", str(DEFAULT_PUPPETEER_CONFIG)])
        subprocess.run(args, check=True)
    finally:
        tmp_path.unlink(missing_ok=True)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("input_file")
    parser.add_argument("output_file")
    parser.add_argument("image_dir")
    args = parser.parse_args()

    command = find_mmdc_command()
    if not command:
        print("ERROR: Mermaid CLI not found. Install mmdc or @mermaid-js/mermaid-cli.", file=sys.stderr)
        return 1

    input_path = Path(args.input_file)
    output_path = Path(args.output_file)
    image_dir = Path(args.image_dir)
    image_dir.mkdir(parents=True, exist_ok=True)

    content = input_path.read_text(encoding="utf-8")
    pattern = re.compile(r"```mermaid\s*(.*?)\s*```", re.DOTALL)

    parts = []
    last_idx = 0
    for i, match in enumerate(pattern.finditer(content), start=1):
        parts.append(content[last_idx:match.start()])
        image_name = f"diagram_{i}.png"
        render_diagram(command, match.group(1), image_dir / image_name)
        parts.append(f"![Diagram](./photo/{image_name})")
        last_idx = match.end()

    parts.append(content[last_idx:])
    output_path.write_text("".join(parts), encoding="utf-8")
    print(f"Rendered {len(pattern.findall(content))} Mermaid diagram(s)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
