---
name: lab
description: "Build a change with the owner in the loop: micro on a branch alone, macro with a lab.md in docs/tickets/"
argument-hint: "[<lab>] [init <topic> | step <goal> | implement [L<n>] | run L<n> | research <q> | review [L<n> | all] [design] | close [L<n>] | <your move>]"
disable-model-invocation: true
---

Run the move in `$ARGUMENTS` here, in the main session. The owner leads: the intent, the shape,
the decisions, the order of moves, a stop at any time in any words. You keep the rails; only the
owner's explicit word lifts one, for one step. "The check" below is `bash scripts/check.sh`.

## The rails

1. **The owner's edits first.** Before you write anything, read `git status --short`. At the
   session's first move, ask whose the changes are; later, a change this session did not make is
   the owner's. Commit the owner's as an `OWNER` round of the step they touch.
2. **No by default.** A proposal to add something says what the stack loses without it: no
   setting that repeats the tool's or LazyVim's default, no alias, keybind, plugin or guard that
   the intent or a `Later` item the owner picked does not name. When a review finds an edge case
   in config this branch wrote, first try deleting its cause.
3. **Stop.** `[!]`, or a phrase such as "too much", "hack?", "do we need this?", stops the whole
   move; then show by a run what goes: delete the candidate, run, show what broke. Stop yourself
   on something not asked for, the same thing fixed twice, or a check weakened; after two failed
   fixes, go back to the intent. Each stop is a line `[N:ai] Stop (<signal>): <what went>` in the
   step's Notes.
4. **Red, then green.** A behaviour is first seen failing: a validator of the check turned red by
   the break it is meant to catch, a probe command that fails before the piece and passes after,
   or a keypress with the result to expect, which the owner presses. An agent never claims a
   keypress it could not make.
5. **Small, honest commits.** A piece is what the owner reads at one sitting, about 100 changed
   lines; a step past ~400 splits (whole-file deletions apart). Each unit commits once the check
   is green and the owner said so (`.claude/rules/workflow/commit-scope.md`). A commit the owner
   has seen is never amended or squashed: revert it while it is the branch's last, else fix
   forward. The owner's "don't commit" holds until their next "commit", which covers only what
   exists then.
