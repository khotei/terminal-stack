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

Proposed rows, until the owner picks a size.

| Step | Goal, and how to see it | Pass | Kind | Status |
|---|---|---|---|---|
| L1 | What is already known: the vendor's guidance on an instruction kept across model generations, the problem each part of the rule was written for, what the owner's own sessions show, and how one prompt runs with and without the rule · visible: each `[R]` of L1's Notes has its `[A:ai]` with sources | minimal | learn | in progress |
| L2 | The rule's effect, measured: the same tasks with and without it on each model in use, judged blind · visible: the command that reruns one pair, and the table of verdicts | minimal | learn | todo |
| L3 | The rule kept, cut or rewritten by what L2 showed · visible: L2's run repeated on the new text | minimal | build | todo |
| L4 | Later: the items of the open list the owner picks | hard | build | todo |

## L1 — What is already known

Reference: none; the step reads and probes, it writes no config.

### Shape

Five questions, each to a `researcher` and its answer then to a second one to disprove.

### Notes

- [N:ai] `~/.claude/rules/communication-style.md` is a link into this repository's main tree, so
  an edit of the rule on this branch, checked out there, binds every running session at once. An
  arm of a run never edits the file in place; a variant text lives outside the tree.
- [N:ai] The repository is public: what the owner typed in his sessions stays out of this file;
  an answer drawn from session transcripts is written as counts.
- [N:ai] Each answer below is a `researcher`'s on `opus high`, re-checked by a second one told to
  disprove it; "re-read" and "rerun" name what the second did. Line numbers are the rule's at
  `main`. Probe files sat in the session's scratch folder, which is not kept.
- [R] The idea: what does the vendor's current guidance say about an instruction written for an
  older model and kept for a newer one, and which lines of the rule does it bear on?
  - [A:ai] The premise needs two corrections. The rule's body was written under Opus 5.5, not
    Opus 5: the trailers of `d92f33c`, `ca6f22d`, `8efc90d`, `30ac3b1` and `13bbc36` name it,
    and the edit of 12-18 (`cae1f1a`) was made by `claude-fable-5-2` (the session transcript of
    that day). The agents now run `claude-opus-5-6`, released 2026-12-21: all ten agents of this
    step's run reported that id. `claude/settings.json` sets an effort for Opus 5.5 and
    Fable 5.2 and holds no entry for Opus 5.6.
  - [A:ai] The vendor says a prompt carries over. Opus 5.5 page: "Existing Claude Opus 5 prompts
    should perform well without changes". Opus 5.6 page: "Keep the prompts you run on Claude
    Opus 5.5, and change them only where you see a behavior that this guide describes." (pages
    `prompting-claude-opus-5-5` and `-5-6` under
    platform.claude.com/docs/en/build-with-claude/prompt-engineering/, re-read.)
  - [A:ai] The documented risk is narrow, on `prompting-claude-fable-5-2` (re-read): Fable 5.2
    "follows them closely, so a hard limit such as 'one instruction per sentence, in 20 words or
    fewer' can make its prose choppy. Remove the rules you no longer need"; it "treats an
    instruction that contains 'never' as absolute"; advice is added "one at a time, and measure
    its effect". The same page recommends for a report text close to the rule's lines 6-9, 36
    and 57-64 (a low-context reader, no made-up term, one idea a sentence, prose where ideas
    connect).
  - [A:ai] Hypotheses the pages suggest and no run has shown: the numeric caps (lines 10, 72,
    119); the fixed forms (the status card 14-32, diagram with code 70-88, the decision block
    96-100); the rule's own arrow chains and bold-led items, since "Your prompt's formatting
    might influence Claude's"; the absolutes (73-74, 99, 128-130); and a gap: no line asks for
    an update during a long turn, where Fable 5.2 "sometimes writes little user-facing text
    during long runs of tool calls".
  - [A:ai] Two tools the docs name: `/doctor prompt-audit <path>` reports "instructions written
    for older models" and changes nothing until asked (code.claude.com/docs/en/memory.md:104-108,
    read by the main session); an output style shapes the main session and no subagent but a
    fork (`output-styles`, `sub-agents`, re-read), where the rule exempts agents' reports by its
    lines 3-5 alone.
- [R] The requirements: what must a message do for the owner to count as good, as qualities a
  judge can score, and which problem was each change of the rule written for?
  - [A:ai] Qualities the commits' messages give, each scorable without the rule's form: the
    first sentence carries the answer or the decision asked; a reader who missed the session can
    act on it; no unexplained internal name or jargon; a problem states what it leads to; a
    decision is answerable from its own block; a claim is marked checked or assumed; a choice
    shows the current and the proposed code; routine facts take one line; a disagreement comes
    first with its reason; a re-pitch is simpler and restates the goal. Pure form, which a judge
    would reward by construction: the status card, the ASCII diagram, the order of a decision
    block. Missing from the list and asked by the owner in his requests: an explanation through
    usage and mechanism; and completeness, which `d92f33c` dropped, so lost depth is scored
    apart or stays unseen.
  - [A:ai] Of the seven commits only `30ac3b1` cites a run: three replies, four failures, "A
    second run on this version fixed all four", with no outputs kept and no arm without the
    rule; `cae1f1a` says "Not verified". The rule's length by version: 45, 75, 121, 67, 75, 103,
    130 lines (`git show <commit>:<file> | wc -l`, rerun).
  - [A:ai] Other instructions shape the same message: both projects' `review-brief` skill fixes
    a section order with the questions last, and `app-template`'s `/lab` shows a plan as What,
    How, Why, where the rule's lines 36 and 96 put the decisions first. A weak reply in a lab
    session may be the skill's. `claude/settings.json:43` sets `"language": "Русский"`, which
    stays when the rule is excluded (seen in the probe below).
