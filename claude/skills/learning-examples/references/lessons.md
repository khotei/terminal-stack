# Lessons: why the format and the checks are so

Read before changing the skill. A change that removes a rule should say which defect it lets back in.

The form was shaped on one learner and one user-interface library: a pilot, then five lessons built ahead by
a heavier process than this one. He asked for the next lesson, for several ahead and for this skill, so the
form was accepted; nothing measured whether he learned. The guess before the answer has not been tried on
him: those lessons told each result beside its change. It comes, as the exercise does, from
[the learning research of the neighbour skill](../../learning-notes/references/learning-science.md),
findings 1, 2, 3 and 7.

## What carried it

- The learner's own knowledge as the map: each concept he had, with its counterpart, the place in the
  source, and where the likeness ends.
- Facts read at the pinned version, and somebody else trying to refute them: 21 of 225 claims were
  corrected before a lesson was written.
- One file read top to bottom, asked for as soon as a 54-line example had been shown with its output.
- Each change to try made beforehand and seen failing. Repeated later, all five failed as told.
- A pilot before the list: its build and its review changed the plan of every lesson after it.

## Defects seen, and what stops them

| Defect | Stopped by |
|---|---|
| Fourteen agents read, a plan was drawn and audited, and the learner asked what the output was before he had seen one line run | step 1: no agents, the library's example in the first reply |
| The form was guessed as notes and sittings, and found only when code was shown | the first reply shows ten lines as a lesson; the pilot is the full form |
| Parts he had named in the request were missing from the first half of the course | the request reread; each named part in the first half, his words beside the draft list |
| Hours per lesson, with no method behind them | size is a count of lessons and measured lines |
| Many questions at once, most unanswered | one at the start, one after the pilot, each with a default already taken |
| He finished a lesson and waited for the next to be built | the next one starts in the turn that delivers the last |
| He had to ask where the lessons are, how one is opened, which copy is the true one | the delivery's few lines; one course folder that is his |
| A comment told what the page shows, and was false: its test half was true, so the check was green | the sheet marks each line that speaks of a page; `--verdicts` wants `seen` |
| A test named "the whole loop" stayed green with a handler deleted | each check must fail under a recorded edit; the checker deletes what it claims to cover |
| A trap stood beside a test that did not see it | each ⚠️ has an edit that springs it, or says that no test sees it |
| A change broke more than its comment said | `fails` is the whole set, not one name |
| A citation showed half of its sentence | the checker opens each and asks whether it shows the whole |
| Two sentences said "only" and "no" where the project's own corrected research had exceptions | the sheet marks general words; corrections are read first by both agents |
| A citation named a file that exists seven times in the package, one for each database, and the check was green on the wrong one | a file name that several files share is refused |
| Sentences in the header, after code and in the exercise reached no second reader | the sheet holds every comment of the lesson's files |
| Line numbers in citations go stale (foreseen) | `file › name`; the script refuses `file:line` |
| The header did not say how to run the lesson | the header's commands and the record's are the same list, and each is run |
| Ports of two lessons collided; names and style classes were about to | a free port, printed; names of their own; a lesson runs where the others are missing |
| The 🧪 line told its result, so nobody had to guess | the question in the step, the answer at the end |
| The example of this skill, in its first draft, gave one reason for two passing tests, and it was false for one | an answer gives the reason of each check it speaks of; the checker tests each "because" |
| Review fixes were edits in place, which put a learner's work at risk | the script works in a copy; lessons are built in a staging copy; a delivered lesson is not edited without a yes |

The five lessons after the pilot, by the reports of those who built and read them; in brackets, in how many
of the five the kind was seen, one caught in the plan counted too:

| Defect | Stopped by |
|---|---|
| (5) The exercise's test passed for an answer that never used what the lesson teaches, was fitted to its one input, or was a line copied from above. This skill's example passed two such answers | the record's `wrong` answers, each run and seen red; the format's list of those to try |
| (5) A line that carried the mechanism, or did nothing at all, could be deleted with every check green | `--lines` deletes each; what nothing misses is cut, checked, or named in the record |
| (1) A fix changed what the lesson does, and the sentences it left alone kept their old verdicts | verdicts carry a hash of the code |
| (4) A double click deleted the learner's data, a long word pushed the buttons away, line breaks were lost, and every check was green | the checker's third duty: the lesson used in a hurry, on the surface the learner uses |
| (4) A change worked only with a step, an import, a typing speed or a clean start that its words did not name | the format's lines on a 🧪; the checker makes the changes in order, by the words alone, in one running copy |
| (5) A check stayed green when the wrong item changed, when all did, when a switch worked one way; a lesson broke its own rule two lines below it. This skill's example gave back `None` unseen | what a check's data must differ in; the builder bends the code as well as deleting it, the checker repeats it and looks for exceptions in the lesson's own files |
| (5) The lesson built by hand what the library ships, left its guide's way without a word, or taught a protection and not where it stops; the mistake that nothing refuses was missing from the traps | the builder looks up the subject too, and makes the learner's mistakes on purpose |
| (5) Headings stood on words nobody had explained; one word meant two things, one value stood in two places | unknown words above their first use; one word for one thing, settled before the build; a value written once |
| (5) A departure from the brief went unreported, a known flaw sat in a "later" list, a reader's proposed fix held only in the setting it was tried in | departures and doubts apart; each finding returns with its end and what was seen |
| (4) A trap did not say that only the type checker shows it, or said too early that no test sees it | a trap names what shows it and what stays green; an assertion is tried at each level first |
| (5) Each lesson passed the size planned for it, and each fix added lines | room for fixes; a whole step leaves, not half a comment |
| (5) The same kinds came back lesson after lesson; three finished lessons lay undelivered because the last one's readers were lost | kinds go into `course.md` before the next build; each lesson is delivered when its own check ends |
| (2) Agents side by side wrote over each other's probes, and one ended browsers by name | a folder of its own for each agent; processes ended by PID |

## Left out, and why

- **A research stage, a course plan, audits of the plan:** most of the first plan was redrawn after the
  learner saw code.
- **A choice of forms at the start:** one more question before any value.
- **Three review passes a lesson:** one reader with three duties. In the five later lessons, read by three
  separate passes, defects of use and wrong answers that passed the exercise lay outside the two duties
  written here before. Whether one reader finds them all is not measured; a second comes back when a checker
  did all three duties and such a defect still reached the learner.
- **A workflow script:** each lesson is a builder, then a checker, which plain agent calls run.
- **A skeleton file:** the example is one.

## Changing the skill

- **A remedy is an act, not an aim.** One builder was told seven earlier kinds. Those that named a thing to
  look at were avoided; "each behaviour is seen by a test" still left six unseen, and "a wrong answer fails"
  let the likeliest pass. So: delete each line in turn, try this list.
- A new defect gets a check if a script can see it, else a line in the matching reference. Add its row here.
- `python3 scripts/selftest.py` passes before the change lands. A new check comes with a planted defect
  there.
- The builder runs at medium effort: the pilot's did, and its changes were all right; the one builder at
  high effort still missed the kinds above. Raise it when checkers keep finding its 🔬 sentences false.
- The example names the Python it was written on, and the self-test tells it for the one that runs. After a
  change to it, a `lesson-checker` judges it into its `.verdicts`: the new ids, all of them when the code
  changed. The self-test refuses it before.
