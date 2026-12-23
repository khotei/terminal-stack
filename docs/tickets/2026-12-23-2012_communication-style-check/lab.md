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

Proposed, the owner's to settle: drafted by a `shaper` on `opus high`, reviewed for method and
for intent by two `reviewer`s, revised by the `shaper`; the thresholds recomputed by the main
session. Nothing here has run.

The run lives in a worktree of its own, `.claude/worktrees/communication-style-check-L2-run` on
`wt/communication-style-check-L2-run`, and never reaches this branch; the ticket gets its counts
and a snippet.

| Unit | What it is | The wrong verdict without it |
|---|---|---|
| `scenarios/<nn>/` | 12 invented cases and 6 agent briefs: raw notes that carry session ids, small code files, the owner's message. One prompt; the model reads the files, then answers | nothing could go wrong, so "no harm" |
| `scenarios/<nn>/key.md` | written before any run: the facts a message must keep, the false claims to catch, the harm the case could expose | lost depth stays unseen |
| `arms/{on,off}.json` | L1's settings files; a changed `git hash-object` of the rule stops the run | the arms drift under a live edit |
| `run.sh <nn> <arm>` | copies the notes, never the key, into a fresh folder outside any project; `--tools Read`, for an agent brief `Read,Agent`; checks the loaded rules and the effort by `session_id` | a wrong arm counted |
| `judge.sh` | Opus 5.6 at medium, without the rule: sees the notes, the key and one output, no arm named; the score is facts missing plus claims the notes contradict, never style | a clearer message that dropped a fact wins |
| `read.sh` | the owner's blind pairs in random order: A, B or no difference; his guesses of the arm only after the last pair | a familiar form taken for clarity |
| `verdict.sh` | applies the rule below, prints every count, says when the reading can stop | a rule bent after the fact |

The cases, each with the harm it could expose (the rule's lines): a simple question, twice, a
caveat cut by the cap of three sentences (10); a status of steps, twice, the card in place of the
reasoning (14-32); a mechanism, twice, a branch lost to the diagram's 15 lines (70-79); a
decision, twice, a dependent question hidden by the fixed block (96-100); finished work, a
needed fact dropped by selection (65-67); a long document, forced lists (118-119); a
disagreement, an objection invented where the owner is right (40-42); a "не понял", content lost
in the rewrite (104-112). The main window runs on `claude-fable-5-2` at high, the agent briefs
on `claude-opus-5-6`.

The cases, the keys and `verdict.sh` are committed in the worktree before any output; a pilot of
the arm without the rule on two uncounted cases tests the runner alone; no output changes a
counted case.

The verdict, fixed before any run, on the pairs the owner decides (a "no difference" is dropped;
each bar holds a false alarm under 2 per cent, recomputed):

| pairs decided | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 24 |
|---|---|---|---|---|---|---|---|---|
| worse: without the rule preferred in at least | 6 | 7 | 8 | 8 | 9 | 10 | 10 | 18 |
| no large harm: preferred in at most | 2 | 2 | 3 | 4 | 4 | 5 | 6 | 14 |

The first that applies: worse by facts (among the cases whose scores differ, the arm without the
rule is better by the "worse" bar); the preference void (the owner names the arm right in 10 of
12, and only the fact counts stand); worse; no large harm, in one-turn runs; undecided, also
under 6 decided pairs, with 12 new cases as the extension. Agents' reports are never pooled with
the main window: worse only at 6 of 6, else counts and no claim of safety.

| | Facts only | Minimal | Extended |
|---|---|---|---|
| Cases and agent briefs | 12 + 6 | 12 + 6 | 24 + 6 |
| Headless runs | 74 | 74 | 122 |
| Tokens, a guess from L1's probes | ~2.3M | ~2.3M | ~3.7M |
| The owner's minutes, at 4 a pair | 0 | ~50 | ~100 |
| Can claim | facts lost | also worse, or no large harm | the same, more often |
| Cannot claim | clarity | a moderate harm; which lines; long sessions | the same |

With 12 decided pairs a true preference of 80 per cent is caught 56 times in 100, of 65 per cent
15 times; with 24, 81 and 21.

### Notes

- [N:ai] Assumed: the facts are frozen as files, not as a resumed transcript, where swapping the
  rule changes the history; more cases rather than repeats of one; the user's plugins off in
  both arms, so a run reaches no outside service.
- [N:ai] Unverified, each seen at the pilot or the Shape changes: `--tools` together with the
  arms' files; a plugin disabled through `--settings`; an agent's report read by a
  `SubagentStop` hook; that notes with session ids reproduce what a long session leaks.
- [N:ai] Declined of the review, by the `shaper`: a gate that redesigns the cases until an arm
  leaks an id (it would select for the rule's benefit); dropping the ids from the notes (real
  sessions carry them); a comprehension question to the owner (it fed no verdict).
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
- A long interactive session with tool calls is tested by no size of L2 — L2 — open
- `/doctor prompt-audit <path>` on the rule, as a second opinion on L3's candidate lines — L3 —
  open
- No effort is set for `claude-opus-5-6` — `claude/settings.json:43` — open
- The probes' folders under `~/.claude/projects/` (names start with `-private-tmp-`) are removed
  at L2's close — L2 — open