- [R] The field: do the owner's sessions show his messages landing worse or better as the models
  and the rule changed, and does the rule reach the agents' reports it exempts?
  - [A:ai] The sessions cannot answer it. There is no period without the rule, and the model,
    the effort, the rule's text and the tasks changed together. An owner's message that says the
    reply did not land came at 1.1 to 2.5 per 100 of his messages in every period from 15 Oct
    (532 to 3,264 messages a period, 444 since 18 Dec); the rise since 18 Dec is p=0.37 on the
    first labelling and between p=0.12 and p=0.75 on the second researcher's, each one pass of
    hand labels. By answering model, 16 Nov to 18 Dec: Opus 5.5 45 of 1,742, Fable 5.2 35 of
    1,098, p=0.35.
  - [A:ai] The final message of a turn: median 1,692 characters on Opus 5.5 (n=1,756) and 2,061
    on Fable 5.2 (n=988) to 18 Dec, 1,676 on Fable 5.2 since (n=334); a status card in 12 to 22
    per cent (rerun).
  - [A:ai] Agents' reports with an English brief, last 14 days: 47 of 549 were mostly Russian or
    held a status card before `cae1f1a`, 39 of them from one session; from 13 Dec to that commit
    5 of 397; after it 0 of 356 (rerun). The drop came before the exemption was written, so the
    counts do not show the exemption working, only that the leak is rare now.
- [R] The constraints: by what mechanism does one prompt run with the rule and without it, on a
  chosen model and effort, everything else equal, with no file of a running session touched?
  - [A:ai] `claude -p --model <full id> --effort <level> --settings <arm>.json
    --strict-mcp-config --no-session-persistence --output-format json < prompt.txt`, the arms'
    files alike but for `"claudeMdExcludes": ["<the rule's path>"]` in the one without. Seen in
    seven headless runs by two researchers, on Fable 5.2 and Opus 5.6: the model lists the rule
    with it and not without; the input is about 3,400 tokens larger with it (9,004 against
    5,596 on Fable 5.2, 7,779 against 4,411 on Opus 5.6); a spawned agent inherits its parent's
    arm; the language setting stays in both. A `Stop` hook logs the effort applied.
  - [A:ai] What did not work or differs: a scratch `CLAUDE_CONFIG_DIR` loses the sign-in;
    `--bare` cannot use the subscription; `--setting-sources project` with
    `--append-system-prompt-file` drops the user's settings too and moves the rule into the
    system prompt, another placement. `-p` is not the interactive session; `worktrees.md` stays
    in both arms; cost in dollars is no measure, as cache reads differ between arms. Each run
    leaves a folder under `~/.claude/projects/` despite the flag, and the user's plugins run in
    it.
  - [A:ai] Not probed: whether a workflow's `agent()` inherits the exclusion.
- [R] The risks: what would make a with/without comparison give a wrong verdict, and what does a
  sound method need at the least?
  - [A:ai] The likeliest wrong verdict is "no harm". Its causes: too few scenarios (no harm seen
    in 12 still allows a true rate of 22 per cent, one-sided 95 per cent); a judge that rewards
    the rule's form or its own family's prose; a rubric taken from the rule; the status card
    telling the judge which arm it reads; a one-turn prompt, which holds no session names to
    leak, so the rule's main purpose goes untested; Fable and Opus pooled.
  - [A:ai] Power of the owner's blind pairs, at a true preference of 80 per cent: 56 per cent
    with 12 pairs (10 must agree), 81 per cent with 24 (18 must agree); at 65 per cent, about 15
    and 21 per cent, so a moderate harm is missed by either (computed, rerun). On or off also
    cannot say which lines do the harm: that needs an arm with a trimmed rule.

### Output

Proposed, the owner's to accept: nothing read shows the rule harming or helping. The vendor's
pages expect a prompt to carry over and name one narrow risk on Fable 5.2, the session history
cannot split the rule from the model, and no commit of the rule tested it against no rule. A run
can answer: one settings key excludes the rule alone, proven on both models. Can you write the
config now? Not yet: L2 measures first.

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
- [Q:ai] Is "worse" the owner preferring the arm without the rule by the bars above, or facts
  lost by the same bars? Recommended: yes.
- [Q:ai] May the worktree outlive L2, until L3 has rerun the same pairs? Recommended: yes; it
  holds the owner's answers, on this machine only.
- [D:ai] A reader that is no owner: for each output, Opus 5.6 without the rule and without the
  notes answers the key's questions from the message alone, scored against the key. Without it,
  a preference made void by the owner knowing his own form leaves clarity unmeasured. Cost:
  about 26 calls more. The main session's proposal, not reviewed.

### Output

## Knowledge

## Later

- Arms with a trimmed rule (no numeric caps; no fixed forms), to say which lines do harm — L3 —
  open
- A long interactive session with tool calls is tested by no size of L2 — L2 — open
- `/doctor prompt-audit <path>` on the rule, as a second opinion on L3's candidate lines — L3 —
  open
- No effort is set for `claude-opus-5-6` — `claude/settings.json:43` — open
- The probes' folders under `~/.claude/projects/` (names start with `-private-tmp-`) are removed
  at L2's close — L2 — open

