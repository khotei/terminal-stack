#!/usr/bin/env python3
"""Self-test of the writing-books scripts: build a tiny sample book, run the whole pipeline on it,
then plant one defect at a time and require the right script to refuse it. Exit 1 on a miss.

  selftest.py [--out DIR] [--smoke]

The sample: a code book on a two-file online shop repository (made here with git), two chapters,
one full and one short entry page, one entry line, a glossary of two terms, one cached source.
--out keeps the sample (default: a temporary folder, removed after); --smoke also runs smoke.mjs.
"""
from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from bookcore import prose_words  # noqa: E402

SHOP_TS = """export type Order = { id: string; total: number }

export interface Shipping {
  cost(order: Order): number
}

export const flat: Shipping = { cost: () => 5 }
export const free: Shipping = { cost: (o) => (o.total > 50 ? 0 : 5) }

export const checkout = (order: Order, shipping: Shipping) => order.total + shipping.cost(order)
"""

SVG = ('<figure class="diagram"><svg viewBox="0 0 320 80" role="img" aria-label="{claim}">'
       '<defs><marker id="m-{view}-1" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">'
       '<path d="M0,0 L10,5 L0,10 z" class="d-head"/></marker></defs>'
       '<rect class="d-box" x="10" y="20" width="110" height="40"/><text x="65" y="45" text-anchor="middle">{a}</text>'
       '<rect class="d-box d-accent" x="200" y="20" width="110" height="40"/><text x="255" y="45" text-anchor="middle">{b}</text>'
       '<line class="d-arrow" x1="120" y1="40" x2="198" y2="40" marker-end="url(#m-{view}-1)"/>'
       '<text x="160" y="32" text-anchor="middle">{msg}</text></svg><figcaption>{claim}</figcaption></figure>')

FRONT = """<section class="view" data-view="front" data-kind="front" data-title="How to read this book">
<p class="lede">This book follows one order through a small shop, and each chapter removes one pain of the plain version.</p>
<h2 id="front-example">The running example</h2>
<p>A customer puts a kettle in the cart and pays. The <dfn class="term" data-g="g-order">order</dfn> then travels from checkout to a <dfn class="term" data-g="g-parcel">parcel</dfn>. Every chapter returns to this one order.</p>
<p class="imprint">Code read at {{code.sha_short}}. Review: {{run.reviewed}}. Cold read: {{run.cold_read}}.</p>
</section>
"""

