#!/usr/bin/env python3
"""Validate a book against its contract; exit 1 on any error, 0 when only warnings remain.

  validate.py <dir> --fragment parts/ch-03.html [more …]   # an author, before handing back
  validate.py <dir>                                        # the assembled build/book.html
  validate.py <dir> --final                                # plus every view reviewed by a non-author
  validate.py <dir> --allow-missing                        # a pilot: only the fragments assembled

Configured by the book's contract.json (classes, data attributes, ids, sections, statuses, limits,
forbidden patterns), terms.json (forbidden synonyms), registry.json (views, sections, exercises,
budgets) and book.json (code.sha, budget tolerance). Checks, by name as printed:

  fragment shape · ids · links · glossary refs · code links · classes · data attributes ·
  views vs registry · entry pages · chapter blocks · exercises · sections vs registry · svg ·
  sentences · forbidden text · emoji · synonyms · budget · notes · quotes · sketches ·
  placeholders · review (--final)

A fragment mode run checks links against the registry (other authors' pages are not there yet);
the book run checks them against the assembled page.
"""
from __future__ import annotations

import argparse
import fnmatch
import re
import sys
from collections import Counter, OrderedDict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from bookcore import Book, Doc, die, parse, sentence_words, sentences, term_regex  # noqa: E402

REVIEWED_KINDS = ("front", "chapter", "entry", "back")


class Report:
    def __init__(self):
        self.err, self.warn = OrderedDict(), OrderedDict()

    def e(self, check, msg):
        self.err.setdefault(check, []).append(msg)

    def w(self, check, msg):
        self.warn.setdefault(check, []).append(msg)

    def print(self, cap):
        for title, group in (("ERRORS", self.err), ("warnings", self.warn)):
            for check, items in group.items():
                print(f"[{title[:-1] if title == 'ERRORS' else 'warning'}: {check}] {len(items)}")
                for it in items[:cap] if cap else items:
                    print(f"  - {it}")
                if cap and len(items) > cap:
                    print(f"  … {len(items) - cap} more (use --all)")
        n_e = sum(len(v) for v in self.err.values())
        n_w = sum(len(v) for v in self.warn.values())
        print(f"\nvalidate: {n_e} error(s), {n_w} warning(s)" + ("" if n_e else " — clean"))
        return 1 if n_e else 0


def allowed(cls: str, patterns) -> bool:
    return any(fnmatch.fnmatchcase(cls, p) for p in patterns)


def notes_check(b: Book, files, r: Report):
    """Each view and section of a fragment has an `idea:` line under its id in notes/<file stem>.md."""
    for f in files:
        stem = Path(f).stem
        p = b.notes / f"{stem}.md"
        need = []
        for v in b.views():
            if b.file_of(v) != f or v.get("kind") not in REVIEWED_KINDS:
                continue
            need.append(v["id"])
            need += [s["id"] for s in v.get("sections", [])]
        if not need:
            continue
        if not p.is_file():
            r.e("notes", f"{p.relative_to(b.root)} is missing (one `## <id>` heading and an `idea:` line per view and section)")
            continue
        blocks, cur = {}, None
        for line in p.read_text(encoding="utf-8").splitlines():
            m = re.match(r"#+\s+(.*)", line)
            if m:
                cur = m.group(1)
                blocks[cur] = []
            elif cur is not None:
                blocks[cur].append(line)
        for i in need:
            heads = [h for h in blocks if re.search(rf"(?<![\w-]){re.escape(i)}(?![\w-])", h)]
            ok = any(re.search(r"^\s*[-*]?\s*idea:\s*\S", "\n".join(blocks[h]), re.I | re.M) for h in heads)
            if not ok:
                r.e("notes", f"{p.name}: no heading naming {i} with an `idea:` line under it")


