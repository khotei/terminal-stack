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
| 4 | `lab-toolkit` | `refactor` | 1 | done: [docs/tickets/2026-12-04-2021_lab-toolkit/](../tickets/2026-12-04-2021_lab-toolkit/lab.md) |
| 5 | [`check-json`](#5-check-json) | `fix` | — | planned |
| 6 | [`check-lua-specs`](#6-check-lua-specs) | `fix` | — | planned |
| 7 | [`review-brief-example`](#7-review-brief-example) | `docs` | 4 | planned |
| 8 | `communication-style-check` | `docs` | — | the rule rewritten 2026-12-24: [docs/tickets/2026-12-23-2012_communication-style-check/](../tickets/2026-12-23-2012_communication-style-check/lab.md); its steps L2 to L4 and its `Later` list stay open there |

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

### 5. `check-json`

- **Goal.** A broken `claude/settings.json` fails `scripts/check.sh`, as a broken `init.lua` does.
- **Scope.** A validator that parses the JSON config files the repo installs; `claude/README.md`'s
  "Validate" line then says what the check really runs.
- **Facts (2026-12-04).** No validator parses JSON: `grep -n jq scripts/check.sh
  .github/workflows/ci.yml` is empty, though `claude/README.md:22` says `/check` and CI run `jq`.

### 6. `check-lua-specs`

- **Goal.** A Lua syntax error in a plugin spec fails `scripts/check.sh`.
- **Scope.** The Neovim section, which loads LazyVim headless and reports `✓` when lazy.nvim only
  notifies a spec's error.
- **Facts (2026-12-04).** `return {` in `nvim/lua/plugins/zz-probe.lua` left the check at
  `✓ nvim loads (LazyVim bootstrap ok)`, exit 0.

### 7. `review-brief-example`

- **Goal.** `/review-brief` writes its brief from a worked example, as `app-template`'s does.
- **Scope.** An `example.md` for a config range (keys, settings, a reading path), or fewer sections.
- **Facts (2026-12-04).** `app-template`'s `example.md` is drawn on a code range (tables, use cases)
  and was not ported.
