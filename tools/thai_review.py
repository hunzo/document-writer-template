#!/usr/bin/env python3
"""Review Thai text for long lines/sentences that may be hard to format in DOCX."""

from pathlib import Path
import re
import sys

try:
    from pythainlp.tokenize import word_tokenize
except ImportError:
    print("ERROR: pythainlp not installed. Run: python3 -m pip install pythainlp", file=sys.stderr)
    sys.exit(1)

BASE = Path(__file__).resolve().parents[1]
DRAFT = BASE / "draft"
THAI = r"\u0E00-\u0E7F"
SENTENCE_SPLIT = re.compile(r"(?<=[.!?;:])\s+|(?<=ฯ)\s+|(?<=\))\s+(?=[ก-๙])")


def clean_markdown(line: str) -> str:
    text = re.sub(r"^#+\s*", "", line.strip())
    text = re.sub(r"`[^`]+`", " ", text)
    text = re.sub(r"!\[[^\]]*\]\([^)]*\)", " ", text)
    text = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", text)
    text = re.sub(r"[*_>~-]", " ", text)
    return re.sub(r"\s+", " ", text).strip()


findings = []
for path in sorted(DRAFT.glob("*.md")):
    in_fence = False
    for lineno, raw in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if raw.strip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence or raw.strip().startswith("|") or raw.strip().startswith("!["):
            continue
        text = clean_markdown(raw)
        if not re.search(f"[{THAI}]", text):
            continue
        if len(text) >= 360:
            findings.append((path, lineno, "long_line", len(text), text[:140]))
        parts = [p.strip() for p in SENTENCE_SPLIT.split(text) if p.strip()]
        longest = max(parts, key=len) if parts else text
        if len(longest) >= 260:
            findings.append((path, lineno, "long_sentence", len(longest), longest[:140]))
        tokens = word_tokenize(text, engine="newmm", keep_whitespace=False)
        if any(len(t) >= 28 and re.search(f"[{THAI}]", t) for t in tokens):
            findings.append((path, lineno, "long_token", 0, text[:140]))

for path, lineno, kind, length, excerpt in findings:
    metric = f" len={length}" if length else ""
    print(f"{kind} {path}:{lineno}{metric}: {excerpt}")

print(f"findings={len(findings)}")

