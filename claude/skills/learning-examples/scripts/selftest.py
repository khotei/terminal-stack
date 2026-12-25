#!/usr/bin/env python3
"""Self-test of check_lesson.py: the example must pass, then each planted defect must be refused by
the check that owns it. The agent files and the links between the skill's files are read as well.
Exit 1 on a miss. Offline, under a minute.
"""
from __future__ import annotations

import hashlib
import json
import re
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import check_lesson  # noqa: E402

SKILL = HERE.parent
EXAMPLE = SKILL / "assets" / "example"
MAIN, TEST, RECORD = "l01-with/borrow.py", "l01-with/test_borrow.py", ".course/l01-with.json"
EXERCISE = "l01-with/exercise_timeout.py"
passed = failed = 0


def run(*args) -> tuple[int, str]:
    p = subprocess.run([str(a) for a in args], capture_output=True, text=True, encoding="utf-8")
    return p.returncode, p.stdout + p.stderr


def expect(name: str, ok: bool, detail: str = "") -> None:
    global passed, failed
    if ok:
        passed += 1
        print(f"  ok {name}")
    else:
        failed += 1
        print(f"  MISS {name}\n{detail}")


VERSION = run("python3", "--version")[1].strip().split()[1]


def course(at: Path) -> Path:
    """The example, told for the Python that runs here."""
    shutil.copytree(EXAMPLE, at, ignore=shutil.ignore_patterns("__pycache__"))
    for name in (MAIN, RECORD):
        text = (at / name).read_text(encoding="utf-8")
        (at / name).write_text(text.replace("Python 3.9.6", f"Python {VERSION}"), encoding="utf-8")
    return at


def check(at: Path, *more) -> tuple[int, str]:
    return run(sys.executable, HERE / "check_lesson.py", at, "l01-with", *more)


def digest(at: Path) -> str:
    return hashlib.sha1(b"".join(f.as_posix().encode() + f.read_bytes() for f in sorted(at.rglob("*")) if f.is_file())).hexdigest()


DEAD = "    connection = pool.pop()\n", "    connection = pool.pop()\n    unused = 1\n"

