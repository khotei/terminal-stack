#!/usr/bin/env python3
"""Self-test of the learning-notes scripts: the example must pass, then each planted defect must be
refused by the script that owns its check. Exit 1 on a miss.

  selftest.py [--render]

--render also draws the example in headless Chrome. The agent files are read as well. The drawing checks need Node 22+ and are
skipped, and said so, without it.
"""
from __future__ import annotations

import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
EXAMPLE = HERE.parent / "assets" / "example"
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


def embedded(text: str) -> set[str]:
    return set(re.findall(r"!\[\[([^|\]]+)\.png", text))


def notes(tmp: Path) -> None:
    check, py = HERE / "check_notes.py", sys.executable
    box = tmp / "notes"
    shutil.copytree(EXAMPLE, box)
    note = next(box.glob("*.md"))
    good = note.read_text(encoding="utf-8")
    (box / "attachments").mkdir(exist_ok=True)
    for name in embedded(good):  # the repo keeps the scenes, not the pictures drawn from them
        (box / "attachments" / f"{name}.png").touch()
    code, out = run(py, check, box)
    expect("the example passes", code == 0, out)

    first = good[good.index("### 1. ") : good.index("### 2. ")]
    hook = next(l for l in first.split("\n") if l.startswith("*") and l.endswith("*"))
    recall = first[first.index("> [!question]- ") :].strip()
    picture = next(l for l in first.split("\n") if l.startswith("![["))
    plants = {
        "a missing picture file": (good.replace("voprosy-1-karta.png", "voprosy-9.png"), "no picture"),
        "a picture used twice": (good.replace("voprosy-2-chasy.png", "voprosy-1-karta.png"), "used twice"),
        "a link to no note": (good + "\n[[Нет такой]]\n", "no note for the link"),
        "a link to no heading": (good + f"\n[[{note.stem}#Нет такого]]\n", "no such heading"),
        "a bare | in a table link": (good.replace("| 1. Карта |", f"| [[{note.stem}|Карта]] |"), "needs \\|"),
        "an empty callout": (good + "\n> [!tip] Пусто\n\nтекст\n", "empty callout"),
        "an unfilled hole": (good.replace("Ты картограф.", "Ты <роль>."), "unfilled hole"),
        "a code block": (good + "\n```ts\nconst a = 1\n```\n", "a code block"),
        "a chapter with no hook": (good.replace(hook + "\n", ""), "no hook"),
        "a chapter with no picture": (good.replace(picture + "\n", ""), "no picture"),
        "a chapter with no recall": (good.replace(recall, ""), "0 recall"),
        "a chapter with no steps": (good.replace(first, first.replace("\n1. ", "\n- ")), "no numbered steps"),
        "chapters out of order": (good.replace("### 3. ", "### 7. "), "numbered in order"),
        "no opening questions": (good.replace("> [!question] Сначала", "> [!note] Сначала", 1), "must open"),
        "no blank map": (good.replace("![[voprosy-karta-pustaya.png|680]]", ""), "no blank map"),
        "answers that miss a chapter": (good.replace("> 4. Развилка: ту ли задачу я решаю?\n", ""), "do not match"),
        "no dates to return": (good.replace("- [ ] ", "- "), "no dates"),
        "no sources": (good.replace("> [!quote]- ", "> "), "no sources"),
    }
    for name, (text, want) in plants.items():
        note.write_text(text, encoding="utf-8")
        code, out = run(py, check, box, "--kind", "note")
        expect(f"refused: {name}", text != good and code == 1 and want in out, out)
    note.write_text(good, encoding="utf-8")
    code, out = run(py, check, box, "--limit", "300")
    expect("refused: a note over its limit", code == 1 and "the limit is 300" in out, out)

    cards = box / "Cards.md"
    make = [py, HERE / "make_cards.py", box, "--out", cards, "--tag", "flashcards/Test"]
    code, out = run(*make)
    expect("cards: one per chapter", code == 0 and "4 added" in out, out)
    code, out = run(py, check, box)
    expect("cards: every link resolves", code == 0, out)
    text = cards.read_text(encoding="utf-8")
    scheduled = text.replace("|Карта]]", "|Карта]]\n<!--SR:!2030-01-01,3,250-->", 1)
    cards.write_text(scheduled, encoding="utf-8")
    code, out = run(*make)
    expect("cards: a second run keeps the schedule", "0 added, 4 kept" in out and "~" not in out and cards.read_text(encoding="utf-8") == scheduled, out)
    note.write_text(good.replace("С грубой версии ответа.", "С черновика."), encoding="utf-8")
    code, out = run(*make)
    expect("cards: a changed answer is reported, not rewritten", "differs" in out and cards.read_text(encoding="utf-8") == scheduled, out)
    code, out = run(*make[:-1], "flashcards/My Topic")
    expect("refused: a tag with a space", code == 1, out)

    note.write_text(good + f"\n[[{note.stem}#Суть: вопрос|к сути]] и [[Чужая]]\n", encoding="utf-8")
    code, out = run(py, HERE / "plain_md.py", note, "--out", tmp / "plain")
    text = (tmp / "plain" / note.name).read_text(encoding="utf-8")
    expect("plain: no Obsidian marks are left", code == 0 and "[[" not in text and "[!" not in text, out)
    expect("plain: answers stay folded, pictures come along", text.count("<details>") == 6 and len(list((tmp / "plain" / "attachments").glob("*.png"))) == 6, text[:300])
    expect("plain: a link to a note left behind becomes words", "и Чужая" in text and "[к сути](" in text)
    code, out = run(py, HERE / "plain_md.py", box, "--out", box)
    expect("refused: a plain copy over the notes", code == 1, out)


