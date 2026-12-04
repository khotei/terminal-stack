---
paths:
  - "rex/**"
  - "vorssaint/**"
  - "nvim/**"
  - "zsh/**"
  - "git/**"
  - "lazygit/**"
  - "claude/**"
  - "cursor/**"
  - "jetbrains/**"
  - "macos/**"
  - "chrome/**"
  - "docs/**"
---

# Naming & file layout conventions

The repo is organised **by tool**, one top-level folder each, mirroring where the tool reads its
config under `~/.config` (or `$HOME`). The folder name *is* the index — a reader knows which tool a
file configures from its path alone.

## Top-level layout

| Folder | Tool | Maps to (on install) | Primary file |
|---|---|---|---|
| `rex/` | Rex (terminal + multiplexer) | `~/.config/rex/` | `init.lua` (+ `settings.plist`, saved GUI settings) |
| `nvim/` | Neovim / LazyVim (editor) | `~/.config/nvim/` | `init.lua` + `lua/**/*.lua` |
| `vorssaint/` | Vorssaint (Mac utilities) | `~/.config/vorssaint/settings.plist` | `settings.plist` |
| `zsh/` | zsh + Starship (shell) | `$HOME` / `~/.config` | `.zshrc`, `*.zsh`, `starship.toml` |
| `.claude/` | Claude Code (agent) | repo-local | the SDD toolkit + rules |
| `docs/` | reference guides / cheatsheets | repo-local | `*.md` |

> `specs/` does **not** exist: a change's intent, steps and decisions live in its
> `docs/tickets/<date>_<slug>/lab.md` (`.claude/skills/lab/SKILL.md`).

## File naming

- **Rex** reads one Lua file, `init.lua` (keys and actions). Its theme, font and notifications are
  GUI settings, saved to `settings.plist` by `make settings-save` (`rex/README.md`).
- **Vorssaint** reads `settings.plist`, an export trimmed by `make settings-save`.
- **Neovim** files are **Lua** (`.lua`), kebab-case, under `lua/` namespaced by plugin/area
  (LazyVim convention: `lua/plugins/<name>.lua`, `lua/config/*.lua`). The entrypoint is `init.lua`.
- **zsh** files are kebab-case `.zsh` modules (`aliases.zsh`, `env.zsh`, `prompt.zsh`) sourced from
  `.zshrc`, which stays thin. Starship's prompt config is `starship.toml`.
- **Group by concern, not by line count.** A long single file (one giant `.zshrc`, one
  thousand-line keymap) splits into role files sourced/required from a thin entrypoint — so the same
  concern always reads from the same place.

## General

- **kebab-case** for every multi-word filename we author (`git-prompt.zsh`, `dev-split.kdl`,
  `which-key.lua`). Single-word files stay single-word (`env.zsh`, `config`).
- **Match the tool's expected name where it's fixed** — Rex's and Neovim's `init.lua`, Starship's `starship.toml` are named by the tool, not by us; don't rename
  them.
- **Keep the keymap in one place per tool.** Don't scatter Rex binds across files — a single owning file is the keybinding source of truth (see
  `@.claude/rules/comments.md` for the collision invariants).