# name → (file, what to replace, with what, what the check must say, more arguments for it)
PLANTS = {
    "a run that never ends": (RECORD, "    except BaseException:", "    except BaseException:\\n        while True: pass\\n    finally:", "no end after", "--timeout", "3"),
    "a header with no question": (MAIN, "become a `with` block?", "becomes a `with` block.", "lesson's question"),
    "a header with no picture": (MAIN, re.compile(r"    with borrow\(pool\) as c:.*?throw\(error\)\n", re.S), "", "no picture"),
    "a header with no version": (MAIN, f"Python {VERSION}", "Python", "does not name the version"),
    "another version than the one that runs": (RECORD, '"python3 --version"', '"echo Python 9.9"', "the version that runs is not"),
    "a command the header leaves out": (MAIN, "  $ python3 l01-with/borrow.py\n", "", "not in the header"),
    "a command nobody ran": (MAIN, "$ python3 l01-with/borrow.py", "$ python3 borrow.py", "not in the record"),
    "a command with another output": (RECORD, "in the pool: 1", "in the pool: 7", "does not print"),
    "a step out of order": (MAIN, "# STEP 3.", "# STEP 5.", "in order"),
    "a marker outside the legend": (MAIN, "⚠️ a trap · ", "", "not in the header's legend"),
    "a legend with a marker nobody uses": (MAIN, "⚠️ a trap · ", "⚠️ a trap · ⚡ what keeps it fast · ", "no step uses it"),
    "a sixth marker": (MAIN, "# ↪️ A class", "# 💡 A class", "outside the five"),
    "a marker beside code": (MAIN, "yield connection\n    finally", "yield connection  # ⚠️ here\n    finally", "beside code"),
    "a marker in another file": (TEST, "import unittest\n", "import unittest  # 🔬 inside\n", "main file alone"),
    "a marker of five lines": (MAIN, "for each resource.\n", "for each resource.\n# a\n# b\n# c\n# d\n", "one thought"),
    "a file over its limit": (MAIN, "\n# ANSWERS", "\npass" * 100 + "\n# ANSWERS", "the limit is 150"),
    "a change that asks nothing": (MAIN, "Which check fails?", "One check fails.", "asks nothing"),
    "a change alone": (MAIN, re.compile(r"    # 🧪 2\..*\n"), "", "two to five of them: [1]"),
    "a sixth change": (MAIN, "    # 🧪 1.", "".join(f"    # 🧪 {n}. Which check fails?\n" for n in range(3, 7)) + "    # 🧪 1.", "two to five of them"),
    "a change with no answer": (MAIN, "# 2. \"gives", "# \"gives", "missing under ANSWERS"),
    "an answer that names no failing check": (MAIN, "\"gives it back when the block fails\"", "One", "does not name a check"),
    "a trap nothing springs": (RECORD, '"springs": "hides the block\'s error from the caller",', "", "springs this trap"),
    "a line number": (MAIN, "contextlib.py › _GeneratorContextManager\n", "contextlib.py:132\n", "goes stale"),
    "a mechanism with no source": (MAIN, "    #    contextlib.py › _GeneratorContextManager\n", "", "no `file › name`"),
    "a file the source does not have": (MAIN, "contextlib.py › _GeneratorContextManagerBase", "contextmanager.py › Base", "no such file"),
    "a name the file does not have": (MAIN, "› _GeneratorContextManagerBase", "› _GeneratorManagerBase", "is not in"),
    "a file name the source has more than once": (MAIN, "contextlib.py › _GeneratorContextManagerBase", "__init__.py › JSONDecoder", "cite a longer path"),
    "a red start": (TEST, "(pool, others)", "(pool, 5)", "all passing"),
    "a change that fails another check": (RECORD, '["test_gives_it_back_when_the_block_fails"]', '["test_gives_it_back_after_the_block"]', "the record says"),
    "a change that breaks more than told": (RECORD, "    yield connection\\n    pool.append(connection)\"", "    yield connection\"", "the record says"),
    "an edit whose place is not there": (RECORD, '"find": "    finally:"', '"find": "finaly:"', "it must be there once"),
    "a check no edit makes fail": (TEST, "import borrow, make_pool\n\n\nclass Borrow(unittest.TestCase):\n",
                                   "import borrow, make_pool\n\n\nclass Borrow(unittest.TestCase):\n    def test_holds(self):\n        pass\n\n", "is unknown: test_holds"),
    "an exercise that is already solved": (EXERCISE, "class Timeout", "@unittest.skip('')\nclass Timeout", "before it is solved"),
    "an exercise its solution does not solve": (RECORD, 'connection[\\"timeout\\"] = old', "pass", "when it is solved"),
    "an exercise that is red for another reason": (EXERCISE, "import unittest\n", "import unittest\nimport nowhere\n", "fail with its own words"),
    "one wrong answer alone": (RECORD, re.compile(r',\s*\{\s*"why".*?\n      \}(?=\n    \])', re.S), "", "1 wrong answers, two at least"),
    "a wrong answer that passes": (EXERCISE, "(5, 40)", "(5,)", "a wrong answer passes the exercise, puts back"),
    "a wrong answer that is a typing slip": (RECORD, 'finally:\\n        connection[\\"timeout\\"] = 5', 'finally:\\n        conection[\\"timeout\\"] = 5', "its failure must print"),
    "a line that does nothing": (MAIN, DEAD[0], DEAD[1], "no command fails when this line is deleted: unused = 1", "--lines"),
    "a line that a command notices, called unwatched": (RECORD, '"edits"', '"unwatched": [{ "line": "pool = make_pool()", "why": "none" }],\n  "edits"',
                                        "a command notices, or that is not there: pool = make_pool()", "--lines"),
    "a text in the place of a list": (RECORD, '["NotImplementedError: yours to write"]', '"zebra"', "exercise needs `sees`, a list of texts"),
    "a wrong answer with no edits": (RECORD, '"why": "puts back the 5 of the test",\n        "edits"', '"why": "puts back the 5 of the test",\n        "edit"', "exercise.wrong 3 needs `edits`"),
    "a wrong answer with no reason": (RECORD, '"why": "puts back the 5 of the test",', "", "exercise.wrong 3 needs `why`"),
    "an unwatched line as a text": (RECORD, '"edits"', '"unwatched": ["unused = 1"],\n  "edits"', "unwatched 1 needs `line`"),
    "an unwatched line with no reason": (RECORD, '"edits"', '"unwatched": [{ "line": "unused = 1" }],\n  "edits"', "unwatched 1 needs `why`"),
    "a lesson that needs another lesson": (MAIN, "from contextlib import contextmanager\n",
                                           "import sys; sys.path.insert(0, 'l02-other')\nimport other\nfrom contextlib import contextmanager\n", "ended with"),
}


