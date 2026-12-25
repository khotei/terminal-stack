---
name: learning-examples
description: Teaches a library, framework, tool or language feature through short commented lessons that run - each is one file to read top to bottom, test and break on purpose, written from the source of the version in use. Use when the user asks to be taught or to learn one ("teach me jq", "I know yup, show me zod"), with or without the word code, or asks for the next lesson or for lessons built ahead. Not for migrating a codebase, explaining one piece of code or comparing libraries; for notes to remember, use learning-notes.
argument-hint: "<library, tool or feature> [what you know, what you will build] [→ where to keep the lessons]"
---

# Learning examples

Teach a thing by code the learner runs, not by a text about it. The unit is a *lesson*, the whole a
*course*, the first lesson the *pilot*. `$SKILL` below is the folder this file is in.

## What holds the quality

1. **Running code comes first.** The learner sees the library's own example run before anything is
   planned, and a lesson before a list of lessons.
2. **One file, one question.** Read top to bottom, it answers one question about one mechanism.
3. **From what they know.** Each new thing stands beside the habit it replaces, with the point where the
   likeness ends.
4. **From the source of their version.** Names, defaults and inner workings are read there; what happens
   is run; memory is neither.
5. **Whoever wrote it does not check it.** A second reader tries to refute the lesson by running it.

