---
name: review-brief
description: "A brief before you review a range of commits: what it changes, the keys and layers it touches, and a reading path"
argument-hint: "[L<n> | <base>..<head> | all]"
disable-model-invocation: true
---

Write the owner a **brief** for the range in `$ARGUMENTS`: what the change means, how a keypress
or a start-up runs now, and the path to read its diff. It prepares the review; it is not one, so it
judges no config and spawns no agent. It takes one session's reading, about ten tool calls.

## Steps

1. **The range.** `L<n>`: from the parent of the step's oldest round to its newest, both found
   by the subject search of `.claude/skills/lab/SKILL.md › Rounds`; `<base>..<head>` as given;
   `all`: from the Base `lab.md` names, else `git merge-base main HEAD`, to `HEAD`; none: the
   Map's step in progress, else `all`. Done when `git log --oneline` and `git diff --shortstat`
   of the range are in hand, the lines split into config, scripts, instructions and docs.
2. **The intent.** Read what the range was asked to do: the step's Shape and Notes in `lab.md`,
   or a micro change's request in its first commit, and the commits' `Decision:` paragraphs. Done
   when each deviation from the Shape or the request is listed with the commit that made it.
3. **The facts.** Read the diff of the config files, the keymaps, `install.sh`, `scripts/check.sh`
   and the instruction files; READMEs only by `--stat`. Every claim carries a `path:line` at `HEAD`
   or a command and its output; the last green check is cited with its commit, not rerun. Done
   when each section below has its facts.
4. **Write the brief** in the owner's language, by `communication-style.md`, its sections in this
   order, each present or marked "none":
   1. **Verdict:** one sentence: what the range does, whether the check is green, what waits on
      the owner; then the "Где мы" block.
   2. **Meaning:** a table, one row per behaviour that moved: before, after, why.
   3. **Flow:** an ASCII diagram per path that changed (a keypress through the layers, a start-up,
      an install), every arrow named by its key or action, a changed arrow marked `*`.
   4. **Keys:** a table of each binding added, moved or freed: keys, action, layer, what it shadows.
   5. **Settings:** before → after for each setting a user feels, at most five; the rest by name.
   6. **Review map:** the reading path, keymaps first and docs last, each stop a few files with
      `path:line`, its size and the one question to answer there; then what to skip and why.
   7. **Decisions:** each non-obvious choice and deviation: the rejected alternative, its cost.
   8. **Unverified and risks:** what no run proved (a keypress not yet pressed), gaps moved to
      Later, own mistakes as "моя ошибка: …; вывод: …".
   9. **Questions:** numbered, each one the owner answers with "yes" to take the recommendation.
5. **Check before posting.** Every number comes from git; every path exists (`git ls-files`);
   every file of the diff sits in a stop of the review map or on its skip line; each diagram is
   ASCII, one idea, at most 15 lines. Over three screens, the detail goes to "ещё N, перечислю,
   если нужно". Then post it in the session.
