#!/usr/bin/env python3
"""The book's one word counter: prose words per view against the plan's budget.

  wordcount.py <dir>                      # the assembled build/book.html
  wordcount.py <dir> --files parts/ch-01.html …   # fragments
  wordcount.py <dir> --json               # machine-readable

Prose is text minus pre, code, svg, script and style. A chapter's budget is its body plus the
tier size of each of its entries (bottom up, as plan_check.py sums it). Use only this script for
budgets and reports; validate.py imports the same counter. Exit 0; it reports, validate refuses.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from bookcore import Book, die, prose_words  # noqa: E402


def table(b: Book, words) -> dict:
    vm = b.view_map()
    rows, total, core, plan_total = [], 0, 0, 0
    for vid, n in words.items():
        v = vm.get(vid)
        if v is None or v.get("kind") == "generated":
            continue
        budget = b.budget_of(v)
        rows.append({"view": vid, "kind": v.get("kind"), "words": n, "budget": budget,
                     "delta": (n - budget) / budget if budget else None, "core": b.is_core(v)})
        total += n
        plan_total += budget
        if b.is_core(v):
            core += n
    chapters = []
    for v in b.views():
        if v.get("kind") != "chapter" or v["id"] not in words:
            continue
        got = words[v["id"]] + sum(words.get(e["id"], 0) for e in b.views()
                                   if e.get("kind") == "entry" and e.get("chapter") == v["id"])
        want = b.chapter_total(v)
        chapters.append({"chapter": v["id"], "words": got, "budget": want, "delta": (got - want) / want if want else None})
    bud = b.book.get("budget", {})
    return {"views": rows, "chapters": chapters, "total": total, "core": core,
            "budget_total": int(bud.get("total", 0)), "budget_core": int(bud.get("core", 0)),
            "tolerance": float(bud.get("tolerance", 0.10))}


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("dir")
    ap.add_argument("--files", nargs="+")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()
    b = Book(args.dir)
    paths = [Path(f) if Path(f).is_absolute() else b.root / f for f in args.files] if args.files else [b.book_html]
    for p in paths:
        if not p.is_file():
            die(f"missing {p}")
    t = table(b, prose_words(paths))
    if args.json:
        print(json.dumps(t, ensure_ascii=False, indent=2))
        return 0
    pct = lambda d: "" if d is None else f"{d:+.0%}"  # noqa: E731
    print(f"{'view':<34} {'kind':<8} {'words':>7} {'budget':>7} {'delta':>6}")
    for r in t["views"]:
        print(f"{r['view']:<34} {r['kind']:<8} {r['words']:>7} {r['budget']:>7} {pct(r['delta']):>6}{'  *' if r['core'] else ''}")
    print("\nChapters with their entries:")
    for r in t["chapters"]:
        print(f"  {r['chapter']:<8} {r['words']:>7} of {r['budget']:>7} {pct(r['delta']):>6}")
    print(f"\nTotal {t['total']} (book.json budget {t['budget_total']}); core route {t['core']} (budget {t['budget_core']}); * core")
    return 0


if __name__ == "__main__":
    sys.exit(main())