def planted(tmp: Path, number: int, name: str) -> tuple[str, bool, str]:
    file, old, new, want, *more = PLANTS[name]
    at = course(tmp / f"plant{number}")
    (at / "l02-other").mkdir()
    (at / "l02-other" / "other.py").write_text("x = 1\n", encoding="utf-8")
    good = (at / file).read_text(encoding="utf-8")
    text = old.sub(new, good, count=1) if isinstance(old, re.Pattern) else good.replace(old, new, 1)
    (at / file).write_text(text, encoding="utf-8")
    code, out = check(at, *more)
    return name, text != good and code == 1 and want in out, out


def lessons(tmp: Path) -> None:
    at = course(tmp / "good")
    before = digest(at)
    code, out = check(at)
    expect("the example passes", code == 0, out)
    code, out = check(at, "--lines")
    expect("some command fails without each code line of the example", code == 0, out)
    code, out = check(at, "--break", json.dumps({"file": "borrow.py", "find": "pool.append(connection)", "replace": "pass"}))
    expect("one edit of a reader's own shows what fails", code == 0 and "FAILED (failures=2)" in out, out)
    code, out = check(at, "--break", json.dumps({"file": "../.course/l01-with.json", "find": "borrow.py", "replace": ""}))
    expect("refused: an edit outside the lesson", code == 1 and "no such file in the lesson" in out, out)
    for wrong in ('{"borrow.py": "x"}', "not json"):
        code, out = check(at, "--break", wrong)
        expect(f"refused: an edit of another shape, {wrong}", code == 1 and "--break takes" in out and "Traceback" not in out, out)
    expect("the course is byte for byte as it was", digest(at) == before)

    with ThreadPoolExecutor(8) as pool:
        for name, ok, out in pool.map(lambda p: planted(tmp, *p), enumerate(PLANTS)):
            expect(f"refused: {name}", ok, out)

    told = course(tmp / "told")
    for name, old, new in ((MAIN, *DEAD), (RECORD, '"edits"', '"unwatched": [{ "line": "unused = 1", "why": "nothing" }],\n  "edits"')):
        (told / name).write_text((told / name).read_text(encoding="utf-8").replace(old, new, 1), encoding="utf-8")
    code, out = check(told, "--lines")
    expect("a line no command notices passes when the record tells why it stays", code == 0, out)

    bare = course(tmp / "bare")
    text = (bare / MAIN).read_text(encoding="utf-8").split('"""\n', 2)[2].replace(*DEAD)
    (bare / MAIN).write_text(re.sub(r"(?m)^ *#.*\n", "", text), encoding="utf-8")
    code, out = check(bare, "--lines")
    expect("--lines deletes before the comments are written", code == 1 and "lesson's question" in out and "is deleted: unused = 1" in out, out)

    served = course(tmp / "served")
    cmd = "python3 l01-with/borrow.py serve"
    main, record = served / MAIN, served / RECORD
    text = main.read_text(encoding="utf-8").replace("  $ python3 l01-with/borrow.py", f"  $ python3 l01-with/borrow.py\n  $ {cmd}")
    text = text.replace("from contextlib import contextmanager\n", "import sys\nfrom contextlib import contextmanager\nfrom http.server import HTTPServer, SimpleHTTPRequestHandler\n")
    main.write_text(text.replace("    pool = make_pool()\n", """    pool = make_pool()
    if sys.argv[1:]:
        server = HTTPServer(("127.0.0.1", 0), SimpleHTTPRequestHandler)
        print(f"http://127.0.0.1:{server.server_port}", flush=True)
        server.serve_forever()
""", 1), encoding="utf-8")
    rec = json.loads(record.read_text(encoding="utf-8"))
    rec["commands"].append({"cmd": cmd, "serve": r"http://[^\s)]+", "open": "/l01-with/", "sees": ["borrow.py"]})
    record.write_text(json.dumps(rec), encoding="utf-8")
    code, out = check(served)
    expect("a server is started, opened and stopped", code == 0, out)
    main.write_text(main.read_text(encoding="utf-8").replace(*DEAD), encoding="utf-8")
    code, out = check(served, "--lines")
    expect("refused: a line that does nothing, and none that only the server needs", code == 1 and "is deleted: unused = 1" in out and ", 1 defect(s)" in out, out)

    leans = course(tmp / "leans")
    main, record = leans / MAIN, leans / RECORD
    place = 'python3 -c "import contextlib; print(contextlib.__file__)"'
    main.write_text(main.read_text(encoding="utf-8").replace(f"  $ {place}", f"  $ {place} | tee place.txt\n  $ cat place.txt").replace(*DEAD), encoding="utf-8")
    rec = json.loads(record.read_text(encoding="utf-8"))
    rec["commands"][2]["cmd"] += " | tee place.txt"
    rec["commands"].append({"cmd": "cat place.txt", "sees": ["contextlib.py"]})
    record.write_text(json.dumps(rec), encoding="utf-8")
    code, out = check(leans, "--lines")
    expect("refused: a copy that fails before a line is deleted", code == 1 and "no line was deleted: `cat place.txt` fails" in out, out)

    bones = ["#!/usr/bin/env bash", "<!doctype html>", '<html lang="en">', "<head>", '<meta charset="utf-8">', "<title>A lesson</title>", "</head>", "<body>", "</script>", "</html>"]
    flesh = ["set -euo pipefail", "<script>", "<body>text", '<button type="button">Add</button>', "x = 1  #!"]
    told = [line for line in bones + flesh if check_lesson.SCAFFOLD.fullmatch(line)]
    expect("a shebang and a document's scaffold are not asked for a check", told == bones, str(told))

    paged = course(tmp / "paged")
    (paged / ".course" / "source").mkdir()
    (paged / ".course" / "source" / "with.txt").write_text("8.5. The with\n     statement\n", encoding="utf-8")
    main, record = paged / MAIN, paged / RECORD
    main.write_text(main.read_text(encoding="utf-8").replace("contextlib.py › _GeneratorContextManagerBase", "Language Reference, 3.9 › The with statement"), encoding="utf-8")
    good = record.read_text(encoding="utf-8")
    record.write_text(good.replace('"main"', '"pages": { "Language Reference, 3.9": "with.txt" }, "main"', 1), encoding="utf-8")
    code, out = check(paged)
    expect("a section of a kept specification can be cited", code == 0, out)
    (paged / ".course" / "source" / "with.txt").write_text("8.6. Pattern matching\n", encoding="utf-8")
    code, out = check(paged)
    expect("refused: a section the kept page does not have", code == 1 and "is not in" in out, out)


