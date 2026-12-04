# terminal-stack

`khotei/terminal-stack` — a public, terminal-first dev environment as config. There is **no
application code**; the "code" is config files for four tools that wire into one workflow:

- **Terminal + multiplexer** — Rex (`rex/init.lua`, Lua; GUI settings in `rex/settings.plist`)
- **Editor** — Neovim / LazyVim (`nvim/`, Lua + lazy.nvim)
- **Shell** — zsh + Starship (`zsh/.zshrc`, `*.zsh`, `starship.toml`)
- **Agent** — Claude Code (`.claude/`), running in a multiplexer pane

Layout is by tool, mirroring `~/.config` (`@.claude/rules/config/files.md`).

## How work happens — the lab

A change of substance runs through the lab, `.claude/skills/lab/SKILL.md`: micro on a branch
alone, macro with a `lab.md` in `docs/tickets/`. The owner starts it with `/lab`; asked for such a
change without it, read that file and follow it as if `/lab <request>` had been typed. A typo, a
version bump and a doc fix are no change of substance. Why it is cut so: `docs/knowledge/sdd.md`.

## Golden rules

1. **Never invent a config key.** Every key/keybind/Lua option/shell setting must be citable upstream
   (superlogical.com/rex/docs · lazyvim.org · neovim.io · starship.rs) and present in the installed
   version. If you can't cite it, it's a `[TBD]`, not a guess. (`@.claude/rules/config/keys.md`)
2. **Configs must validate.** A change isn't done until it loads — run `/check`, which runs
   `scripts/check.sh`, the one list of validators.
3. **No keybinding collisions** across the keyboard layers — macOS/Vorssaint global keys, Rex `cmd`
   keys, the nvim leader must not shadow each other.
4. **Every PR is a reference guide** — annotated per-setting rationale, how to try it, the
   keybinding cheatsheet, and the ticket's requirement mapping (`@.claude/rules/workflow/pull-requests.md`).

## Rules

Each rule loads on its own when a file under its `paths:` is read; `commits.md` loads always.
Open the one a task needs when no matching file is read yet (a PR touches no `.github/` file):

- `@.claude/rules/tech-stack.md` — the four tools + companion CLIs + the keyboard-layer contract.
- `@.claude/rules/config/keys.md` — cross-tool config conventions (never-invent, one-file-owns-one-concern).
- `@.claude/rules/config/validation.md` — validation: how each tool's config is proven to load.
- `@.claude/rules/workflow/tooling.md` — Homebrew install + the validators/formatters.
- `@.claude/rules/config/files.md` — folder/file layout per tool.
- `@.claude/rules/workflow/commits.md` · `@.claude/rules/workflow/pull-requests.md` — commit + PR format.
- `@.claude/rules/config/comments.md` · `@.claude/rules/workflow/claude-md.md` — what earns a comment / a doc line.

## Maintaining these docs

A `CLAUDE.md`/rule caches what the **config cannot say** — the *why*, not the *what*. If a rebind
forces a doc edit, the doc was holding *what*; move it back to the config. Refresh only when a real
change lands, then run `/check`. (`@.claude/rules/workflow/claude-md.md`)
