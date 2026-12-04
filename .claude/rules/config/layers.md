---
paths:
  - "rex/**"
  - "vorssaint/**"
  - "nvim/**"
  - "zsh/**"
  - "claude/**"
  - "cursor/**"
  - "jetbrains/**"
  - "macos/**"
---

# The keyboard layers

A key reaches a layer only if every layer above leaves it free:

```
macOS + Vorssaint (global keys) ──▶ Rex (cmd keys) ──▶ nvim · zsh · Claude Code (ctrl keys, leader)
```

### rex-binds-cmd-only
- **Subject:** a Rex binding.
- **Requirement:** it stays on `cmd`, and never takes a `ctrl` key nvim, zsh or Claude Code uses
  daily.
- **Applicability:** Rex's own defaults take `ctrl+tab` and `ctrl+shift+tab` (next and previous
  tab, `docs/knowledge/rex-vs-zellij.md`); every other `ctrl` key reaches the program.
- **Purpose:** no lock mode to remember: the program gets its `ctrl` keys as they are
  ([decision](../../../docs/knowledge/decisions.md#rex-binds-cmd-keys)).

### no-key-a-layer-above-takes
- **Subject:** a new binding in any layer.
- **Requirement:** it takes no key a layer above already takes: macOS's (`ctrl+space` switches
  the input source), Vorssaint's (`vorssaint/settings.plist`), Rex's (`rex keymap` for
  `init.lua`, Rex's docs for its defaults).
- **Purpose:** a key a layer above takes never arrives, and nothing reports it.

### one-keymap-per-tool
- **Subject:** where a tool's bindings live.
- **Requirement:** in one file per tool: Rex in `rex/init.lua`, nvim in
  `nvim/lua/config/keymaps.lua` and the `keys` of its plugin specs; never copied into a rule or a
  `CLAUDE.md`.
- **Purpose:** the owning file is the one place to check for a collision, and a copy goes stale on
  the next rebind.

### a-collision-is-read-not-validated
- **Subject:** a collision across layers.
- **Requirement:** it is found by reading the keymaps of the layers above and below, before the
  bind is written; no validator catches it.
- **Purpose:** a bind is valid in isolation and still shadows another layer's key.
