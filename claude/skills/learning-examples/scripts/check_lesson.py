#!/usr/bin/env python3
"""Check one lesson before the learner gets it. Exit 1 when anything is broken.

  check_lesson.py <course> <lesson>                    the form, every command, every recorded edit
  check_lesson.py <course> <lesson> --lines            the same, then each code line of the main file deleted;
                                                       it runs before the comments are written too
  check_lesson.py <course> <lesson> --sheet            what a second reader must judge, an id a line
  check_lesson.py <course> <lesson> --verdicts <file>  the whole check with --lines, and a verdict for every id
  check_lesson.py <course> <lesson> --break '<json>' [--run '<command>']
                                                       make one edit, run, print what came out

--timeout  seconds for one command, 120 when left out.
--break    {"file": "…", "find": "…", "replace": "…"}, or a list of them.

The form and the record are described in references/lesson-format.md. Every run happens in a
temporary copy that holds the course's own files and this one lesson, with the installed
dependencies linked, so the course is never written and a lesson that needs another one fails.
The runs start once the form is right, the edits a few at a time. With --lines they start at once, and the
deletions follow whatever was found; with --verdicts the deletions wait until all else is right.
"""
from __future__ import annotations

import argparse
import hashlib
import http.client
import json
import os
import re
import shutil
import signal
import subprocess
import sys
import tempfile
import threading
import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HABIT, INSIDE, TRAP, TRY, FAST = "\u21aa", "\U0001f52c", "\u26a0", "\U0001f9ea", "\u26a1"
KINDS = {HABIT: "habit", INSIDE: "inside", TRAP: "trap", TRY: "try", FAST: "fast"}
SIGN = re.compile("[" + "".join(KINDS) + "]")
STRANGER = re.compile("[\U0001f300-\U0001faff\u2600-\u27bf]")
UNSEEN = ["no test here sees it", "ни один тест здесь этого не видит"]
READ = ["read, not run", "прочитано, не запущено"]
GENERAL = ["only", "never", "always", "every", "all", "none", "nothing", "no", "any",
           "each", "cannot", "can['’]t", "most", "usually", "often",
           "только", "никогда", "всегда", "кажд\\w+", "все", "всё", "ничего", "никак\\w+", "люб\\w+",
           "нельзя", "не мо[жг]\\w+", "большинств\\w+", "обычно", "часто"]
PAGE = ["pages?", "browser", "screen", "hot reload", "страниц\\w*", "браузер\\w*", "экран\\w*"]
LINKED = {"node_modules", ".venv", "venv"}
SKIPPED = {".git", "__pycache__", "target", "course.md"}
CACHE = re.compile(r"\.[\w-]*cache")
SCAFFOLD = re.compile(r"#!.*|<!doctype\b[^>]*>|<(?:html|head|body|meta charset)\b[^>]*>|<title>[^<]*</title>|</[\w:.-]+>", re.I)
NO_SLASHES = {".py", ".jq", ".sh", ".bash", ".zsh", ".rb"}  # there `//` is an operator or nothing
DASHES = {".sql", ".lua", ".hs"}
MAX_LINES, MAX_BLOCK = 150, 4

bad: list[str] = []
took: list[tuple[float, str]] = []


# ── The main file: comment lines, then blocks of them ────────────────

def comment_lines(text: str):
    """(number, the comment's words or None for code) of each line, whatever the language."""
    close = string = None
    for no, line in enumerate(text.split("\n"), 1):
        s = line.strip()
        if string:  # code: a string of several lines, whatever it holds
            string = None if string in s else string
            yield no, None
            continue
        if close:
            end = close in s
            s = s.split(close)[0]
            body = re.sub(r"^\s*\* ?", "", s if s.startswith("*") else line.split(close)[0]).rstrip()
            close = None if end else close
            yield no, body
            continue
        m = re.match(r"\{?(/\*+|<!--|\"\"\"|''')", s)
        if m:
            rest, stop = s[m.end():], {"/": "*/", "<": "-->"}.get(m[1][0], m[1])
            close = None if stop in rest else stop
            yield no, rest.split(stop)[0].strip()
            continue
        m = re.match(r"(?:#|//+|--|;+|%)(?: (.*))?$", s)
        string = None if m else next((q for q in ('"""', "'''") if s.count(q) % 2), None)
        yield no, (m[1] or "").rstrip() if m else None


