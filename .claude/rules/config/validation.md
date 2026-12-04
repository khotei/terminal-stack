---
paths:
  - "rex/**"
  - "vorssaint/**"
  - "nvim/**"
  - "zsh/**"
  - "claude/**"
---

# Validation

There are no unit tests here: a config that loads, and does what its keypress should, is the
equivalent of a green test. The validators and what each proves: `scripts/check.sh`.

### a-change-loads-before-done
- **Subject:** a config edit.
- **Requirement:** it is done only when `bash scripts/check.sh` is green for every tool it
  touched; a section that says `skip` proved nothing on this machine.
- **Purpose:** an edit that does not load breaks the stack at its next start.

### a-keypress-is-pressed-by-the-owner
- **Subject:** a behaviour only a keypress shows (a split, a zoom, a mode).
- **Requirement:** the owner presses it; an agent names the key and the result to expect, and
  never claims the press. A validator that a bind parses proves it parses, not what it does.
- **Purpose:** `rex config check` proves the bind loads, not that the pane splits.

### what-no-validator-catches
- **Subject:** a break the check stays green on.
- **Requirement:** read for it by hand: a collision across layers
  ([layers.md](layers.md)); a misspelt field in a plugin's `opts`, which is ignored; a Rex action
  bound to a name no client has, which shows only in `rex keymap`.
- **Purpose:** these pass every validator and fail only at the keyboard.

### reload-before-judging
- **Subject:** a change that "doesn't take".
- **Requirement:** reload it first: Rex `rex config reload` (GUI settings only by
  `make settings-restore`, with Rex quit); Vorssaint at launch; nvim on restart, a plugin change
  after `:Lazy sync`; zsh and Starship in a new shell or `source ~/.zshrc`.
- **Purpose:** each tool reloads differently, and an unloaded change looks like a broken one.
