# Vorssaint

The Mac-level utility layer. One menu-bar app takes over from three:

| Was | Now, in Vorssaint |
|---|---|
| Raycast | Command Bar (launcher) and Window layout (thirds) |
| AltTab | App switcher |
| Shottr | Screen capture |

Activity Monitor stays in macOS, but the System monitor takes its place day to day.

- **Install:** `cask "vorssaint"` in the [`Brewfile`](../Brewfile) (Apple Silicon, macOS 14+)
- **Upstream:** [github.com/vorssaint/vorssaint-utils](https://github.com/vorssaint/vorssaint-utils)

## First setup

Do this once, from the menu-bar icon → Settings.

1. **Grant permissions when asked.** Accessibility covers the switcher, window layout and Dock.
   Screen Recording covers window previews and screenshots
   ([PERMISSIONS.md](https://github.com/vorssaint/vorssaint-utils/blob/main/docs/PERMISSIONS.md)).
2. **Give the Command Bar a shortcut.** It starts with none.
3. **Bind Left 2/3 and Right 1/3** in Window layout. They are the two splits
   [`chrome/README.md`](../chrome/README.md) uses.
4. **Leave the Super key and the macOS shortcut takeover off for now.** They would add a
   keyboard layer above Rex and Neovim. Check each binding first against Rex's `cmd` keys
   (command palette, `shift+cmd+p`, or [`rex/README.md`](../rex/README.md)). Also keep off
   `Ctrl+Space`: macOS uses it to switch input source.

## Keeping the settings in git

Vorssaint reads `~/.config/vorssaint/settings.plist` at every launch
([TROUBLESHOOTING.md → Keeping settings in your dotfiles](https://github.com/vorssaint/vorssaint-utils/blob/main/docs/TROUBLESHOOTING.md#keeping-settings-in-your-dotfiles)),
so it works like our other configs: the file lives in the repo and a symlink puts it in place.

```
vorssaint/settings.plist ──symlink (install.sh)──▶ ~/.config/vorssaint/settings.plist ──launch──▶ app
                         ◀──make settings-save──  Vorssaint --export-settings
```

- **Restore:** `./install.sh` links the file; the next launch of Vorssaint applies it. Quit and
  reopen the app to apply it now.
- **Save:** `make settings-save` runs `Vorssaint --export-settings` into a temp file and trims it
  into `vorssaint/settings.plist` ([`scripts/app-settings.sh`](../scripts/app-settings.sh)). It
  keeps the backup version and the `settings` dictionary, and drops what must not be public:
  the text snippets and this Mac's audio device ids. The same command saves Rex's settings
  ([`rex/README.md`](../rex/README.md)).

**Gotcha: the file wins at every launch.** The app never writes it on its own. If you change a
setting in the app and don't save, the next launch brings back the value in the file. After every
change in Settings:

1. `make settings-save`
2. `git diff vorssaint/settings.plist`
3. Commit.
