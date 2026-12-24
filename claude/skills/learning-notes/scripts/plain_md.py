#!/usr/bin/env python3
"""Copy Obsidian notes as plain Markdown, for GitHub, a site or any other editor.

  plain_md.py <file or folder>... --out DIR

Links become relative ones, embeds become images, folded callouts become <details>, other callouts
quotes with a bold title. Pictures are copied to DIR/attachments. The sources are not touched, and
an --out that holds one of them is refused. Exit 1 when a picture is missing.
"""
from __future__ import annotations

import argparse
import re
import shutil
import sys
from pathlib import Path
from urllib.parse import quote

sys.path.insert(0, str(Path(__file__).resolve().parent))
from notelib import notes_in  # noqa: E402


def slug(heading: str) -> str:
    """The anchor GitHub gives a heading."""
    return re.sub(r"\s", "-", re.sub(r"[^\w\s-]", "", heading.strip().lower()))


def plain(text: str, known: set[str]) -> tuple[str, list[str]]:
    pictures: list[str] = []

    def embed(m: re.Match) -> str:
        name = Path(m[1].strip()).name
        pictures.append(name)
        return f"![{Path(name).stem}](attachments/{quote(name)})"

    def link(m: re.Match) -> str:
        note, heading = m[1].strip(), (m[2] or "").lstrip("#").split("#")[-1]
        label = (m[3] or "").lstrip("\\|") or note or heading
        if note and note.split("/")[-1] not in known:
            return label  # it was not exported, so a link would lead nowhere
        target = f"{quote(note.split('/')[-1])}.md" if note else ""
        return f"[{label}]({target}{'#' + quote(slug(heading)) if heading else ''})"

    def callout(m: re.Match) -> str:
        fold, title = m[1], m[2].strip()
        body = "\n".join(re.sub(r"^> ?", "", line) for line in m[3].rstrip("\n").split("\n"))
        if fold == "-":
            return f"<details>\n<summary>{title}</summary>\n\n{body}\n\n</details>\n"
        return f"> **{title}**\n>\n" + "\n".join(f"> {line}".rstrip() for line in body.split("\n")) + "\n"

    parts = re.split(r"(^```.*?^```[ \t]*$)", text, flags=re.M | re.S)
    for i in range(0, len(parts), 2):  # odd parts are code
        s = re.sub(r"!\[\[([^\]|\\]+)[^\]]*\]\]", embed, parts[i])
        s = re.sub(r"\[\[([^\]|#\\]*)((?:#[^\]|\\]+)?)(\\?\|[^\]]*)?\]\]", link, s)
        parts[i] = re.sub(r"^> \[!\w+\]([-+]?) (.*)\n((?:>.*(?:\n|\Z))*)", callout, s, flags=re.M)
    return "".join(parts), pictures


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("paths", nargs="+")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    out, files = Path(a.out), notes_in(a.paths)
    if any(f.resolve().parent == out.resolve() for f in files):
        print("--out holds the notes themselves: choose another folder", file=sys.stderr)
        return 1
    (out / "attachments").mkdir(parents=True, exist_ok=True)
    known, missing = {f.stem for f in files}, 0
    for f in files:
        text, pictures = plain(f.read_text(encoding="utf-8"), known)
        if not re.match(r"# ", text):
            text = f"# {f.stem}\n\n{text}"
        (out / f.name).write_text(text, encoding="utf-8")
        for name in pictures:
            source = next(iter(sorted(f.parent.rglob(name))), None)
            if source:
                shutil.copy(source, out / "attachments" / name)
            else:
                missing += 1
                print(f"{f.name}: no picture {name}", file=sys.stderr)
        print(f"{f.name}: {len(pictures)} pictures")
    return 1 if missing else 0


if __name__ == "__main__":
    sys.exit(main())