def parted(line: str, suffix: str) -> tuple[str, str | None]:
    """A line's code, and the comment that stands after it."""
    marks = ["#+", r"/\*+", "<!--"] + ["//+"] * (suffix not in NO_SLASHES) + ["--"] * (suffix in DASHES)
    bare = re.sub(r"\"(?:\\.|[^\"\\])*\"|'(?:\\.|[^'\\])*'|`[^`]*`", lambda m: "_" * len(m[0]), line)
    m = re.search(rf"\S\s*\s(?:{'|'.join(marks)})\s+(\S.*)$", bare)
    return (line[:m.start() + 1], re.sub(r"\s*(\*/|-->)\}?\s*$", "", line[m.start(1):])) if m else (line.rstrip(), None)


class Block:
    def __init__(self, kind: str, line: int, *lines: str, file: str = ""):
        self.kind, self.line, self.lines, self.file = kind, line, list(lines), file

    @property
    def where(self) -> str:
        return f"{self.file} line {self.line}".strip()

    @property
    def text(self) -> str:
        return re.sub(r"\s+", " ", " ".join(self.lines)).strip()

    @property
    def number(self) -> int:
        m = re.match(r"\W*(?:STEP )?(\d+)\.", self.text)
        return int(m[1]) if m else 0

    @property
    def flags(self) -> list[str]:
        return [name for name, words in (("general", GENERAL), ("page", PAGE)) if has(self.text, words)]

    @property
    def id(self) -> str:
        return hashlib.sha1(f"{self.kind} {self.text}".encode()).hexdigest()[:6]


def has(text: str, words: list[str]) -> bool:
    return re.search(r"(?<!\w)(?:" + "|".join(words) + r")(?!\w)", text, re.I) is not None


def parse(text: str) -> tuple[list[tuple[int, str]], list[Block]]:
    """The header's comment lines, and the blocks after it: step, text, one a marker, answer."""
    header, blocks, part, current = [], [], "header", None
    for no, words in comment_lines(text):
        if words is None:
            current = None
            continue
        flat = words.strip()
        if re.match(r"STEP \d+\.", flat):
            part, current = "steps", Block("step", no, flat)
            blocks.append(current)
        elif part == "header":
            header.append((no, words))
        elif flat.rstrip(":") == "ANSWERS":
            part, current = "answers", None
        elif not flat:
            current = None
        elif part == "answers" and re.match(r"\d+\. ", flat):
            current = Block("answer", no, flat)
            blocks.append(current)
        elif part == "steps" and (SIGN.match(flat) or STRANGER.match(flat)):
            current = Block(KINDS.get(flat[0], "stranger"), no, flat)
            blocks.append(current)
        elif current:
            current.lines.append(flat)
        else:
            current = Block("text", no, flat)
            blocks.append(current)
    return header, blocks


def own_files(lesson: Path) -> list[Path]:
    """The lesson's text files; what a run left there, a tool's cache or a file that git ignores, is none of them."""
    files = [f for f in sorted(lesson.rglob("*")) if f.is_file() and b"\0" not in f.read_bytes()
             and not any(p in LINKED | SKIPPED or CACHE.fullmatch(p) for p in f.relative_to(lesson).parts)]
    left = ignored(lesson, [lesson, *files])
    return files if lesson in left else [f for f in files if f not in left]


def ignored(lesson: Path, paths: list[Path]) -> set[Path]:
    """Those that git ignores; none where there is no git or no repository."""
    try:
        p = subprocess.run(["git", "-C", str(lesson), "check-ignore", "-z", "--stdin"], input="\0".join(map(str, paths)),
                           capture_output=True, text=True, encoding="utf-8")
    except OSError:
        return set()
    return {Path(name) for name in p.stdout.split("\0") if name}


def asides(lesson: Path, main: str) -> list[Block]:
    """The comments the main file's blocks do not hold: after code, and in the lesson's other files."""
    found: list[Block] = []
    for f in own_files(lesson):
        name, current = f.relative_to(lesson).as_posix(), None
        text = f.read_text(encoding="utf-8", errors="ignore")
        for (no, words), line in zip(comment_lines(text), text.split("\n")):
            if words is None:
                current, words = None, parted(line, f.suffix)[1]
                if words:
                    found.append(Block("comment", no, words, file=name))
            elif name == main or not words.strip():
                current = None
            elif current:
                current.lines.append(words)
            else:
                current = Block("comment", no, words, file=name)
                found.append(current)
    return found


