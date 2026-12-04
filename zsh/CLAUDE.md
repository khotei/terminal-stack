# zsh

zsh with Starship. How to use it: [README.md](README.md); where each file is linked:
[architecture.md](../docs/knowledge/architecture.md#how-config-reaches-the-machine).

- **`.zshrc` stays thin:** it sources the role files in a fixed order, `env` first and `plugins`
  last; a new concern is a new role file added to that list, never a block in `.zshrc`.
- **`~/.zshrc.local` is sourced after the role files,** so a machine's own line there overrides
  ours.
- **`$REX_BIN_DIR` goes first on `PATH`, as the last line of `.zshrc`,** so no startup file puts
  another `rex` ahead of the one matching the running server.
- Colours are ANSI slots, as in nvim, so Rex's theme flip repaints the prompt and the tools.
