# Learning examples

Flow: lab · Worktree: `.claude/worktrees/learning-examples`

## Intent

The owner's words, of 2026-12-25, in a session of another project where a library was taught by
runnable lessons:

> Sees like this is a good skill to learn. Maybe we could create such skill inside terminal-stack?
> which research&investigate&good in lib internal... and create such learning examples... Graps why
> this is success, what pricnciples used, what should be provided on init and create skill. snap
> agent on it.

And, of the lessons themselves, on the same day:

> build a few lessons so if I finish fast I don't wait to build, build 5 lessons ahead

Proposed reading, the owner's to rewrite: a global skill, `/learning-examples <library, tool or
feature>`, that teaches any library the way that session came to teach one: the library's own example
running in the first reply, then short commented lessons that run, each written from the source of the
version in use, checked by somebody who did not write it, and built ahead of the reader. It keeps why
that worked and leaves out what made it slow: the wide research, the plan and its audits, the questions.

## Map

| Step | Goal, and how to see it | Pass | Kind | Status |
|---|---|---|---|---|
| L1 | A lesson's form, and a script that refuses a lesson whose words do not match its runs · visible: `python3 claude/skills/learning-examples/scripts/selftest.py` | minimal | build | in progress |
| L2 | The skill around it: the start, the pilot, lessons ahead, two agents, the source and why each check is there · visible: after `./install.sh`, `/learning-examples <a tool you want to learn>` in a new session | minimal | build | todo |
| L3 | Played on a real request, beside the same request without the skill · visible: the first reply and the pilot of both | minimal | build | todo |
| L4 | Later: the items of the open list the owner picks | hard | build | todo |

## L1 — A lesson's form and its check

Reference: a finished lesson of the session above, and a prototype on Python's `contextlib`, which ran
as written and whose first change failed the test it names · Budget: none was set

### Shape

A draft on the owner's "create skill. snap agent on it", taken as the `[DO]`; it waits for his word.

- `references/lesson-format.md`: one file, one question; a header with a picture, a legend of five
  markers and the commands; three to six steps; changes to try, their answers at the end; the record.
- `scripts/check_lesson.py`: the form, then every command, then every recorded change in a temporary
  copy; the sheet of all a lesson tells, and a verdict for each line of it.
- `assets/example/`: one finished lesson about nobody's project, on a library every machine with Python
  has.
- `scripts/selftest.py`: its red. The example passes, then each defect planted in a copy is refused.

The questions of `stops.md`: without the script each builder and each checker writes the same edit, run,
compare and restore by hand; its readers are the two agents and the session; its shape is the
neighbour's, `check_notes.py` with a self-test.

### Notes

- [N:ai] `selftest.py`: 55 of 55 on Python 3.9.6 with the agents and the links of L2; the lessons' part
  also on 3.12.16 and 3.14.11, and on Linux in `python:3.12-slim`. 7 seconds here, so
  `scripts/check.sh` takes that much longer.
- [N:ai] The script also passed two lessons made in a scratch folder: one on `jq` that compares output,
  its source cloned at the tag, and one on a hand-made npm package with a page served by Node. An
  `npm install` was refused in that session, so vitest, vite and a real package's linked
  `node_modules` have not run.
- [N:ai] The prototype's first answer was false: it gave one reason for two passing tests, and one of the
  two raises inside its block. A reviewer of the design found it by repeating the change. The answer is
  rewritten, and the format asks for a reason for each check an answer speaks of.
- [N:ai] The author of the example judged its sheet; no `lesson-checker` in a fresh context has.
- [D:ai] The script works in a temporary copy that holds this lesson alone, never in the course. The cost:
  a course that only builds inside a larger repository cannot be checked by it.
- [D:ai] A record in JSON beside each lesson, and a verdict for every line it tells, tied to the line's
  text. The cost: more to write for each lesson. Without it a false comment passes with green tests, as
  it did once.
- [D:ai] The answers to the changes stand at the file's end, so that there is something to guess. It
  differs from the lessons the owner accepted, which tell the result at once; one scroll more.
- [D:ai] Five signs as markers, the same everywhere; no second set in words.
- [D:ai] An exercise only in the pilot and the last lesson: it was offered once and never answered.
- [D:ai] 150 lines at most for a lesson's main file, the length of the one the owner accepted. Whether
  that is too long was never asked.

### Output

Waits for the owner.

## Knowledge

Nothing yet.

## Later

- A course that builds only inside a larger repository: the check's copy lacks what lies outside the
  course — `scripts/check_lesson.py`, `copy_tree` — open
- A real npm course with vitest and a page under vite: linked `node_modules` and the server's stop —
  `scripts/check_lesson.py`, `serve` — open