def code_hash(lesson: Path) -> str:
    """Of the lesson's code alone: a verdict is given for the code it was run on, whatever a comment says since."""
    told = hashlib.sha1()
    for f in own_files(lesson):
        text = f.read_text(encoding="utf-8", errors="ignore")
        rows = [parted(line, f.suffix)[0] for (_, words), line in zip(comment_lines(text), text.split("\n")) if words is None]
        told.update("\n".join([f.relative_to(lesson).as_posix(), *filter(None, rows), ""]).encode())
    return told.hexdigest()[:12]


def picture(header: list[tuple[int, str]]) -> list[tuple[int, str]]:
    return [(no, w) for no, w in header if w.startswith("  ") and not w.strip().startswith("$ ")]


def commands_shown(header: list[tuple[int, str]]) -> list[str]:
    return [w.strip()[2:].strip() for _, w in header if w.strip().startswith("$ ")]


def is_text(v) -> bool:
    """a text"""
    return isinstance(v, str) and bool(v.strip())


def is_texts(v) -> bool:
    """a list of texts"""
    return isinstance(v, list) and all(map(is_text, v))


def is_edits(v) -> bool:
    """a list of edits, each with the texts `file`, `find` and `replace`"""
    return isinstance(v, list) and all(isinstance(e, dict) and is_text(e.get("file")) and is_text(e.get("find"))
                                       and isinstance(e.get("replace"), str) for e in v)


def shape(rec: dict) -> None:
    """Fields of another type than told: a text in the place of a list is compared letter by letter, and passes."""
    def need(where: str, item, **fields) -> None:
        bad.extend(f"the record's {where} needs `{name}`, {kind.__doc__}" for name, kind in fields.items()
                   if not isinstance(item, dict) or not kind(item.get(name)))

    def each(where: str, items, **fields) -> None:
        if not isinstance(items, list):
            bad.append(f"the record's {where} is no list")
            return
        for i, item in enumerate(items, 1):
            need(f"{where} {i}", item, **fields)

    each("commands", rec["commands"], cmd=is_text, sees=is_texts)
    if not is_edits(rec["edits"]):
        bad.append(f"the record's `edits` is not {is_edits.__doc__}")
    else:
        bad.extend(f"the record's edits {i} needs `{name}`, {is_texts.__doc__}" for i, e in enumerate(rec["edits"], 1)
                   for name in ("fails", "prints") if name in e and not is_texts(e[name]))
    if "exercise" in rec:
        need("exercise", rec["exercise"], cmd=is_text, sees=is_texts, solution=is_edits)
        each("exercise.wrong", rec["exercise"].get("wrong", []) if isinstance(rec["exercise"], dict) else [], why=is_text, edits=is_edits, prints=is_texts)
    each("unwatched", rec.get("unwatched", []), line=is_text, why=is_text)


