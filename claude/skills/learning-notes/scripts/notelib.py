"""What check_notes.py and make_cards.py both read out of an Obsidian note. Import only."""
from __future__ import annotations

import re
from pathlib import Path

FENCE = re.compile(r"^```.*?^```[ \t]*$", re.M | re.S)
CHAPTER = re.compile(r"^### (\d+)\. (.+)$", re.M)
RECALL = re.compile(r"^> \[!question\]- (.+)\n((?:>.*(?:\n|\Z))*)", re.M)


def natural(path: Path) -> list:
    """Sort key: «Topic 2» before «Topic 10»."""
    return [int(p) if p.isdigit() else p.lower() for p in re.split(r"(\d+)", path.stem)]


def notes_in(paths: list[str]) -> list[Path]:
    """The .md files named, and those directly inside the folders named, in reading order."""
    out: list[Path] = []
    for p in map(Path, paths):
        if p.is_dir():
            out += sorted(p.glob("*.md"), key=natural)
        elif p.is_file():
            out.append(p)
        else:
            raise SystemExit(f"no such file or folder: {p}")
    return out


def heading_link(text: str) -> str:
    """A heading as Obsidian writes it after `#` in a link: `: # | ^ \\` become spaces."""
    return re.sub(r"\s+", " ", re.sub(r"[:#|^\\]|%%|\[\[|\]\]", " ", text)).strip()


def heading_key(text: str) -> str:
    """How Obsidian compares a link's heading with a real one: punctuation and case aside."""
    return re.sub(r"\s+", " ", re.sub(r"[^\w\s]", " ", text)).strip().lower()


def headings(text: str) -> set[str]:
    return {heading_key(h) for h in re.findall(r"^#{1,6} (.+)$", FENCE.sub("", text), re.M)}


def chapters(text: str) -> list[tuple[int, str, str]]:
    """(number, title, body) of each `### N. Title`; a body ends at the next `##`, `###` or `---`."""
    text, found = FENCE.sub("", text), []
    for m in CHAPTER.finditer(text):
        rest = text[m.end():]
        end = re.search(r"^(#{2,3} |---\s*$)", rest, re.M)
        found.append((int(m[1]), m[2].strip(), rest[: end.start()] if end else rest))
    return found


def recalls(text: str) -> list[tuple[str, str]]:
    """(question, answer) of each collapsed `> [!question]- Label: question?` callout."""
    out = []
    for m in RECALL.finditer(text):
        question = re.sub(r"^\w+:\s+", "", m[1].strip())
        answer = " ".join(line.lstrip(">").strip() for line in m[2].strip().split("\n")).strip()
        out.append((question[:1].upper() + question[1:], answer))
    return out
