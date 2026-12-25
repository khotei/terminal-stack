# Learning examples

Flow: lab · Worktree: `.claude/worktrees/learning-examples`

## Intent

The owner's words, of 2026-12-25, in a session of another project where a library was taught by
runnable lessons:

> Sees like this is a good skill to learn. Maybe we could create such skill inside terminal-stack?
> which research&investigate&good in lib internal... and create such learning examples... Graps why
> this is success, what pricnciples used, what should be provided on init and create skill. snap
> agent on it.

And, of the lessons themselves, on the same day:

> build a few lessons so if I finish fast I don't wait to build, build 5 lessons ahead

Proposed reading, the owner's to rewrite: a global skill, `/learning-examples <library, tool or
feature>`, that teaches any library the way that session came to teach one: the library's own example
running in the first reply, then short commented lessons that run, each written from the source of the
version in use, checked by somebody who did not write it, and built ahead of the reader. It keeps why
that worked and leaves out what made it slow: the wide research, the plan and its audits, the questions.

## Map

| Step | Goal, and how to see it | Pass | Kind | Status |
|---|---|---|---|---|
| L1 | A lesson's form, and a script that refuses a lesson whose words do not match its runs · visible: `python3 claude/skills/learning-examples/scripts/selftest.py` | minimal | build | todo |
| L2 | The skill around it: the start, the pilot, lessons ahead, two agents, the source and why each check is there · visible: after `./install.sh`, `/learning-examples <a tool you want to learn>` in a new session | minimal | build | todo |
| L3 | Played on a real request, beside the same request without the skill · visible: the first reply and the pilot of both | minimal | build | todo |
| L4 | Later: the items of the open list the owner picks | hard | build | todo |

## Knowledge

Nothing yet.

## Later

None yet.
