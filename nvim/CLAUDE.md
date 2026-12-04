# nvim

Neovim on LazyVim and lazy.nvim, linked whole to `~/.config/nvim`. How to use it:
[README.md](README.md).

- **One plugin per file** in `lua/plugins/<name>.lua`, as a lazy.nvim spec that extends LazyVim's;
  LazyVim's extras are switched on in `lazyvim.json`, never by an import here.
- **Editor maps live in `lua/config/keymaps.lua`**, a plugin's own keys in its spec's `keys`; a
  `ctrl` key here must stay free in Rex ([layers.md](../.claude/rules/config/layers.md)).
- **Colours are the terminal's 16 ANSI slots** (`termguicolors = false`, `lua/config/options.lua`),
  so Rex's light and dark theme repaint the editor: a highlight takes `ctermfg`/`ctermbg` slot
  numbers, never a hex colour, which would not follow the flip
  ([decision](../docs/knowledge/decisions.md#colours-in-ansi-slots)).
- **A plugin option is confirmed in its source** under `~/.local/share/nvim/lazy/<plugin>/`: a
  misspelt field in `opts` is ignored, and the check stays green.
- Lua is formatted by `stylua` (`stylua.toml`); a new or removed plugin needs `:Lazy sync`, and
  `lazy-lock.json` changes with it in the same commit.
