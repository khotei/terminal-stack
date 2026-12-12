#!/usr/bin/env python3
"""Check the plan before any text is written; exit 1 on any error.

  plan_check.py <dir>                    # check registry.json, terms.json, contract.json, outline.md
  plan_check.py <dir> --workflow-args    # also write build/workflow-args.json (writers, reviewers)

What it refuses:
- ids: duplicates, wrong form (chapter ch-NN, section <chapter>-sN, exercise ex-NN-k, entry and
  glossary prefixes), non-ASCII; an entry whose chapter does not exist;
- vocabulary: a family, status or tier missing from contract.json;
- ideas: a view or section without its one-sentence `idea`;
- budget, bottom up: chapter = body words + the tier size of each of its entries; the sum must
  match book.json budget.total (and budget.core for the core route) within budget.tolerance;
- exercises: two exercise goals that ask the same thing;
- terms: a duplicated slug, a forbidden synonym equal to another canonical term;
- outline.md: a chapter title the outline does not name.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from bookcore import Book, norm_text, WORD  # noqa: E402


def jaccard(a: str, b: str) -> float:
    x, y = set(WORD.findall(norm_text(a))), set(WORD.findall(norm_text(b)))
    return len(x & y) / len(x | y) if x and y else 0.0


def check(b: Book) -> tuple:
    errors, info = [], []
    c, views = b.contract, b.views()
    ids = c["ids"]
    seen = {}

    def claim(i: str, where: str):
        if i in seen:
            errors.append(f"duplicate id {i}: {seen[i]} and {where}")
        seen[i] = where
        if not re.fullmatch(r"[A-Za-z][A-Za-z0-9-]*", i):
            errors.append(f"id {i} ({where}) is not ASCII letters, digits and hyphens")

    chapters = {v["id"] for v in views if v.get("kind") == "chapter"}
    parts = {p["key"] for p in b.registry.get("parts", [])}
    fams, stats, tiers = c.get("families", {}), c.get("statuses", {}), c.get("tiers", {})
    for v in views:
        vid, kind = v.get("id", "?"), v.get("kind", "")
        claim(vid, f"view {vid}")
        if kind not in ("front", "chapter", "entry", "line", "back", "generated"):
            errors.append(f"{vid}: kind '{kind}' is not front, chapter, entry, line, back or generated")
        if kind == "chapter":
            if not re.fullmatch(ids["chapter"], vid):
                errors.append(f"{vid}: chapter id does not match {ids['chapter']}")
            if v.get("part") not in parts:
                errors.append(f"{vid}: part '{v.get('part')}' is not in registry parts")
            if not v.get("title"):
                errors.append(f"{vid}: no title")
        if kind in ("front", "chapter", "back") and not str(v.get("idea", "")).strip():
            errors.append(f"{vid}: no idea (one sentence the view must leave in the reader's head)")
        if kind in ("front", "chapter", "back") and not v.get("words"):
            errors.append(f"{vid}: no words (its own body budget)")
        sec_re = ids["section"].replace("{chapter}", re.escape(vid))
        for s in v.get("sections", []):
            claim(s.get("id", "?"), f"section of {vid}")
            if kind == "chapter" and not re.fullmatch(sec_re, s.get("id", "")):
                errors.append(f"{s.get('id')}: section id does not match {ids['section']} for {vid}")
            if not str(s.get("idea", "")).strip():
                errors.append(f"{s.get('id')}: section has no idea")
        for x in v.get("exercises", []):
            claim(x.get("id", "?"), f"exercise of {vid}")
            if not re.fullmatch(ids["exercise"], x.get("id", "")):
                errors.append(f"{x.get('id')}: exercise id does not match {ids['exercise']}")
            if not str(x.get("goal", "")).strip():
                errors.append(f"{x.get('id')}: exercise has no goal")
        if kind in ("entry", "line"):
            if not vid.startswith(ids["entry_prefix"]):
                errors.append(f"{vid}: entry id does not start with {ids['entry_prefix']}")
            if v.get("chapter") not in chapters:
                errors.append(f"{vid}: chapter '{v.get('chapter')}' does not exist")
            tier = v.get("tier", "L" if kind == "line" else "")
            if tier not in tiers:
                errors.append(f"{vid}: tier '{tier}' is not in contract tiers")
            if kind == "entry" and tier == "L":
                errors.append(f"{vid}: tier L is a line in its chapter (kind line), not a page")
            if fams and v.get("family") not in fams:
                errors.append(f"{vid}: family '{v.get('family')}' is not in contract families")
            if stats and v.get("status") not in stats:
                errors.append(f"{vid}: status '{v.get('status')}' is not in contract statuses")
            if not v.get("title") or not v.get("intent"):
                errors.append(f"{vid}: an entry needs title and intent")
            if kind == "entry" and not str(v.get("idea", "")).strip():
                errors.append(f"{vid}: no idea")
    if not chapters:
        errors.append("registry has no chapters")

    # terms
    gp = ids["glossary_prefix"]
    canon = {}
    for t in b.terms.get("terms", []):
        s = b.term_slug(t)
        claim(s, f"term {t.get('term')}")
        if not s.startswith(gp):
            errors.append(f"term {t.get('term')}: slug {s} does not start with {gp}")
        if not t.get("meaning"):
            errors.append(f"term {t.get('term')}: no meaning")
        canon[norm_text(t["term"])] = t["term"]
    for t in b.terms.get("terms", []) + b.terms.get("names", []):
        for f in t.get("forbidden", []):
            other = canon.get(norm_text(f.rstrip("*")))
            name = t.get("term") or t.get("canonical")
            if other and other != name:
                errors.append(f"'{f}' is forbidden for {name} but is the canonical word of {other}")

    # exercises asking the same thing
    goals = [(x["id"], x.get("goal", "")) for v in views for x in v.get("exercises", [])]
    for i in range(len(goals)):
        for j in range(i + 1, len(goals)):
            if jaccard(goals[i][1], goals[j][1]) >= 0.6:
                errors.append(f"exercises {goals[i][0]} and {goals[j][0]} have the same goal: '{goals[i][1]}'")

    # budget, bottom up
    bud = b.book.get("budget", {})
    tol = float(bud.get("tolerance", 0.10))
    total = core = 0
    for v in views:
        if v.get("kind") in ("front", "back"):
            n = b.budget_of(v)
        elif v.get("kind") == "chapter":
            n = b.chapter_total(v)
            info.append(f"  {v['id']:<8} body {b.budget_of(v):>6} + entries {n - b.budget_of(v):>6} = {n:>6}"
                        f"{'  *' if v.get('core') else ''}")
        else:
            continue
        total += n
        if b.is_core(v):
            core += n
    info.append(f"  bottom-up total {total}, core route {core}")
    for name, got, want in (("total", total, int(bud.get("total", 0))), ("core", core, int(bud.get("core", 0)))):
        if want <= 0:
            if name == "total":
                errors.append("book.json budget.total is not set")
            continue
        if abs(got - want) > want * tol:
            errors.append(f"budget {name}: the plan sums to {got} words bottom up, book.json says {want} "
                          f"(off by {(got - want) / want:+.0%}, tolerance {tol:.0%}); change chapter bodies, "
                          f"tiers or the budget until they agree")

    # outline names every chapter
    outline = b.root / "outline.md"
    if not outline.is_file():
        errors.append("outline.md is missing")
    else:
        text = norm_text(outline.read_text(encoding="utf-8"))
        for v in views:
            if v.get("kind") == "chapter" and norm_text(v.get("title", "")) not in text:
                errors.append(f"{v['id']}: title '{v.get('title')}' is not in outline.md")
    return errors, info


def workflow_args(b: Book) -> dict:
    """Writers: contiguous fragment files up to budget.author_words each. Reviewer groups: whole
    writers up to budget.reviewer_words each, at least two groups when there are two writers."""
    bud = b.book.get("budget", {})
    per_author, per_reviewer = int(bud.get("author_words", 7000)), int(bud.get("reviewer_words", 35000))
    files = []
    for f in b.files():
        vs = [v for v in b.views() if b.file_of(v) == f and v.get("kind") not in ("generated", "line")]
        words = sum(b.chapter_total(v) if v.get("kind") == "chapter" else b.budget_of(v)
                    for v in vs if v.get("kind") in ("front", "chapter", "back"))
        files.append({"file": f, "views": [v["id"] for v in vs], "words": words})
    writers, cur = [], None
    for f in files:
        if cur is None or (cur["words"] + f["words"] > per_author and cur["files"]):
            cur = {"key": f"w{len(writers) + 1}", "files": [], "views": [], "words": 0, "parts": []}
            writers.append(cur)
        cur["files"].append(f["file"])
        cur["parts"].append(f)
        cur["views"] += f["views"]
        cur["words"] += f["words"]
    total = sum(w["words"] for w in writers)
    n_groups = max(1 if len(writers) < 2 else 2, -(-total // per_reviewer))
    target = total / n_groups if n_groups else total
    groups, cur = [], None
    for w in writers:
        if cur is None or (cur["words"] + w["words"] > target * 1.15 and len(groups) < n_groups and cur["writers"]):
            cur = {"key": f"r{len(groups) + 1}", "writers": [], "words": 0}
            groups.append(cur)
        cur["writers"].append(w["key"])
        cur["words"] += w["words"]
    code = b.code()
    return {
        "book_dir": str(b.root),
        "skill_dir": str(Path(__file__).resolve().parent.parent),
        "title": b.book.get("title", ""),
        "lang": b.book.get("lang", "en"),
        "owner_words": b.book.get("owner_words", ""),
        "code": code,
        "checks": b.book.get("checks", {}),
        "writers": writers,
        "reviewers": groups,
        "cold_read": 3,
        "extra_safety": [],
    }


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("dir")
    ap.add_argument("--workflow-args", action="store_true", help="write build/workflow-args.json")
    args = ap.parse_args()
    b = Book(args.dir)
    errors, info = check(b)
    print("Budget, bottom up (chapter = body + its entries' tier sizes; * core route):")
    print("\n".join(info))
    if errors:
        print(f"\n{len(errors)} error(s):")
        for e in errors:
            print(f"  - {e}")
        return 1
    print("\nplan_check: clean")
    if args.workflow_args:
        wa = workflow_args(b)
        out = b.build / "workflow-args.json"
        out.write_text(json.dumps(wa, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"wrote {out}: {len(wa['writers'])} writers, {len(wa['reviewers'])} reviewer groups")
        for w in wa["writers"]:
            print(f"  {w['key']}: {', '.join(w['files'])} ({w['words']} words)")
        for g in wa["reviewers"]:
            print(f"  {g['key']}: reviews {', '.join(g['writers'])} ({g['words']} words)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