DRAW = """
import { readFileSync } from 'node:fs'
import * as kit from %(kit)s
const scenes = JSON.parse(readFileSync(%(scenes)s, 'utf8'))
const icons = { ...JSON.parse(readFileSync(%(icons)s, 'utf8')), ...scenes.icons }
const look = (items, w = 800, h = 294, o = {}) => { try { return kit.lint(kit.toSvg(items, w, h, { icons }), w, h, o) } catch (e) { return ['threw: ' + e.message] } }
const all = kit.pictures(scenes)
const row = Array.from({ length: 11 }, (_, n) => ({ n, icon: 'shop', name: 'Стоп один', q: 'в каком контексте?' }))
const [map, blank] = kit.pictures({ pages: [{ page: 'm', map: { name: 'a', title: 'Карта', blank: 'b', blankTitle: 'Карта', stops: row } }] })
const calls = []
const editor = { pages: [], getPages: () => editor.pages, createPage: (p) => editor.pages.push({ id: p.name, ...p }), setCurrentPage: () => {},
  shapes: [{ id: 'mine', meta: {} }], getCurrentPageShapes: () => editor.shapes, deleteShapes: (ids) => { editor.shapes = editor.shapes.filter((s) => !ids.includes(s.id)) },
  createShape: (s) => editor.shapes.push(s), updateShape: () => {}, getShapePageBounds: () => ({ h: 20 }) }
let id = 0
const b = kit.board(editor, { createShapeId: () => `s${++id}`, toRichText: (t) => t })
b.page('Тест'); b.draw('a', all[0].items, icons); const once = editor.shapes.length; b.draw('a', all[0].items, icons)
console.log(JSON.stringify({
  names: all.map((p) => p.name),
  icons: Object.keys(icons).flatMap((n) => look([['I', n, 400, 200, 1]])),
  map: look(map.items, map.w, map.h, map), blank: look(blank.items, blank.w, blank.h, blank), blankHides: !JSON.stringify(blank.items).includes('Стоп'),
  kept: editor.shapes.some((s) => s.id === 'mine') && editor.shapes.length === once,
  outside: look([['T', 700, 100, 300, 'слишком длинная подпись', { al: 'start' }]]),
  wide: look([['R', 100, 100, 60, 60, 'согласование', 'b', 's']]),
  tall: look([['R', 100, 100, 90, 30, 'три слова тут', 'b', 's']]),
  overlap: look([['M', 200, 100, 200, 'первая'], ['M', 210, 106, 200, 'вторая']]),
  crossed: look([['M', 200, 100, 200, 'подпись'], ['A', 100, 100, 300, 100]]),
  edge: look([['R', 100, 100, 200, 60, '', 'b', 's'], ['M', 300, 130, 120, 'подпись']]),
  small: look([['M', 200, 100, 200, 'мелко', { sc: 0.7 }]]),
  wordy: look([['T', 20, 40, 760, Array(40).fill('слово').join(' ')]]),
  icon: look([['I', 'unicorn', 100, 100]]), colour: look([['G', 'r', 0, 0, 9, 9, 'pink']]),
}))
"""


