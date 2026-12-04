# 🐳 Sandbox & validation

A disposable **Linux container** to spin up and try the stack without touching your machine, plus the
**shared validator** that gates every PR. Feature: `F-META-001`.

> **Why not Rex too?** Rex, the terminal and multiplexer, is a **macOS app** — it draws a window, it
> doesn't run *inside* a shell. So it can't live in a headless Linux container. The sandbox covers
> everything that runs *inside* the terminal — **Neovim, zsh, Starship** and the companion CLIs. Rex's
> config is validated separately by `rex config check rex/init.lua` on a Mac with Rex installed (the
> validator notes-skips it everywhere else).

---

## Quick start

```sh
make try      # build + drop into an interactive zsh in the sandbox (repo mounted live)
make check    # run the validators inside the sandbox (Linux-accurate)
make clean    # remove the image
make help     # list targets
```

The repo is **bind-mounted** at `/work`, so edits on your host are live in the container — change a
config, re-run, see the result. Nothing is installed on your machine.

## What's in the image

`debian:bookworm-slim`, arch-aware (builds natively on Intel **and** Apple Silicon):

| Tool | Source | Role |
|---|---|---|
| **Neovim** | `stable` release tarball | editor |
| **zsh** + **Starship** | apt + install script | shell + prompt |
| ripgrep · fd · fzf · zoxide | apt | companion CLIs |

The sandbox includes **Neovim** and **zsh + Starship** (plus the companion CLIs). On start,
[`scripts/entrypoint.sh`](../scripts/entrypoint.sh) symlinks whatever config layers the repo has into
`~/.config`, **skipping any that are absent**. Rex is host-only — the terminal itself isn't run
inside the container.

> **Note:** the image carries the core in-terminal layers (Neovim, zsh, Starship,
> ripgrep/fd/fzf/zoxide/atuin). The newer power-ups — **eza**/**bat** and the zsh plugins
> (autosuggestions, syntax-highlighting, fzf-tab) — are **not** baked into the sandbox; install them
> via `brew bundle` on a real machine.

## Validation — `scripts/check.sh`

One script is the **single source of validation truth**, run identically by `make check`, by CI, and
by the `/check` Claude skill ([`.claude/skills/check/SKILL.md`](../.claude/skills/check/SKILL.md)) — so
local and CI never drift.

**Contract:** run each tool's validator **iff** both the config and the tool are present; otherwise
print a `↷ skip` note. Exit non-zero **only on a real failure**. Style gates (`stylua`, `shfmt`) are
soft — they warn, never fail.

| Layer | Validator | Gate |
|---|---|---|
| Rex | `rex config check rex/init.lua` | hard (macOS-only → skipped in the container and CI) |
| App settings | `plutil -lint` on `rex/settings.plist`, `vorssaint/settings.plist` | hard |
| Neovim | `nvim --headless -u nvim/init.lua +qa` (timeout-guarded) | hard |
| Shell | `zsh -n <file>` per `zsh/*.zsh`, `zsh/.zshrc` | hard |
| Lua style | `stylua --check nvim/` | soft |
| Shell style | `shfmt -d zsh/` | soft |

> **Neovim caveat:** loading a LazyVim config triggers first-run plugin bootstrap (network). The
> validator is a timeout-guarded load and may pull plugins; CI caching / a lighter check will be
> tuned when the **Editor** feature lands.

## CI

[`.github/workflows/ci.yml`](../.github/workflows/ci.yml) runs on every PR and every push to `main`:
it installs the same toolchain and runs `scripts/check.sh`. No separate CI logic — the script *is*
the gate.

## References

- Neovim releases — `stable`, `nvim-linux-<arch>.tar.gz` · <https://github.com/neovim/neovim/releases>
- Starship install — <https://starship.rs/install.sh>
