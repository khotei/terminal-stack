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
| L3 | The rule kept, cut or rewritten by what L2 showed · visible: L2's run repeated on the new text | minimal | build | todo |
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
| `scenarios/<nn>/key.md` | written before any run: 4 to 6 closed questions with options, the first being the message's point; the false claims to catch; the harm the case could expose | lost depth stays unseen |
| `arms/template.json` | one settings file filled per run; a changed `git hash-object` of the rule stops the run | the arms drift under a live edit |
| `run.sh <nn> <arm>` | copies the notes, never the key, into a fresh folder outside any repository, with the instruction files of the owner's main project at a pinned commit; `--tools Read`, for a brief `Read,Agent`; stops on a wrong list of loaded files, a wrong effort, or an agent's prompt that is not the brief | a wrong arm, or a reworded brief, counted |
| `reader.sh` | the second reader: Opus 5.6 at medium, no rule, no tools; answers the key's questions from one message alone, or "cannot tell"; it first runs with no message, and a question it guesses then is replaced | a fact present but unintelligible counts as kept |
| `judge.sh` | Opus 5.6 at medium, no rule, no arm named: marks the reader's answers against the notes and the key, and lists false claims no question covers; never style | a clear, false message wins |
| `read.sh` | the owner's blind pairs, the heavy first, each arm first in half of the heavy and of the light; it stops at 50 minutes | a familiar form taken for clarity |
| `verdict.sh` | applies the rules below, prints every count | a rule bent after the fact |

What is measured, each case counting once a measure:

- Facts (the reader, the judge): questions not answered right, plus false claims no question
  covers.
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
messages without the rule hold 2,500 characters or more (the median of a real final message is
1,676 to 2,061, L1.1) and the reader misses something in some arm.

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
  each note; the session knows the date, so the notes carry today's. An agent runs at medium
  whatever the parent's effort, and its model is logged as `claude-opus-5-6[1m]` with an
  `unrecognized_model` line on stderr. One run with three short notes: 20,802 input tokens with
  the rule, 14,073 without, 18 and 11 seconds.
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

## Later

- Arms with a trimmed rule (no numeric caps; no fixed forms), to say which lines do harm — L3 —
  open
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