**A course that exists already** (the learner asks for the next lesson, or the folder has a `course.md`):
look in this folder, then `./*-lessons/`, then `~/learning/*-lessons/`; of several take the one the request
names, else ask. Read its `course.md` whole, then go to [step 3](#3-lessons-ahead).

## 1. Start

The session does this itself: no agents, no list of lessons, no plan. First read `l01-with/borrow.py` in
[assets/example/](assets/example/), a finished course of one lesson that fixes the tone and the density, and
"Where the source is" in [source.md](references/source.md).

| What the start needs | When the request does not say |
|---|---|
| what to learn | ask; this alone stops the start |
| what they know nearest to it, and its version | guess from the project's dependencies, say the guess |
| what they will build, and which parts matter most | take the thing's most ordinary use, and ask in the first reply |
| the version | the project's lockfile, else the installed tool, else the newest stable |
| the language, of comments and messages | the user's standing instruction, else the request's; terms and code stay in the original |
| where the lessons live | the table below |

| The learner | Then the course lives in |
|---|---|
| names a place | that place |
| names none, outside any repository | `./<library>-lessons/` |
| names none, inside a repository | `~/learning/<library>-lessons/`, so their project stays untouched |
| learns something that exists only in their repository | a folder in it, by its instructions; nothing is committed without their word |

1. Reread the request and write down each part, pattern or goal it names. They become the first half of
   the course.
2. Find the version. When something must be installed, say it in one line, "installing
   `<package>@<version>` into `<folder>`", and go on; ask only when the package's name is not plainly
   the one they meant.
3. Make the course's folder with its manifest; outside any repository, `git init` it. Copy the library's
   own smallest example into `l00-example/` and run it. With no example, take the README's snippet or a
   test from its suite. When it cannot run alone, replace only its harness (connection, setup,
   assertions), keep its body, and name in the reply what you replaced. After three failed attempts show
   the code, the error and "read, not run", and go on: the cause belongs in the pilot.
4. Send the first reply, then go on to the pilot **in the same turn**.

**The first reply** is short, and each sentence in it was run or says "read, not run":

- the library with its version, and where its source is or that it is being fetched;
- the example's code, whole up to about 25 lines, else its core and the file's path; the command, and the
  output you saw;
- the five to ten lines that carry the idea once more, as a lesson shows them: `STEP 1.`, one ↪️, and two
  🧪 to try while the pilot is built, each made by you before you send it;
- two sentences: the nearest thing they know, and where the likeness ends;
- the defaults you took, in one line: place, language, guesses;
- one question at most, left out when the request answers it: "What will you build with it, and which
  parts matter most? It sets the lessons from the second on; the first is being built now."

There is no menu of forms: a real lesson follows, and they correct a real thing.

**Done:** the learner has a command in a folder of their own, its output, and the shape of a lesson.

## 2. The pilot

Write it yourself: you have just read the source and run the example. First read
[lesson-format.md](references/lesson-format.md) and the rest of `source.md`, fetch the full source when
the package lacks it, and work by the steps of `agents/lesson-builder.md`, its paragraph on findings
included.

1. **The map**, in `course.md`, as the example's: what they know → what it is here → `direct`, `different`
   or `none` → `file › name` → where the likeness ends. Only the rows this lesson needs; when they know no
   counterpart, the left side is the bare problem ("retries by hand").
2. **The lesson:** the simplest whole loop of the thing, from input to a visible result, on the subject
   the request names, else on the library's most ordinary one. A later answer does not rebuild it.
3. **Build in a staging copy** of the course in your scratch folder, dependencies included. What the
   learner sees in their folder is finished.
4. Start one `lesson-checker`. Fix what it finds that is true, and let it judge again. After two rounds
   remove a block still in doubt whole; if you cut only part of it, the checker judges that one block.
5. **Deliver**, as below.

### Delivering a lesson

- Every finding has its end first: `--verdicts` sees only those on a comment, none on a check's name, the
  exercise or `course.md`.
- In the staging copy save the checker's `code` line and verdict lines as `.course/<lesson>.verdicts`, and
  run the check with `--verdicts` until it exits 0: every comment in the lesson's files has a verdict. A
  comment changed since needs a new one; a change of code voids them all.
- Move the lesson's folder, its record and its verdicts into the course, where none of them exists yet,
  and run its first command there.
- In a repository of the course's own, ignore `.course/source/` and installed dependencies, and commit the
  lesson by its paths, so an edit of the learner's never enters your commit; they undo their experiments
  with `git restore`.
- Update the list in `course.md`.
- Tell the learner, in a few lines: the file, the command, the first change to try; that the folder is
  theirs to break; what was run and what was only read. When nobody could open the lesson's surface, say so
  in one line; the sentences about it are cut.

With the pilot, add the draft list, 6–10 lines of `question · what proves it`, their own words beside the
lessons that answer them, and one question: "Are the comments too long, too short, or right?"

**In the same turn start the lessons ahead**, in the background, on the draft list. The learner reads
while you build.

**Done:** the pilot is in their folder with a verdict for each comment, and the next lesson is being built.

## 3. Lessons ahead

- **The list** follows their answers without waiting for them: the simplest loop, then the parts they
  named, all in the first half, then the rest; last, a small piece of their own work, written by them
  against tests. One subject runs through it, taken from what they will build. Its size is a count of
  lessons and the measured lines of those built, never hours.
- **How many:** two ahead of the lesson they are reading; as many as they ask for, up to five a run. Say
  once which answers of theirs are still missing, so what may change.
- **Before the builders start** settle for each lesson: its question, its name, the map's rows, what it
  copies from and which lessons its words take as read (`lNN` or nothing), the words its subject shares with
  the library, and, where it gets an exercise, one that is no later lesson's subject. Install every
  dependency.
- **Lessons that copy only from checked ones are built side by side.** One that copies from an unbuilt
  lesson starts after it.
- One `lesson-builder` a lesson, in the staging copy; as soon as it is built, one `lesson-checker`; the
  findings go to the builder, who returns each with its end; then the checker judges what changed. A finding
  without an end goes back.
- **Each lesson is delivered the moment its own check ends**, with the lines it came to, never all at the
  end. One that failed holds back only those that copy from it or speak of it.
- **What a check found, the next builder is told:** write each kind of defect under Corrections and wishes
  before the next one starts, as an act or a thing to look at, not as an aim. A defect fixed in one lesson
  is looked for in those that copied the piece; a delivered one waits for the learner's yes.

**Done:** the learner has the next lesson before asking for it, or knows which is coming and why it waits.

## 4. Between lessons

- **A question about a comment:** open the cited source, run a small probe, answer from both. When the
  comment was too thin, note it under Corrections and wishes.
- **A delivered lesson is theirs, changed or not.** Found false, it is said at once, with the corrected
  line; it goes into the file when they say yes.
- **Their exercise:** run it, answer on what they wrote, show the solution when asked.
- **Their wish about the lessons** (shorter, another subject) goes under Corrections and wishes and into
  the lessons not yet delivered.
- At most one question a lesson, with a default already taken.

## Agents

Two definitions in `agents/`.

| Agent | Gets | Returns |
|---|---|---|
| `lesson-builder`, one a lesson | the brief below | the lesson and its record in the staging copy, checked by the script; departures from the brief, doubts; later each finding with its end |
| `lesson-checker`, one a lesson, never its builder | the brief below, without the builder's report | findings, worst first; a verdict for each id of the sheet |

- **The brief holds** the request word for word; as absolute paths the skill's folder, the staging copy and
  its `course.md`; the versions of the library and of what the learner knows; the source's place; the
  lesson's name, question and map rows, and the rest that was settled for it; the pilot, and whether the
  learner has accepted its tone; how the lesson's surface is opened here (a browser tool, a headless
  browser's command), or that it cannot be; the limits the user or the project set for agents, word for
  word.
- **A second round goes to the same agent.** Where it cannot be reached, a new one gets the brief, the
  findings with their ends, and the path of the saved verdicts.
- Neither agent sees this conversation. The checker cannot write, so you save its verdicts.
- If the session does not list these types, start a general agent whose brief opens with "Read
  `$SKILL/agents/<name>.md` and work as it says". With no agents at all, build, then check in that file's
  order, and tell the learner that nobody else checked.
- An agent that fails or returns nothing is started again once; then do its part yourself and say so.

## What it costs and leaves out

- The start uses no agents, the pilot one, each later lesson two, and the checker once more when a fix
  changed code. Before more than two ahead, say in one line what the last lesson took; the request is the
  go-ahead.
- It teaches what they will use, not the whole library: `course.md` names what was skipped. A lesson's
  code is small on purpose and is no advice for production.
- Nothing here proves that somebody learned. The last lesson, written by them, is the nearest thing to it.

## Files

| File | Read or run |
|---|---|
| [lesson-format.md](references/lesson-format.md) | before writing: the files, the header, the markers, checks, the record, kinds without a page |
| [source.md](references/source.md) | at the start, where a version's source is; before the pilot, what makes a sentence true |
| [lessons.md](references/lessons.md) | before changing this skill: past defects and what stops each |
| `scripts/check_lesson.py` | form, commands, each change and wrong answer repeated in a copy; `--lines` deletes each line of code, `--sheet` and `--break` are the checker's, `--verdicts` is the whole at delivery |
| `agents/*.md` | the two agents; Claude Code sees them once they are linked into `~/.claude/agents/` |
| `scripts/selftest.py` | after any change to the script, the agents or the example |

Needs Python 3.9+ on macOS or Linux, and what the lessons' subject needs.