CH1 = """<section class="view" data-view="ch-01" data-kind="chapter" data-part="I" data-part-title="Orders" data-num="1" data-title="Prices that change by rule" data-core="1">
<h1>Prices that change by rule</h1>
<p>A price rule that lives in one function can change without touching checkout.</p>
<h2 id="ch-01-s1">1.1 Our order at checkout</h2>
<p>Ada pays for a kettle that costs 40. Checkout adds the shipping cost and charges 45.</p>
<figure class="code" data-label="ours" data-src="src/shop.ts:9-9"></figure>
<p>Checkout asks the shipping rule for a cost and adds it. It never names the rule it got.</p>
""" + SVG.format(view="ch-01", a="checkout", b="Shipping", msg="cost(order)",
                 claim="Checkout asks for a cost, so a new rule leaves checkout unchanged") + """
<h2 id="ch-01-s2">1.2 Two rules side by side</h2>
<p>The flat rule always charges 5. The free rule charges nothing above 50. Both answer the same question, so checkout takes either.</p>
<p>The classic book names the move: <q data-source="gof">Define a family of algorithms, encapsulate each one, and make them interchangeable.</q></p>
<a class="entry-card" href="#p-strategy">Strategy</a>
<div class="remember"><h2 id="ch-01-remember">Remember</h2><ul><li>A rule behind one interface changes alone, because checkout only calls it.</li><li>Two rules side by side show the shape before it gets a name.</li></ul></div>
<div class="exercises"><h2 id="ch-01-exercises">Exercises</h2><ol>
<li id="ex-01-1"><p><span class="ex-kind">Predict</span> What does checkout charge for an order of 60 with the free rule? <span class="ex-ref">to 1.2</span></p><details><summary>Answer</summary><p>60, because the free rule returns 0 above 50.</p></details></li>
<li id="ex-01-2"><p><span class="ex-kind">Design</span> Write a rule that charges 2 for orders under 10. <span class="ex-ref">to 1.1</span></p><details><summary>Answer</summary><p>Return 2 when the total is under 10, else 5.</p></details></li>
</ol></div>
</section>

<section class="view" data-view="p-strategy" data-kind="entry" data-chapter="ch-01" data-title="Strategy" data-gloss="interchangeable rule" data-family="code" data-status="applied" data-status-note="" data-tier="F" data-intent="Pick a rule at run time behind one interface.">
<h2 class="pp" data-pp="question" id="p-strategy-question">Question</h2>
<p class="pp-question"><strong>How can checkout use a new shipping rule without changing?</strong></p>
<h2 class="pp" data-pp="base" id="p-strategy-base">Base example</h2>
<p>A parcel service prices by weight today and by distance tomorrow. A plain function with both branches grows with every new rule.</p>
<h2 class="pp" data-pp="idea" id="p-strategy-idea">Idea</h2>
<p class="pp-solution"><strong>Put each rule behind one interface and pass the rule in.</strong></p>
""" + SVG.format(view="p-strategy", a="caller", b="rule", msg="cost()", claim="The caller holds a rule and calls it, so rules swap freely") + """
<h2 class="pp" data-pp="without" id="p-strategy-without">Without it here</h2>
<p>Checkout would test a flag for each rule. A third rule would edit checkout again.</p>
<h2 class="pp" data-pp="ours" id="p-strategy-ours">Here</h2>
<p>Our checkout takes a Shipping value. The flat and free rules are two such values.</p>
<h2 class="pp" data-pp="tradeoff" id="p-strategy-tradeoff">Trade-off</h2>
<div class="tradeoff"><div><h3>Gives</h3><ul><li>A new rule is a new value.</li></ul></div><div><h3>Costs</h3><ul><li>One more name to learn.</li></ul></div><div><h3>Requires</h3><ul><li>One shared signature.</li></ul></div></div>
<h2 class="pp" data-pp="alternatives" id="p-strategy-alternatives">Alternatives and why not</h2>
<p>A switch on a rule name works for two rules and breaks at the third.</p>
<h2 class="pp" data-pp="revisit" id="p-strategy-revisit">When to revisit</h2>
<ul><li>When rules need shared state, a class may read better.</li></ul>
<h2 class="pp" data-pp="mistakes" id="p-strategy-mistakes">Common mistakes</h2>
<ul><li>Passing the rule name instead of the rule.</li></ul>
<h2 class="pp" data-pp="relations" id="p-strategy-relations">Relations</h2>
<ul class="relations"><li><a href="#p-retry">Retry</a> wraps a call where Strategy replaces it.</li></ul>
<h2 class="pp" data-pp="takeaway" id="p-strategy-takeaway">Takeaway</h2>
<p>Pass the rule, not a flag.</p>
<h2 class="pp" data-pp="source" id="p-strategy-source">Source</h2>
<p>Design Patterns, the Strategy chapter.</p>
</section>
"""

