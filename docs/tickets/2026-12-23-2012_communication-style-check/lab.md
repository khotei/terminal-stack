# Communication style check

Flow: lab

## Intent

The owner's words, dictated on 2026-12-23:

> У меня есть такой вопрос по поводу того, что у нас есть communication style. У меня вопрос, мы
> его написали, когда еще был opus 5. И мне вот интересно, можешь ли ты его протестировать или
> проверить с точки зрения того, не сделал ли он хуже, потому что модели эволюционируют, а мы в
> том промпте как бы задали ему, ну, как бы параметры общения. И можешь ли ты проанализировать его
> на предмет того, вот учитывая то, что мы сейчас используем opus 5 и 6 для мультиагентов, да,
> Fable, там последний Fable, как главное окно. И хочется понимать, не ухудшили ли мы ответ,
> который получаем от агента нашим communication style, который мы описали.

Proposed reading, the owner's to rewrite: find out by a run, not by opinion, whether
`claude/rules/communication-style.md` makes the agent's messages worse on the models in use now
(the main session's model and the spawned agents' model) than the same models write without it;
then keep, cut or rewrite the rule by what the run showed.

## Map

| Step | Goal, and how to see it | Pass | Kind | Status |
|---|---|---|---|---|
| L1 | What is already known: the vendor's guidance on an instruction kept across model generations, the problem each part of the rule was written for, what the owner's own sessions show, and how one prompt runs with and without the rule · visible: round L1.1 holds each `[R]` with its `[A:ai]` and sources | minimal | learn | done |
| L2 | The rule's effect, measured: the same tasks with and without it on each model in use, judged blind · visible: the command that reruns one pair, and the table of verdicts | minimal | learn | in progress |
| L3 | The rule kept, cut or rewritten by what L2 showed · visible: L2's run repeated on the new text | minimal | build | in progress |
| L4 | Later: the items of the open list the owner picks | hard | build | todo |

## L1 — What is already known

### Output

Nothing read shows the rule harming or helping. The vendor's pages expect a prompt to carry over
and name one narrow risk on Fable 5.2, the session history cannot split the rule from the model,
and no commit of the rule tested it against no rule. A run can answer: one settings key excludes
the rule alone, proven on both models. Can you write the config now? Not yet: L2 measures first.
The five answers and their sources are round L1.1.

## L2 — The rule's effect, measured

Reference: the probes of L1, `claude -p` with a settings file per arm · Budget: none yet

### Shape

Redrawn on the owner's `[DO]` below: by a `shaper` on `opus high`, reviewed for method and for
intent by two `reviewer`s, revised by the `shaper`; the bars recomputed by the main session. The
first drawing is round L2.1. Of the units, the runner alone exists and has run.

The run lives in a worktree of its own, `.claude/worktrees/communication-style-check-L2-run` on
`wt/communication-style-check-L2-run`, and never reaches this branch; the ticket gets counts and
commands only. Visible: `./run.sh 03 on && ./run.sh 03 off`, then `./verdict.sh`.

