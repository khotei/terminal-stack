"""Shared core of the writing-books scripts: the book folder, its JSON files, the HTML parser and
the one prose-word counter. Every script imports this module, so a word or an id is counted and
read one way everywhere (three counters gave three totals in the run this skill came from).

Python 3.9+, standard library only.
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
from collections import Counter, defaultdict
from html.parser import HTMLParser
from pathlib import Path

SKILL = Path(__file__).resolve().parent.parent
ASSETS = SKILL / "assets"

# A word is a run of letters or digits in any script; code, pre, svg, script and style are not prose.
WORD = re.compile(r"[^\W_]+", re.UNICODE)
NON_PROSE = {"pre", "code", "svg", "script", "style"}
VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "param",
        "source", "track", "wbr"}
BLOCKS = {"p", "li", "td", "th", "dd", "dt", "figcaption", "blockquote", "summary",
          "h1", "h2", "h3", "h4", "h5", "h6"}
SENT_SPLIT = re.compile(r"(?<=[.!?…])\s+", re.UNICODE)
EMOJI = re.compile("[\U0001F000-\U0001FAFF☀-➿⭐⭕⌚⌛⏩-⏳️]")
LITERAL_COLOR = re.compile(r"#[0-9a-fA-F]{3,8}\b|\brgba?\(|\bhsla?\(|\b(?:white|black|red|blue|green)\b")
COLOR_ATTRS = {"fill", "stroke", "style", "stop-color", "color", "flood-color", "lighting-color"}


def slug(name: str, prefix: str = "") -> str:
    """The id rule: prefix + lowercase ASCII, every run of other characters becomes one hyphen."""
    return prefix + re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")


def norm_text(s: str) -> str:
    """Text for comparing quotes and goals: lowercase, one space, plain quotes and dashes."""
    s = s.lower().replace("ё", "е")
    s = re.sub(r"[«»“”„\"'’‘`]", "", s)
    s = re.sub(r"[‐-―−-]", "-", s)
    return re.sub(r"\s+", " ", s).strip()


def die(msg: str, code: int = 2) -> None:
    print(f"error: {msg}", file=sys.stderr)
    sys.exit(code)


# ---------------------------------------------------------------- the book folder

# attributes whose text a reader sees or hears: a tooltip, a caption, a screen reader
READER_ATTRS = ("title", "alt", "aria-label", "placeholder", "data-title")


class Book:
    """A book folder made by init_book.py: book.json, contract.json, terms.json, registry.json,
    status.json, parts/, notes/, sources/, build/."""

    def __init__(self, root: str | Path):
        self.root = Path(root).resolve()
        if not (self.root / "book.json").is_file():
            die(f"{self.root} has no book.json; create the folder with init_book.py")
        self.book = self._json("book.json")
        self.contract = self._json("contract.json")
        self.terms = self._json("terms.json", {"terms": [], "names": []})
        self.registry = self._json("registry.json", {"parts": [], "views": []})
        self.sources = self._json("sources/index.json", {"sources": []})

    def _json(self, rel: str, default=None):
        p = self.root / rel
        if not p.is_file():
            if default is not None:
                return default
            die(f"missing {p}")
        try:
            return json.loads(p.read_text(encoding="utf-8"))
        except json.JSONDecodeError as e:
            die(f"{p}: invalid JSON: {e}")

    # paths
    @property
    def parts(self) -> Path: return self.root / "parts"
    @property
    def notes(self) -> Path: return self.root / "notes"
    @property
    def build(self) -> Path: return self.root / "build"
    @property
    def book_html(self) -> Path: return self.build / "book.html"

    # status.json: per view, who wrote, reviewed and cold-read it
    def status(self) -> dict:
        p = self.root / "status.json"
        return json.loads(p.read_text(encoding="utf-8")) if p.is_file() else {"views": {}}

    def save_status(self, st: dict) -> None:
        (self.root / "status.json").write_text(json.dumps(st, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    # registry helpers
    def views(self) -> list:
        return self.registry.get("views", [])

    def view_map(self) -> dict:
        return {v["id"]: v for v in self.views()}

    def file_of(self, v: dict) -> str:
        """The fragment file that holds a view: its own `file`, else its chapter's, else <id>.html."""
        if v.get("file"):
            return v["file"]
        if v.get("kind") in ("entry", "line") and v.get("chapter"):
            ch = self.view_map().get(v["chapter"])
            if ch:
                return self.file_of(ch)
        return f"{v['id']}.html"

    def files(self) -> list:
        out = []
        for v in self.views():
            if v.get("kind") in ("line", "generated"):
                continue
            f = self.file_of(v)
            if f not in out:
                out.append(f)
        return out

    def tier_words(self, tier: str) -> int:
        return int(self.contract.get("tiers", {}).get(tier, {}).get("words", 0))

    def budget_of(self, v: dict) -> int:
        """Bottom-up budget of one view: an entry's tier size, a chapter's own body, a front's words."""
        if v.get("kind") in ("entry", "line"):
            return int(v.get("words") or self.tier_words(v.get("tier", "")))
        return int(v.get("words") or 0)

    def chapter_total(self, ch: dict) -> int:
        """A chapter's budget = its body + the sum of its entries' tier sizes."""
        return self.budget_of(ch) + sum(self.budget_of(e) for e in self.views()
                                        if e.get("kind") in ("entry", "line") and e.get("chapter") == ch["id"])

    def is_core(self, v: dict) -> bool:
        if v.get("kind") in ("entry", "line"):
            ch = self.view_map().get(v.get("chapter", ""))
            return bool(ch and ch.get("core"))
        return bool(v.get("core"))

    def all_ids(self) -> set:
        """Every id an author may link to: views, sections, exercises, entry lines, glossary slugs."""
        ids = {"home", "catalog", "glossary", "sources"}
        for v in self.views():
            ids.add(v["id"])
            for s in v.get("sections", []):
                ids.add(s["id"])
            for x in v.get("exercises", []):
                ids.add(x["id"])
        for t in self.terms.get("terms", []):
            ids.add(self.term_slug(t))
        return ids

    def term_slug(self, t: dict) -> str:
        return t.get("slug") or slug(t.get("translit") or t["term"], self.contract["ids"]["glossary_prefix"])

    # code books: read a file at the pinned commit, never from a working tree whose HEAD moves
    def code(self) -> dict | None:
        c = self.book.get("code")
        return c if c and c.get("repo") and c.get("sha") else None

    def show(self, path: str) -> str | None:
        c = self.code()
        if not c:
            return None
        r = subprocess.run(["git", "-C", c["repo"], "show", f"{c['sha']}:{path}"],
                           capture_output=True, text=True)
        return r.stdout if r.returncode == 0 else None