def form(text: str, rec: dict, lesson: Path) -> tuple[list, list[Block]]:
    header, blocks = parse(text)
    head = "\n".join(w for _, w in header)
    count = len(text.rstrip("\n").split("\n"))
    if count > MAX_LINES:
        bad.append(f"{rec['main']} has {count} lines, the limit is {MAX_LINES}")
    opening = " ".join(head.strip().split("\n")[:3])
    if "?" not in opening:
        bad.append("the header does not open with the lesson's question")
    if len(picture(header)) < 2:
        bad.append("the header has no picture: 3-8 indented lines that draw the mechanism")
    if rec["version"]["sees"] not in head:
        bad.append(f"the header does not name the version, {rec['version']['sees']}")

    shown, kept = commands_shown(header), [c["cmd"] for c in all_commands(rec)]
    bad.extend(f"a command of the record is not in the header as `$ …`: {c}" for c in kept if c not in shown)
    bad.extend(f"a command of the header is not in the record, so nobody ran it: {c}" for c in shown if c not in kept)

    steps = [b.number for b in blocks if b.kind == "step"]
    if steps != list(range(1, len(steps) + 1)) or not 3 <= len(steps) <= 6:
        bad.append(f"steps must be STEP 1. to STEP n., in order, 3 to 6 of them: {steps}")
    legend = {KINDS[s] for s in SIGN.findall(head)}
    used = {b.kind for b in blocks} & set(KINDS.values())
    bad.extend(f"the marker `{k}` is used and not in the header's legend" for k in sorted(used - legend))
    bad.extend(f"the legend declares `{k}` and no step uses it" for k in sorted(legend - used))
    for b in blocks:
        if b.kind == "stranger":
            bad.append(f"line {b.line}: a marker outside the five: {b.text[:40]}")
        if b.kind in KINDS.values() and len(b.lines) > MAX_BLOCK:
            bad.append(f"line {b.line}: a marker with {len(b.lines)} lines, the limit is {MAX_BLOCK}: one thought")
        if b.kind == "try" and "?" not in b.text:
            bad.append(f"line {b.line}: a change to try that asks nothing, so there is nothing to guess")
    for no, words in comment_lines(text):
        if words is None and SIGN.search(text.split("\n")[no - 1]):
            bad.append(f"line {no}: a marker beside code; it goes in a comment of its own above the code")
        elif words and re.search(r"(?<![/\w.])[\w/-]+\.[A-Za-z]\w*:\d+\b", re.sub(r"\S+://\S+", "", words)):
            bad.append(f"line {no}: a line number goes stale, cite `file › name`: {words.strip()[:60]}")
    for f in own_files(lesson):
        if f != lesson / rec["main"] and SIGN.search(f.read_text(encoding="utf-8", errors="ignore")):
            bad.append(f"{f.name}: markers live in the main file alone")

    tries = [b.number for b in blocks if b.kind == "try"]
    answers = {b.number: b for b in blocks if b.kind == "answer"}
    made = {e["try"]: e for e in rec["edits"] if "try" in e}
    if not 2 <= len(tries) <= 5 or len(set(tries)) != len(tries):
        bad.append(f"changes to try are numbered, each number once, two to five of them: {tries}")
    for n in sorted(set(tries) | set(answers) | set(made)):
        for where, there in (("in the steps", tries), ("under ANSWERS", answers), ("in the record", made)):
            if n not in there:
                bad.append(f"change {n} is missing {where}")
        for name in made.get(n, {}).get("fails", []):
            if n in answers and plain(name) not in plain(answers[n].text):
                bad.append(f"answer {n} does not name a check that fails: {name}")

    traps = [b for b in blocks if b.kind == "trap"]
    sprung = [e["springs"] for e in rec["edits"] if "springs" in e]
    for b in traps:
        if not has(b.text, UNSEEN) and not any(plain(s) in plain(b.text) for s in sprung):
            bad.append(f"line {b.line}: no recorded edit springs this trap, and it does not say \"{UNSEEN[0]}\"")
    bad.extend(f"`springs` matches no trap: {s}" for s in sprung if not any(plain(s) in plain(b.text) for b in traps))
    return header, blocks


def plain(text: str) -> str:
    """Words alone, so `test_lets_the_error_through` meets "lets the error through"."""
    text = re.sub(r"['’`\"]", "", text).lower()
    return re.sub(r"^test ", "", re.sub(r"[\W_]+", " ", text)).strip()


# ── The source ───────────────────────────────────────────────────────

def citations(blocks: list[Block], rec: dict, roots: list[Path], course: Path) -> None:
    pages = rec.get("pages", {})
    for b in blocks:
        cited = [part for line in b.lines if " › " in line for part in line.split(" · ") if " › " in part]
        if b.kind == "inside" and not cited:
            bad.append(f"line {b.line}: how it works inside, with no `file › name` to open")
        for part in cited:
            place, name = (p.strip() for p in part.split(" › ", 1))
            name = re.sub(r"\s*\((?:" + "|".join(READ) + r")\)", "", name).rstrip(".,; ")
            if place in pages:
                files = [course / ".course" / "source" / pages[place]]
            else:  # the path from the source's root, else the end of one path alone
                files = [r / place for r in roots if (r / place).is_file()] or sorted(
                    {f for r in roots for f in r.rglob(Path(place).name) if f.is_file() and f.as_posix().endswith(f"/{place}")})
            if len(files) > 1:
                bad.append(f"line {b.line}: {place} is {len(files)} files of the source, cite a longer path: "
                           + ", ".join("/".join(f.parts[-3:]) for f in files[:3]))
            elif not files or not files[0].is_file():
                bad.append(f"line {b.line}: no such file in the source: {place}")
            elif not holds(files[0].read_text(encoding="utf-8", errors="ignore"), name):
                bad.append(f"line {b.line}: `{name}` is not in {place}")


