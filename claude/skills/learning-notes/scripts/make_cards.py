#!/usr/bin/env python3
"""Collect the recall questions of the notes into one flashcard note for Obsidian.

  make_cards.py <file or folder>... --out "<Topic>. Cards.md" --tag flashcards/<Topic>
                [--intro TEXT]

The format is the Spaced Repetition plugin's multi-line card: question, `?`, answer. One deck per
note; every answer ends with a link to its chapter. When --out exists, the file is only added to:
the plugin keeps its schedule in that file, so a card already there is never rewritten, and one
whose answer has changed in the note is reported for the owner to edit by hand.
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from notelib import chapters, heading_link, notes_in, recalls  # noqa: E402

SR = re.compile(r"\s*<!--SR:.*?-->", re.S)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("paths", nargs="+")
    ap.add_argument("--out", required=True)
    ap.add_argument("--tag", required=True)
    ap.add_argument("--intro", default="")
    a = ap.parse_args()
    tag = a.tag.lstrip("#")
    if re.search(r"[^\w/-]", tag):
        print(f"a tag holds letters, digits, _ - and /: {tag}", file=sys.stderr)
        return 1
    out = Path(a.out)
    old = out.read_text(encoding="utf-8") if out.exists() else ""
    known = {m[1].strip(): SR.sub("", m[2]).strip() for m in re.finditer(r"^(.+)\n\?\n(.+(?:\n(?!\n).+)*)", old, re.M)}
    text = old.rstrip() or a.intro.strip()
    added, changed, asked = 0, [], {}
    decks = [n for n in notes_in(a.paths) if n.resolve() != out.resolve() and chapters(n.read_text(encoding="utf-8"))]
    for i, note in enumerate(decks, 1):
        cards = []
        for n, title, body in chapters(note.read_text(encoding="utf-8")):
            link = f"[[{note.stem}#{heading_link(f'{n}. {title}')}|{title.split(':')[0]}]]"
            for question, answer in recalls(body):
                if question in asked:
                    print(f"the same question in {asked[question]} and {note.stem}: {question}", file=sys.stderr)
                    return 1
                asked[question] = note.stem
                card = f"{answer} → {link}"
                if question not in known:
                    cards.append(f"{question}\n?\n{card}")
                elif known[question] != card:
                    changed.append(question)
        if cards:
            deck = f"{tag}/{i:02}_" + re.sub(r"\W+", "_", note.stem).strip("_")
            text += f"\n\n## {note.stem}\n\n#{deck}\n\n" + "\n\n".join(cards)
            added += len(cards)
    if added or not old:
        out.write_text(text.strip() + "\n", encoding="utf-8")
    print(f"{out.name}: {added} added, {len(known)} kept, {len(decks)} decks")
    for q in changed:
        print(f"  ~ the note's answer differs, edit the card by hand: {q}")
    for q in sorted(set(known) - set(asked)):
        print(f"  ~ no note asks this any more: {q}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
