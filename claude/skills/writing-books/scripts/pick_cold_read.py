#!/usr/bin/env python3
"""Pick pages for the cold read and extract them, so the reader sees the page and nothing else.

  pick_cold_read.py <dir> [--n 3] [--seed S] [--only id,id]   # --only: a pilot's views

Candidates are full entry pages (tier F); a book without them uses its chapters. The picks spread
over the parts, chosen at random here (a workflow script has no randomness of its own). Each page
is written to build/coldread/<id>.html with its view's HTML only: no notes, no sources, no brief.
The picks are recorded in status.json under "cold_read_picks".
"""
from __future__ import annotations

import argparse
import random
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from bookcore import Book, die  # noqa: E402


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("dir")
    ap.add_argument("--n", type=int, default=3)
    ap.add_argument("--seed")
    ap.add_argument("--only", help="comma-separated view ids to pick from (a pilot)")
    a = ap.parse_args()
    b = Book(a.dir)
    if not b.book_html.is_file():
        die("missing build/book.html; assemble first")
    vm = b.view_map()
    only = set(a.only.split(",")) if a.only else None
    views = [v for v in b.views() if only is None or v["id"] in only]
    cands = [v for v in views if v.get("kind") == "entry" and v.get("tier") == "F"] or \
            [v for v in views if v.get("kind") == "chapter"]
    if not cands:
        die("no page to pick: no full entry page or chapter among the views")
    part_of = lambda v: vm.get(v.get("chapter"), v).get("part", "")  # noqa: E731
    rng = random.Random(a.seed)
    by_part = {}
    for v in cands:
        by_part.setdefault(part_of(v), []).append(v)
    groups = list(by_part.values())
    rng.shuffle(groups)
    picks = []
    while len(picks) < min(a.n, len(cands)):
        for g in groups:
            left = [v for v in g if v not in picks]
            if left and len(picks) < a.n:
                picks.append(rng.choice(left))
    page = b.book_html.read_text(encoding="utf-8")
    out = b.build / "coldread"
    out.mkdir(parents=True, exist_ok=True)
    for v in picks:
        m = re.search(r'<section[^>]*\bdata-view="' + re.escape(v["id"]) + r'".*?</section>', page, re.S)
        if not m:
            die(f"{v['id']} is not in build/book.html")
        (out / f"{v['id']}.html").write_text(m.group(0) + "\n", encoding="utf-8")
        print(f"{v['id']}\t{out / (v['id'] + '.html')}")
    st = b.status()
    st["cold_read_picks"] = [v["id"] for v in picks]
    b.save_status(st)
    return 0


if __name__ == "__main__":
    sys.exit(main())
