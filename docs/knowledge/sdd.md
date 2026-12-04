# How a change gets built

Every change of substance, from a one-key fix to a new tool in the stack, runs through one skill,
`/lab`, with you in the loop on the intent and the weak decisions. A typo, a version bump or a doc
fix needs none. The binding text lives in [the skill](../../.claude/skills/lab/SKILL.md); this
page explains why it is cut so ([decision](decisions.md#one-flow-sized-at-intake)). The toolkit is a copy of `app-template`'s, adapted to a repo whose
"code" is config.

```mermaid
graph LR
  Ask["your request"] --> Size{fits one session?}
  Size -->|micro| B["branch · plan in 5 lines · your go"] --> P1["pieces through to the end"]
  P1 --> RV1["review all"] --> PR["PR on your word"]
  Size -->|macro| I["init: lab.md, Intent"] --> S["step: Shape"]
  S -->|you pair| P2["piece, diff, your word"]
  S -->|"run: Shape settled"| IM["implementer"]
  P2 --> RV["review L&lt;n&gt;"]
  IM --> RV
  RV --> C["close L&lt;n&gt;"] -->|next step| S
  C -->|all done| F["play the whole feature · review all"] --> PR
```

## Micro or macro

Both build the same way: a red first, a piece you can read at one sitting, a commit per unit on
your word, fresh reviewers once per range, a check you can repeat. What differs is the context
around it.

| | Micro | Macro |
|---|---|---|
| When | one session, no new tool, plugin or key that moves between layers, every choice settled ([the rule](../../.claude/skills/lab/SKILL.md#micro-or-macro)) | everything else |
| File | none: your request is the intent | `docs/tickets/<date>_<slug>/lab.md`: Intent, Map, a Shape per step, Knowledge, `Later` |
| You are asked | the plan in five lines, then the result | each Shape, each piece, each `[D:ai]`, each close |
| Commits | the tool as scope, `(OWNER)` and `(REVIEW)` alone | `L<step>.<round>` with the slug as scope |
| Review | once, over the branch | once per step, then once over the branch |

A micro change that breaks a condition midway becomes macro on its branch. A macro step goes one
of two ways: you pair with the main session piece by piece, or, once its Shape is settled, `run`
hands it to an `implementer`, which a `scripts/check.sh` hook keeps working until it is green.

## The red in a config repo

There are no unit tests here, so rail 4's red is one of three things:

- **a validator** of `scripts/check.sh`, seen red on the break it is meant to catch;
- **a probe**: a command that fails before the piece and passes after (`rex keymap | grep …`,
  `nvim --headless … +qa`);
- **a keypress** with the result to expect. No agent can press a key, so only you can show that a
  binding does what it should; an agent names the key and the result, never claims it.

## Why each part

| Part | What it prevents |
|---|---|
| Your Intent and Shape before config | an agent's design you rework after the fact |
| Facts by a `researcher`, decisions by you | being asked what the installed tool or its docs can answer |
| A red first, a check seen red | a check that cannot fail |
| A piece read at one sitting, committed on your word | a diff you cannot judge alone |
| Your edits as their own `OWNER` round | your changes mixed into the agent's |
| Intent pass | a diff that leaves out, overdoes or quietly changes what was asked |
| Hunt pass | a key that collides across layers; a setting that does not load on a fresh machine |
| Rules pass; `hard` fixed, `judgement` deferred | the repo's rules drifting |
| Design pass, on request | a shape question raised when you are not deciding shape |
| One review round; an edge case met by deleting first | review rounds that add settings and guards |
| Minimal, right, hard, and `Later` | polish before anything runs |
| The stops file | the same rejected design proposed again |

## Minimal, right, hard

A feature runs in three passes, each on your word, so you judge it on config that runs before
anything is built for a case nobody has hit: **minimal**, the whole feature in its smallest form;
**right**, its design adjusted to what the play showed; **hard**, the items of `Later` you pick.
`Later` is the one open list, and before the PR each item is done, moved to the roadmap, or
dropped. Never deferred: a secret in a committed file, a keybinding collision, a config that no
longer loads.

## Roadmap and history

A change starts as an entry in [the roadmap](./roadmap.md) or as your request, and ends as one
squash commit on `main`, whose body is the PR description: a reference guide to the config it
added (`.claude/rules/workflow/pull-requests.md`). The rounds stay in the merged PR's commit list and in
the lab's `lab.md`. Older tickets keep their `feature.md`, `architecture.md`, `plan.md` and
`verification.md`, their steps named `S<n>`; `git log --grep 'S4\.'` finds a step's rounds.

## The plugin skills

`/lab` calls skills of the [mattpocock-skills](https://github.com/mattpocock/skills) plugin by
name, so its updates arrive on their own: `grilling` when an intent is vague, `diagnosing-bugs`
phases 1 and 2 for a bug's red command, and `writing-for-agents` for the Rules pass on an
instruction file. The plugins whose skills overlap these (`superpowers`, `code-review-anthropics`,
`code-simplifier`, `commit-commands`, `pr-review-toolkit`) are off in `.claude/settings.json`, so
the lab does not depend on a machine's own settings. Two overrides hold: the glossary is
`docs/knowledge/glossary.md`, never `GLOSSARY.md` or `docs/adr/`; a `research` notes file is never
written into the repo, the `researcher` answers in its report.

## Troubleshooting

| Symptom | Cause | Fix |
|---|---|---|
| `/lab` is not offered when typing `/` | Claude Code was started outside the repository root | start it in the root |
| plugin skills are missing | the plugin is not installed, or a `settings.local.json` overrides it | install `mattpocock-skills` from `claude-plugins-official`, then restart |
| `implementer` never stops | `scripts/check.sh` stays red and the agent keeps fixing | stop it; resume with guidance, or let it report `BLOCKED:` |
| the implementer waits minutes after its last edit | the hook's check runs the full Neovim load, which may bootstrap plugins | wait: the hook's timeout is set in `.claude/agents/implementer.md` |
| the check hook never runs | the folder's workspace trust was never accepted | open Claude Code interactively in the folder once and accept the trust dialog |
| the check is green but a section says `skip` | that tool is not installed on this machine | `brew bundle` (`docs/install.md`), then `/check` again before trusting the step |
| a `GLOSSARY.md` or `docs/adr/` appeared | a plugin skill wrote its default | move the terms into `docs/knowledge/glossary.md` and delete the file |
