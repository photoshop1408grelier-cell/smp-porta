#!/usr/bin/env python3
"""Check local Markdown links in repository documentation."""
from pathlib import Path
import re
import sys
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
LINK = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
errors = []

for document in sorted(ROOT.rglob("*.md")):
    if ".git" in document.parts:
        continue
    for raw in LINK.findall(document.read_text(encoding="utf-8")):
        target = raw.strip().split(maxsplit=1)[0].strip("<>")
        parsed = urlsplit(target)
        if parsed.scheme or parsed.netloc or not parsed.path:
            continue
        candidate = (document.parent / unquote(parsed.path)).resolve()
        try:
            candidate.relative_to(ROOT.resolve())
        except ValueError:
            errors.append(f"{document.relative_to(ROOT)}: link escapes repository: {target}")
            continue
        if not candidate.exists():
            errors.append(f"{document.relative_to(ROOT)}: missing local target: {target}")

if errors:
    print("\n".join(errors))
    sys.exit(1)
print("All local Markdown links resolve.")
