# Roadmap

The tickets that come next for **terminal-stack**. This file is the **only place a future ticket
exists** before its lab starts: an entry holds what a ticket is *for* (goal, scope, out of scope,
dependencies, open questions); the *how* is decided in its `lab.md`. When a ticket starts,
`/lab init <slug>` seeds the Intent from its entry, and the entry's status becomes a link to the
ticket folder.

- **One ticket = one branch `<type>/<slug>` cut from `main` = one squash-merged PR**
  (`docs/knowledge/sdd.md`).
- **Order below is the default, dependencies are the law.** A ticket may start when every entry in
  its `Depends on` is done; two independent tickets may run in parallel on separate branches.
- **Facts expire.** Every `Facts` line carries the date it was checked; `/lab init` has a
  `researcher` re-check the ones it relies on.
- Work done before this roadmap was tracked in Notion and is not carried over; its commits keep
  their `Refs:` links.

## Tickets

| # | Ticket | Type | Depends on | Status |
|---|---|---|---|---|
| 1 | [`sdd-in-git`](#1-sdd-in-git) | `chore` | — | done in `lab-toolkit`: S1–S3 here, the rest replaced by `/lab` |
| 2 | [`shared-toolkit`](#2-shared-toolkit) | `chore` | 1 | planned |
| 3 | [`agent-attention`](#3-agent-attention) | `feat` | — | dropped 2026-12-04: Rex Activity covers it |
| 4 | `lab-toolkit` | `refactor` | 1 | in progress: [docs/tickets/2026-12-04-2021_lab-toolkit/](../tickets/2026-12-04-2021_lab-toolkit/lab.md) |

### 1. `sdd-in-git`

- **Goal.** The spec-driven loop runs from files in this repository, after `app-template`'s model,
  with no Notion connector.
- **Status.** Done: S1–S3 in [docs/tickets/2026-10-30-2031_sdd-in-git/](../tickets/2026-10-30-2031_sdd-in-git/plan.md); its S4–S6 were replaced by [`lab-toolkit`](../tickets/2026-12-04-2021_lab-toolkit/lab.md).

### 2. `shared-toolkit`

- **Goal.** One copy of the ticket skills and the agents, shared by this repo and `app-template`,
  so a lesson learned in one reaches the other.
- **Scope.** Extract what both copies hold identically into a plugin both repos enable; keep the
  stack-specific lines (the check command, the kinds of evidence) as each repo's own override.
- **Out of scope.** Changing the loop's gates.
- **Open questions for its feature phase.** Whether a plugin's skills can be overridden per repo
  without copying them; where the plugin lives (its own repo, or one of the two); how a repo pins
  its version.
- **Facts (2026-12-04).** Both repos hold the skill at `.claude/skills/lab/` and the guide and
  roadmap at `docs/knowledge/`; this repo's copy adapts `app-template`'s at PR #97, so the copies
  can be diffed file by file.

### 3. `agent-attention`

- **Goal.** You see which agent waits for you (a permission prompt, a question, a finished task).
- **Status.** Dropped on 2026-12-04. Rex replaced Zellij, and its Activity (`cmd+.`) shows each
  Claude Code's state through Rex's `SessionStart` hook; see [rex.md](rex.md).
