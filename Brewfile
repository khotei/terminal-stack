# terminal-stack — Homebrew bundle. Install everything with:  brew bundle
# Verify the file:  brew bundle check   ·   list deps:  brew bundle list
# Update the stack's tools later:  make update
# Names verified against Homebrew. Reference: docs/install.md

# ══════════════════════════════════════════════════════════════════════
# THE STACK
# ══════════════════════════════════════════════════════════════════════

# ── terminal + multiplexer ────────────────────────────────────────────
cask "rex-app"                          # Rex, not `brew "rex"` (an unrelated tool) — rex/README.md

# ── editor / shell / prompt ───────────────────────────────────────────
brew "neovim"
brew "starship"
brew "zsh-vi-mode"                       # Vim editing on the command line (zsh/vi-mode.zsh)

# ── agent ─────────────────────────────────────────────────────────────
cask "claude-code"                      # the whole point — Claude Code, runs in a Rex pane

# ── companion CLIs (wired into the shell + editor) ────────────────────
brew "zoxide"                           # smarter cd
brew "atuin"                            # shell history
brew "fzf"                              # fuzzy finder
brew "fd"                               # fast find
brew "ripgrep"                          # fast grep
brew "lazygit"                          # git TUI
brew "yazi"                             # file manager TUI
brew "jq"                               # JSON (Claude Code statusline)
brew "eza"                              # modern ls (zsh/aliases.zsh)
brew "bat"                              # better cat / man pager (zsh/tools.zsh)
brew "zsh-autosuggestions"             # grey inline history suggestions (zsh/plugins.zsh)
brew "zsh-syntax-highlighting"         # colour the command line as you type (must load last)
brew "fzf-tab"                         # Tab completion becomes an fzf picker

# ── validators / formatters (used by /check + CI) ─────────────────────
brew "stylua"                           # Lua formatter (nvim)
brew "shfmt"                            # shell formatter

# ── git / containers (the SDD workflow + the sandbox) ─────────────────
brew "gh"                               # PRs, the SDD loop
cask "docker-desktop"                   # the `make try` sandbox
tap  "pulumi/tap", trusted: true        # pulumi.com/docs/install: install from the vendor tap, not core
brew "pulumi/tap/pulumi"                # infra as code

# ── fonts ─────────────────────────────────────────────────────────────
cask "font-symbols-only-nerd-font"      # icon fallback for Rex / Starship / LazyVim
cask "font-jetbrains-mono-nerd-font"    # a full Nerd Font (fallback / free alternative)
cask "font-maple-mono-nf"               # the Rex terminal font (set in Rex Settings)
cask "font-libron"                      # reading serif, not for Rex: proportional, no Cyrillic
# Dank Mono (a former terminal font) is not on Homebrew — it's bundled under
# fonts/ and installed by ./install.sh (see fonts/README.md for its license).

# ══════════════════════════════════════════════════════════════════════
# PERSONAL — apps used to actually drive the machine
# ══════════════════════════════════════════════════════════════════════
brew "mas"                              # Mac App Store CLI (for the `mas` lines below)

cask "google-chrome"                    # browser
cask "claude"                           # Claude desktop app (distinct from claude-code above)
cask "notion"                           # the SDD specs/hub live here
cask "obsidian"                         # notes
cask "telegram"                         # chat
cask "whatsapp"                         # word chat
cask "tailscale-app"                    # work VPN
cask "vorssaint"                        # launcher, window switcher + layout, screenshots, system monitor
cask "hiddenbar"                        # menu-bar declutter
cask "languagetool-desktop"             # grammar
mas  "OS Cleaner Pro", id: 1084211765

# ══════════════════════════════════════════════════════════════════════
# DEVELOPMENT — tooling beyond the terminal stack
# ══════════════════════════════════════════════════════════════════════
tap  "oven-sh/bun", trusted: true
brew "bun"                              # JS runtime / package manager
brew "fnm"                              # fast Node version manager — wired in zsh/tools.zsh; bootstrap installs an LTS. Provides node for the Neovim TS LSP (mason → vtsls).