def verdicts(tmp: Path) -> None:
    at, file = course(tmp / "judged"), tmp / "verdicts"
    main = at / MAIN
    good = main.read_text(encoding="utf-8")

    def judged(text: str = good, change=lambda line: line, keep: bool = False) -> str:
        """What the check says of the sheet's lines, each judged "ok ran" unless `change` says else."""
        items = check_lesson.sheet(*check_lesson.parse(text), check_lesson.asides(at / "l01-with", "borrow.py"))
        if not keep:
            lines = (change(f"{b.id} ok ran seen in a run | {b.kind}{' page' if 'page' in b.flags else ''}") for b in items)
            file.write_text("\n".join([f"code {check_lesson.code_hash(at / 'l01-with')}", *filter(None, lines)]), encoding="utf-8")
        check_lesson.bad.clear()
        check_lesson.judge(items, file, at / "l01-with")
        return "\n".join(check_lesson.bad)

    def read(kind: str):
        return lambda line: line.replace(" ran ", " read ") if f"| {kind}" in line else line

    check_lesson.bad.clear()
    check_lesson.judge(check_lesson.sheet(*check_lesson.parse((EXAMPLE / MAIN).read_text(encoding="utf-8")),
                                          check_lesson.asides(EXAMPLE / "l01-with", "borrow.py")), EXAMPLE / ".course/l01-with.verdicts", EXAMPLE / "l01-with")
    expect("the example's own verdicts fit its text", not check_lesson.bad, "\n".join(check_lesson.bad))
    expect("a verdict for every line passes", judged() == "", judged())
    code, out = check(at, "--verdicts", file)
    expect("the whole check passes with its verdicts", code == 0, out)
    flagged = [word for word in ("each", "cannot", "can't", "most", "often", "нельзя", "обычно") if "general" not in check_lesson.Block("text", 1, f"it {word} is").flags]
    expect("the sheet marks a general word", not flagged and not check_lesson.Block("text", 1, "it is").flags, str(flagged))
    paged = good.replace("that nobody is using.", "that the page shows.")
    said = good.replace("› _GeneratorContextManagerBase", "› _GeneratorContextManagerBase (read, not run)").replace(
        "› _GeneratorContextManager\n", "› _GeneratorContextManager (read, not run)\n")
    refused = {
        "a sentence changed after its verdict": (judged(paged, keep=True), "no verdict"),
        "a line nobody judged": (judged(change=lambda line: None if "| trap" in line else line), "no verdict"),
        "a line found wrong": (judged(change=lambda line: line.replace(" ok ", " wrong ")), "found wrong"),
        "an answer that was only read": (judged(change=read("answer")), "only read"),
        "a trap that was only read": (judged(change=read("trap")), "only read"),
        "a mechanism nobody ran and the lesson does not say so": (judged(change=read("inside")), "ends with (read, not run)"),
        "a sentence about a page nobody looked at": (judged(paged), "nobody looked"),
        "a step nobody ran and the lesson does not say so": (judged(change=read("step")), "ends with (read, not run)"),
        "a sentence added to the header": (judged(good.replace("The library: ", "It is thread-safe. The library: "), keep=True), "header"),
    }
    test = at / TEST
    kept = test.read_text(encoding="utf-8")
    judged()
    test.write_text("# The pool never runs dry.\n" + kept.replace("make_pool()\n", "make_pool()  # it is thread-safe\n", 1), encoding="utf-8")
    out = judged(keep=True)
    refused["a comment in another file"] = (out, "never runs dry")
    refused["a comment after code"] = (out, "it is thread-safe")
    expect("a comment reworded leaves the code's hash as it was", "the code changed" not in out, out)
    test.write_text(kept.replace("(pool, others)", "(pool, list(others))"), encoding="utf-8")
    refused["verdicts given for other code"] = (judged(keep=True), "the code changed since these verdicts")
    test.write_text(kept, encoding="utf-8")
    judged()
    (at / "l01-with" / ".pytest_cache").mkdir()
    (at / "l01-with" / ".pytest_cache" / "README.md").write_text("# A cache\n", encoding="utf-8")
    out = judged(keep=True)
    expect("a tool's cache in the lesson's folder leaves the verdicts standing", out == "", out)
    (at / "l01-with" / "out.json").write_text("{}\n", encoding="utf-8")
    refused["a file a run left there, by its name"] = (judged(keep=True), "out.json")
    (at / ".gitignore").write_text("out.json\n", encoding="utf-8")
    run("git", "init", "-q", at)
    out = judged(keep=True)
    expect("a file that git ignores leaves the verdicts standing", out == "", out)
    (at / ".gitignore").write_text("*\n", encoding="utf-8")
    refused["other code in a course that git ignores whole"] = (judged(keep=True), "out.json")
    for name, (out, want) in refused.items():
        expect(f"refused: {name}", want in out, out)
    out = judged(said, read("inside"))
    expect("a mechanism that says it was only read passes", out == "", out)
    out = judged(change=lambda line: line.replace("ran seen in a run", "read no behaviour: a name") if "| habit" in line else line)
    expect("a line that tells no behaviour may be only read", out == "", out)
    out = judged(paged, lambda line: line.replace(" ran ", " seen "))
    expect("a page that was looked at passes", out == "", out)