CH2 = """<section class="view" data-view="ch-02" data-kind="chapter" data-part="I" data-part-title="Orders" data-num="2" data-title="Payments that fail">
<h1>Payments that fail</h1>
<p>A payment call can fail for a moment, and the order should survive that moment.</p>
<h2 id="ch-02-s1">2.1 Our order meets a timeout</h2>
<p>The bank does not answer within two seconds. The plain checkout gives up, and Ada pays nothing for her kettle.</p>
""" + SVG.format(view="ch-02", a="checkout", b="bank", msg="charge()", claim="A charge that times out leaves the order unpaid") + """
<a class="entry-card" href="#p-retry">Retry</a>
<div class="entry-line" id="p-observer" data-title="Observer" data-gloss="listener" data-family="code" data-status="not" data-status-note="" data-intent="Notify listeners when an order changes."><p>Nothing in the shop listens to orders yet, so no listener list exists.</p></div>
<div class="remember"><h2 id="ch-02-remember">Remember</h2><ul><li>A short failure is not a lost order, because a second try often succeeds.</li></ul></div>
<div class="exercises"><h2 id="ch-02-exercises">Exercises</h2><ol>
<li id="ex-02-1"><p><span class="ex-kind">Compare</span> When does a retry make a double charge more likely? <span class="ex-ref">to 2.1</span></p><details><summary>Answer</summary><p>When the first charge succeeded but its answer was lost.</p></details></li>
</ol></div>
</section>

<section class="view" data-view="p-retry" data-kind="entry" data-chapter="ch-02" data-title="Retry" data-gloss="second attempt" data-family="code" data-status="should" data-status-note="" data-tier="S" data-intent="Try a failed call again after a pause.">
<h2 class="pp" data-pp="question" id="p-retry-question">Question</h2>
<p class="pp-question"><strong>How can a short bank outage leave the order paid?</strong></p>
<h2 class="pp" data-pp="idea" id="p-retry-idea">Idea</h2>
<p class="pp-solution"><strong>Call again after a pause, a fixed number of times.</strong></p>
""" + SVG.format(view="p-retry", a="caller", b="service", msg="call, wait, call", claim="A second call after a pause often finds the service back") + """
<h2 class="pp" data-pp="ifwe" id="p-retry-ifwe">If we had it</h2>
<p>Checkout would wrap the charge in two more attempts, one second apart.</p>
<h2 class="pp" data-pp="tradeoff" id="p-retry-tradeoff">Trade-off</h2>
<div class="tradeoff"><div><h3>Gives</h3><ul><li>Fewer lost orders.</li></ul></div><div><h3>Costs</h3><ul><li>Slower failures.</li></ul></div><div><h3>Requires</h3><ul><li>A charge that is safe to repeat.</li></ul></div></div>
<h2 class="pp" data-pp="relations" id="p-retry-relations">Relations</h2>
<ul class="relations"><li><a href="#p-strategy">Strategy</a> could choose the retry rule.</li></ul>
</section>
"""

NOTES = {
    "front": "# Notes: front\n\n## front\nidea: one order runs through the whole book.\n",
    "ch-01": ("# Notes: ch-01\n\n## ch-01\nidea: a rule behind one interface changes alone.\n\n"
              "## ch-01-s1\nidea: checkout adds a cost and never names the rule.\n\n"
              "## ch-01-s2\nidea: two rules side by side show the shared shape.\n\n"
              "## p-strategy\nidea: pass the rule, not a flag.\n"),
    "ch-02": ("# Notes: ch-02\n\n## ch-02\nidea: a short failure need not lose the order.\n\n"
              "## ch-02-s1\nidea: the plain checkout gives up on the first timeout.\n\n"
              "## p-retry\nidea: a second call after a pause often succeeds.\n"),
}

OUTLINE = "# Outline\n\n## Part I. Orders\n\n- ch-01 Prices that change by rule\n- ch-02 Payments that fail\n"


def run(*cmd, cwd=None):
    r = subprocess.run([str(c) for c in cmd], capture_output=True, text=True, cwd=cwd)
    return r.returncode, r.stdout + r.stderr


def py(script, *args):
    return run(sys.executable, HERE / script, *args)


def make_repo(root: Path) -> str:
    repo = root / "shop-repo"
    (repo / "src").mkdir(parents=True)
    (repo / "src" / "shop.ts").write_text(SHOP_TS, encoding="utf-8")
    env = ["-c", "user.name=sample", "-c", "user.email=sample@example.com", "-c", "commit.gpgsign=false"]
    for cmd in (["init", "-q"], ["add", "."], [*env, "commit", "-q", "-m", "shop"]):
        rc, out = run("git", "-C", repo, *cmd)
        if rc:
            sys.exit(f"git {cmd}: {out}")
    return repo


