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
---

# Config keys

### never-invent-a-key
- **Subject:** every key, keybind, action, Lua option or shell setting written into config.
- **Requirement:** it is citable in the tool's upstream docs (superlogical.com/rex/docs,
  lazyvim.org, neovim.io, starship.rs, a plugin's README) and present in the installed version;
  one that cannot be cited is a `[TBD]` in the step's Notes, never a guess.
- **Purpose:** a guessed key is the likeliest silent break: a typo'd Lua option or plugin field
  is usually ignored, and `rex config check` loads an action bound to a name no client has.

### the-installed-version-wins
- **Subject:** a key the website documents.
- **Requirement:** confirm it against the installed version before writing it: `rex config check`,
  `rex keymap`, `starship print-config --default`, `:h <option>` in nvim, a plugin's source
  under `~/.local/share/nvim/lazy/<plugin>/`.
- **Purpose:** the website documents the latest release, which may be ahead of, or behind, what
  Homebrew installed.

### no-default-restated
- **Subject:** a setting equal to the tool's or LazyVim's default.
- **Requirement:** it is not written.
- **Purpose:** a restated default hides which lines are choices, and pins a value the tool may
  improve.

### no-secret-committed
- **Subject:** a secret or a machine-local value.
- **Requirement:** it lives in a git-ignored sibling (`zsh/.zshrc.local`,
  `.claude/settings.local.json`, `*.local`), never in a committed file.
- **Purpose:** the repo is public: every committed line is world-readable.