def holds(text: str, name: str) -> bool:
    if re.fullmatch(r"[\w.$#:]+", name):
        return all(re.search(rf"(?<!\w){re.escape(p)}(?!\w)", text) for p in re.split(r"[.#:]+", name) if p)
    return re.sub(r"\s+", " ", name).lower() in re.sub(r"\s+", " ", text).lower()


# ── Runs, each in a copy ─────────────────────────────────────────────

def copy_tree(src: Path, dst: Path, others: str | None = None) -> None:
    dst.mkdir(parents=True, exist_ok=True)
    for f in src.iterdir():
        if f.name in SKIPPED or (others and f.is_dir() and re.match(r"l\d\d-", f.name) and f.name != others):
            continue
        if f.name in LINKED or (src.name == ".course" and f.name == "source"):
            (dst / f.name).symlink_to(f.resolve())
        elif f.is_dir():
            copy_tree(f, dst / f.name)
        else:
            shutil.copy2(f, dst / f.name)


class Box:
    """A fresh copy of the course with one lesson in it."""

    def __init__(self, course: Path, lesson: str):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name).resolve() / "course"
        self.lesson = self.root / lesson
        copy_tree(course, self.root, others=lesson)

    def __enter__(self):
        return self

    def __exit__(self, *_):
        self.tmp.cleanup()

    def edit(self, change: dict) -> str | None:
        """Make one edit; the reason when it cannot be made."""
        path = (self.lesson / change["file"]).resolve()
        if self.lesson.resolve() not in path.parents or not path.is_file():
            return f"no such file in the lesson: {change['file']}"
        text = path.read_text(encoding="utf-8")
        if text.count(change["find"]) != 1:
            return f"`find` is in {change['file']} {text.count(change['find'])} times, it must be there once: {change['find'][:60]!r}"
        path.write_text(text.replace(change["find"], change["replace"]), encoding="utf-8")
        return None


def start(cmd: str, cwd: Path) -> subprocess.Popen:
    env = {**os.environ, "NO_COLOR": "1", "PYTHONDONTWRITEBYTECODE": "1", "PYTHONUNBUFFERED": "1"}
    env.pop("FORCE_COLOR", None)
    return subprocess.Popen(cmd, shell=True, cwd=cwd, env=env, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                            stderr=subprocess.STDOUT, start_new_session=True)


def stop(p: subprocess.Popen) -> None:
    try:
        os.killpg(p.pid, signal.SIGKILL)
    except (ProcessLookupError, PermissionError):
        pass
    p.wait()


def clean(raw: bytes) -> str:
    return re.sub(r"\x1b\[[0-9;]*[A-Za-z]", "", raw.decode("utf-8", "replace")).replace("\r", "")


def run(cmd: str, cwd: Path, timeout: float) -> tuple[int, str]:
    p, began = start(cmd, cwd), time.monotonic()
    try:
        out = p.communicate(timeout=timeout)[0]
        return p.returncode, clean(out)
    except subprocess.TimeoutExpired:
        stop(p)
        return -1, f"no end after {timeout:g} seconds"
    finally:
        took.append((time.monotonic() - began, cmd))


def serve(command: dict, cwd: Path, timeout: float) -> tuple[int, str]:
    """Start a server, open the first URL it prints that `serve` matches, stop it."""
    p, seen, found, began = start(command["cmd"], cwd), [], threading.Event(), time.monotonic()

    def read() -> None:
        for raw in p.stdout:
            seen.append(clean(raw))
            if re.search(command["serve"], "".join(seen)):
                found.set()
        found.set()

    threading.Thread(target=read, daemon=True).start()
    found.wait(timeout)
    m = re.search(command["serve"], "".join(seen))
    try:
        if not m:
            return 1, "it printed no URL: " + "".join(seen)[-300:]
        with urllib.request.urlopen(m[0].rstrip("/") + command.get("open", "/"), timeout=timeout) as r:
            return 0, r.read().decode("utf-8", "replace")
    except (OSError, ValueError, http.client.HTTPException) as e:  # a broken server's traceback can hold what looks like a URL
        return 1, f"{m[0]}: {e}"
    finally:
        stop(p)
        took.append((time.monotonic() - began, command["cmd"]))