def check_doc(b: Book, d: Doc, r: Report, fragment: bool, final: bool, files, partial: bool = False):
    """`partial`: a pilot page built with assemble.py --allow-missing; views of the files not yet
    written are not expected, and links to them are checked against the registry."""
    c = b.contract
    vm = b.view_map()
    gen = {v for v, a in d.views.items() if a.get("data-generated") or a.get("data-shell")}
    tol = float(b.book.get("budget", {}).get("tolerance", 0.10))

    # fragment shape
    if fragment:
        for tag, line in d.bad_tags:
            r.e("fragment shape", f"<{tag}> at line {line}: a fragment holds <section class=\"view\"> elements only")

    # ids
    counts = Counter(i for i, _, _ in d.ids)
    for i, n in counts.items():
        if n > 1:
            r.e("ids", f"{i} appears {n} times (lines {', '.join(str(l) for j, _, l in d.ids if j == i)})")
    for i, v, l in d.ids:
        if not re.fullmatch(r"[A-Za-z][A-Za-z0-9-]*", i):
            r.e("ids", f"{i} (line {l}) is not ASCII letters, digits and hyphens")
    for v in d.views:
        if v in counts:
            r.e("ids", f"{v} is both a view and an element id")
    targets = set(counts) | set(d.views) | {"home", "catalog"}
    if fragment or partial:
        targets |= b.all_ids()

    # links
    for h in d.hrefs:
        href = h["href"]
        if href.startswith("#"):
            if href[1:] not in targets:
                r.e("links", f"{href} has no target (view {h['view']}, line {h['line']})"
                    + ("; link only to ids in registry.json or this fragment" if fragment else ""))
        elif href.startswith("http"):
            if h["target"] != "_blank" or "noopener" not in h["rel"].split():
                r.e("links", f"{href[:80]} needs target=\"_blank\" rel=\"noopener\" (line {h['line']})")
    slugs = {b.term_slug(t) for t in b.terms.get("terms", [])}
    for g, v, l in d.grefs:
        if g not in slugs:
            r.e("glossary refs", f"data-g={g} is not a term in terms.json (view {v}, line {l})")

    # code links: href into the repository must name the pinned commit and real lines
    code = b.code()
    if code and code.get("url"):
        gh = re.compile(re.escape(code["url"]) + r"/blob/([0-9a-f]{7,40})/([^#?]+)(?:#L(\d+)(?:-L(\d+))?)?$")
        cache = {}
        for h in d.hrefs:
            m = gh.match(h["href"])
            if not m:
                continue
            sha, path, a, z = m.groups()
            where = f"(view {h['view']}, line {h['line']})"
            if sha != code["sha"]:
                r.e("code links", f"{path}: commit {sha[:10]} is not the pinned {code['sha'][:10]} {where}")
                continue
            if path not in cache:
                src = b.show(path)
                cache[path] = None if src is None else len(src.splitlines())
            n = cache[path]
            if n is None:
                r.e("code links", f"{path} does not exist at the pinned commit {where}")
                continue
            if a:
                ai, zi = int(a), int(z or a)
                if ai < 1 or zi < ai or zi > n:
                    r.e("code links", f"{path}#L{a}{'-L' + z if z else ''}: file has {n} lines {where}")
                text = re.sub(r"\s+", "", "".join(h["text"]))
                if text not in (f"{path}:{a}", f"{path}:{a}-{z}"):
                    r.e("code links", f"visible text '{text[:60]}' is not {path}:{a}{'-' + z if z else ''} {where}")
    if fragment:  # data-src spans: the same resolution assemble.py runs on every build
        from assemble import Assembler
        a = Assembler(b)
        for f in files:
            a.code((b.parts / f).read_text(encoding="utf-8"), f)
        for msg in a.errors:
            r.e("code links", msg)

    # classes and data attributes
    cls_ok, svg_ok = c.get("classes", []), c.get("svg_classes", []) + c.get("classes", [])
    for cls, tag, v, l, in_svg in d.classes:
        if v is None or v in gen:
            continue
        if not allowed(cls, svg_ok if in_svg else cls_ok):
            r.e("classes", f"'{cls}' on <{tag}> (view {v}, line {l}) is not in contract.json classes; "
                "a new class is a change to the contract and the shell")
    attrs_ok = set(c.get("attributes", []))
    for a, tag, v, l in d.data_attrs:
        if v is None or v in gen or a in ("data-generated", "data-shell"):
            continue
        if a not in attrs_ok:
            r.e("data attributes", f"{a} on <{tag}> (view {v}, line {l}) is not in contract.json attributes")

    # views against the registry
    fams, stats, tiers = c.get("families", {}), c.get("statuses", {}), c.get("tiers", {})
    present = set(d.views)
    for v, attrs in d.views.items():
        if v in gen:
            continue
        reg = vm.get(v)
        if reg is None:
            r.e("views vs registry", f"{v} (line {attrs['_line']}) is not in registry.json")
            continue
        if fragment and b.file_of(reg) != attrs["_file"]:
            r.e("views vs registry", f"{v} belongs in {b.file_of(reg)}, found in {attrs['_file']}")
        kind = attrs.get("data-kind", "")
        if kind != reg.get("kind"):
            r.e("views vs registry", f"{v}: data-kind '{kind}', registry says '{reg.get('kind')}'")
        want = {"data-title": reg.get("title")}
        if kind == "chapter":
            want.update({"data-num": str(int(reg.get("num", 0))), "data-part": reg.get("part")})
            if bool(reg.get("core")) != (attrs.get("data-core") == "1"):
                r.e("views vs registry", f"{v}: data-core does not match registry core")
        if kind == "entry":
            want.update({"data-chapter": reg.get("chapter"), "data-tier": reg.get("tier"),
                         "data-family": reg.get("family"), "data-status": reg.get("status")})
        for k, val in want.items():
            if val is not None and str(attrs.get(k, "")).strip() != str(val).strip():
                r.e("views vs registry", f"{v}: {k}=\"{attrs.get(k, '')}\", registry says \"{val}\"")
    expect = [v for v in b.views() if v.get("kind") not in ("line", "generated")]
    if fragment or partial:
        expect = [v for v in expect if b.file_of(v) in files]
    for v in expect:
        if v["id"] not in present:
            r.e("views vs registry", f"{v['id']} ({b.file_of(v)}) is in registry.json but not in the "
                + ("fragment" if fragment else "book"))
    lines_present = {a.get("id") for a, _, _ in d.lines}
    for v in b.views():
        if v.get("kind") == "line" and (not (fragment or partial) or b.file_of(v) in files) and v["id"] not in lines_present:
            r.e("views vs registry", f"{v['id']}: registry entry line has no <div class=\"entry-line\" id=\"{v['id']}\">")
    for a, v, l in d.lines:
        reg = vm.get(a.get("id", ""))
        if not reg or reg.get("kind") != "line":
            r.e("views vs registry", f"entry line {a.get('id')} (line {l}) is not a registry line")

    # entry pages
    heads = c.get("headings", {})
    canon = c.get("sections", [])
    for v, attrs in d.views.items():
        if attrs.get("data-kind") != "entry" or v in gen:
            continue
        tier, status = attrs.get("data-tier", ""), attrs.get("data-status", "")
        seq = d.pp[v]
        keys = [k for k, _, _, _ in seq]
        for k, hid, l, holder in seq:
            if k not in canon:
                r.e("entry pages", f"{v}: unknown section '{k}' (line {l})")
                continue
            if hid != f"{v}-{k}":
                r.e("entry pages", f"{v}: section {k} has id '{hid}', expected {v}-{k}")
            text = re.sub(r"\s+", " ", "".join(holder)).strip()
            if heads.get(k) and text != heads[k]:
                r.e("entry pages", f"{v}: heading of {k} is '{text}', the contract says '{heads[k]}'")
        for k, n in Counter(keys).items():
            if n > 1:
                r.e("entry pages", f"{v}: section {k} appears {n} times")
        idx = [canon.index(k) for k in keys if k in canon]
        if idx != sorted(idx):
            r.e("entry pages", f"{v}: sections out of order: {' > '.join(keys)}")
        rule = c.get("tier_sections", {}).get(tier, {})
        miss = [k for k in rule.get("required", []) if k not in keys]
        miss += ["|".join(g) for g in rule.get("one_of", []) if not any(k in keys for k in g)]
        for a_, b_ in c.get("pairs", {}).items():
            if a_ in keys and b_ not in keys:
                miss.append(b_)
        if miss:
            r.e("entry pages", f"{v} (tier {tier}): missing {', '.join(miss)}")
        st = c.get("status_sections", {}).get(status, {})
        bad = [k for k in st.get("forbid", []) if k in keys]
        if bad:
            r.e("entry pages", f"{v}: status {status} forbids {', '.join(bad)}")
        if d.svgs[v] < int(c.get("entry", {}).get("min_diagrams", 0)):
            r.e("entry pages", f"{v}: no diagram")
        if "question" in keys and "pp-question" not in d.has[v]:
            r.e("entry pages", f"{v}: no <p class=\"pp-question\">")
        if fams and attrs.get("data-family") not in fams:
            r.e("entry pages", f"{v}: family {attrs.get('data-family')} is not in the contract")
        if stats and status not in stats:
            r.e("entry pages", f"{v}: status {status} is not in the contract")
        if tier not in tiers:
            r.e("entry pages", f"{v}: tier {tier} is not in the contract")

    # chapter blocks, exercises, sections
    ch_rule = c.get("chapter", {})
    ex_seen = {i for i, _, _ in d.exercises}
    for v, attrs in d.views.items():
        reg = vm.get(v)
        if v in gen or not reg:
            continue
        if attrs.get("data-kind") == "chapter":
            for blk in ch_rule.get("required_blocks", []):
                if blk not in d.has[v]:
                    r.e("chapter blocks", f"{v}: no <div class=\"{blk}\">")
            if d.svgs[v] < int(ch_rule.get("min_diagrams", 0)):
                r.e("chapter blocks", f"{v}: fewer than {ch_rule.get('min_diagrams')} diagram(s)")
        for x in reg.get("exercises", []):
            if x["id"] not in ex_seen:
                r.e("exercises", f"{v}: exercise {x['id']} ({x.get('goal', '')[:50]}) is missing")
        ids_here = {i for i, vv, _ in d.ids if vv == v}
        for s in reg.get("sections", []):
            if s["id"] not in ids_here:
                r.e("sections vs registry", f"{v}: section {s['id']} ({s.get('title', '')}) has no element with that id")
    reg_ex = {x["id"] for v in b.views() for x in v.get("exercises", [])}
    for i, v, l in d.exercises:
        if i not in reg_ex:
            r.e("exercises", f"{i} (view {v}, line {l}) is not in registry.json; its goal goes there first")

    # svg
    mk = c["ids"]["marker"]
    marker_ids = {m for m, _, _ in d.markers}
    for m, v, l in d.markers:
        if v and not re.fullmatch(mk.replace("{view}", re.escape(v)), m):
            r.e("svg", f"marker id '{m}' (line {l}) does not match {mk} for view {v}")
    for ref, v, l in d.marker_refs:
        if ref not in marker_ids and ref not in counts:
            r.e("svg", f"url(#{ref}) has no target (view {v}, line {l})")
    for v, l, val in d.colors:
        r.e("svg", f"literal colour {val} (view {v}, line {l}); use currentColor or the d-* classes")

    # sentences
    lim = c.get("limits", {})
    mx, avg = int(lim.get("sentence_max", 35)), float(lim.get("sentence_avg", 20))
    per_view = {}
    for v, l, text in d.blocks:
        if v in gen or v is None:
            continue
        for s in sentences(text):
            n = sentence_words(s)
            per_view.setdefault(v, []).append(n)
            if n > mx:
                r.e("sentences", f"{n} words (max {mx}), view {v}, line {l}: {s[:70]}…")
    for v, ns in per_view.items():
        if len(ns) >= 10 and sum(ns) / len(ns) > avg:
            r.w("sentences", f"{v}: average {sum(ns) / len(ns):.1f} words per sentence (target {avg:g})")

    # forbidden text and emoji
    pats = [(f["name"], re.compile(f["regex"]), set(f.get("except_kinds", []))) for f in c.get("forbidden", [])]
    for v, chunks in d.text.items():
        if v in gen:
            continue
        kind = d.views.get(v, {}).get("data-kind", "")
        for l, t in chunks:
            for name, rx, exc in pats:
                if kind in exc:
                    continue
                for m in rx.finditer(t):
                    r.e("forbidden text", f"{name}: '{t[max(0, m.start() - 20):m.end() + 10].strip()}' (view {v}, line {l})")
    for v, l, t in d.emoji:
        r.e("emoji", f"{t} (view {v}, line {l})")

    # synonyms: one concept, one word
    rules = []
    for t in b.terms.get("terms", []):
        for f in t.get("forbidden", []):
            rules.append((t["term"], f, term_regex(f)))
    for t in b.terms.get("names", []):
        for f in t.get("forbidden", []):
            rules.append((t["canonical"], f, term_regex(f)))
    for v, chunks in d.text.items():
        if v in gen:
            continue
        for l, t in chunks:
            for canon_word, f, rx in rules:
                for m in rx.finditer(t):
                    r.e("synonyms", f"'{m.group(0)}' where terms.json says '{canon_word}' (view {v}, line {l})")
    for v, l, where, t in d.attr_text:
        if v in gen:
            continue
        for canon_word, f, rx in rules:
            for m in rx.finditer(t):
                r.e("synonyms", f"'{m.group(0)}' in {where} where terms.json says '{canon_word}' (view {v}, line {l})")

    # budget
    for v, n in d.words.items():
        reg = vm.get(v)
        if not reg or v in gen:
            continue
        if reg.get("kind") == "entry":
            t = tiers.get(reg.get("tier", ""), {})
            hi, lo = t.get("max"), t.get("min")
            if hi and n > hi * (1 + tol):
                r.e("budget", f"{v}: {n} words, tier {reg.get('tier')} allows {lo}-{hi} (+{tol:.0%})")
            elif lo and n < lo * (1 - tol):
                r.w("budget", f"{v}: {n} words, under tier {reg.get('tier')} minimum {lo}")
        else:
            want = b.budget_of(reg)
            if want and n > want * (1 + tol):
                r.e("budget", f"{v}: {n} prose words, budget {want} (+{(n - want) / want:.0%}, tolerance {tol:.0%})")
            elif want and n < want * (1 - tol):
                r.w("budget", f"{v}: {n} prose words, budget {want} ({(n - want) / want:.0%})")
    if not fragment:
        total = sum(n for v, n in d.words.items() if v in vm and v not in gen)
        want = int(b.book.get("budget", {}).get("total", 0))
        if want and total > want * (1 + tol):
            r.e("budget", f"book: {total} prose words, budget {want} (+{(total - want) / want:.0%})")

    # quotes
    src_ids = {s["id"] for s in b.sources.get("sources", [])}
    for q in d.quotes:
        sid = q["attrs"].get("data-source", "")
        if not sid:
            r.e("quotes", f"<q>/<blockquote> without data-source (view {q['view']}, line {q['line']})")
        elif sid not in src_ids:
            r.e("quotes", f"data-source={sid} is not in sources/index.json (view {q['view']}, line {q['line']})")

    # sketches: typechecked, or counted for the owner
    labels = c.get("code_labels", [])
    sk, unchecked = 0, []
    for attrs, v, l in d.code_figs:
        lab = attrs.get("data-label", "")
        if lab not in labels:
            r.e("sketches", f"figure.code data-label '{lab}' (view {v}, line {l}) is not one of {labels}")
        if lab == "sketch":
            sk += 1
            if attrs.get("data-checked", "") in ("", "none"):
                unchecked.append(f"view {v}, line {l}")
    if unchecked:
        msg = f"{len(unchecked)} of {sk} sketches not typechecked (data-checked missing or none): {unchecked[0]}…"
        (r.e if b.book.get("checks", {}).get("compile_sketches") else r.w)("sketches", msg)

    # placeholders
    if not fragment:
        for t, l in d.placeholders:
            r.e("placeholders", f"unfilled {t[:50]} (line {l}); assemble.py fills {{...}}")

    # review markers
    if final:
        st = b.status().get("views", {})
        for v in b.views():
            if v.get("kind") not in REVIEWED_KINDS:
                continue
            s = st.get(v["id"], {})
            if not s.get("written"):
                r.e("review", f"{v['id']}: no author recorded in status.json (mark.py written), so a "
                    "review by its own author cannot be ruled out")
            if not s.get("reviewed"):
                r.e("review", f"{v['id']}: no reviewer recorded in status.json (mark.py reviewed)")
            elif s.get("written") and s["reviewed"].get("by") == s["written"].get("by"):
                r.e("review", f"{v['id']}: reviewed by its own author {s['reviewed'].get('by')}")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("dir")
    ap.add_argument("--fragment", nargs="+", metavar="FILE", help="check fragments, before assembly")
    ap.add_argument("--book", help="an assembled page other than build/book.html")
    ap.add_argument("--final", action="store_true", help="also require a non-author review of every view")
    ap.add_argument("--allow-missing", action="store_true",
                    help="a pilot page: expect only the views of fragments present in parts/")
    ap.add_argument("--all", action="store_true", help="print every finding, not the first 30 per check")
    args = ap.parse_args()
    b = Book(args.dir)
    r = Report()
    if args.fragment:
        paths = [Path(f) if Path(f).is_absolute() else (b.root / f) for f in args.fragment]
        for p in paths:
            if not p.is_file():
                die(f"missing {p}")
        files = [p.name for p in paths]
        d = parse(paths, fragment=True)
        check_doc(b, d, r, fragment=True, final=False, files=files)
        notes_check(b, files, r)
    else:
        book = Path(args.book) if args.book else b.book_html
        if not book.is_file():
            die(f"missing {book}; run assemble.py first")
        d = parse([book])
        files = [f for f in b.files() if (b.parts / f).is_file()] if args.allow_missing else b.files()
        check_doc(b, d, r, fragment=False, final=args.final, files=files, partial=args.allow_missing)
        if args.final:
            notes_check(b, b.files(), r)
    total = sum(n for v, n in d.words.items() if v in b.view_map())
    print(f"views {len(d.views)} · ids {len(d.ids)} · diagrams {sum(d.svgs.values())} · prose words {total}")
    return r.print(None if args.all else 30)


if __name__ == "__main__":
    sys.exit(main())
