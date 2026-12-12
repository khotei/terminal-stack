#!/usr/bin/env python3
"""Record a stage of the run in status.json; the imprint and validate.py --final read it.

  mark.py <dir> written  <view …> --by w3
  mark.py <dir> reviewed <view …> --by r1 [--fixed 12 --open 2]
  mark.py <dir> cold_read <view> --by c1 --matched yes|no [--note "the idea read"]

A view must be in registry.json. A reviewer must not be the view's author: mark.py refuses it.
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from bookcore import Book  # noqa: E402


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("dir")
    ap.add_argument("stage", choices=["written", "reviewed", "cold_read"])
    ap.add_argument("views", nargs="+")
    ap.add_argument("--by", required=True, help="the agent's key: w1, r1, c1 …")
    ap.add_argument("--fixed", type=int)
    ap.add_argument("--open", type=int)
    ap.add_argument("--matched", choices=["yes", "no"])
    ap.add_argument("--note", default="")
    a = ap.parse_args()
    b = Book(a.dir)
    vm = b.view_map()
    st = b.status()
    st.setdefault("views", {})
    bad = [v for v in a.views if v not in vm]
    if bad:
        print(f"error: not in registry.json: {', '.join(bad)}", file=sys.stderr)
        return 1
    if a.stage == "cold_read" and not a.matched:
        print("error: cold_read needs --matched yes|no", file=sys.stderr)
        return 1
    for v in a.views:
        rec = st["views"].setdefault(v, {})
        if a.stage == "reviewed" and rec.get("written", {}).get("by") == a.by:
            print(f"error: {a.by} wrote {v}; a reviewer is never the author", file=sys.stderr)
            return 1
        entry = {"by": a.by}
        if a.fixed is not None:
            entry["fixed"] = a.fixed
        if a.open is not None:
            entry["open"] = a.open
        if a.matched:
            entry["matched"] = a.matched == "yes"
        if a.note:
            entry["note"] = a.note
        rec[a.stage] = entry
    b.save_status(st)
    print(f"status.json: {a.stage} by {a.by}: {', '.join(a.views)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
