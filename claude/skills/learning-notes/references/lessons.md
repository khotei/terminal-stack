# Lessons: why the format and the checks are so

Read before changing the skill. A change that removes a rule should say which defect it lets back in.

The learning research behind the format is in [learning-science.md](learning-science.md). It gives reasons
for the format, not proof that it works for every reader: the format was shaped on the notes of one
reader, who chose it after longer versions had failed him.

## Defects seen, and what stops them

| Defect | Stopped by |
|---|---|
| Notes grew to 7–11 thousand words: each thought told as an explanation, an example, a practice and code | word limits; one thought per chapter; steps in words |
| Only the map was redrawn in the good style; chapter pictures stayed poor | "all of them are drawn"; the checker wants a picture in each chapter |
| Labels lay on arrows and edges, words left their boxes; seen only after delivery | the lint in `render.mjs`, then the contact sheet |
| Links to headings with a colon led nowhere | `heading_link()`; the checker resolves every heading |
| Regenerated cards would have wiped the repetition schedule | `make_cards.py` only adds |
| A redraw deleted everything on the page to the right | shapes carry `meta.picture`; only those are replaced |
| The drawing helpers lived in one board view and vanished with it | `kit.mjs` in the skill; one scenes file, two outputs |
| No board in a terminal, so no pictures at all | the local renderer |
| A source digest skipped terms and warnings | ask by chapter for claims, terms, examples, warnings |
| The guide explained the method but not how to notice the need or talk to a client | "find what comes before and after the source" |
| The writer checked its own facts and found nothing | `note-reviewer`: Facts and Reader, two fresh contexts |
| The example itself, once reviewed: half of a study's result left out, a test described with faulty logic, invented numbers read as data, folds that asked for copying | the two passes, and the lines they added to the format and picture rules |
| Pictures by several hands would not match | one `note-illustrator` for a whole series |
| An agent file inside a skill's folder is not loaded by Claude Code (seen in 2.1.358) | the installer links `agents/*.md` into `~/.claude/agents/`; the skill says what to do without them |
| The skill held a short table of principles while the notes it came from held fourteen findings | `learning-science.md`, read before every plan |
| Nobody could say where a note would be saved | "Where it goes" in `SKILL.md`; `plain_md.py` |
| A meta-analysis was quoted with numbers its authors had later corrected | the Facts pass looks for a correction and compares with the published abstract, not a preprint |
| A quote everyone repeats had no source | every fact opened; doubts named in the limits |

## Changing the skill

- A new defect gets a check if a script can see it, else a line in the matching reference. Add its row
  here.
- `python3 scripts/selftest.py --render` passes before the change lands. A new check comes with a
  planted defect in the self-test.
- The kit serves both outputs. After a change to `kit.mjs`, compare one picture from the renderer
  with the same one exported from a board.
- After a change to the example's scenes, render them into a scratch folder with
  `--sheet assets/example/sheet.png`. Only the sheet is committed: the single pictures repeat what
  `scenes.json` holds.
