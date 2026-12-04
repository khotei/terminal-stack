# Rex

The terminal and the multiplexer, in one Mac app. It replaced Ghostty and Zellij on 2026-12-04;
why, and what we gave up: [docs/knowledge/rex.md](../docs/knowledge/rex.md). Every Zellij key and
feature next to Rex's: [docs/knowledge/rex-vs-zellij.md](../docs/knowledge/rex-vs-zellij.md).

- **Install:** `cask "rex-app"` in the [`Brewfile`](../Brewfile). `brew "rex"` is an unrelated tool.
- **Docs:** [superlogical.com/rex/docs](https://www.superlogical.com/rex/docs)

## Keys we use daily

Rex binds only `cmd` keys, so every `ctrl` key reaches Neovim and Claude Code. There is no lock
mode to remember. Full list: command palette (`shift+cmd+p`) or the
[Mac actions reference](https://www.superlogical.com/rex/docs/reference/mac-actions).

| Key | Does |
|---|---|
| `cmd+d` / `shift+cmd+d` | split right / down |
| `alt+cmd+arrows` | move focus; a zoomed pane stays zoomed ([`init.lua`](init.lua)) |
| `shift+cmd+enter` | zoom the pane |
| `cmd+t` · `alt+cmd+w` | new tab · close tab |
| `cmd+n` · `cmd+k` | new session · switch session |
| `cmd+.` | Activity: which agent works, waits or is done |
| `shift+cmd+c` | copy mode (vi keys: `v`, `y`, `/`) |
| `cmd+f` | find in the scrollback |
| `cmd+/` | sidebar |

## Where the settings live, and how they reach git

Rex keeps settings in two places, and each gets back from the repo its own way.

```
rex/init.lua        ──symlink (install.sh)──▶ ~/.config/rex/init.lua          keys, Lua actions
rex/settings.plist  ◀──make settings-save──   ~/Library/Preferences/          theme, font,
                    ──make settings-restore─▶   com.superlogical.rex.plist    notifications, tabs
```

- **`init.lua` is a plain file.** `install.sh` links the whole folder to `~/.config/rex`, so an edit
  in the repo is live after `rex config reload`. Check it with `rex config check rex/init.lua`
  (also run by `make check-local`).
- **The GUI settings can't be a symlink.** macOS's preferences daemon rewrites the plist and would
  replace a link with a file. So we copy them:
  - `make settings-save` exports the `com.superlogical.rex` domain and keeps only what you set in
    Settings: the `Workspace.*` keys (theme pair, font and size, tab and sidebar layout,
    notifications), the agent and server switches and the updater. Window frames, session ids and
    the Activity history stay out.
  - `make settings-restore` merges `settings.plist` into the domain with `defaults import`. **Quit
    Rex first** (`cmd+q`): a running Rex writes its own values back over the import. The script
    refuses to run while Rex is open.
- **The key names are not documented upstream.** They are what Rex 1.0.0 writes. After a Rex update,
  run `make settings-save` and read `git diff rex/settings.plist` before committing.

After changing anything in Rex Settings:

1. `make settings-save`
2. `git diff rex/settings.plist`
3. Commit.

## Claude Code integration

Rex's first launch added two things outside this folder:

- the `rex` skill in `~/.claude/skills/rex`;
- a `SessionStart` hook in [`claude/settings.json`](../claude/settings.json) that calls
  `rex __internal session-start`. It does nothing outside Rex. Through it, Rex shows Claude's state
  in Activity and resumes the same conversation after a restart.

Inside Rex, the `rex` CLI is on `PATH` through `REX_BIN_DIR`; [`zsh/.zshrc`](../zsh/.zshrc) puts it
first, as the [CLI docs](https://www.superlogical.com/rex/docs/automate/cli#path) ask.
[`cc-worktree`](../claude/cc-worktree.sh) uses it to open a Rex session in a new worktree.

## Remember

- Keys and actions: `rex/init.lua`, symlinked. Theme, font, notifications: `rex/settings.plist`,
  copied by `make settings-save` and `make settings-restore`.
- Quit Rex before restoring.
- Rex binds `cmd` only; never give it a `ctrl` key nvim or Claude Code uses.
