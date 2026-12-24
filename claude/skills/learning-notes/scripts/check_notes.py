#!/usr/bin/env python3
"""Check learning notes before they are delivered. Exit 1 when anything is broken.

  check_notes.py <file or folder>... [--kind note|chapter|page] [--limit WORDS]
                 [--also FOLDER]... [--code]

--kind   what the files must hold (references/note-format.md). Left out, each file is judged by
         its shape: a map and numbered chapters → note; numbered chapters → chapter; else page.
--limit  the most words one file may have.
--also   more folders whose notes and pictures links may point to, such as the rest of the vault.
--code   code blocks are wanted (a note about programming); without it a fence is a finding.

✗ is a defect and fails the run; ~ is a matter of style to reread, and does not.
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from notelib import FENCE, chapters, heading_key, headings, notes_in, recalls  # noqa: E402

EMBED = re.compile(r"!\[\[([^\]|\\]+)[^\]]*\]\]")
LINK = re.compile(r"(?<!!)\[\[([^\]|#\\]*)((?:#[^\]|\\]+)?)(\\?\|[^\]]*)?\]\]")
HOLES = re.compile(r"\b(TODO|TBD|FIXME)\b|\{\{|<[а-яё][^>\n]*>|<(?:topic|name|text|fact)[^>\n]*>", re.I)
CLICHES = re.compile(r"не просто [^.\n]{2,60}, а |в современном мире|важно (?:понимать|отметить)|"
                     r"not just [^.\n]{2,60}, but|in today's world|it's important to note|delve", re.I)


def kind_of(text: str) -> str:
    if not chapters(text):
        return "page"
    return "note" if re.search(r"^> \[!success\]- ", text, re.M) else "chapter"


def check(path: Path, text: str, kind: str, notes: dict[str, str], pictures: set[str], limit: int | None, code: bool):
    bad: list[str] = []
    soft: list[str] = []
    plain = FENCE.sub("", text)
    words = len(text.split())
    if limit and words > limit:
        bad.append(f"{words} words, the limit is {limit}")
    if not code and plain != text:
        bad.append("a code block: say it in words, or pass --code")

    seen: set[str] = set()
    for name in (m[1].strip() for m in EMBED.finditer(plain)):
        if Path(name).suffix and Path(name).name not in pictures:
            bad.append(f"no picture {name}")
        if name in seen:
            bad.append(f"the picture is used twice: {name}")
        seen.add(name)
    for m in LINK.finditer(plain):
        target = m[1].strip().split("/")[-1]
        body = notes.get(target.lower()) if target else text
        if body is None:
            bad.append(f"no note for the link {m[0]}")
        elif m[2] and heading_key(m[2][1:].split("#")[-1]) not in headings(body):
            bad.append(f"no such heading: {m[0]}")
    for line in plain.split("\n"):
        if line.startswith("|") and re.search(r"\[\[[^\]\\]*\|", line):
            bad.append(f"inside a table a link needs \\| : {line[:60]}")
    for m in re.finditer(r"^> \[!\w+\][-+]? .*\n(?!>)", plain + "\n", re.M):
        bad.append(f"an empty callout: {m[0].strip()[:60]}")
    if HOLES.search(plain):
        bad.append(f"an unfilled hole: {HOLES.search(plain)[0]}")

    parts = chapters(text)
    if kind in ("note", "chapter"):
        if not re.match(r"> \[!question\] .+\n(?:>.*\n)*?> 1\. .+\n> 2\. ", text):
            bad.append("the file must open with a question callout of two or three numbered questions")
        if "> [!quote]- " not in text:
            bad.append("no sources: the last block is `> [!quote]- `")
        numbers = [n for n, _, _ in parts]
        if numbers != list(range(numbers[0] if numbers else 1, (numbers[0] if numbers else 1) + len(numbers))) or not numbers:
            bad.append(f"chapters must be `### N. Title`, numbered in order: {numbers}")
        for n, title, body in parts:
            where = f"chapter {n}"
            if not re.search(r"^\*[^*\n]+\*$", body, re.M):
                bad.append(f"{where}: no hook, the one-line question in italics under the title")
            lax = soft if kind == "chapter" else bad  # a chapter of a series may show a table instead
            if not EMBED.search(body):
                lax.append(f"{where}: no picture")
            if not re.search(r"^1\. ", body, re.M):
                lax.append(f"{where}: no numbered steps")
            count = len(recalls(body))
            if count != 1:
                bad.append(f"{where}: {count} recall callouts, one is needed")
            if ":" not in title and kind == "note":
                soft.append(f"{where}: the title has a place but no thought after a colon")
    if kind == "note":
        first = re.search(r"^### 1\. ", text, re.M)
        if first and not EMBED.search(text[: first.start()]):
            bad.append("no map before the first chapter")
        tail = text[text.rfind("\n### ") :]
        if not (EMBED.search(tail[tail.find("\n## ") :]) and "> [!success]- " in tail):
            bad.append("no blank map with its answers after the last chapter")
        if len(re.findall(r"^- \[ \] ", text, re.M)) < 3:
            bad.append("no dates to return: three or more checkboxes after the blank map")
        answers = re.search(r"^> \[!success\]- .*\n((?:>.*\n?)*)", text, re.M)
        if answers and len(re.findall(r"^> \d+\. ", answers[1], re.M)) != len(parts):
            bad.append("the answers under the blank map do not match the chapters")

    if words > 150 and plain.count(" — ") * 60 > words:
        soft.append(f"{plain.count(' — ')} dashes in {words} words")
    for m in CLICHES.finditer(plain):
        soft.append(f"a stock phrase: {m[0].strip()}")
    for s in re.split(r"(?<=[.!?])\s+", re.sub(r"^(?:[>|#*!-].*|\d+\. .*)$", ".", plain, flags=re.M)):
        if len(s.split()) > 32:
            soft.append(f"a sentence of {len(s.split())} words: {' '.join(s.split()[:7])}…")
    return words, len(parts), len(seen), bad, soft, seen


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("paths", nargs="+")
    ap.add_argument("--kind", choices=("note", "chapter", "page"))
    ap.add_argument("--limit", type=int)
    ap.add_argument("--also", action="append", default=[])
    ap.add_argument("--code", action="store_true")
    a = ap.parse_args()
    files = notes_in(a.paths)
    if not files:
        print("nothing to check", file=sys.stderr)
        return 1
    homes = {(p if p.is_dir() else p.parent) for p in map(Path, a.paths)}
    roots = homes | {Path(p) for p in a.also}
    notes = {p.stem.lower(): p.read_text(encoding="utf-8") for r in roots for p in r.rglob("*.md")}
    pictures = {p.name for r in roots for p in r.rglob("*") if p.suffix.lower() in (".png", ".jpg", ".jpeg", ".svg", ".webp", ".gif")}
    failed, used = 0, set()
    for f in files:
        text = f.read_text(encoding="utf-8")
        kind = a.kind or kind_of(text)
        words, parts, shots, bad, soft, seen = check(f, text, kind, notes, pictures, a.limit, a.code)
        used |= {Path(s).name for s in seen}
        failed += len(bad)
        print(f"{'✗' if bad else '✓'} {f.name}: {kind}, {words} words, {parts} chapters, {shots} pictures")
        for b in bad:
            print(f"    ✗ {b}")
        for s in soft:
            print(f"    ~ {s}")
    if all(Path(p).is_dir() for p in a.paths):
        idle = sorted(p.name for h in homes for p in (h / "attachments").glob("*.png") if p.name not in used)
        if idle:
            print(f"  ~ pictures no note shows: {', '.join(idle)}")
    print(f"{failed} defect(s) in {len(files)} file(s)")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
