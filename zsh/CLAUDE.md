# zsh

zsh with Starship. How to use it: [README.md](README.md). `install.sh` links `.zshrc` to `$HOME`,
each `*.zsh` to `~/.config/zsh/` on its own, and `starship.toml` to `~/.config/`.

- **`.zshrc` stays thin:** it sources the role files in a fixed order, `env` first and `plugins`
  last; a new concern is a new role file added to that list, never a block in `.zshrc`.
- **`~/.zshrc.local` is the machine's own:** secrets and per-machine paths go there, never into a
  committed file; it is sourced after the role files.
- **`$REX_BIN_DIR` goes first on `PATH`, as the last line of `.zshrc`,** so no startup file puts
  another `rex` ahead of the one matching the running server.
- Colours are ANSI slots, as in nvim, so Rex's theme flip repaints the prompt and the tools.
- Validated by `zsh -n`; formatted by `shfmt` as a soft gate, which may misread zsh syntax.
