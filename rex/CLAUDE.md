# rex

Rex is the terminal and the multiplexer in one closed-source Mac app; a server keeps the sessions.
How to use it: [README.md](README.md); why it replaced Ghostty and Zellij:
[decisions.md](../docs/knowledge/decisions.md#rex-as-terminal-and-multiplexer).

- **`init.lua` holds keys and actions only**, through `rex.bind`, `rex.action` and `rex.call`
  (superlogical.com/rex/docs). Validate with `rex config check rex/init.lua`; `rex keymap` lists
  only what `init.lua` binds, never Rex's defaults, so a default is checked in the docs.
- **A bind stays on `cmd`** ([layers.md](../.claude/rules/config/layers.md)).
- **`settings.plist` is a filtered copy, never edited by hand:** change the setting in Rex's GUI,
  then `make settings-save` and read `git diff rex/settings.plist`; it loads back only by
  `make settings-restore` with Rex quit, since a running Rex writes its values over the import.
- **Rex reaches into Claude Code:** its first launch adds a `SessionStart` hook to
  `claude/settings.json` and the `rex` skill to `~/.claude/skills/`; the hook is kept, as it lets
  Rex name and resume Claude sessions.
- Reload `init.lua` with `rex config reload`; no restart.