def all_commands(rec: dict) -> list[dict]:
    return rec["commands"] + ([rec["exercise"]] if "exercise" in rec else [])


def names(pattern: str, out: str) -> set[str]:
    return {m.group(1 if m.re.groups else 0).strip() for m in re.finditer(pattern, out, re.M)}


def runs(course: Path, lesson: str, rec: dict, timeout: float) -> list[Path]:
    """Every command as told, then every edit; the places the source is in."""
    passes, fails, first = rec["checks"]["passes"], rec["checks"]["fails"], rec["commands"][0]["cmd"]
    good: dict[str, str] = {}
    roots: list[Path] = []
    with Box(course, lesson) as box:
        code, out = run(rec["version"]["cmd"], box.root, timeout)
        if code or rec["version"]["sees"] not in out:
            bad.append(f"the version that runs is not {rec['version']['sees']}: {out.strip()[:80]}")
        for c in rec["commands"]:
            code, out = serve(c, box.root, timeout) if "serve" in c else run(c["cmd"], box.root, timeout)
            good[c["cmd"]] = out
            if code != c.get("exit", 0):
                bad.append(f"`{c['cmd']}` ended with {code}:\n{tail(out)}")
            bad.extend(f"`{c['cmd']}` does not print {s!r}:\n{tail(out)}" for s in c["sees"] if s not in out)
            if c.get("source") and out.strip():
                place = box.root / out.strip().split("\n")[-1]
                roots.append(place if place.is_dir() else place.parent)
        roots = [r.resolve() for r in roots if r.exists()]
    checks = names(passes, good[first])
    if not checks or names(fails, good[first]):
        bad.append(f"`{first}` must print each check by name, all passing; `checks` found {sorted(checks)}")

    def attempt(numbered: tuple[int, dict]) -> tuple[list[str], set[str]]:
        i, e = numbered
        label, said = f"change {e['try']}" if "try" in e else f"edit {i}", []
        cmd = e.get("run", first)
        want, prints = set(e.get("fails", [])), e.get("prints", [])
        if "springs" in e and not want and not prints:
            said.append(f"{label}: it springs a trap, and the record names nothing that shows it")
        if cmd not in good:
            return [*said, f"{label}: `run` is not one of the record's commands: {cmd}"], set()
        with Box(course, lesson) as box:
            if why := box.edit(e):
                return [*said, f"{label}: {why}"], set()
            code, out = run(cmd, box.root, timeout)
        failed = names(fails, out)
        if failed != want:
            said.append(f"{label}: fails {sorted(failed)}, the record says {sorted(want)}\n{tail(out)}")
        elif cmd == first and not prints and not checks <= failed | names(passes, out):
            said.append(f"{label}: some checks did not run at all\n{tail(out)}")
        said.extend(f"{label}: {s!r} must be printed after the edit and not before it\n{tail(out)}"
                    for s in prints if s not in out or s in good[cmd])
        return said, failed & want

    proven: set[str] = set()
    with ThreadPoolExecutor(4) as pool:
        for said, seen in pool.map(attempt, enumerate(rec["edits"], 1)):
            bad.extend(said)
            proven |= seen
    bad.extend(f"no recorded edit makes this check fail, so what it covers is unknown: {n}" for n in sorted(checks - proven))

    if "exercise" in rec:
        exercise(course, lesson, rec["exercise"], timeout)
    return roots


