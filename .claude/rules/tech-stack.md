---
paths:
  - "rex/**"
  - "nvim/**"
  - "zsh/**"
  - "git/**"
  - "lazygit/**"
  - "claude/**"
  - "cursor/**"
  - "jetbrains/**"
  - "macos/**"
  - "chrome/**"
  - "Brewfile"
---

# Tech stack

A terminal-first dev environment. Each tool owns one layer; the configs wire them into a coherent
whole. Install via **Homebrew** (`@.claude/rules/workflow/tooling.md`). Always cite the upstream doc for a
config key — **never invent one** (`@.claude/rules/config/keys.md`).

| Layer | Tool | Config | Notes |
|---|---|---|---|
| **Terminal + multiplexer** | **Rex** | `rex/init.lua` → `~/.config/rex/` | Native Mac app drawn with libghostty; a server keeps sessions. **Lua** for keys and actions; theme, font and notifications are GUI settings saved to `rex/settings.plist`. Binds `cmd` keys only, so every `ctrl` key reaches nvim and Claude Code. Closed source. Docs: superlogical.com/rex/docs. |
| **Editor** | **Neovim + LazyVim** | `nvim/` → `~/.config/nvim/` | **Lua** config on the **lazy.nvim** plugin manager; LazyVim is the distro/preset on top. Entry `init.lua`; plugins as lazy.nvim specs under `lua/plugins/*.lua`, settings under `lua/config/`. Docs: lazyvim.org, neovim.io. |
| **Shell** | **zsh + Starship** | `zsh/.zshrc`, `zsh/*.zsh`, `zsh/starship.toml` | zsh as the login shell; **Starship** the cross-shell prompt (`starship.toml`). Thin `.zshrc` sourcing role files (`env.zsh`, `aliases.zsh`, `prompt.zsh`). Docs: starship.rs. |
| **Agent** | **Claude Code** | `.claude/` | Lives in a multiplexer pane; runs the ticket loop (`docs/knowledge/sdd.md`). The `.claude/` toolkit + rules are themselves config in this repo. |

## Shell companion tools

The shell layer wires together a set of standard CLIs (installed via Homebrew):

- **zoxide** — smarter `cd` (frecency-ranked jumps).
- **atuin** — shell history (searchable, optionally synced).
- **fzf** — fuzzy finder; powers history/file pickers.
- **fd** — fast `find` replacement; **ripgrep** (`rg`) — fast `grep`.
- **lazygit** — TUI git client (often bound in nvim and/or a Rex pane).
- **yazi** — TUI file manager.

These are runtime dependencies the configs reference (aliases, fzf keybinds, nvim integrations), not
themselves configured by their own files in this repo unless a feature adds one.

## The keyboard-layer contract

Rex and Neovim own keyboard input, with macOS and Vorssaint above them; they **must not
collide**. The contract lives in `@.claude/rules/config/keys.md`.

## Platform

Primary target is **macOS** (Homebrew, Rex). Most of the stack is cross-platform (Linux); where
a key or install step is macOS-specific, note it at the site.