def build_clean(root: Path) -> Path:
    repo = make_repo(root)
    sha = run("git", "-C", repo, "rev-parse", "HEAD")[1].strip()
    book = root / "book"
    rc, out = py("init_book.py", book, "--title", "Orders in a small shop", "--lang", "en",
                 "--repo", repo, "--sha", sha, "--repo-url", "https://github.com/example/shop")
    if rc:
        sys.exit(out)
    # fragments and notes first, so the sample's budgets are its real counts
    for name, text in (("front.html", FRONT), ("ch-01.html", CH1), ("ch-02.html", CH2)):
        (book / "parts" / name).write_text(text, encoding="utf-8")
    for stem, text in NOTES.items():
        (book / "notes" / f"{stem}.md").write_text(text, encoding="utf-8")
    (book / "outline.md").write_text(OUTLINE, encoding="utf-8")
    words = prose_words([book / "parts" / f for f in ("front.html", "ch-01.html", "ch-02.html")])

    c = json.loads((book / "contract.json").read_text(encoding="utf-8"))
    c["families"] = {"code": {"label": "Code patterns", "about": "How a rule or a call is shaped."}}
    c["tiers"] = {"F": {"words": words["p-strategy"], "min": 100, "max": 260},
                  "S": {"words": words["p-retry"], "min": 40, "max": 120},
                  "L": {"words": 20, "min": 5, "max": 60}}
    c["headings"].update({})
    (book / "contract.json").write_text(json.dumps(c, ensure_ascii=False, indent=2), encoding="utf-8")

    reg = {
        "parts": [{"key": "I", "title": "Orders"}],
        "views": [
            {"id": "front", "kind": "front", "title": "How to read this book", "core": True, "words": words["front"],
             "idea": "One order runs through the whole book.", "sections": []},
            {"id": "ch-01", "kind": "chapter", "part": "I", "num": 1, "title": "Prices that change by rule", "core": True,
             "words": words["ch-01"], "idea": "A rule behind one interface changes alone.",
             "sections": [{"id": "ch-01-s1", "title": "Our order at checkout", "idea": "Checkout never names the rule."},
                          {"id": "ch-01-s2", "title": "Two rules side by side", "idea": "Two rules show the shared shape."}],
             "exercises": [{"id": "ex-01-1", "goal": "predict the free rule's charge above the threshold"},
                           {"id": "ex-01-2", "goal": "design a new small-order shipping rule"}]},
            {"id": "p-strategy", "kind": "entry", "chapter": "ch-01", "title": "Strategy", "gloss": "interchangeable rule",
             "family": "code", "status": "applied", "tier": "F", "intent": "Pick a rule at run time behind one interface.",
             "idea": "Pass the rule, not a flag."},
            {"id": "ch-02", "kind": "chapter", "part": "I", "num": 2, "title": "Payments that fail", "core": False,
             "words": words["ch-02"], "idea": "A short failure need not lose the order.",
             "sections": [{"id": "ch-02-s1", "title": "Our order meets a timeout", "idea": "The plain checkout gives up."}],
             "exercises": [{"id": "ex-02-1", "goal": "compare retry against the risk of a double charge"}]},
            {"id": "p-retry", "kind": "entry", "chapter": "ch-02", "title": "Retry", "gloss": "second attempt",
             "family": "code", "status": "should", "tier": "S", "intent": "Try a failed call again after a pause.",
             "idea": "A second call after a pause often succeeds."},
            {"id": "p-observer", "kind": "line", "chapter": "ch-02", "title": "Observer", "gloss": "listener",
             "family": "code", "status": "not", "tier": "L", "intent": "Notify listeners when an order changes."},
            {"id": "glossary", "kind": "generated", "title": "Glossary"},
            {"id": "sources", "kind": "generated", "title": "Sources"},
        ],
    }
    (book / "registry.json").write_text(json.dumps(reg, ensure_ascii=False, indent=2), encoding="utf-8")
    terms = {"terms": [
        {"term": "Order", "area": "shop", "meaning": "What a customer buys in one checkout.", "not": "a parcel",
         "source": "the shop's code", "forbidden": ["purchase*"]},
        {"term": "Parcel", "area": "shop", "meaning": "What leaves the warehouse for one order.", "forbidden": ["package*"]},
    ], "names": [{"canonical": "Ada", "forbidden": ["Adah"]}]}
    (book / "terms.json").write_text(json.dumps(terms, ensure_ascii=False, indent=2), encoding="utf-8")
    (book / "sources" / "index.json").write_text(json.dumps({"sources": [
        {"id": "gof", "title": "Design Patterns (Gamma, Helm, Johnson, Vlissides)", "url": "https://example.com/gof"}]}),
        encoding="utf-8")
    (book / "sources" / "cache" / "gof.txt").write_text(
        "Strategy. Intent: Define a family of algorithms, encapsulate each one, and make them interchangeable.\n",
        encoding="utf-8")
    bj = json.loads((book / "book.json").read_text(encoding="utf-8"))
    total = words["front"] + words["ch-01"] + words["ch-02"] + words["p-strategy"] + words["p-retry"] + 20
    bj["budget"].update({"total": total, "core": words["front"] + words["ch-01"] + words["p-strategy"],
                         "author_words": 400, "reviewer_words": 600})
    bj["owner_words"] = "A sample book for the self-test."
    bj["home"] = {"eyebrow": "A sample book", "lede": "One order through a small shop."}
    (book / "book.json").write_text(json.dumps(bj, ensure_ascii=False, indent=2), encoding="utf-8")
    return book


