---
paths:
  - "scripts/**"
  - "*.sh"
  - "Makefile"
  - "Brewfile"
  - "Dockerfile"
  - ".github/workflows/**"
---

# Tooling

### brewfile-lists-the-stack
- **Subject:** a tool the configs start to rely on.
- **Requirement:** it goes into the `Brewfile` in the same commit; `brew bundle` installs it and
  `make bootstrap` takes a fresh Mac there. `zsh` ships with macOS.
- **Purpose:** a fresh machine gets every tool the config names, with no step done by hand.

### one-list-of-validators
- **Subject:** a validator.
- **Requirement:** it goes into `scripts/check.sh`, never into a doc; the script skips and notes
  one whose tool is not installed. `make check-local`, `make check` (the Linux sandbox), CI,
  `/check` and the implementer's hook all run it.
- **Purpose:** local, CI and agent never drift apart
  ([decision](../../../docs/knowledge/decisions.md#one-list-of-validators)).

### check-seen-red
- **Subject:** a change to a validator or a hook.
- **Requirement:** it is first seen red on a probe of the break it catches, reverted after.
- **Purpose:** a check that never failed proves nothing.

### formatters-are-soft
- **Subject:** `stylua` (Neovim Lua) and `shfmt` (shell).
- **Requirement:** a formatting diff is a soft fail: `stylua --check` and `shfmt -d` report it,
  `stylua` and `shfmt -w` fix it; the load validators are the hard gate.
- **Purpose:** style never blocks a config that loads.

### no-commit-hook
- **Subject:** validation on `git commit`.
- **Requirement:** none; CI runs `scripts/check.sh` on every PR and every push to `main`, and
  `/lab` runs it before each round.
- **Purpose:** a commit stays fast, and every change still passes the check before it merges.
