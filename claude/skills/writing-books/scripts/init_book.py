#!/usr/bin/env python3
"""Create a book folder with its configuration, before any text exists.

  init_book.py <dir> --title "…" --lang en|ru [--type catalogue|textbook]
               [--repo PATH --sha SHA [--repo-url https://github.com/<owner>/<repo>]]

Writes book.json (intake answers), contract.json (markup, ids, sections, statuses, limits),
terms.json, registry.json, status.json, sources/index.json and the folders parts/, notes/,
sources/cache/, build/, probe/. Refuses to touch a folder that already has a book.json.
Language files: assets/lang/<lang>.json; a new language is one more file there.
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from bookcore import ASSETS, slug  # noqa: E402

FONTS = ("https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Condensed:wght@400;500;600;700"
         "&family=JetBrains+Mono:wght@400;600&family=Literata:ital,opsz,wght@0,7..72,400;0,7..72,600;"
         "1,7..72,400&display=swap")

# Which sections an entry page may not have, per default status (the catalogue type's five).
STATUS_SECTIONS = {
    "applied": {"forbid": ["ifwe"]},
    "partial": {"forbid": ["ifwe"]},
    "should": {"forbid": ["without", "ours"]},
    "can": {"forbid": ["without", "ours"]},
    "not": {"forbid": ["without", "ours"]},
}


def write(p: Path, data) -> None:
    p.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("dir")
    ap.add_argument("--title", required=True)
    ap.add_argument("--lang", default="en", help="a file in assets/lang/ (en, ru)")
    ap.add_argument("--type", choices=["catalogue", "textbook"], default="catalogue",
                    help="catalogue: chapters plus entry pages with families and statuses; textbook: chapters only")
    ap.add_argument("--repo", help="a code book: the repository the book reads")
    ap.add_argument("--sha", help="a code book: the pinned commit every fact is read at")
    ap.add_argument("--repo-url", help="a code book: https://github.com/<owner>/<repo>, for path:line links")
    args = ap.parse_args()

    root = Path(args.dir).resolve()
    if (root / "book.json").exists():
        print(f"error: {root}/book.json exists; init_book.py never overwrites a book", file=sys.stderr)
        return 1
    lang_file = ASSETS / "lang" / f"{args.lang}.json"
    if not lang_file.is_file():
        print(f"error: no {lang_file}; add the language there first", file=sys.stderr)
        return 1
    lang = json.loads(lang_file.read_text(encoding="utf-8"))

    code = None
    if args.repo or args.sha:
        if not (args.repo and args.sha):
            print("error: a code book needs both --repo and --sha", file=sys.stderr)
            return 1
        r = subprocess.run(["git", "-C", args.repo, "rev-parse", "--verify", f"{args.sha}^{{commit}}"],
                           capture_output=True, text=True)
        if r.returncode != 0:
            print(f"error: {args.sha} is not a commit in {args.repo}", file=sys.stderr)
            return 1
        code = {"repo": str(Path(args.repo).resolve()), "sha": r.stdout.strip(),
                "url": (args.repo_url or "").rstrip("/")}

    for d in ("parts", "notes", "sources/cache", "build", "probe"):
        (root / d).mkdir(parents=True, exist_ok=True)

    book = {
        "title": args.title,
        "lang": args.lang,
        "type": args.type,
        "address": "",
        "reader": "",
        "outcomes": [],
        "owner_words": "",
        "budget": {"total": 0, "core": 0, "tolerance": 0.10, "author_words": 7000, "reviewer_words": 35000},
        "target": "claude-artifact",
        "checks": {"compile_sketches": False, "quotes": True, "smoke": True},
        "code": code,
        "home": {"eyebrow": "", "lede": ""},
        "fonts": {"href": FONTS},
        "theme": {"light": {}, "dark": {}},
        "reading_wpm": 170,
        "storage_key": slug(args.title)[:24] or "book",
    }
    contract = json.loads((ASSETS / "contract.json").read_text(encoding="utf-8"))
    contract["headings"] = lang["headings"]
    contract["chapter_blocks"] = lang["chapter_blocks"]
    contract["tier_labels"] = lang["tiers"]
    contract["code_label_text"] = lang["code_labels"]
    contract["callouts"] = lang["callouts"]
    contract["ui"] = lang["ui"]
    contract["view_titles"] = lang["views"]
    contract["glossary_fields"] = lang["glossary_fields"]
    contract["imprint"] = lang["imprint"]
    if args.type == "catalogue":
        contract["statuses"] = lang["statuses"]
        contract["status_sections"] = STATUS_SECTIONS
    else:
        contract["statuses"] = {}
        contract["status_sections"] = {}
        contract["tier_sections"] = {}

    registry = {
        "parts": [],
        "views": [
            {"id": "front", "kind": "front", "title": "", "core": True, "words": 0, "idea": "", "sections": []},
            {"id": "glossary", "kind": "generated", "title": lang["views"]["glossary"]},
            {"id": "sources", "kind": "generated", "title": lang["views"]["sources"]},
        ],
    }
    write(root / "book.json", book)
    write(root / "contract.json", contract)
    write(root / "terms.json", {"terms": [], "names": []})
    write(root / "registry.json", registry)
    write(root / "status.json", {"views": {}})
    write(root / "sources" / "index.json", {"sources": []})
    print(f"created {root}: book.json, contract.json, terms.json, registry.json, status.json, sources/index.json")
    print("next: fill book.json from the intake, then write brief.md, outline.md, registry.json, terms.json")
    return 0


if __name__ == "__main__":
    sys.exit(main())