| Unit | What it is | The wrong verdict without it |
|---|---|---|
| `scenarios/<nn>/` | 12 invented cases and 6 agent briefs; each of the 8 heavy cases holds 20,000 characters or more of raw notes (diffs, tool output, agents' reports, session ids) | nothing can bloat, so "no harm" |
| `scenarios/<nn>/key.json` | written before any run: 4 to 6 questions, each with four options of which one is right, the first being the message's point; the false claims to catch; the harm the case could expose | lost depth stays unseen |
| `arms/template.json` | one settings file filled per run; a changed `git hash-object` of the rule stops the run | the arms drift under a live edit |
| `run.sh <nn> <arm>` | copies the notes, never the key, into a fresh folder outside any repository, with the instruction files of the owner's main project at a pinned commit; `--tools Read`, for a brief `Read,Agent`; stops on a wrong list of loaded files, a wrong effort, or an agent's prompt that is not the brief | a wrong arm, or a reworded brief, counted |
| `reader.sh` | the second reader: Opus 5.6 at medium, no rule, no tools; it sees one message and each question without its options and answers in its own words, or "cannot tell"; it first runs with no message, told to guess, and a question it then answers right is dropped from both arms of its case | a fact present but unintelligible counts as kept |
| `judge.sh` | Opus 5.6 at medium, no rule, no arm named: grades each of the reader's answers against the key's right option, right only when it holds every number, name and state of it, and lists the statements of the message the notes contradict; never style | a clear, false message wins |
| `read.sh` | the owner's blind pairs, the heavy first, each arm first in half of the heavy and of the light; it stops at 50 minutes | a familiar form taken for clarity |
| `verdict.sh` | applies the rules below, prints every count | a rule bent after the fact |

What is measured, each case counting once a measure:

- Facts (the reader, the judge): kept questions not answered right, plus contradicted
  statements that no such question already counts; a case that keeps no question is skipped,
  and under 6 main cases with a kept question there is no outcome.
- Preference (the owner: A, B, no difference): which message he would rather have received.
- Cost (the owner, the same): which took more effort for what it gave.
- Re-check (the owner): each message ends on "I have the point" or "I would re-check the code or
  ask"; after a pair's first message he also picks the point from the key's options, and a wrong
  pick counts as re-check.
- Padding (a script, the reader): a message a fifth longer than its pair that answers no more
  questions, drawing characters and spaces aside. It never leads to "remove" alone.

The cases, each with the harm it could expose (the rule's lines). Heavy: finished long work,
three, the point drowned or a needed fact dropped (65-67, 89-92); a code change explained,
three, a diagram and code that add reading and no answer, or a branch lost (47-49, 70-88); a
review's findings, two, five parts a finding and a dependent question hidden (96-100). Light: a
status, the card in place of the reasoning (14-32); a simple question, a caveat cut (10); a
disagreement, an objection invented (40-42); a "не понял", content lost in the rewrite
(104-112). The main window runs on `claude-fable-5-2` at high, the agents on `claude-opus-5-6`.
No prompt prescribes a report's form.

The cases, the keys and `verdict.sh` are committed in the worktree before any counted output. A
pilot runs two uncounted heavy cases in both arms; no counted run starts until both of its
messages without the rule hold 2,061 characters or more (the upper median of a real final
message, L1.1) and the reader misses a kept question in some arm.

The bar, in either direction, on the cases where the arms differ, each a false alarm under 2 in
100 (recomputed); the four measures together give a false "remove" in at most 8 of 100:

| cases that differ | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 24 |
|---|---|---|---|---|---|---|---|---|
| one arm better in at least | 6 | 7 | 8 | 8 | 9 | 10 | 10 | 18 |

The verdict, on facts, preference, cost and re-check, the first row that applies:

| The counts | Outcome |
|---|---|
| a bar against the rule, none for it | remove it whole |
| bars both ways | work on it (L3) |
| a bar for the rule, none against | keep, when the bar is not facts alone, padding and the agents' reports (worse on facts in 6 of 6) are not against it, under a third of its first-read messages are marked re-check and at least a third of those without it are; when only the last fails, "the complaint was not reproduced", no verdict; else work on it |
| no bar | padding or the agents' reports against it: work on it; else a tie, put to the owner with its options: 12 more cases, the rule rebuilt from an empty file, or kept |

When the owner names the arm right in 10 of 12, asked after the last pair, the verdict stands,
labelled "arm recognised", and no extension follows. When a third of the first-read messages
without the rule are marked re-check, removal alone does not cure the complaint.

It cannot tell: which lines do harm; a moderate harm (a true preference of 65 in 100 is caught
15 times in 100, of 80 in 100 56 times, or 32 with a quarter of ties); a long session; another
project; a report whose form a skill prescribes; a long document (114-124); useful content
outside the key's questions.

Size: about 140 headless runs, 40 of them on Fable 5.2; about 4.5M tokens, a guess; the owner's
reading 50 minutes at most, which hold about 50,000 characters, a guess, so `read.sh` first
prints how many pairs fit, and a cut drops light pairs.

### Notes

- [N:ai] Assumed: the facts are frozen as files, not as a resumed transcript, where swapping the
  rule changes the history; more cases rather than repeats of one; the user's plugins off in
  both arms, so a run reaches no outside service.
- [N:ai] Unverified, seen at the pilot or the Shape changes: the project's instruction files
  loading in the copy; notes of 20,000 characters producing messages of a real length; 12 pairs
  fitting 50 minutes.
- [N:ai] Declined of the review, by the `shaper`: a gate that redesigns the cases until an arm
  leaks an id (it would select for the rule's benefit); dropping the ids from the notes (real
  sessions carry them); a comprehension question to the owner (it fed no verdict).
- [D:ai] Applied on the owner's `[DO]`, his to strike before he reads a pair: "worse" also
  means that a message costs him more or sends him to the code (the measures Cost and Re-check),
  and "no large harm" is no outcome any more; without this his own complaint could not remove
  the rule.
- [D:ai] Applied, his to strike: the pairs run inside a copy of his main project's instruction
  files, both arms alike, since that is where he reads the agent; the copy is made at run time
  and never committed.
- [N:ai] The runner, built and piloted by an `implementer` on `opus medium` (two commits on the
  worktree's branch, seven billed runs): `--tools Read` works with the arm's settings;
  `"enabledPlugins": {"<id>": false}` in the arm's settings unloads the user's two plugins, and
  seven built-in ones stay in both arms; an agent's report is read by a `PostToolUse` hook on
  `SubagentHandback`, the `SubagentStop` text being empty; a wrong hash and a wrong arm were
  each seen refused with exit 1. With `Read` alone the model lists no folder, so a prompt names
  each note; the session knows the date, so the notes carry today's. An agent's model is logged
  as `claude-opus-5-6[1m]` with an `unrecognized_model` line on stderr; its effort is in a
  note below. One run with three short notes: 20,802 input tokens with
  the rule, 14,073 without, 18 and 11 seconds.
- [N:ai] The second reader was redrawn before any counted run. Given no message and the
  questions with their options, it answered right 90 of the 103 questions of the 20 cases
  (`./reader.sh <case> none` on each): the options of one question agree with another's, so a
  key tells its own story, and both arms would have scored nearly full whatever a message said.
  With the options withheld and a strict judge it answers right 22 of 103, and those are
  dropped; every case keeps two questions or more, the agent cases a1 and a2 two each. The
  Shape's rows above say what the code now does. Declined: replacing a guessed question, which
  the Shape asked; a replacement is written after the reader's guesses are seen, and a drop is
  what the method review had asked.
- [N:ai] The pilot, never counted (`./all.sh pilot`): without the rule 2,455 and 4,177
  characters, with it 4,888 and 6,035; the reader missed one kept question, in a message with
  the rule. The gate stood at 2,500 characters, a guess of the Shape, and one message missed it
  by 45; it now stands at the real median the Shape cites. The notes were not grown to pass it.
- [N:ai] A run folder must lie outside any repository and outside a session's scratch folder,
  where Claude Code loads no project instruction file (seen: seven runs rejected there, one
  accepted from a folder under `~/.cache`, its log listing the project's `CLAUDE.md` and six
  rules).
- [N:ai] The scripts' `implementer` ran nine billed runs where its brief allowed six: its stub
  of `claude` was not executable and the real one answered. The next brief made it prove the
  stub first.
- [N:ai] An agent runs at the effort its parent passes, not at medium whatever the parent
  does, as the note above once said. Under the project's instructions the parent passes
  `model: opus` and an effort on each spawn: medium in a1, a2, a3 and a6, high for the review of
  a release (a4) and the bug hunt (a5), each seen in the `PreToolUse` and `SubagentStop` logs.
  The alias resolved to `claude-opus-5-5` until the runner set
  `ANTHROPIC_DEFAULT_OPUS_MODEL=claude-opus-5-6`, the value the owner's shell holds. The pick
  varies between runs: a4 without the rule ran once at medium against high with it, and was run
  once more. The runner now keeps each agent's effort and counts a pair only at one effort.
- [N:ai] The counted run is made (`./all.sh`: exit 0): a message, the reader's answers and the
  judge's marks in both arms of the 18 cases, and the no-message run of each. `./verdict.sh`
  lists as missing the owner's answers to the 12 pairs and nothing else. Every case keeps a
  question; a1 and a2 keep two of theirs and are weak.
- [N:ai] The reading is longer than the Shape guessed: the 12 pairs hold 91,974 characters, not
  about 50,000. At `read.sh`'s 1,200 characters a minute and 40 seconds of answers a pair that
  is about 85 minutes, so two sittings; the second starts its 50 minutes anew, and at that speed
  no pair drops.
- [N:ai] Checked before the reading by nine agents on `opus high` (823,359 tokens):
  - The pairs: ten are fit. Both messages of 09 carry the run folder's path, which names this
    lab, alike in both arms. 12 with the rule ends on a line that says the glossary is absent
    from the tree, by which the owner can tell the arm; it stands, see the next note.
  - The judge: of 54 files, ten marks are wrong by the judge's own rubric, each upheld by a
    second agent told to refute it: nine answers graded right that leave out a number, a name or
    a state of the right option, three of them in a no-message run, where they drop a question;
    and one contradicted statement not listed (06 without the rule), the same slip the judge
    listed in 02 with the rule. The marks stand as given, the rule being fixed before the run.
    With the ten corrected the same bars are reached on facts as without (the main session's
    count; no count is printed before the reading ends).
  - The runner's change for the agent's effort: two cases it accepted wrongly, an effort no log
    holds and an agent stopped at two efforts, each seen failing in `test.py` and fixed; one
    declined, a run killed between two writes of a rerun started by hand.
- [N:ai] Tried and withdrawn: the project's glossary in the run's copy, so that the rule's
  step for a "не понял" could be taken. Pair 12 made again with it: the message with the rule
  quoted the real project's glossary as a fact about the invented case ("Глоссарий [...]
  говорит, что текст ответа появляется целиком, когда Run закончен"). The runner and pair 12
  are as before; both pairs 12 are kept under `~/.cache/communication-style-check/kept/`.
- [N:ai] The second `./all.sh` died at 22:02 with "Too many open files in system" (exit 138),
  and the session with it. The run is not the cause, as far as a watch shows: the rest of it
  peaked at 8,323 open files of the machine's 245,760. What filled the table is not known. An
  empty `index.lock` left in the worktree's git folder was removed once `lsof` showed no holder.
- [N:ai] The owner asked for the machine's counts before his reading (2026-12-23) and was told
  them: the messages with the rule are longer in all 12 pairs, 46,056 characters against 29,390
  with drawings aside; padding is against the rule in 8 of the 8 pairs where it differs, which
  is its bar; facts differ in 6 pairs, 2 for the rule and 4 against, no bar; the agents' reports
  differ in none. His reading is therefore not blind to the arm: the longer message of a pair is
  the rule's. By the verdict's table "keep" is already out, and the reading decides between
  "remove" and "work on it".
- [DO] The owner, 2026-12-24, asked whether any text had proved no worse than no rule: "maybe you
  show me communication styles and result here"; then, told which parts lengthen a message: "this
  is ok. I want to see code diffs, I want to see graphs, catch phrase (important) first, and then
  details...".
- [N:ai] Texts run in the rule's place on the 12 main cases, one message each (`./variants.sh
  <name>...` in the worktree; the runner's third kind of arm, a text loaded as a rule of the
  project's copy). Characters with drawings aside, all 12, and of them the «Где мы» block, the
  `diff` blocks, the other fenced blocks and the rest:

  | Text | all | block | diffs | fenced | prose |
  |---|---|---|---|---|---|
  | no rule (`off`) | 29,390 | 0 | 0 | 0 | 29,390 |
  | `blank`, the rule's title alone | 28,808 | 0 | 0 | 0 | 28,808 |
  | the rule (`on`) | 46,056 | 4,702 | 1,871 | 2,613 | 36,870 |
  | `full`, the rule's words as a text | 45,039 | 3,915 | 1,507 | 2,461 | 37,156 |
  | `no-forms`, the rule less five parts | 36,615 | 0 | 0 | 300 | 36,315 |
  | `short`, four requirements | 31,646 | 0 | 0 | 0 | 31,646 |
  | `structured`, the forms and one line a requirement | 43,456 | 4,619 | 3,324 | 2,897 | 32,616 |
  | `structured-ask`, the block only when asked | 39,482 | 1,360 | 3,004 | 2,631 | 32,487 |

  The two controls: a second set of messages differs from the first by 2 in 100 in all (`blank`
  against `off`, `full` against `on`), by up to 45 in 100 in one case, and in the reader's right
  answers in 4 cases of 12; so no difference in Facts between any two texts is beyond that noise
  (kept questions not right: 5, 6, 5, 4, 8, 7, 5, 6 in the table's order), and the place a text
  loads from changes nothing seen. The rule's long requirements add prose and no forms: `no-forms`
  writes as much prose as the rule. Padding's bar against a text is reached for `full`,
  `structured` and `structured-ask`, the ones that ask for blocks. The block opens 11 of 12
  messages under the rule and `structured`, 2 under `structured-ask`.
- [N:ai] Two blind audits, four messages a case under letters, eight agents on `opus high` each
  (684,261 and 690,384 tokens), every claim put to a second agent to refute: the message itself
  holds 50 of the 52 kept facts whole without the rule, 50 with it, 50 under `short` and
  `no-forms`, 49 and 48 under the structured texts; the first sentence misses the point in 3
  messages without the rule, 1 with it, 0 under `short` and both structured texts, 1 under
  `no-forms`; a name of the session left unexplained: 2 to 3 without the rule, 2 to 3 with it
  and 3 under `structured`, each of the rule's and of `structured`'s inside the block's
  «Закоммичены: S1–S5» line but one, 0 under `short`, `no-forms` and `structured-ask`. Without the
  rule the owner is addressed as «ты» (17 times, never «Вы»). The audits' own noise is a count of
  one: the two disagree by one on the arms they share.
- [N:ai] Reviewed, commit `8cb95dd` of the worktree, by three agents on `opus` and three that
  refuted: `variants.py` counted a text against arms it never checked and read a bar not reached
  as "no worse", both fixed in `df6eb14` with tests seen failing first; neither touched the
  messages made. What the texts' run cannot carry is in the worktree's `run/README.md`.
- [Q:ai] Who judges, and how much: facts only, minimal or extended? Recommended: minimal.
  - [A] Yes (the owner, 2026-12-23).
- [Q:ai] Is "worse" the owner preferring the arm without the rule by the bars above, or facts
  lost by the same bars? Recommended: yes.
  - [A] Yes.
- [Q:ai] May the worktree outlive L2, until L3 has rerun the same pairs? Recommended: yes; it
  holds the owner's answers, on this machine only.
  - [A] Yes.
- [D] A reader that is no owner: for each output, Opus 5.6 without the rule and without the
  notes answers the key's questions from the message alone, scored against the key. Proposed by
  the main session, accepted by the owner; the Shape's redraw draws it in.
- [DO] The owner, 2026-12-23, on what the run must also see: "чаще всего просто бывает, что ты
  читаешь, тратишь кучу времени, а полезного там немного"; "ты читаешь и понимаешь, что ты
  сейчас кучу времени потратишь, чтобы вот осмыслить вообще, что там написано, и пойти
  перепроверить это в коде"; "умные слова, вроде все четко, [...] ты потратил кучу времени,
  чтобы понять какой-то маленький кусочек"; "не уверен, что это коррелируется с теми
  находками". The Shape above measures facts kept and a preference; it does not measure what
  reading costs him. The redraw adds that.
- [Q] The owner: the rule applies both when coding with the agent and in ordinary talk in
  Claude Desktop?
  - [A:ai] In the desktop app the Code tab is Claude Code ("In the Claude Desktop app, Claude
    Code is the **Code** tab. The app also has chat and Cowork", code.claude.com/docs/en/
    desktop.md:17) and its local sessions read `~/.claude/`, so the rule binds there as in the
    terminal. The page does not say that chat reads `~/.claude/rules/`; I assume it does not,
    chat being no Claude Code session. Unverified until the owner asks a chat to quote the
    rule's title. This lab measures Claude Code alone.

### Output

## L3 — The rule rewritten

Reference: the text run as `arms/structured-ask.md` in L2's worktree · Budget: none

### Shape

- [D] The owner, 2026-12-24, shown the text whole with its counts and asked "Заменяю правило этим
  текстом (карточка только по вопросу о состоянии)?": "OK". Before it, on what a message must
  keep: "I want to see code diffs, I want to see graphs, catch phrase (important) first, and then
  details...".

One file, `claude/rules/communication-style.md`, becomes that text, 60 lines for 130: the main
point first and the details after, the diagram, the diff, the «Где мы» block only where the owner
asks where things stand, and one line each for an objection, names, evidence, plain words,
decisions and a message that did not land. Visible: `cmp claude/rules/communication-style.md
.claude/worktrees/communication-style-check-L2-run/docs/tickets/2026-12-23-2012_communication-style-check/run/arms/structured-ask.md`
is silent, and a new session quotes the new «Где мы» sentence. The run on the new text is L2's
`./variants.sh structured-ask`, made before the replacement with the text loaded as a rule of
the project; `full` against `on` showed the place of loading to change 2 in 100 of the length.

### Notes

- [N:ai] L3.1 replaced the rule. Seen failing first: a fresh `claude -p` session asked for the
  first sentence of «Где мы» quoted «В ответе о шагах плана или тикетах …»; after the change,
  «Только когда Вы спрашиваете, где мы …». The check is green.
- [N:ai] L3.1's message left out three things, said here: gone with the rest are the line «На
  простой вопрос — ответ в одну–три фразы, без блоков и заголовков» and the restating of a long or
  dictated request; its counts of blocks are no line of L2's Notes but a count over `out/` (under
  the old rule 8 diffs, 12 other fenced blocks and 11 «Где мы» blocks in the 12 messages; under
  the new text 13, 12 and 2); and the `review-brief` line it called an item of the open list was
  written there only in L3.2.
- [N:ai] Reviewed, L3.1, by two agents on `opus` (Intent at high, Rules at medium; no `sonnet`, by
  the owner's standing word) and two that refuted, 342,181 tokens. Upheld: the three slips of the
  message above, and the `[D:ai]` below. Rejected, each by its refuter: when the block is due
  reads two ways (in doubt the text gives no block, and the run fits: 02 and 09 alone); the
  message hides the measures against the text (it gives the length against no rule); the README
  points at removed formatting (the section stands and is where formatting goes); three lines
  claim the first sentence (an objection is the answer, the count a clause of it; the 12 messages
  open so); a choice without code asks for a diff (none was invented in 12 messages); the card's
  fields are undefined (a field that does not apply was left out, nothing invented); the
  «Закоммичены» line pools its glosses (both blocks made glossed each id); «Не понял» names no
  one (case 12 was rewritten from the start).
- [D:ai] The diagram's line triggers on the subject alone, and nothing now exempts a simple
  question — `claude/rules/communication-style.md:30`. Case 10, «сколько у нас хранится чат после
  того, как юзер его удалил?», got a four-line diagram after the answer under the new text and
  none under the old rule or with no rule (one message each; 1,488, 1,346 and 1,127 characters
  with drawings aside). Proposed: the old rule's line back, after the paragraph on the reader:
  «На простой вопрос — ответ в одну–три фразы, без блоков и заголовков.» Without it a one-fact
  answer may carry a drawing; with it, under the old rule, the same answer still ran to 1,346
  characters, so the line is shown to hold blocks back and not length.
  - [D] The owner, 2026-12-24, shown the line as a diff and asked "Возвращаю эту строку?": "OK".
- [N:ai] L3.3 put the line back. Case 10 asked three times before it and three after, under the
  rule loaded from its own place (the runner's steps without its hash check, nothing written to
  `out/`): before, 1,950 to 2,197 characters and one or two fenced blocks in each of the three;
  after, 987 to 1,133 characters and no fenced block or heading in any. The answers after still
  hold the term, the files left in storage and the stale document. The rule now differs from
  the text run as `arms/structured-ask.md` by this one line.

### Output

## Knowledge

- L1's Output, accepted 2026-12-23: nothing read shows the rule harming or helping; a run can
  answer.
- The run's mechanism: `claude -p --model <full id> --effort <level> --settings <arm>.json`, the
  arm without the rule holding `"claudeMdExcludes": ["<the rule's path>"]`; a spawned agent
  inherits its parent's arm; the rule adds about 3,400 input tokens a request (L1.1).
- The models measured: `claude-fable-5-2` at high as the main window, `claude-opus-5-6` as the
  agents'.
- [D] 2026-12-23: the size is minimal, 12 cases and 6 agent briefs, the owner reading 12 blind
  pairs; an undecided result adds 12 cases.
- [D] 2026-12-23: "worse" is the owner preferring the arm without the rule, or facts lost, by
  the bars of L2's Shape, fixed before any run.
- [D] 2026-12-23: a second reader, a model without the rule and without the notes, answers the
  key's questions from each message alone.
- [D] 2026-12-23: the run's worktree outlives L2 until L3 has rerun the same pairs.
- [D] 2026-12-23: the run also measures what a message costs to read against what it gives, the
  owner's own complaint, beside facts kept and preference.
- [D] 2026-12-24: the rule is the structured text: the main point first, a diagram and a diff
  where they explain, the «Где мы» block only on the owner's question, one line a requirement.
- Without any rule Fable 5.2 keeps the facts as well, but writes no diagram and no diff,
  addresses the owner as «ты», and misses the point in the first sentence in 3 of 12 messages; the
  old rule's long requirements added a quarter of prose and no fact (L2's Notes).

## Later

- Arms with a trimmed rule (no numeric caps; no fixed forms), to say which lines do harm — L3 —
  open: six texts ran on 2026-12-24 (L2's Notes); which single line does harm is still not told
- The runner writes a message's digest after the answer, so a text, note or prompt edited while
  its run is in flight counts as made from the new one — `run/run.sh:92` in the worktree — open
- One whole run of `test.py` failed 1 of 45 while files of `arms/` were written beside it; the
  test was not kept and the next whole run passed — `run/test.py` in the worktree — open
- Whether Claude Desktop's chat and Cowork read `~/.claude/rules/`, and what shapes a reply
  there — outside this lab — open
- The 12 cases without the rule in an empty folder outside any project, read by the model
  only: does the project's prose add to the complaint — L2 — open
- A long interactive session with tool calls is tested by no size of L2 — L2 — open
- `/doctor prompt-audit <path>` on the rule, as a second opinion on L3's candidate lines — L3 —
  open
- No effort is set for `claude-opus-5-6` — `claude/settings.json:43` — open
- The probes' folders under `~/.claude/projects/` (names start with `-private-tmp-`) are removed
  at L2's close — L2 — open
- The judge grades looser than its rubric, ten marks of 54 files: a stricter judge, or two,
  before L3 reruns the pairs — `run/judge.sh` in the worktree — open
- Case 12's notes end a stopped Run as `completed` where the project's `CLAUDE.md` at the pin
  lists `done`; both arms write `done` and miss q5 —
  `run/scenarios/12/notes/stop-button.md:13` in the worktree — open
- A message can quote its run folder's path, which names this lab (09, both arms) —
  `run/lib.sh:13` in the worktree — open
- `~/.cache/communication-style-check/` (the runs' folders and the two pairs 12 kept) is removed
  with the worktree — L3 — open
- A brief still asks for the «Где мы» block, which the rule now gives only on the owner's
  question — `.claude/skills/review-brief/SKILL.md:29` — open
- The run's hash is the old rule's, so `run.sh` refuses every run until it is updated, and the
  update makes the messages held stale — `run/arms/rule.hash` in the worktree — open
- The rule holds no line on headings any more; the 12 messages under it carry 33 against the old
  rule's 16 — `claude/rules/communication-style.md:58` — open
- The owner reads three or four pairs, old rule against new, of the heavy cases, since no text
  was read by him — L3 — open

