# A lesson's format

Read before writing or checking a lesson. The finished one in `assets/example/` shows every part in
place, `course.md` too; `scripts/check_lesson.py` refuses what breaks a line marked **checked**.

## Contents

- The course's files
- One lesson, one question
- The main file: header, steps, markers
- Changes to try, and their answers
- The checks
- The exercise
- Beside other lessons
- The record
- When there is no page

## The course's files

```text
<library>-lessons/
  course.md              what the course is about, its list and its state
  <one manifest>         the library pinned exactly, where the ecosystem has a manifest
  l00-example/           the library's own example
  l01-<name>/
    <main file>          the lesson
    <its checks>         tests, or a script that compares output
    <only if needed>     named states, an input file, a fake, a style sheet, an exercise
  .course/
    l01-<name>.json      the lesson's record, below
    l01-<name>.verdicts  the second reader's verdicts
    source/              sources that were fetched, ignored by git
```

`course.md` is the one place for the course's state. It holds, in this order: the goal in the
learner's words · the versions of the library and of what they know, and where the source is, with the
command that fetched it · defaults taken · the map · the list, each lesson with `draft`, `built`,
`checked` or `delivered` · **Corrections and wishes**: each sentence a check corrected, as wrong → right
with its source; each kind of defect found in code, checks or exercise, in one general line; and what the
learner said of the lessons.

## One lesson, one question

- The header asks one question that starts on the learner's side and names one mechanism: "how does
  one `yield` become a `with` block?". After reading, they can answer it in one sentence.
- Everything in the file serves the answer. A second mechanism is another lesson, or one line that
  names it.
