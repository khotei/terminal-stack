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
- [R] The idea: what does the vendor's current guidance say about an instruction written for an
  older model and kept for a newer one, and which lines of the rule does it bear on?
- [R] The requirements: what must a message do for the owner to count as good, as qualities a
  judge can score, and which problem was each change of the rule written for?
- [R] The field: do the owner's sessions show his messages landing worse or better as the models
  and the rule changed, and does the rule reach the agents' reports it exempts?
- [R] The constraints: by what mechanism does one prompt run with the rule and without it, on a
  chosen model and effort, everything else equal, with no file of a running session touched?
- [R] The risks: what would make a with/without comparison give a wrong verdict, and what does a
  sound method need at the least?

### Output

## Knowledge

## Later