AGENT_FIELDS = {"name", "description", "model", "effort", "tools", "disallowedTools"}


def agents() -> None:
    """Claude Code ignores an unknown field silently, so a typo would lift a limit unnoticed."""
    skill = (SKILL / "SKILL.md").read_text(encoding="utf-8")
    files = sorted((SKILL / "agents").glob("*.md"))
    for f in files:
        text = f.read_text(encoding="utf-8")
        head = text.split("---\n")[1] if text.startswith("---\n") else ""
        fields = dict(re.findall(r"^(\w+): ?(.*)$", head, re.M))
        ok = fields.get("name") == f.stem and "description" in fields and set(fields) <= AGENT_FIELDS and "Agent" in fields.get("disallowedTools", "")
        expect(f"agent {f.stem}: its fields are known, it starts no agents", ok, str(fields))
    named = set(re.findall(r"`(lesson-(?!format)[a-z]+)`", skill))
    expect("the skill names its agents, and none that is missing", named == {f.stem for f in files}, str(named))
    text = (SKILL / "agents" / "lesson-checker.md").read_text(encoding="utf-8")
    expect("agent lesson-checker cannot write", re.search(r"^disallowedTools:.*Edit.*Write", text, re.M) is not None)


def links() -> None:
    for f in sorted(SKILL.rglob("*.md")):
        for target in re.findall(r"\]\((?!https?:)([^)#]*)(?:#[^)]*)?\)", re.sub(r"```.*?```", "", f.read_text(encoding="utf-8"), flags=re.S)):
            if target and not (f.parent / target).exists():
                expect(f"{f.relative_to(SKILL)}: the link {target}", False, "no such file")
    expect("every link between the skill's files was followed", True)


def main() -> int:
    with tempfile.TemporaryDirectory() as t:
        lessons(Path(t))
        verdicts(Path(t))
    agents()
    links()
    print(f"selftest: {passed}/{passed + failed} as expected")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
