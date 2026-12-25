# Lessons: why the format and the checks are so

Read before changing the skill. A change that removes a rule should say which defect it lets back in.

The form was shaped on one learner and one user-interface library, in one session. He asked for the next lesson,
for several ahead and for this skill, so the form was accepted; nothing measured whether he learned. The
exercise and the guess before the answer were not part of that session: they come from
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

## Left out, and why

- **A research stage, a course plan, audits of the plan:** most of the first plan was redrawn after the
  learner saw code.
- **A choice of forms at the start:** one more question before any value.
- **Three review passes a lesson:** one reader with two duties covers what the three found.
- **A workflow script:** each lesson is a builder, then a checker, which plain agent calls run.
- **A skeleton file:** the example is one.

## Changing the skill

- A new defect gets a check if a script can see it, else a line in the matching reference. Add its row here.
- `python3 scripts/selftest.py` passes before the change lands. A new check comes with a planted defect
  there.
- The builder runs at medium effort since the one measured builder did, and its changes were all right.
  Raise it when checkers keep finding its 🔬 sentences false.
- The example names the Python it was written on, and the self-test tells it for the one that runs. After a
  change to it, a `lesson-checker` judges the new ids into its `.verdicts`; the self-test refuses it before.