# ---------------------------------------------------------------- the parser

class Doc(HTMLParser):
    """Parses fragments or the assembled page and collects, per view (`section[data-view]`),
    what the checks need. `only_fragments` skips the shell's own views (data-shell)."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack = []                      # [tag, attrs, block-buffer or None, line]
        self.raw = 0                         # inside script/style outside svg
        self.views = {}                      # view -> attrs (+ _line, _file)
        self.order = []
        self.ids = []                        # (id, view, line)
        self.hrefs = []                      # dict(href, view, line, text[])
        self.anchors = []
        self.grefs = []                      # (data-g, view, line)
        self.words = Counter()               # view -> prose words
        self.text = defaultdict(list)        # view -> [(line, prose text)]
        self.blocks = []                     # (view, line, block text)
        self.buf = []
        self.pp = defaultdict(list)          # view -> [(key, id, line, text-holder)]
        self.svgs = Counter()
        self.markers = []                    # (id, view, line)
        self.marker_refs = []
        self.colors = []
        self.emoji = []
        self.classes = []                    # (class, tag, view, line, in_svg)
        self.data_attrs = []                 # (attr, tag, view, line)
        self.code_figs = []                  # (attrs, view, line)
        self.quotes = []                     # dict(attrs, view, line, text[])
        self.lines = []                      # entry lines: (attrs, view, line)
        self.has = defaultdict(set)
        self.exercises = []                  # (id, view, line)
        self.bad_tags = []                   # (tag, line) for fragments
        self.placeholders = []               # (text, line)
        self.attr_text = []                  # (view, line, "tag[attr]", text): words a reader meets in attributes
        self.file = ""

    def feed_file(self, path: Path, fragment: bool = False) -> None:
        self.file = path.name
        src = path.read_text(encoding="utf-8")
        if fragment:
            for m in re.finditer(r"<\s*(html|head|body|style|script|!doctype)\b", src, re.I):
                self.bad_tags.append((m.group(1).lower(), src.count("\n", 0, m.start()) + 1))
        self.reset()
        self.feed(src)
        self.close()

    def view(self):
        for e in reversed(self.stack):
            if e[0] == "section" and "data-view" in e[1]:
                return e[1]["data-view"]
        return None

    def inside(self, *tags) -> bool:
        return any(e[0] in tags for e in self.stack)

    def handle_starttag(self, tag, attrs):
        self._start(tag, attrs, closed=False)

    def handle_startendtag(self, tag, attrs):
        self._start(tag, attrs, closed=True)

    def _start(self, tag, attrs_list, closed):
        attrs = {k: (v if v is not None else "") for k, v in attrs_list}
        line = self.getpos()[0]
        in_svg = self.inside("svg") or tag == "svg"
        if tag in ("script", "style") and not self.inside("svg"):
            if not closed:
                self.raw += 1
                self.stack.append([tag, attrs, None, line])
            return
        if tag == "section" and "data-view" in attrs:
            self.views[attrs["data-view"]] = dict(attrs, _line=line, _file=self.file)
            self.order.append(attrs["data-view"])
        view = self.view() if not (tag == "section" and "data-view" in attrs) else attrs["data-view"]
        for c in attrs.get("class", "").split():
            self.classes.append((c, tag, view, line, in_svg))
        for k, v in attrs.items():
            if k.startswith("data-"):
                self.data_attrs.append((k, tag, view, line))
            if EMOJI.search(v):
                self.emoji.append((view, line, f"{tag}[{k}]"))
            if "{{" in v:
                self.placeholders.append((v, line))
            if k in READER_ATTRS and v.strip():
                self.attr_text.append((view, line, f"{tag}[{k}]", v))
        cls = attrs.get("class", "").split()
        if "id" in attrs:
            self.ids.append((attrs["id"], view, line))
        if tag == "a" and "href" in attrs:
            h = {"href": attrs["href"], "view": view, "line": line, "text": [],
                 "target": attrs.get("target", ""), "rel": attrs.get("rel", "")}
            self.hrefs.append(h)
            if not closed:
                self.anchors.append(h)
        if tag == "dfn" and "data-g" in attrs:
            self.grefs.append((attrs["data-g"], view, line))
        holder = None
        if tag == "h2" and "pp" in cls:
            holder = []
            self.pp[view].append((attrs.get("data-pp", ""), attrs.get("id", ""), line, holder))
        if tag == "svg":
            self.svgs[view] += 1
        if tag == "marker":
            self.markers.append((attrs.get("id", ""), view, line))
        if in_svg:
            for k, v in attrs.items():
                if k in COLOR_ATTRS and LITERAL_COLOR.search(v):
                    self.colors.append((view, line, f'{tag} {k}="{v[:40]}"'))
                for ref in re.findall(r"url\(#([^)]+)\)", v):
                    self.marker_refs.append((ref, view, line))
        if tag == "figure" and "code" in cls:
            self.code_figs.append((attrs, view, line))
        if tag in ("q", "blockquote"):
            q = {"attrs": attrs, "view": view, "line": line, "text": []}
            self.quotes.append(q)
            holder = holder if holder is not None else q["text"]
        if tag == "div" and "entry-line" in cls:
            self.lines.append((attrs, view, line))
        for marker in ("remember", "exercises", "pp-question", "pp-solution"):
            if marker in cls:
                self.has[view].add(marker)
        if tag == "li" and attrs.get("id", "").startswith("ex-"):
            self.exercises.append((attrs["id"], view, line))
        if closed or tag in VOID:
            return
        block = None
        if tag in BLOCKS and not self.inside("pre", "svg"):
            block = [view, line, []]
            self.buf.append(block)
        self.stack.append([tag, attrs, block, line])
        if holder is not None:
            self.stack[-1].append(holder)

    def handle_endtag(self, tag):
        if not any(t[0] == tag for t in self.stack):
            return
        while self.stack:
            entry = self.stack.pop()
            t, _, block = entry[0], entry[1], entry[2]
            if t in ("script", "style") and self.raw and not self.inside("svg"):
                self.raw -= 1
            if block is not None:
                if self.buf and self.buf[-1] is block:
                    self.buf.pop()
                text = re.sub(r"\s+", " ", "".join(block[2])).strip()
                if text:
                    self.blocks.append((block[0], block[1], text))
            if t == "a" and self.anchors:
                self.anchors.pop()
            if t == tag:
                break

    def handle_data(self, data):
        if self.raw:
            if self.inside("svg") and LITERAL_COLOR.search(data):
                self.colors.append((self.view(), self.getpos()[0], "svg <style>"))
            return
        view, line = self.view(), self.getpos()[0]
        if "{{" in data:
            self.placeholders.append((data.strip()[:60], line))
        for a in self.anchors:
            a["text"].append(data)
        for entry in self.stack:
            if len(entry) > 4:
                entry[4].append(data)
        if view is None:
            return
        if EMOJI.search(data):
            self.emoji.append((view, line, data.strip()[:50]))
        if self.inside(*NON_PROSE) or any("imprint" in e[1].get("class", "").split() for e in self.stack):
            return  # the imprint is filled by assemble.py from the run's records, not written prose
        self.words[view] += len(WORD.findall(data))
        self.text[view].append((line, data))
        if self.buf:
            self.buf[-1][2].append(data)


def parse(paths, fragment: bool = False) -> Doc:
    d = Doc()
    for p in paths:
        d.feed_file(Path(p), fragment=fragment)
    return d


def prose_words(paths) -> Counter:
    """The one counter: prose words per view (text minus pre, code, svg, script, style)."""
    return parse(paths).words


def sentences(text: str) -> list:
    """Split after . ! ? … when the next piece opens with a capital or a digit, in any script."""
    out = []
    for piece in SENT_SPLIT.split(text):
        head = piece.lstrip("«\"“([`")
        if out and head and head[0].islower():
            out[-1] += " " + piece
        elif piece.strip():
            out.append(piece)
    return out


def sentence_words(s: str) -> int:
    return sum(1 for t in s.split() if WORD.search(t))


def term_regex(word: str):
    """A forbidden synonym from terms.json: `stem*` matches any ending; whole words otherwise."""
    w = word.strip()
    tail = r"[^\W_]*" if w.endswith("*") else ""
    w = w.rstrip("*")
    return re.compile(r"(?<![^\W_])" + re.escape(w) + tail + r"(?![^\W_])", re.IGNORECASE | re.UNICODE)