def exercise(course: Path, lesson: str, ex: dict, timeout: float) -> None:
    """Its test: red as it is, green with the solution, red with each wrong answer, each for its own reason."""
    wrong = ex.get("wrong", [])
    if len(wrong) < 2:
        bad.append(f"the exercise's record holds {len(wrong)} wrong answers, two at least")

    def answer(edits: list[dict]) -> tuple[int, str]:
        with Box(course, lesson) as box:
            for change in edits:
                if why := box.edit(change):
                    return -2, why
            return run(ex["cmd"], box.root, timeout)

    with ThreadPoolExecutor(4) as pool:
        (undone, stub), (solved, out), *lazy = pool.map(answer, [[], ex["solution"], *(w["edits"] for w in wrong)])
    if undone == 0:
        bad.append("the exercise passes before it is solved")
    elif not ex.get("sees") or any(s not in stub for s in ex["sees"]):
        bad.append(f"the unsolved exercise must fail with its own words, the record's `sees`: {ex.get('sees')}\n{tail(stub)}")
    if solved:
        bad.append(f"the exercise fails when it is solved:\n{tail(out)}")
    for w, (code, out) in zip(wrong, lazy):
        if code == 0:
            bad.append(f"a wrong answer passes the exercise, {w['why']}:\n{tail(out)}")
        elif not w.get("prints") or any(s not in out or s in stub for s in w["prints"]):
            bad.append(f"a wrong answer, {w['why']}: its failure must print {w.get('prints')}, which the unsolved exercise does not\n{tail(out)}")


def lines(course: Path, lesson: str, rec: dict, timeout: float) -> None:
    """From code to checks: the main file's lines whose deletion makes no command fail."""
    rows = (course / lesson / rec["main"]).read_text(encoding="utf-8").split("\n")
    code = [no for no, words in comment_lines("\n".join(rows))
            if words is None and rows[no - 1].strip() and not SCAFFOLD.fullmatch(rows[no - 1].strip())]
    commands = sorted((c for c in rec["commands"] if not c.get("source")), key=lambda c: "serve" in c)  # servers last: they are slow
    timeout = min(timeout, 5 + 10 * max(took)[0])  # a deletion can make a loop endless

    def passing(gone: int | None) -> set[str] | str:
        """The checks that pass without this line, or the first command that fails."""
        with Box(course, lesson) as box:
            (box.lesson / rec["main"]).write_text("\n".join(r for no, r in enumerate(rows, 1) if no != gone), encoding="utf-8")
            told: list[str] = []
            for c in commands:
                ended, out = serve(c, box.root, timeout) if "serve" in c else run(c["cmd"], box.root, timeout)
                if ended != c.get("exit", 0) or any(s not in out for s in c["sees"]):
                    return c["cmd"]
                told.append(out)
        return names(rec["checks"]["passes"], told[0])

    whole = passing(None)
    if isinstance(whole, str):
        bad.append(f"no line was deleted: `{whole}` fails on an untouched copy, where the `source` command does not run")
        return
    with ThreadPoolExecutor(4) as pool:
        idle = [(no, rows[no - 1].strip()) for no, left in zip(code, pool.map(passing, code)) if left == whole]
    kept = {u["line"].strip() for u in rec.get("unwatched", [])}
    bad.extend(f"line {no}: no command fails when this line is deleted: {line}" for no, line in idle if line not in kept)
    bad.extend(f"`unwatched` names a line whose deletion a command notices, or that is not there: {line}"
               for line in sorted(kept - {line for _, line in idle}))


def tail(out: str) -> str:
    return "\n".join("        " + line for line in out.strip().split("\n")[-8:])


# ── The second reader's sheet ────────────────────────────────────────

def sheet(header: list, blocks: list[Block], others: list[Block]) -> list[Block]:
    """Every comment of the lesson, as blocks to judge one by one; the header's words are one."""
    drawn = picture(header)
    words = [(no, w) for no, w in header if w.strip() and (no, w) not in drawn and not w.strip().startswith("$ ")]
    top = [Block(kind, part[0][0], *(w for _, w in part)) for kind, part in (("header", words), ("picture", drawn)) if part]
    return top + blocks + others