AGENT_FIELDS = {"name", "description", "model", "effort", "tools", "disallowedTools"}


def agents() -> None:
    """Claude Code ignores an unknown field silently, so a typo would lift a limit unnoticed."""
    skill = (HERE.parent / "SKILL.md").read_text(encoding="utf-8")
    files = sorted((HERE.parent / "agents").glob("*.md"))
    for f in files:
        text = f.read_text(encoding="utf-8")
        head = text.split("---\n")[1] if text.startswith("---\n") else ""
        fields = dict(re.findall(r"^(\w+): ?(.*)$", head, re.M))
        ok = fields.get("name") == f.stem and "description" in fields and set(fields) <= AGENT_FIELDS and "Agent" in fields.get("disallowedTools", "")
        expect(f"agent {f.stem}: its fields are known, it starts no agents", ok, str(fields))
        expect(f"agent {f.stem}: the skill says when to use it", f"`{f.stem}`" in skill)
    named = set(re.findall(r"`(note-(?!format)[a-z]+)`", skill))
    expect("the skill names no agent that is missing", named == {f.stem for f in files}, str(named))
    for name in ("note-researcher", "note-reviewer"):
        text = (HERE.parent / "agents" / f"{name}.md").read_text(encoding="utf-8")
        expect(f"agent {name} cannot write", re.search(r"^disallowedTools:.*Edit.*Write", text, re.M) is not None)


def drawing(tmp: Path) -> None:
    node = shutil.which("node")
    if not node or int(run(node, "-p", "process.versions.node.split('.')[0]")[1] or 0) < 22:
        print("  -- drawing checks skipped: Node 22+ is not installed")
        return
    script = tmp / "draw.mjs"
    paths = {"kit": (HERE / "kit.mjs").as_uri(), "icons": str(HERE.parent / "assets" / "icons.json"), "scenes": str(EXAMPLE / "scenes.json")}
    script.write_text(DRAW % {k: json.dumps(v) for k, v in paths.items()}, encoding="utf-8")
    code, out = run(node, script)
    if code:
        expect("the kit runs", False, out)
        return
    r = json.loads(out.strip().split("\n")[-1])
    shown = embedded(next(EXAMPLE.glob("*.md")).read_text(encoding="utf-8"))
    expect("the example's scenes are its pictures", set(r["names"]) == shown, str(r["names"]))
    for good in ("icons", "map", "blank"):
        expect(f"clean: {good}", r[good] == [], str(r[good]))
    expect("a blank map hides the names", r["blankHides"])
    expect("a redraw replaces its own shapes and keeps the owner's", r["kept"])
    wants = {"outside": "leaves the picture", "wide": "wider than its room", "tall": "taller than its box", "overlap": "texts overlap",
             "crossed": "line crosses", "edge": "edge of a box", "small": "under 15 px", "wordy": "the limit is", "icon": "no icon", "colour": "unknown colour"}
    for name, want in wants.items():
        expect(f"refused in a picture: {name}", any(want in f for f in r[name]), str(r[name]))
    code, out = run(node, HERE / "board.mjs", "--install")
    probe = tmp / "install.mjs"
    probe.write_text(f"new Function({json.dumps(out)})(); if (typeof globalThis.notesKit.board !== 'function') process.exit(1)", encoding="utf-8")
    code2, out2 = run(node, probe)
    expect("the board code installs", code == 0 and code2 == 0, out2)
    if "--render" in sys.argv:
        code, out = run(node, HERE / "render.mjs", EXAMPLE / "scenes.json", "--out", tmp / "png", "--sheet", tmp / "sheet.png")
        expect("the example renders clean", code == 0 and len(list((tmp / "png").glob("*.png"))) == len(shown), out)


def main() -> int:
    with tempfile.TemporaryDirectory() as t:
        notes(Path(t))
        agents()
        drawing(Path(t))
    print(f"selftest: {passed}/{passed + failed} as expected")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
