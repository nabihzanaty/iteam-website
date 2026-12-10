#!/usr/bin/env python3
"""Inline local images into an HTML proposal so it is a single portable file.

Rewrites every src="..." / url(...) that points at a local image into a base64
data URI, resolving paths against the skill's assets/ folder first and then
against the HTML file's own directory.

    python inline-assets.py proposal-Acme-2026-09-23.html

Edits in place by default; pass -o to write a copy instead.
"""

import argparse
import base64
import mimetypes
import re
import sys
from pathlib import Path

SKILL_ASSETS = Path(__file__).resolve().parent.parent / "assets"
PATTERN = re.compile(r"""(src=|url\()(["']?)([^"')]+\.(?:png|jpg|jpeg|gif|svg|webp))\2""", re.I)


def resolve(ref: str, html_dir: Path) -> Path | None:
    for base in (html_dir, SKILL_ASSETS, SKILL_ASSETS.parent):
        candidate = (base / ref).resolve()
        if candidate.is_file():
            return candidate
    # bare filename anywhere under assets/
    matches = list(SKILL_ASSETS.glob(Path(ref).name))
    return matches[0] if matches else None


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("html", type=Path)
    ap.add_argument("-o", "--out", type=Path, help="write here instead of editing in place")
    args = ap.parse_args()

    if not args.html.is_file():
        print(f"error: {args.html} not found", file=sys.stderr)
        return 1

    html_dir = args.html.resolve().parent
    text = args.html.read_text(encoding="utf-8")
    inlined, missing = [], []

    def swap(m: re.Match) -> str:
        prefix, quote, ref = m.group(1), m.group(2), m.group(3)
        if ref.startswith(("data:", "http://", "https://", "//")):
            return m.group(0)
        path = resolve(ref, html_dir)
        if path is None:
            missing.append(ref)
            return m.group(0)
        mime = mimetypes.guess_type(path.name)[0] or "application/octet-stream"
        data = base64.b64encode(path.read_bytes()).decode("ascii")
        inlined.append(f"{ref} ({path.stat().st_size // 1024} KB)")
        return f'{prefix}{quote}data:{mime};base64,{data}{quote}'

    result = PATTERN.sub(swap, text)
    target = args.out or args.html
    target.write_text(result, encoding="utf-8")

    for ref in inlined:
        print(f"  inlined  {ref}")
    for ref in missing:
        print(f"  MISSING  {ref}", file=sys.stderr)
    print(f"\n{target}  ({target.stat().st_size // 1024} KB)")
    return 1 if missing else 0


if __name__ == "__main__":
    raise SystemExit(main())
