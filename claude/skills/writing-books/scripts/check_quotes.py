#!/usr/bin/env python3
"""Every quotation is found in the source's cached text, or is marked unverified. Exit 1 otherwise.

  check_quotes.py <dir> [--files parts/ch-03.html …]

A quote is <q data-source="id"> or <blockquote data-source="id"> in a fragment. The source is an
entry of sources/index.json ({"id", "title", "url"}) whose fetched text lives in
sources/cache/<id>.txt (fetch it once, save it there; the cache is what the check reads). A
translated quote carries the original in data-original="…", and the original is what is searched.
A quote that cannot be checked carries data-unverified="1"; the page labels it, and this script
lists it so the owner sees the count.
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from bookcore import Book, norm_text, parse  # noqa: E402


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("dir")
    ap.add_argument("--files", nargs="+")
    a = ap.parse_args()
    b = Book(a.dir)
    paths = [b.root / f for f in a.files] if a.files else [b.parts / f for f in b.files() if (b.parts / f).is_file()]
    d = parse(paths)
    index = {s["id"]: s for s in b.sources.get("sources", [])}
    cache = {}
    errors, unverified, ok = [], [], 0
    for q in d.quotes:
        at, where = q["attrs"], f"view {q['view']}, line {q['line']}"
        sid = at.get("data-source", "")
        text = at.get("data-original") or re.sub(r"\s+", " ", "".join(q["text"])).strip()
        if at.get("data-unverified"):
            unverified.append(f"{sid or '?'}: «{text[:60]}» ({where})")
            continue
        if not norm_text(text):
            errors.append(f"{sid or '?'}: an empty quote proves nothing; quote the words ({where})")
            continue
        if sid not in index:
            errors.append(f"data-source '{sid}' is not in sources/index.json ({where})")
            continue
        if sid not in cache:
            p = b.root / "sources" / "cache" / f"{sid}.txt"
            cache[sid] = norm_text(p.read_text(encoding="utf-8")) if p.is_file() else None
        if cache[sid] is None:
            errors.append(f"{sid}: no sources/cache/{sid}.txt; fetch the source or mark the quote data-unverified ({where})")
        elif norm_text(text) not in cache[sid]:
            errors.append(f"{sid}: «{text[:70]}» is not in the cached text ({where})")
        else:
            ok += 1
    print(f"quotes: {ok} found in their sources, {len(unverified)} marked unverified, {len(errors)} error(s)")
    for u in unverified:
        print(f"  unverified: {u}")
    for e in errors:
        print(f"  - {e}")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
