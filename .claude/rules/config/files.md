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
  - "install.sh"
  - "docs/**"
---

# Files and folders

### a-folder-per-tool
- **Subject:** a tool's config.
- **Requirement:** one top-level folder per tool, laid out as the tool reads it under `~/.config`
  or `$HOME`; `install.sh` links it there. A file the tool names (`init.lua`, `starship.toml`,
  `settings.plist`) keeps that name.
- **Purpose:** the path alone tells which tool a file configures.

### one-file-owns-a-concern
- **Subject:** a concern within a tool (its keymap, its options, one plugin).
- **Requirement:** one file owns it; an entrypoint stays thin and sources or requires role files
  (`.zshrc` sources `env.zsh`, `aliases.zsh`, `prompt.zsh`; nvim's `lua/plugins/<name>.lua` holds
  one plugin's spec).
- **Purpose:** the same concern always reads from the same place, so a change finds one file.

### kebab-case-names
- **Subject:** a file name we author.
- **Requirement:** kebab-case for a multi-word name (`vi-mode.zsh`, `neo-tree.lua`); a single word
  stays a single word.
- **Purpose:** one naming scheme across tools.

### gui-settings-by-copy
- **Subject:** a setting a tool keeps only in its GUI (Rex's theme and font, Vorssaint's
  shortcuts).
- **Requirement:** it reaches git by `make settings-save` into the tool's folder, and back by
  `make settings-restore`; the diff is read before it is committed.
- **Purpose:** a link cannot carry them back: cfprefsd rewrites Rex's plist over a symlink, and
  Vorssaint reads its file but never writes it
  ([decision](../../../docs/knowledge/decisions.md#config-linked-gui-settings-copied)).