6. **Facts are yours, decisions the owner's.** Answer a question from the config, the installed
   tool (`rex keymap`, `:h`, a plugin's source under `~/.local/share/nvim/lazy/`) and its upstream
   docs, or hand it to a `researcher`; ask the owner only to decide. A claim carries its
   `path:line` or its run, else says "I assume". A key no upstream doc names is never written.
7. **Done is visible:** a command, a keypress or a link the owner can repeat, the check green,
   and the step's review settled.
8. **On the owner's word.** Each move starts on it; a push, a PR and a merge wait for it.

## Passes and `Later`

A feature runs in three passes, each on the owner's word: **minimal**, the whole feature in its
smallest form, played end to end from steps the owner can repeat; **right**, its design adjusted
to what the play showed; **hard**, the items of `Later` the owner picks. `Later` is the open list
of edge cases, other machines, open questions and polish: whoever notices one writes it there at
once with its `path:line`. Never deferred: a secret in a committed file, a keybinding collision
across the layers, a config that no longer loads. Before the PR, each item is done, moved to the
roadmap, or dropped on the owner's word.

## Micro or macro

When no lab holds the change, size it once and say which in one line; the owner's word overrides:

- **Micro** fits one session: at most ~400 changed lines; no new tool, plugin or Homebrew entry,
  and no key that moves between layers; every choice in it already settled by the owner's words
  or the config. No ticket folder: once `git status --short` is empty, cut `<type>/<slug>` from
  `main`, say the plan in at most five lines (the pieces, each one's red and visible check) and
  wait for the go. Then build the pieces through to the end, here or handed to an `implementer`
  as `run` does; the owner's request stands for Intent and Shape and is quoted in the first
  commit's body. Then `review all`, and show the diff's stat and the review; the PR carries the
  open `Later` lines. A subject carries the tool as its scope and, past the first pass, opens with
  its source alone (`(REVIEW) Drop the default font size`).
- **Macro** is everything else: `init`. A micro that breaks a condition midway stops, says which,
  and becomes macro on its branch, its commits so far standing as `L1`.

## Every move

1. **Pick the lab:** a first word that is a slug picks `docs/tickets/*_<slug>/lab.md`; else the
   lab of the current branch `<type>/<slug>`. When `git worktree list` shows that branch in
   another tree, `cd` into that path first. With no lab, and a change asked rather than a move,
   size it.
2. **Rail 1.**
3. **Read** `lab.md` whole at the session's first move and after a compaction; later, the step's
   section and the diff of each `OWNER` round rail 1 made.
4. **Markers in config:**
   `git grep -nE '\[(Q|A|R|DO|D|!)\]' -- ':!docs/tickets' ':!.claude/skills/lab'`; move each
   into its step's Notes with its `path:line`, and delete the comment.
5. **Before a Shape or a design** this move drafts, settles or builds on, read
   [stops.md](stops.md) whole and ask its questions aloud; one that fails becomes a `[Q:ai]`.
   Search `docs/knowledge/decisions.md` for a decision the change reverses,
   and name it to the owner, with what the reversal costs, before the config is shown.
6. **The move**, below. After each write to `lab.md`, one chat line says what it wrote.

## The file

`docs/tickets/<YYYY-MM-DD-HHmm>_<slug>/lab.md`, from `docs/tickets/_template/lab.md`. The owner
writes the Intent, each Shape and each `[D]`, in any language; you never rewrite an owner's line.
The Map is the only place for a step's status. A closed step keeps only its Output; the rest
stays in git, each round named by its id, never by a hash. Markers: the owner's `[Q]` question,
`[A]` answer, `[R]` research, `[DO]` task, `[D]` decision, `[!]` stop; yours end in `:ai`:
`[Q:ai]`, `[A:ai]`, `[D:ai]` (a proposal until the owner makes it `[D]`), `[N:ai]` (a note).

## Moves

- **`init <topic> [worktree]`:** the slug is the topic in kebab case, the type (`feat`, `fix`,
  `refactor`, `chore`, `docs`) the kind of change. Cut `<type>/<slug>` from `main` once
  `git status --short` is empty; with `worktree`,
  `git worktree add -b <type>/<slug> .claude/worktrees/<slug> main`, and `cd` into it for the
  rest of the session. A roadmap entry of the slug seeds the Intent: a `researcher` re-checks its
  dated facts, and its status becomes a link to the folder. Write `lab.md`, commit it as
  `L0.1 Start the lab`, and ask for the Intent. While the Intent leaves the first step's goal
  open, grill with `mattpocock-skills:grilling` until each Map row has a goal the owner can see.
- **`step <goal>`:** ask "can you write the config now?": no makes a `learn` step, yes a `build`
  step; in a mixed goal the unknown parts come first. Its pass is `minimal` until the whole
  feature has been played. For a tool or plugin new to the stack, run its documented example as
  is, write how into the step's Reference, and propose a budget of reference + N lines; an
  overrun stops and asks. A bug's step starts from one command or keypress that shows it failing,
  found by phases 1 and 2 of `mattpocock-skills:diagnosing-bugs`; that is its visible check.
- **Your move, or none:** a phrase is the marker it would be. With none, answer each open marker,
  in this order: `[!]` by rail 3; `[Q]` as an `[A:ai]` now, or as an `[R]` saying why it needs a
  run or wide reading; `[DO]` as `implement` does; `[D]` as its line in Knowledge, in the commit
  that settles it; `[R]` as `research` does.
- **`research <q>`:** `[R] <q>` in the step's Notes, and a `researcher` in the background on
  `opus high`, given the question without the owner's guess and the paths it concerns. Each
  answer lands as an `[A:ai]` with its sources.
- **`implement [L<n>]`:** the step named, else the Map's step in progress. It needs the owner's
  Shape; without one, ask, or draft it on a `[DO]`. A learn step's draft lives in its own
  worktree (`git worktree add -b wt/<name> .claude/worktrees/<name> HEAD`) and never reaches the
  ticket branch; only its answer and proof come back, a command or a snippet of at most 20 lines.
  A build step goes one piece at a time: its red (rail 4), its config, its rounds, a `Later` line
  for each issue it leaves; show the diff and wait for the word.
- **`run L<n>`:** a build step whose Shape the owner has settled goes to an `implementer`, on
  `opus medium` (`opus high` for a new tool or plugin), given the folder, the step id and its
  first round's id. First tell the owner in a few lines what the step will produce: each file it
  changes, and how. A report that starts with `BLOCKED:` goes to the owner as a question. After
  any other, the check is green and the tree holds only the reported change, else hand it back.
  Present the report, its keypresses for the owner to try and its proposed message, and commit
  the round on the owner's word (rail 5): a review reads committed rounds. Then `review`, its
  fixes handed to the same `implementer` as one fix pass, each committed the same way; then
  propose the Output.
- **`review [L<n> | all] [design]`:** as **Review** says.
- **`close [L<n>]`:** a build step closes once its visible check ran and its review is settled.
  Propose its Output, and for each stop whose fix the owner accepted, its before → after pair for
  [stops.md](stops.md). On the owner's yes, collapse the step to its heading and Output, set its
  Map row `done`, add its accepted lines to Knowledge and the pairs to `stops.md`, and commit it as
  the step's next round. A learn step's worktree then goes: `git worktree remove --force`,
  `git branch -D wt/<name>`. The whole lab, once every step is `done`: run every Map row's
  visible check and show the output, `review all`, propose what of Knowledge moves to
  `docs/knowledge/` (terms to the glossary, a binding rule to a decision), ask each open `Later`
  item's fate, mark the slug's roadmap row done with a link to the folder, propose the lessons,
  and commit as the next `L0` round.

Each spawn names its model and effort; choose `fable` instead where a wrong answer would pass
every later check, and say so.

## Review

One round per step or branch, in fresh contexts; no pass runs again unless the owner asks.

1. Rail 1; commit your own open piece on the owner's word; the check green.
2. **The range** is `git diff <base> <end>`: for `L<n>`, from the parent of the step's oldest
   round to its newest, both found by the subject search of **Rounds**; for `all` and a micro
   change, from the Base `lab.md` names, else `git merge-base main HEAD`, to `HEAD`.
3. **A `reviewer` per pass, in parallel**, each brief naming its pass, the range, its sources, the
   word limit of 400 and the findings already rejected on this range, and nothing else. A range
   of docs alone gets Intent and Rules.
   - **Intent**, on `opus high`: the step's goal, Shape and Knowledge (for `all`, the Intent, the
     Map and Knowledge; for a micro change, the owner's request quoted), the range's files;
   - **Hunt**, on `opus high`: the range's files and what reads them (the installer, the check,
     another layer's keymap), for a key that collides, a setting that does not load, a path that
     breaks on a fresh machine;
   - **Rules**, on `sonnet medium`: the rules whose `paths:` match the range's files, the
     always-loaded ones, and the `CLAUDE.md` of each touched folder; on an instruction file, also
     `mattpocock-skills:writing-for-agents`;
   - **Design**, only given `design`, on `opus high`: the range's files, [stops.md](stops.md) and
     the decisions in `docs/knowledge/` that bind them.
4. **Decide** on each finding as its report states it:
   - it breaks the intent, or is of a kind never deferred: fix it, its red first; a check that
     stays green on its scenario refutes it, so drop it and say so, quoting the run;
   - a rule finding marked `hard`: fix it; marked `judgement`: a `Later` line, or rejected;
   - its fix changes the shape (a key, a file's owner, a layer), and every Design candidate: a
     `[D:ai]` in Notes with its `path:line`, its scenario and what the stack loses without it;
   - the stack works without it: a `Later` line; any other: rejected, with one reason.

   Each fix is its own `REVIEW` round, rail 2 first.
5. **Report:** the `REVIEW` rounds; each `[D:ai]` as one block (what is wrong, what it leads to,
   the options with their cost, your recommendation, the question); the rejected findings.

## Rounds

- **The id** opens the subject: `L<step>.<round>` (`L2.3 Bind the split to cmd+d`); `L0` is the
  lab itself, its start and its close. Past the first pass a source follows: `(OWNER)` the
  owner's word or edit, `(REVIEW)` a review's finding. A fix's body opens
  `Fixes L<n>.<r>: <what was wrong>`; a revert's subject names each round it reverts.
- **A step's rounds**, by subject, since the Base `lab.md` names, else `main`:
  `git log -E --grep='^[^ ]+ [a-z]+\(<slug>\): (L[0-9]+\+)*L2(\+L[0-9]+)*[. ]' <Base>..HEAD`
  finds `L2.1` and `L1+L2`, not `L21`; `\S` would match nothing in macOS git's `-E`.

## Lessons

A lesson is a mistake that recurred in this lab (a stop, a `REVIEW` round, a rejected finding).
A config one becomes a pair in [stops.md](stops.md); a toolkit one proposes a check, or a line
that replaces one it names. Apply each on the owner's OK.
