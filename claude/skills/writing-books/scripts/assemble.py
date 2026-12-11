#!/usr/bin/env python3
"""Assemble the book: fragments into the shell, code from the pinned commit, back matter and the
imprint generated from the run's own records. Exit 1 on any error.

  assemble.py <dir> [--target claude-artifact|standalone] [--allow-missing] [--out FILE]

- Fragments: the files registry.json names, in its order (parts/<file>). A missing one is an
  error unless --allow-missing (a pilot chapter).
- Code by construction: <figure class="code" data-src="path:12-30"> gets lines 12-30 of path at
  book.json code.sha (git show, never a working tree) and a caption link; <a data-src="path:12">
  gets its href and the text path:12.
- Back matter: the glossary view from terms.json, the sources view from sources/index.json.
- Placeholders: {{book.<key>}}, {{code.sha}}, {{code.sha_short}}, {{code.url}}, {{run.reviewed}},
  {{run.cold_read}}, {{run.words}}. The run values come from status.json, so the imprint states
  only what passed. An unknown placeholder is an error.
- Target claude-artifact: no doctype (the platform wraps the page); standalone adds one.
"""
from __future__ import annotations

import argparse
import html
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from bookcore import ASSETS, Book, prose_words  # noqa: E402

MARKER = "<!--VIEWS-->"
LANGS = {"ts": "ts", "tsx": "ts", "js": "js", "mjs": "js", "jsx": "js", "json": "json", "py": "python",
         "go": "go", "rs": "rust", "java": "java", "kt": "kotlin", "swift": "swift", "rb": "ruby",
         "sh": "bash", "zsh": "bash", "yml": "yaml", "yaml": "yaml", "toml": "toml", "sql": "sql",
         "md": "markdown", "css": "css", "html": "html", "c": "c", "cpp": "cpp", "cs": "csharp", "lua": "lua"}
REVIEWED_KINDS = ("front", "chapter", "entry", "back")


