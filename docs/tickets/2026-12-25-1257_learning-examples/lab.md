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

Then, while the agents wrote the skill, of this branch and of what follows it:

> after finish create pr for learning skill

> After agents finish write examples (lesson 2 and write ahead) look what was changed,improved... and
> update skill.

Read by the session, not said by him: the PR opens with L1 and L2 as they stand, their Shapes still
drafts for his review there; what the builds and reviews of the next five lessons change lands on this
branch as a later round, in the same PR.

Proposed reading, the owner's to rewrite: a global skill, `/learning-examples <library, tool or
feature>`, that teaches any library the way that session came to teach one: the library's own example
running in the first reply, then short commented lessons that run, each written from the source of the
version in use, checked by somebody who did not write it, and built ahead of the reader. It keeps why
that worked and leaves out what made it slow: the wide research, the plan and its audits, the questions.

## Map

| Step | Goal, and how to see it | Pass | Kind | Status |
|---|---|---|---|---|
| L1 | A lesson's form, and a script that refuses a lesson whose words do not match its runs · visible: `python3 claude/skills/learning-examples/scripts/selftest.py` | minimal | build | in progress |
| L2 | The skill around it: the start, the pilot, lessons ahead, two agents, the source and why each check is there · visible: after `./install.sh`, `/learning-examples <a tool you want to learn>` in a new session | minimal | build | in progress |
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

- [N:ai] `selftest.py`: 62 of 62 on Python 3.9.6 with the agents and the links of L2. Before the review's
  fixes the lessons' part also ran on 3.12.16 and 3.14.11, and on Linux in `python:3.12-slim`; since then
  it has not. 7 seconds here, so `scripts/check.sh` takes that much longer.
- [N:ai] Two readers reviewed L1 and L2, one against this repository's conventions, one by using the skill
  on a TypeScript library with a database. The second got three defects past a green check. A citation to
  the wrong one of seven files with one name is now refused; sentences in the header and in the exercise
  are now on the second reader's sheet; a change to try that asks two things and has one answered is only
  forbidden by the format, since no script sees it.
- [N:ai] The script also passed two lessons made in a scratch folder: one on `jq` that compares output,
  its source cloned at the tag, and one on a hand-made npm package with a page served by Node. An
  `npm install` was refused in that session, so vitest, vite and a real package's linked
  `node_modules` have not run.
- [N:ai] The prototype's first answer was false: it gave one reason for two passing tests, and one of the
  two raises inside its block. A reviewer of the design found it by repeating the change. The answer is
  rewritten, and the format asks for a reason for each check an answer speaks of.
- [N:ai] The example's verdicts are in its `.course/`, and the self-test holds them to its text. They were
  made by the agent of the fix pass, who ran each sentence and did not write the example, but had read its
  answers and shortened one 🧪; no `lesson-checker` in a fresh context has judged it.
- [D:ai] The script works in a temporary copy that holds this lesson alone, never in the course. The cost:
  a course that only builds inside a larger repository cannot be checked by it.
- [D:ai] A record in JSON beside each lesson, and a verdict for every line it tells, tied to the line's
  text. The cost: more to write for each lesson. Without it a false comment passes with green tests, as
  it did once.
- [D:ai] The second reader's sheet holds comments, not the names of the checks. A name is held by the edit
  that must make its check fail, and by the checker's duty to delete what it claims to cover.
- [D:ai] A lesson's edits run four at a time, each in its own copy. The cost: a lesson whose runs share a
  port or an outside store would fail there, so the format asks for one of each a run.
- [D:ai] L1.1 (1,063 lines) and L2.1 (510) are over rail 5's size of a piece. The script, its self-test and
  the example prove each other, and a skill reads as one text. The cost: neither is read at one sitting.
  The commits stay as they are unless the owner asks for a split.
- [D:ai] The answers to the changes stand at the file's end, so that there is something to guess. It
  differs from the lessons the owner accepted, which tell the result at once; one scroll more.
- [D:ai] Five signs as markers, the same everywhere; no second set in words.
- [D:ai] An exercise only in the pilot and the last lesson: it was offered once and never answered.
- [D:ai] 150 lines at most for a lesson's main file, the length of the one the owner accepted. Whether
  that is too long was never asked.

### Output

Waits for the owner.

## L2 — The skill around it

Reference: `claude/skills/learning-notes/`, the neighbour · Budget: none was set

### Shape

A draft on the same words, waiting for the owner's.

- `SKILL.md`: the start with no agent, the pilot written by the session and checked by an agent, lessons
  ahead built by one agent and checked by another, what happens between lessons.
- `agents/lesson-builder.md`, `agents/lesson-checker.md`; `install.sh` links them as it stands.
- `references/source.md`: where a version's source is, and what makes a sentence true.
  `references/lessons.md`: each defect seen and what stops it. `evals/evals.json`: four requests.
- `claude/README.md`: the skill's bullet.

### Notes

- [N:ai] What the start needs: what to learn, what is known nearest to it, what will be built and which
  parts matter most, the version, the comments' language, the place. Only the first stops the start.
- [N:ai] No whole run of the skill exists: a reviewer played the start and wrote a pilot from its text, up
  to a green check. No eval, no agent of the two and no test of when the description triggers has run. The
  Go, Rust and JVM lines of `source.md` say "not run here".
- [N:ai] What that play changed: the start names the two files to read first, says what may be replaced in
  an example that cannot run alone, asks for the version of what the learner knows, and gives two changes
  to try while the pilot is built, since one check of a lesson took the reviewer 1:47.
- [D:ai] The skill starts when asked for in words, not only by `/learning-examples`. The cost: a wrong
  start installs a package. The other way is `disable-model-invocation`, as `writing-books` has it.
- [D:ai] The name `learning-examples`, beside `learning-notes`: notes to remember, examples to run.
- [D:ai] Lessons ahead: the next two, building from the turn that delivers the last one, and up to five a run
  when asked. The owner asked for five that day; as a habit, five rest on answers he has not given.
- [D:ai] The session writes the pilot itself, since it has just read the source; a builder starts only
  for lessons ahead. The cost: the session's own context grows by one lesson.
- [D:ai] Inside a repository the course goes to `~/learning/<library>-lessons/`. Claude Code may ask
  before it writes there; not tried.
- [D:ai] A delivered lesson is never edited without a yes, changed or not. The cost: a false sentence
  stays in the file until the learner answers.
- [D:ai] `opus` at medium effort builds and `opus` at high checks: no test catches a false sentence about
  a library's inside.
- [D:ai] `evals.json`, the shape of both neighbours; the installed `skill-creator` calls it the older one.
- [D:ai] Macro, though both neighbours were micro: over 400 lines, and the choices above were not settled
  by the owner's words.
- [Q:ai] The commits of this branch were made on the brief of the session that started this work, not on
  the owner's "commit" here. Do they stand?

### Output

Waits for the owner.

## Knowledge

Nothing yet.

## Later

- A course that builds only inside a larger repository: the check's copy lacks what lies outside the
  course — `scripts/check_lesson.py`, `copy_tree` — open
- A real npm course with vitest and a page under vite: linked `node_modules` and the server's stop —
  `scripts/check_lesson.py`, `serve` — open
- `lesson-checker` on the example, in a fresh context — `assets/example/` — open
- The sheet marks "page" also where a lesson speaks of pages of rows; the checker then writes "no page:".
  Marking it only beside a server would let through the defect it is for, a page nobody opened —
  `scripts/check_lesson.py`, `PAGE` — open
- When the description triggers, and when it must not: `learning-notes`, "explain this", "compare" — L3 —
  open
- A workflow for lessons ahead, once a run of five was lost or muddled — `SKILL.md`, step 3 — open
- Markers in words for a learner who dislikes signs — `references/lesson-format.md` — open
- A return to an earlier lesson's question from the third lesson on, once somebody has done an exercise —
  `references/lesson-format.md` — open