def judge(items: list[Block], verdicts: Path, lesson: Path) -> None:
    given, text, code = {}, verdicts.read_text(encoding="utf-8"), code_hash(lesson)
    if not re.search(rf"^\W*code\W+{code}\b", text, re.M):
        bad.append(f"the code changed since these verdicts, or they lack the sheet's first line, `code {code}`: judge every line again. "
                   "The code is " + ", ".join(f.relative_to(lesson).as_posix() for f in own_files(lesson)))
    for line in text.split("\n"):
        m = re.match(r"\W*([0-9a-f]{6})\W+(ok|wrong)\W+(ran|read|seen)\W+(\w.*)$", line)
        if m:
            given[m[1]] = m
    for b in items:
        where, v = f"{b.where}, {b.kind} {b.id}", given.get(b.id)
        if not v:
            bad.append(f"{where}: no verdict: {b.text[:60]}")
            continue
        _, word, how, told = v.groups()
        if word == "wrong":
            bad.append(f"{where}: found wrong: {told}")
        elif "page" in b.flags and how != "seen" and not told.lower().startswith("no page:"):
            bad.append(f"{where}: it speaks of a page, and nobody looked at one: {b.text[:60]}")
        elif how != "read" or has(b.text, UNSEEN if b.kind == "trap" else READ) and b.kind not in ("answer", "fast"):
            continue
        elif b.kind in ("answer", "fast", "trap"):
            bad.append(f"{where}: it says what happens, and it was only read")
        elif b.kind == "inside" or not told.lower().startswith("no behaviour:"):
            bad.append(f"{where}: nobody ran it, so it ends with ({READ[0]})")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("course", type=Path)
    ap.add_argument("lesson")
    ap.add_argument("--lines", action="store_true")
    ap.add_argument("--sheet", action="store_true")
    ap.add_argument("--verdicts", type=Path)
    ap.add_argument("--break", dest="change")
    ap.add_argument("--run")
    ap.add_argument("--timeout", type=float, default=120)
    a = ap.parse_args()
    course, lesson = a.course.resolve(), Path(a.lesson).name
    record = course / ".course" / f"{lesson}.json"
    if not (course / lesson).is_dir() or not record.is_file():
        print(f"no lesson {lesson} with its record {record}", file=sys.stderr)
        return 1
    rec = json.loads(record.read_text(encoding="utf-8"))
    missing = [k for k in ("main", "version", "commands", "checks", "edits") if not rec.get(k)]
    if missing:
        print(f"the record has no {', '.join(missing)}", file=sys.stderr)
        return 1
    for words, more in ((UNSEEN, "unseen"), (READ, "read"), (GENERAL, "general"), (PAGE, "page")):
        words.extend(rec.get("words", {}).get(more, []))

    if a.change:
        try:
            changes = json.loads(a.change)
        except ValueError as e:
            changes = e
        changes = changes if isinstance(changes, list) else [changes]
        if not is_edits(changes):
            print(f"--break takes one edit or {is_edits.__doc__}, as JSON: {a.change[:60]}", file=sys.stderr)
            return 1
        with Box(course, lesson) as box:
            for change in changes:
                if why := box.edit(change):
                    print(why, file=sys.stderr)
                    return 1
            code, out = run(a.run or rec["commands"][0]["cmd"], box.root, a.timeout)
        print(f"{out.rstrip()}\nexit {code}")
        return 0

    text = (course / lesson / rec["main"]).read_text(encoding="utf-8")
    if a.sheet:
        print(f"code {code_hash(course / lesson)}")
        for b in sheet(*parse(text), asides(course / lesson, rec["main"])):
            print(f"{b.id}  {b.where}  {' '.join([b.kind, *b.flags])}: {b.text}")
        return 0

    shape(rec)
    if not bad:  # what follows reads the record's fields
        header, blocks = form(text, rec, course / lesson)
        early = a.lines and not a.verdicts  # asked for while the comments are still to come
        if early or not bad:  # the runs cost seconds, so else they wait until the form is right
            citations(blocks, rec, runs(course, lesson, rec, a.timeout), course)
        if early or a.verdicts and not bad:
            lines(course, lesson, rec, a.timeout)
        if a.verdicts:
            judge(sheet(header, blocks, asides(course / lesson, rec["main"])), a.verdicts, course / lesson)
    for b in bad:
        print(f"  ✗ {b}")
    code_lines = sum(1 for (_, w), line in zip(comment_lines(text), text.split("\n")) if w is None and line.strip())
    print(f"{'✗' if bad else '✓'} {lesson}: {len(text.rstrip(chr(10)).split(chr(10)))} lines, {code_lines} of code, "
          f"{len(rec['commands'])} commands, {len(rec['edits'])} edits, {len(bad)} defect(s)"
          + (", the slowest run {:.1f} s: {}".format(*max(took)) if took else ""))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