- The code is the smallest that shows the mechanism, written as real code is.
- One word, one thing, through the whole course. Where the subject and the library share a word (an order's
  `event`, the library's `event`), the library's is qualified every time.
- A value two places show, sample data above all, is written once and read by both.

## The main file

At most 150 lines, comments and answers included (**checked**); leave room for the lines a check's fixes add.
When it does not fit, a whole step leaves, the one whose removal leaves the rest whole, and becomes a lesson
of its own, named in the report. Comments go above the code they explain.
Every comment in the lesson's files goes on the second reader's sheet, the header's words as one block.

**The header**, in this order (**checked**: that each but the reading order is there, not where):

1. the question;
2. a picture of the mechanism: 3–8 indented lines of ASCII;
3. the reading order, then the legend: the markers this file uses, and no others;
4. the library and the version that ran;
5. the commands, each on a line of its own after `$ `, run from the course's folder: the one that
   prints where the source is, the checks, the script or page, the exercise. Each is in the record, so
   each was run. A server takes a free port; the header says "open the URL it prints".

**The steps**, `STEP 1.` to `STEP n.`, three to six (**checked**), in the order the thing runs where the
language allows. A step opens with one or two plain sentences, then its markers.

**The markers**, the same five in every lesson. One thought each, at most four lines (**checked**).

| Sign | Says | Must have |
|---|---|---|
| ↪️ | the habit this line replaces, and where the likeness ends | a row of the map |
| 🔬 | how it works inside | `file › name` on its last line (**checked**) |
| ⚠️ | what goes wrong, which command or surface shows it, and what stays green | an edit in the record that springs it, or the words "no test here sees it" (**checked**: that one of the two is there) |
| 🧪 n. | one change to make, and a question to guess | an answer `n` and an edit `n` (**checked**) |
| ⚡ | what keeps it fast | a run or a measurement that showed it; without one, leave it out |

The marks `STEP n.`, `ANSWERS`, `$ ` and `›` stay as they are in any language, since the script reads
them. The two set phrases, "no test here sees it" and "read, not run", are known in English and Russian;
for another language the record adds its own under `words`.

**A citation** is `file › name`: the file by its path from the source's root, or by an end of that path that
no other file shares (`pg/dialect.ts`, where each database has a `dialect.ts`), then an identifier in it,
never a line number (**checked**); a name the file declares more than once is cited as `Owner.member`. Open
the place: it shows the whole sentence, or the sentence is cut to what it shows. Where the authority is a
specification or a manual, cite `<title>, <version or date> › <section>` and keep the page in
`.course/source/`, named in the record's `pages`.

**A comment that nothing ran** ends with "(read, not run)", so the learner knows it (**checked** against its
verdict); an answer, a ⚡ and a ⚠️ a test sees are run. Better, choose a mechanism that a 🧪 can show.

**General words** (only, never, always, every, each, no, cannot, most, usually) are written of the library, or
of this lesson's own code, when it has no exception; otherwise "in this box", "here", or the exception and
the lesson that shows it.

## Changes to try, and their answers

- Two to five (**checked**). The 🧪 line describes one edit exactly and asks one question: "Which test
  fails?". The result waits at the end of the file under `ANSWERS`, so there is something to guess.
- The line works by its words alone: what to open, what to save and in which order, where to look. Code it
  offers stands in the record's `replace` as the comment has it, imports named in the comment.
- An effect that hangs on speed is shown by an act that does not: a paste, one command that sends both. One
  that hangs on a size or an amount names the value that was run ("at 10,000 rows"), not a paraphrase of it.
- Where state outlives an edit (an open page, a database file, a REPL), the header says how to get back to
  the start, and each result is told from there.
- An answer names each check that fails (**checked**) and says why. Where it speaks of the checks that
  still pass, it gives the reason of each one; one reason stretched over two is how an answer turns
  false.
- A change that breaks nothing is allowed. Its answer says so, and why.

## The checks

- One command runs this lesson's checks alone and prints each by name, passed or failed (**checked**).
  Names are sentences, since the answers quote them.
- Each check is seen failing under at least one recorded edit (**checked**): a check that stays green
  whatever is broken claims what it does not cover.
- Each code line of the main file is missed by some command when it goes: `--lines` deletes them one by one
  (**checked** at delivery). A line nothing misses is cut, gets an assertion, or stands in the record's
  `unwatched` with what is lost without it.
- In a typed language the type check is among the commands, or every type line counts as unmissed. What only
  it or a linter refuses is an edit with that command as `run` and its words as `prints`.
- A check's data tells the right code from nearly right code: the item acted on is not the first, a
  neighbour that must stay is looked at, values that could be mixed up differ, the start differs from the
  end, a switch goes both ways, an input to refuse is the nearest one to an input to take. `given back: 1 in
  the pool` → `given back: the connection that was lent`.
- Failure is reached through the lesson's own code, by an input the learner can give too, said to be there on
  purpose; never by a fake of what the lesson teaches.
- "No test here sees it" is written after one assertion was tried at each level the test tool has, down to
  the one the library's own tests use. Where one sees it, the trap gets that check, or becomes a 🧪.
- **What stands for the outside world**, the first that can be had: the real engine in the process or a
  file (an embedded database); a local server the lesson starts and stops; a fake. A sentence about
  what the outside system does (the SQL that runs, a constraint, a rollback) needs one of the first two.
  With a fake the lesson says "the database here is a fake" and speaks of the calls alone.

## The exercise

The pilot and the last lesson have one; another gets one when the learner did the pilot's, or asks.

- One file: a stub that fails on purpose and its test, with a command of its own (**checked**: red as it is
  and with each wrong answer of the record, green with the solution).
- A neighbouring case, 3–10 lines, which copying a line from above does not solve. Its text does not give
  away the decision it asks for.
- Try these wrong answers, and record two at least, the likeliest first: the taught thing left out; half of
  it; too wide a condition; the nearest code of this lesson pasted; the test's own values written in. One
  that passes gets one more assertion; what no assertion can tell, the exercise says.
- Optional for the learner. Nothing waits for it.

## Beside other lessons

- A lesson never imports another: it runs in a copy where the others are missing (**checked**). It copies
  what it needs, renames it, and comments the copy with "as in l01".
- Names seen outside its files are its own: components, CSS classes, modules, queues, tables. The check
  runs four edits at a time, so ports and stores are each run's own too.
- A new lesson adds a folder and a record, and edits no file that others use.

## The record, `.course/<lesson>.json`

The example's record shows every common field. A few words on each:

| Field | Holds |
|---|---|
| `main` | the main file |
| `version` | `cmd` prints the version, `sees` is in its output and in the header |
| `commands` | each `cmd` of the header with the text it must print, `sees`. The checks come first. `"source": true` marks the one that prints the source's place; `exit` a code other than 0; `serve`, a pattern of the URL a server prints, and `open`, the path to fetch from it: `sees` is then looked for in the reply, and the server is stopped |
| `checks` | two patterns over the first command's output, `passes` and `fails`; group 1 is the check's name |
| `edits` | one edit each: `file`, `find` (there exactly once), `replace`; `fails`, **all** the checks that then fail; `prints`, text that appears and was not there before; `try`, the number of its 🧪; `springs`, words of the ⚠️ it proves; `run`, another command of the list. An edit with neither `try` nor `springs` proves a check |
| `exercise` | `cmd`; `sees`, texts of the unsolved stub's own failure; `solution`, a list of edits; `wrong`, each with `why`, `edits` and `prints`, texts of its failure that the stub does not print |
| `unwatched` | lines of code that no command misses: `line`, its text, which stands for every equal line, and `why` it stays |
| `pages` | title of a cited specification → its file in `.course/source/` |
| `words` | `unseen`, `read`, `general`, `page`: more words for the script, in the lesson's language |

Patterns that were run: unittest with `-v`, in the example; Node's own runner with
`--test-reporter=tap`, `^ok \d+ - (.+)$` and `^not ok \d+ - (.+)$`; a shell script that prints
`ok <name>` and `FAIL <name>`. Take one of these unless the learner or the subject needs another; then run it
once green and once red, and write the pattern from what it printed.

## When there is no page

| Kind | Main file | Its checks | Ways to touch it |
|---|---|---|---|
| UI library | a component | a DOM test or the library's test host; the page itself in a browser | the page, its devtools, a workbench of named states; each lesson its own HTML page |
| Backend library | a script with a main | tests | a REPL, tests in watch mode, a local server and `curl` |
| CLI tool | a script or config the tool reads, the steps as its comments | a script that compares output with what is expected | the command itself on other input |
| Language feature | one program | tests, or the compiler's own output: a type error is a result, held by `prints` | a REPL, a playground |
| Browser or platform feature | one HTML file | a script in the page writes `ok <name>` into it, and headless Chrome's `--dump-dom` prints it | the page and its inspector |

Where a config format allows no comments, the lesson is the script that writes it and runs the tool.