class T:
    def __init__(self):
        self.rows, self.failed = [], 0

    def expect(self, name, rc_out, want_rc, needle=""):
        rc, out = rc_out
        ok = rc == want_rc and (needle in out if needle else True)
        self.rows.append((name, "ok" if ok else "MISS", rc))
        if not ok:
            self.failed += 1
            print(f"--- {name}: exit {rc}, wanted {want_rc}{' with ' + repr(needle) if needle else ''}\n{out}")


def defect(clean: Path, root: Path, name: str, edit) -> Path:
    d = root / f"defect-{name}"
    if d.exists():
        shutil.rmtree(d)
    shutil.copytree(clean, d)
    edit(d)
    return d


def sub(d: Path, rel: str, old: str, new: str):
    p = d / rel
    t = p.read_text(encoding="utf-8")
    assert old in t, (rel, old)
    p.write_text(t.replace(old, new, 1), encoding="utf-8")


def jedit(d: Path, rel: str, fn):
    p = d / rel
    data = json.loads(p.read_text(encoding="utf-8"))
    fn(data)
    p.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out")
    ap.add_argument("--smoke", action="store_true")
    a = ap.parse_args()
    tmp = None
    if a.out:
        root = Path(a.out).resolve()
        if root.exists():
            shutil.rmtree(root)
        root.mkdir(parents=True)
    else:
        tmp = tempfile.TemporaryDirectory()
        root = Path(tmp.name)
    t = T()
    b = build_clean(root)
    frags = ["parts/front.html", "parts/ch-01.html", "parts/ch-02.html"]

    # the clean pipeline
    t.expect("plan_check clean", py("plan_check.py", b, "--workflow-args"), 0, "plan_check: clean")
    t.expect("validate --fragment clean", py("validate.py", b, "--fragment", *frags), 0, "clean")
    t.expect("check_quotes clean", py("check_quotes.py", b), 0, "1 found")
    t.expect("assemble clean", py("assemble.py", b), 0, "wrote")
    t.expect("validate book clean", py("validate.py", b), 0, "clean")
    t.expect("validate --final without review", py("validate.py", b, "--final"), 1, "review")
    for v in ("front", "ch-01", "p-strategy"):
        py("mark.py", b, "written", v, "--by", "w1")
    for v in ("ch-02", "p-retry"):
        py("mark.py", b, "written", v, "--by", "w2")
    t.expect("mark refuses the author as reviewer", py("mark.py", b, "reviewed", "ch-01", "--by", "w1"), 1, "never the author")
    py("mark.py", b, "reviewed", "front", "ch-01", "p-strategy", "ch-02", "p-retry", "--by", "r1", "--fixed", "0")
    t.expect("pick_cold_read", py("pick_cold_read.py", b, "--n", "1", "--seed", "1"), 0, "p-strategy")
    t.expect("pick_cold_read --only a pilot's views", py("pick_cold_read.py", b, "--n", "1", "--only", "ch-02,p-retry"), 0, "ch-02")
    wa = json.loads((b / "build" / "workflow-args.json").read_text(encoding="utf-8"))
    t.expect("workflow-args: each writer lists its files as parts",
             (0 if all([p["file"] for p in w["parts"]] == w["files"] for w in wa["writers"]) else 1, ""), 0)
    py("mark.py", b, "cold_read", "p-strategy", "--by", "c1", "--matched", "yes")
    t.expect("assemble with run records", py("assemble.py", b), 0, "wrote")
    page = (b / "build" / "book.html").read_text(encoding="utf-8")
    t.expect("imprint filled from status.json", (0 if "5 of 5 views reviewed" in page and "{{" not in page else 1, page[:0]), 0)
    t.expect("validate --final clean", py("validate.py", b, "--final"), 0, "clean")
    t.expect("wordcount", py("wordcount.py", b), 0, "Total")
    t.expect("standalone target", py("assemble.py", b, "--target", "standalone", "--out", root / "standalone.html"), 0, "wrote")

    pilot = defect(b, root, "pilot", lambda d: [(d / "parts" / f).unlink() for f in ("front.html", "ch-01.html")])
    t.expect("pilot: assemble one chapter", py("assemble.py", pilot, "--allow-missing"), 0, "wrote")
    t.expect("pilot: validate the views present", py("validate.py", pilot, "--allow-missing"), 0, "clean")
    t.expect("pilot: the full check still wants every view", py("validate.py", pilot), 1, "not in the book")

    # planted defects: each refused by the script that owns the check
    F = lambda name, rel, old, new: defect(b, root, name, lambda d: sub(d, rel, old, new))  # noqa: E731
    d = F("unknown-class", "parts/ch-01.html", "<p>A price rule", '<p class="chapter-claim">A price rule')
    t.expect("defect: unknown class", py("validate.py", d, "--fragment", "parts/ch-01.html"), 1, "classes")
    d = F("synonym", "parts/ch-02.html", "the order should survive", "the purchase should survive")
    t.expect("defect: synonym from terms.json", py("validate.py", d, "--fragment", "parts/ch-02.html"), 1, "synonyms")
    d = F("synonym-attr", "parts/ch-02.html", "<p>The bank does not answer", '<p title="the purchase waits">The bank does not answer')
    t.expect("defect: synonym in a reader's attribute", py("validate.py", d, "--fragment", "parts/ch-02.html"), 1, "in p[title]")
    d = F("name", "parts/ch-02.html", "Ada pays nothing", "Adah pays nothing")
    t.expect("defect: a name's variant", py("validate.py", d, "--fragment", "parts/ch-02.html"), 1, "synonyms")
    d = F("link", "parts/ch-02.html", 'href="#p-retry">Retry', 'href="#p-retries">Retry')
    t.expect("defect: unknown link id", py("validate.py", d, "--fragment", "parts/ch-02.html"), 1, "#p-retries has no target")
    long_par = "<p>" + " ".join(["The bank answers late and the order waits."] * 12) + "</p>\n<div class=\"remember\">"
    d = F("budget", "parts/ch-02.html", '<div class="remember">', long_par)
    t.expect("defect: over budget", py("validate.py", d, "--fragment", "parts/ch-02.html"), 1, "budget")
    d = F("review", "status.json", '"reviewed": {\n        "by": "r1"', '"reviewed_": {\n        "by": "r1"')
    t.expect("defect: missing reviewer marker", py("validate.py", d, "--final"), 1, "no reviewer recorded")
    d = F("author", "status.json", '"written": {\n        "by": "w1"', '"written_": {\n        "by": "w1"')
    t.expect("defect: missing author marker", py("validate.py", d, "--final"), 1, "no author recorded")
    d = F("heading", "parts/ch-01.html", ">Trade-off</h2>", ">Tradeoffs</h2>")
    t.expect("defect: heading off the contract", py("validate.py", d, "--fragment", "parts/ch-01.html"), 1, "entry pages")
    d = F("status-sections", "parts/ch-02.html", 'data-pp="ifwe" id="p-retry-ifwe">If we had it',
          'data-pp="ours" id="p-retry-ours">Here')
    t.expect("defect: status forbids a section", py("validate.py", d, "--fragment", "parts/ch-02.html"), 1, "forbids ours")
    d = F("long-sentence", "parts/ch-02.html", "<p>A payment call can fail",
          "<p>" + " ".join(["word"] * 40) + ". A payment call can fail")
    t.expect("defect: sentence over the limit", py("validate.py", d, "--fragment", "parts/ch-02.html"), 1, "sentences")
    d = F("forbidden", "parts/ch-02.html", "within two seconds.", "within two seconds, fixed in #123.")
    t.expect("defect: PR number in text", py("validate.py", d, "--fragment", "parts/ch-02.html"), 1, "forbidden text")
    d = F("colour", "parts/ch-02.html", 'class="d-box d-accent"', 'fill="#ff0000" class="d-box d-accent"')
    t.expect("defect: literal colour in svg", py("validate.py", d, "--fragment", "parts/ch-02.html"), 1, "literal colour")
    d = F("exercise", "parts/ch-02.html", 'id="ex-02-1"', 'id="ex-02-7"')
    t.expect("defect: exercise not in registry", py("validate.py", d, "--fragment", "parts/ch-02.html"), 1, "exercises")
    d = defect(b, root, "notes", lambda d: (d / "notes" / "ch-02.md").write_text("# Notes\n\n## ch-02\nidea: x\n", encoding="utf-8"))
    t.expect("defect: notes without an idea line", py("validate.py", d, "--fragment", "parts/ch-02.html"), 1, "notes")
    d = F("code-range", "parts/ch-01.html", 'data-src="src/shop.ts:9-9"', 'data-src="src/shop.ts:9-90"')
    t.expect("defect: code range past the file (validate)", py("validate.py", d, "--fragment", "parts/ch-01.html"), 1, "out of range")
    t.expect("defect: code range past the file (assemble)", py("assemble.py", d), 1, "out of range")
    d = F("placeholder", "parts/front.html", "{{run.reviewed}}", "{{run.approved}}")
    t.expect("defect: unknown placeholder", py("assemble.py", d), 1, "unknown placeholder")
    d = F("quote", "parts/ch-01.html", "make them interchangeable.</q>", "make them swappable.</q>")
    t.expect("defect: quote not in its source", py("check_quotes.py", d), 1, "not in the cached text")
    d = F("empty-quote", "parts/ch-02.html", "<p>The bank does not answer", '<p><q data-source="gof"></q> The bank does not answer')
    t.expect("defect: empty quote", py("check_quotes.py", d), 1, "empty quote")
    d = defect(b, root, "translit", lambda d: (
        jedit(d, "terms.json", lambda j: j["terms"].append({"term": "Заказ", "translit": "zakaz", "meaning": "An order."})),
        sub(d, "parts/ch-02.html", "<p>The bank does not answer", '<p>An <a href="#g-zakaz">order</a> waits. The bank does not answer')))
    t.expect("a link to a transliterated term passes", py("validate.py", d, "--fragment", "parts/ch-02.html"), 0, "clean")
    d = F("plan-budget", "book.json", '"total": ', '"total": 9')
    t.expect("defect: plan budget does not sum", py("plan_check.py", d), 1, "budget total")
    d = defect(b, root, "plan-goals", lambda d: jedit(d, "registry.json", lambda r: r["views"][3]["exercises"][0].update(
        goal="predict the free rule's charge above the threshold")))
    t.expect("defect: two exercises, one goal", py("plan_check.py", d), 1, "same goal")
    d = defect(b, root, "plan-family", lambda d: jedit(d, "registry.json", lambda r: r["views"][4].update(family="styles")))
    t.expect("defect: family not in contract", py("plan_check.py", d), 1, "family 'styles'")

    if a.smoke:
        t.expect("smoke in headless Chrome", run("node", HERE / "smoke.mjs", b / "build" / "book.html"), 0, "smoke: clean")

    w = max(len(n) for n, _, _ in t.rows)
    for name, res, rc in t.rows:
        print(f"  {res:<4} {name:<{w}}  exit {rc}")
    print(f"\nselftest: {len(t.rows) - t.failed}/{len(t.rows)} as expected" + (f", sample kept in {root}" if a.out else ""))
    if tmp:
        tmp.cleanup()
    return 1 if t.failed else 0


if __name__ == "__main__":
    sys.exit(main())