class Assembler:
    def __init__(self, b: Book):
        self.b = b
        self.errors = []

    # ------------------------------------------------------------ code from the pinned commit
    def span(self, spec: str, where: str):
        m = re.fullmatch(r"([^:]+):(\d+)(?:-(\d+))?", spec.strip())
        if not m:
            self.errors.append(f"{where}: data-src '{spec}' is not path:start[-end]")
            return None
        path, a, z = m.group(1), int(m.group(2)), int(m.group(3) or m.group(2))
        if not self.b.code():
            self.errors.append(f"{where}: data-src '{spec}' but book.json has no code.repo and code.sha")
            return None
        src = self.b.show(path)
        if src is None:
            self.errors.append(f"{where}: {path} does not exist at {self.b.code()['sha'][:10]}")
            return None
        lines = src.splitlines()
        if a < 1 or z < a or z > len(lines):
            self.errors.append(f"{where}: lines {a}-{z} out of range ({path} has {len(lines)})")
            return None
        return path, a, z, lines[a - 1:z]

    def link(self, path: str, a: int, z: int) -> str:
        c = self.b.code()
        label = f"{path}:{a}" if a == z else f"{path}:{a}-{z}"
        if not c.get("url"):
            return html.escape(label)
        frag = f"#L{a}" if a == z else f"#L{a}-L{z}"
        return f'<a href="{c["url"]}/blob/{c["sha"]}/{html.escape(path)}{frag}" target="_blank" rel="noopener">{html.escape(label)}</a>'

    def code(self, text: str, name: str) -> str:
        def fig(m):
            attrs, spec, inner = m.group(1), m.group(2), m.group(3)
            got = self.span(spec, f"{name}: figure data-src")
            if not got:
                return m.group(0)
            path, a, z, lines = got
            lm = re.search(r'class="(language-[\w-]+)"', inner)
            lang = lm.group(1) if lm else "language-" + LANGS.get(path.rsplit(".", 1)[-1], "text")
            body = html.escape("\n".join(lines))
            return f'<figure{attrs}><figcaption>{self.link(path, a, z)}</figcaption><pre><code class="{lang}">{body}</code></pre></figure>'

        def anchor(m):
            attrs, spec = m.group(1), m.group(2)
            got = self.span(spec, f"{name}: link data-src")
            if not got:
                return m.group(0)
            path, a, z, _ = got
            return self.link(path, a, z)

        text = re.sub(r'<figure\b([^>]*?\bdata-src="([^"]+)"[^>]*)>(.*?)</figure>', fig, text, flags=re.S)
        return re.sub(r'<a\b([^>]*?\bdata-src="([^"]+)"[^>]*)>.*?</a>', anchor, text, flags=re.S)

    # ------------------------------------------------------------ generated back matter
    def glossary(self) -> str:
        c = self.b.contract
        f = c.get("glossary_fields", {"area": "area", "not": "not to confuse with", "source": "source"})
        title = c.get("view_titles", {}).get("glossary", "Glossary")
        rows = []
        for t in sorted(self.b.terms.get("terms", []), key=lambda t: t["term"].casefold()):
            meta = [f"{f['area']}: {t['area']}" if t.get("area") else "",
                    f"{f['not']}: {t['not']}" if t.get("not") else "",
                    f"{f['source']}: {t['source']}" if t.get("source") else ""]
            meta = " · ".join(x for x in meta if x)
            span = '<span class="g-meta">' + html.escape(meta) + "</span>" if meta else ""
            rows.append(f'<dt id="{self.b.term_slug(t)}">{html.escape(t["term"])}</dt>'
                        f'<dd>{html.escape(t.get("meaning", ""))}{span}</dd>')
        return (f'<section class="view" data-view="glossary" data-kind="back" data-generated="1" '
                f'data-title="{html.escape(title)}">\n<h1>{html.escape(title)}</h1>\n<dl class="glossary">\n'
                + "\n".join(rows) + "\n</dl>\n</section>")

    def sources(self) -> str:
        title = self.b.contract.get("view_titles", {}).get("sources", "Sources")
        items = []
        for s in self.b.sources.get("sources", []):
            name = html.escape(s.get("title") or s["id"])
            ref = (f'<a href="{html.escape(s["url"])}" target="_blank" rel="noopener">{name}</a>'
                   if s.get("url") else name)
            note = f" — {html.escape(s['note'])}" if s.get("note") else ""
            items.append(f'<li id="src-{html.escape(s["id"])}">{ref}{note}</li>')
        return (f'<section class="view" data-view="sources" data-kind="back" data-generated="1" '
                f'data-title="{html.escape(title)}">\n<h1>{html.escape(title)}</h1>\n<ol class="sources">\n'
                + "\n".join(items) + "\n</ol>\n</section>")

    # ------------------------------------------------------------ placeholders from the run
    def values(self, words: int) -> dict:
        b, c = self.b, self.b.contract
        im = c.get("imprint", {})
        st = b.status().get("views", {})
        need = [v["id"] for v in b.views() if v.get("kind") in REVIEWED_KINDS]
        reviewed = [v for v in need if st.get(v, {}).get("reviewed")]
        cold = [v for v, s in st.items() if s.get("cold_read")]
        cold_ok = [v for v in cold if st[v]["cold_read"].get("matched")]
        vals = {f"book.{k}": str(v) for k, v in b.book.items() if isinstance(v, (str, int, float))}
        code = b.code() or {}
        vals.update({
            "code.sha": code.get("sha", ""), "code.sha_short": code.get("sha", "")[:10], "code.url": code.get("url", ""),
            "run.words": f"{words:,}".replace(",", " "),
            "run.reviewed": im.get("reviewed", "{n}/{m}").format(n=len(reviewed), m=len(need)),
            "run.cold_read": (im.get("cold_read", "{n}/{ok}").format(n=len(cold), ok=len(cold_ok))
                              if cold else im.get("pending", "pending")),
        })
        return vals

    def fill(self, text: str, vals: dict, name: str) -> str:
        def sub(m):
            k = m.group(1).strip()
            if k not in vals:
                self.errors.append(f"{name}: unknown placeholder {{{{{k}}}}}")
                return m.group(0)
            return html.escape(vals[k])
        return re.sub(r"\{\{\s*([\w.]+)\s*\}\}", sub, text)

    # ------------------------------------------------------------ shell configuration
    def config(self) -> dict:
        b, c = self.b, self.b.contract
        return {
            "title": b.book.get("title", ""), "lang": b.book.get("lang", "en"),
            "home": b.book.get("home", {}), "storage_key": b.book.get("storage_key", "book"),
            "reading_wpm": b.book.get("reading_wpm", 170), "ui": c.get("ui", {}),
            "statuses": c.get("statuses", {}), "tiers": c.get("tier_labels", {}),
            "families": c.get("families", {}), "code_labels": c.get("code_label_text", {}),
            "callouts": c.get("callouts", {}),
        }

    def theme(self) -> str:
        t = self.b.book.get("theme") or {}
        light = "".join(f"--{k}: {v}; " for k, v in (t.get("light") or {}).items())
        dark = "".join(f"--{k}: {v}; " for k, v in (t.get("dark") or {}).items())
        if not light and not dark:
            return ""
        css = f":root {{ {light}}}\n" if light else ""
        if dark:
            css += (f'@media (prefers-color-scheme: dark) {{ :root:not([data-theme="light"]) {{ {dark}}} }}\n'
                    f':root[data-theme="dark"] {{ {dark}}}\n')
        return f"<style>\n{css}</style>"

    def run(self, target: str, allow_missing: bool, shell_path: Path) -> str:
        b = self.b
        shell = shell_path.read_text(encoding="utf-8")
        if shell.count(MARKER) != 1:
            self.errors.append(f"{shell_path} must hold {MARKER} exactly once")
        paths, missing = [], []
        for f in b.files():
            p = b.parts / f
            (paths if p.is_file() else missing).append(p)
        for p in missing:
            (print if allow_missing else self.errors.append)(f"missing fragment {p.name}" + (" (skipped)" if allow_missing else ""))
        words = sum(n for v, n in prose_words(paths).items()) if paths else 0
        vals = self.values(words)
        chunks = []
        for p in paths:
            text = p.read_text(encoding="utf-8").strip()
            for bad in ("<html", "<head", "<body", "<style", "<script", "<!doctype"):
                if bad in text.lower():
                    self.errors.append(f"{p.name}: holds {bad}>; a fragment holds sections only")
            text = self.fill(self.code(text, p.name), vals, p.name)
            chunks.append(f"<!-- part: {p.name} -->\n{text}\n")
        reg = {v["id"] for v in b.views()}
        if "glossary" in reg:
            chunks.append(self.glossary())
        if "sources" in reg:
            chunks.append(self.sources())
        cfg = json.dumps(self.config(), ensure_ascii=False).replace("</", "<\\/")
        fonts = (b.book.get("fonts") or {}).get("href", "")
        page = (shell.replace("{{title}}", html.escape(b.book.get("title", "")))
                .replace("{{fonts_href}}", html.escape(fonts))
                .replace("{{theme_style}}", self.theme())
                .replace("{{config_json}}", cfg)
                .replace(MARKER, "\n".join(chunks)))
        if target == "standalone":
            page = ('<!doctype html>\n<html lang="' + html.escape(b.book.get("lang", "en")) + '">\n<meta charset="utf-8">\n'
                    '<meta name="viewport" content="width=device-width, initial-scale=1">\n' + page + "\n</html>\n")
        return page


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("dir")
    ap.add_argument("--target", choices=["claude-artifact", "standalone"])
    ap.add_argument("--allow-missing", action="store_true", help="skip missing fragments (a pilot chapter)")
    ap.add_argument("--shell", help="a shell other than assets/shell.html")
    ap.add_argument("--out")
    args = ap.parse_args()
    b = Book(args.dir)
    target = args.target or b.book.get("target", "claude-artifact")
    a = Assembler(b)
    page = a.run(target, args.allow_missing, Path(args.shell) if args.shell else ASSETS / "shell.html")
    if a.errors:
        print(f"assemble: {len(a.errors)} error(s), nothing written:")
        for e in a.errors:
            print(f"  - {e}")
        return 1
    out = Path(args.out) if args.out else b.book_html
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(page, encoding="utf-8")
    size = len(page.encode("utf-8"))
    print(f"wrote {out}: {size / 1024:.0f} KB, target {target}")
    if size > 16 * 1024 * 1024:
        print("error: the page exceeds 16 MB, the artifact limit")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
