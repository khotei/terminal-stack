# Lab toolkit

Flow: lab · Base: `rex-replace-ghostty-zellij` (#47), rebased onto `main` once #47 merges

## Intent

Look into `app-template`: grasp its logic, design and architecture around it, its `CLAUDE.md`
files, and apply it to this repo. The source is `app-template`'s PR #97 (`feat/alchemy-move`),
which carries the newest toolkit: rules as trait blocks grouped by domain, `CLAUDE.md` per layer,
one `/lab` skill, three agents. One branch, one PR.

## Map

| Step | Goal, and how to see it | Pass | Kind | Status |
|---|---|---|---|---|
| L1 | The Notion-era toolkit is gone · visible: `ls .claude/commands .claude/sdd` fails; `git grep -nE 'sdd:(specify\|clarify\|plan\|tasks\|research)\|\.claude/(commands\|sdd)/' -- ':!docs/tickets'` is empty | minimal | build | done |
| L2 | `/lab` (micro or macro, `lab.md`), `stops.md` and `/review-brief` replace the five `/ticket-*` skills and `verifier` · visible: `ls .claude/skills` lists `check lab review-brief` | minimal | build | done |
| L3 | Three agents (`implementer`, `researcher`, `reviewer`); the implementer's gate also on `SubagentHandback` · visible: a red `scripts/check.sh` blocks a handback | minimal | build | done |
| L4 | Rules as trait blocks in `.claude/rules/<domain>/`; a root `CLAUDE.md` of at most 40 lines and one per tool folder; `scripts/check.sh` holds both limits · visible: `bash scripts/check.sh` green, red on a 41-line `CLAUDE.md` | minimal | build | done |
| L5 | `docs/knowledge/`: `architecture.md`, `decisions.md`, `glossary.md` · visible: every rule's `decision` link resolves | minimal | build | done |
| L6 | `settings.json` permissions in allow / ask / deny; `main` only through a squash-merged PR · visible: `git push --force` asks | minimal | build | done |

## L1 — The Notion-era toolkit is gone

### Shape

Delete `.claude/commands/` (seven `sdd:*` and the index), `.claude/sdd/` (templates, property
contract, data-source ids) and the agents `spec-author`, `planner` and `task-splitter`; repoint
every remaining link to `/check` (`.claude/skills/check/SKILL.md`) or the ticket loop
(`docs/knowledge/sdd.md`). This is the S6 the ticket `2026-10-30-2031_sdd-in-git` never ran.

### Notes

- [N:ai] `verifier` stays until L2: `/ticket-verify` still spawns it.

## L2 — `/lab` replaces the ticket skills

### Shape

`/lab` and `stops.md` from `app-template` at #97, adapted: the check is `bash scripts/check.sh`;
rail 4's red is a validator, a probe or a keypress the owner presses; the review's Hunt pass looks
for keys that collide and settings that do not load; `stops.md` keeps the questions, rewritten for
config, and no pairs yet. `/review-brief` swaps entities and contracts for keys and settings. The
template is `lab.md` alone. Gone: the five `/ticket-*`, `verifier`, `.claude/rules/sdd.md` (its
gates are now the rails) and the four old templates.

### Notes

- [N:ai] `docs/knowledge/sdd.md` is rewritten here, not in L5: a doc changes in the commit that
  changes what it describes.
- [N:ai] Rail 5 keeps the owner's word before each commit, as this repo's ticket loop asked;
  `app-template` commits once green, before the owner reads.
- [N:ai] The agents only get new descriptions here; `implementer.md`'s body still speaks of
  `plan.md` until L3 rewrites it.

## L3 — Three agents and the gate on handback

### Shape

`implementer`, `reviewer` and `researcher` as at #97, adapted: the implementer leaves its step in
the tree with a proposed commit message (rail 5: the owner's word before each commit), proves a
red by a validator, a probe or a keypress, and never invents a key; the reviewer runs the four
passes, its Hunt on keys and fresh machines. The hook answers as JSON on both `SubagentStop` and
`PreToolUse` on `SubagentHandback`, with `jq` where #97 uses `bun`.

### Notes

- [N:ai] Hook probed by hand: red `zsh/aliases.zsh` → `deny` on `PreToolUse` and `block` on
  `SubagentStop`; `## BLOCKED:` passes; no git tree → `block` with the reason; green → silent.
- [N:ai] The first draft of the hook had a quote error that `scripts/check.sh` let pass, since it
  skipped `.claude/hooks/`; the check now covers it, seen red on a broken probe first.
- [N:ai] `researcher` unchanged: it already matches #97 (read-only, primary sources, facts).

## L4 — Rules as traits, `CLAUDE.md` per tool

### Shape

Two rounds, past ~400 lines together. L4.1: the eight flat rules become trait blocks in
`.claude/rules/workflow/` (claude-md, instruction-patterns, toolkit, commits, commit-scope,
pull-requests, tooling) and `.claude/rules/config/` (keys, layers, files, comments, validation);
`agent-patterns/` goes, every link follows. L4.2: a root `CLAUDE.md` of at most 40 lines, one per
tool folder taking `tech-stack.md`'s facts, and `scripts/check.sh` holding both limits.

### Notes

- [N:ai] The gitmoji stays an emoji character, as this repo's history has it; #97 asks for the
  `:code:`.
- [N:ai] `layers.md` corrected against `docs/knowledge/rex-vs-zellij.md:130`: Rex's defaults take
  `ctrl+tab` and `ctrl+shift+tab`; the old `config.md` said it binds no `ctrl` key.
- [N:ai] No `decision` links yet: `docs/knowledge/decisions.md` lands in L5, which adds them.
- [N:ai] L4.2: the root `CLAUDE.md` is 33 lines; `rex/`, `nvim/`, `zsh/` and `claude/` each get
  one (13–17 lines) from `tech-stack.md`, which goes. The size check reads its two numbers from
  `claude-md.md`'s limits line, so the rule stays their one author; seen red on a 47-line
  `rex/CLAUDE.md`, an 87-line rule and a reworded limits line.
- [N:ai] The map points at `docs/guide.md` until L5 writes `docs/knowledge/architecture.md`.

## L5 — Architecture, decisions, glossary

### Shape

`docs/knowledge/architecture.md`: how config reaches the machine (a folder link, a file link, a
copy, a run once), what proves a change, the toolkit's layout; how to use the stack stays in
`docs/guide.md`. `decisions.md`: seven entries in #97's seven fields. `glossary.md`: the stack's,
the proof's and the lab's words. Rules, `CLAUDE.md` files and `sdd.md` link their decision.

### Notes

- [N:ai] Every relative Markdown link outside the old ticket resolves, anchors included: a script
  over `git ls-files '*.md'` found 0 broken.
- [N:ai] The root `CLAUDE.md` gains #97's line on reading a decision before changing it (36 lines).

## L6 — Permissions and plugins

### Shape

`.claude/settings.json` already splits allow, ask and deny, stricter on push than #97: every
`git push` asks and `--force` is denied. What #97 adds that this repo lacks: the plugins whose
skills overlap `/lab` turned off at project level, not only on one machine.

### Notes

- [N:ai] The visible check was wrong: `git push --force` is denied here, not asked, which is
  stricter. No permission line changes.
- [N:ai] `code-review-anthropics`, `code-simplifier` and `commit-commands` were off only in the
  owner's user settings; `pr-review-toolkit` joins them as in #97. `context7` stays as each machine
  sets it: it looks docs up, which no part of `/lab` does.

## Knowledge

## Later

- `Refs: <Notion URL>` still asked by the commit and PR rules — `.claude/rules/commits.md:19`,
  `.github/PULL_REQUEST_TEMPLATE.md:6`, `.claude/agent-patterns/commit-examples.md:21` — done in
  L4.1
- `scripts/check.sh` stays green on a Lua syntax error in a plugin spec (`return {` in
  `nvim/lua/plugins/`): the Neovim load prints `✓` — `scripts/check.sh` Neovim section — open
- No check parses `claude/settings.json` or `claude/keybindings.json`, though `claude/README.md:22`
  says `/check` and CI run `jq` on them — `scripts/check.sh` — open
- `claude/README.md:18` says `keybindings.json` links to `~/.claude/`; `install.sh:146-150` links no
  such file — `install.sh` — open
