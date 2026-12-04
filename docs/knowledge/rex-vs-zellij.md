# Rex vs Zellij: keys and features side by side

This page keeps what we knew about Zellij and puts Rex next to it, so a Zellij habit finds its Rex
key (or learns it has none). Why we moved and what we gave up is in [rex.md](rex.md); this page is
the lookup table.

**How to read it.**

- **Zellij** is version 0.46.1. Its column shows **our** key where our retired `zellij/config.kdl`
  changed it, marked *(ours)*, then the 0.46.1 default after `/`. Otherwise it is the default from
  `zellij setup --dump-keybinds default`. The config was removed with the switch to Rex; it lives
  in git history.
- **Zellij is modal.** Each group names the key that enters its mode; the keys in the rows are
  then pressed inside that mode, one at a time. `Alt+…` keys work from Normal mode directly.
- **Rex** binds `cmd+…` keys with no modes. Its column is the default shortcut from
  [Mac Actions](https://www.superlogical.com/rex/docs/reference/mac-actions), as Rex writes it
  (`shift+cmd+d`). The last column is the action id, linked to its entry; bind any id to a key in
  `rex/init.lua` with `rex.bind`. Shorthand: `shift+w/b/e` is three keys with one modifier, and
  `cmd+1` is `cmd+[Digit1]` in the docs.
- **—** means the docs list no key or no equivalent. An action id with no key runs from the
  command palette (`shift+cmd+p`) or `rex do <id>`.
- **Words.** Zellij pane = Rex pane (a *block* in Rex's API); Zellij tab = Rex tab (a *window* in
  Rex's API); a session is a session in both
  ([taxonomy](https://www.superlogical.com/rex/docs/automate/cli#taxonomy)).

## Keys

### Modes, lock and the palette

Zellij enters each mode with a Ctrl key; Rex has no modes by default but lets
[`init.lua` define them](https://www.superlogical.com/rex/docs/customize/key-modes) and
[tmux-style sequences](https://www.superlogical.com/rex/docs/customize/key-sequences).

| Action | Zellij key (ours / default) | Rex key | Rex action |
|---|---|---|---|
| Lock: hand every key to the pane | `Ctrl+q` *(ours)* / `Ctrl+g` | — (Rex takes only `cmd` keys) | — |
| Unlock (Locked → Normal) | `Ctrl+q` *(ours)* / `Ctrl+g` | — | — |
| Quit Zellij | — *(ours, `Ctrl+q` took it)* / `Ctrl+q` | — | — |
| Leave the current mode | `Enter`, `Esc` | `esc` | [`client.mode.exit`][client.mode.exit] |
| Enter a named mode | the mode keys below | — | [`client.mode.enter`][client.mode.enter] |
| Leave every mode | — | — | [`client.mode.exit_all`][client.mode.exit_all] |
| tmux-style prefix mode | `Ctrl+b` | — (write `ctrl+b>…` sequences) | — |
| Command palette | — | `shift+cmd+p` | [`client.palette.toggle`][client.palette.toggle] |
| Show key hints | status bar, always | setting "Show Key Sequence Hints" | [`client.setting.terminal.keyboard.sequence_hints`][client.setting.terminal.keyboard.sequence_hints] |
| Rebind a key from the UI | settings screen (`Ctrl+t o c` *(ours)* / `Ctrl+o c`) | — | [`client.shortcuts.edit`][client.shortcuts.edit] |

### Pane

Mode: `Ctrl+;` or `Ctrl+t p` *(ours)* / `Ctrl+p`. Our config freed `Ctrl+p` for nvim and
Claude Code.

| Action | Zellij key (ours / default) | Rex key | Rex action |
|---|---|---|---|
| New pane, best fit | `n`; `Alt+n` | `cmd+enter` | [`pane.split.auto`][pane.split.auto] |
| Split right | `r` | `cmd+d`, `shift+cmd+right` | [`pane.split.right`][pane.split.right] |
| Split down | `d` | `shift+cmd+d`, `shift+cmd+down` | [`pane.split.down`][pane.split.down] |
| Split left | — | `shift+cmd+left` | [`pane.split.left`][pane.split.left] |
| Split up | — | `shift+cmd+up` | [`pane.split.up`][pane.split.up] |
| Split, direction as argument | — | — | [`pane.split`][pane.split] |
| New stacked pane | `s` | — | — |
| Stack titles: row ⇄ column | `Shift+s` | — | — |
| Close pane | `x` | `cmd+w` | [`pane.close`][pane.close], [`client.close`][client.close] |
| Close other panes | — | — | [`pane.close_others`][pane.close_others] |
| Reopen the last closed pane | — | `shift+cmd+t` | [`session.undo_close`][session.undo_close] |
| Focus left / down / up / right | `h j k l`, arrows; `Alt+h j k l`, `Alt+arrows` (`h`/`l` cross into the next tab) | `alt+cmd+left/down/up/right` (ours keep zoom, `rex/init.lua`) | [`pane.focus.left`][pane.focus.left], [`.down`][pane.focus.down], [`.up`][pane.focus.up], [`.right`][pane.focus.right] |
| Focus a pane by id | — (`zellij action focus-pane-id`) | — | [`pane.focus`][pane.focus] |
| Focus next pane | `p` | `cmd+]` | [`pane.focus_next`][pane.focus_next] |
| Focus previous pane | — (`zellij action focus-previous-pane`) | `cmd+[` | [`pane.focus_previous`][pane.focus_previous] |
| Back to the last focused pane | `;` (this tab only) | `alt+cmd+[` (any tab or session) | [`client.navigate.back`][client.navigate.back] |
| Forward again | — | `alt+cmd+]` | [`client.navigate.forward`][client.navigate.forward] |
| Fullscreen (zoom) the pane | `f` | `shift+cmd+enter` | [`pane.zoom`][pane.zoom] |
| Fullscreen over the bars too | `Shift+f` | — | — |
| Pane frames on / off | `z` | — (setting "Pane Style") | [`client.setting.interface.panes.density`][client.setting.interface.panes.density] |
| Hide / show the bars | `Shift+z` | — | — |
| Rename pane | `c` | — | [`pane.rename`][pane.rename] |
| Mute the pane's attention | `u` | — (tabs only, see Tab) | — |
| Ignore the pane's new output | `g` | — | — |
| Watch the pane (notify when done or quiet) | `v` | — | — |
| Mark pane into a group | `Alt+p` | — | — |
| Group marking on / off | `Alt+Shift+p` | — | — |

### Floating panes

Same Pane mode as above.

| Action | Zellij key (ours / default) | Rex key | Rex action |
|---|---|---|---|
| New floating pane | `a` | — | [`pane.new_floating`][pane.new_floating] |
| Show / hide all floating panes | `w`; `Alt+f` | `alt+shift+cmd+enter` (minimize all) | [`pane.minimize_all_floating`][pane.minimize_all_floating] |
| Float ⇄ embed the pane | `e` | `alt+cmd+enter` (float) | [`pane.float`][pane.float] |
| Minimize one floating pane | — | `alt+cmd+m` | [`pane.minimize_floating`][pane.minimize_floating] |
| Pin a floating pane on top | `i` | — | — |

### Resize

Mode: `Ctrl+t R` or `Ctrl+; R` *(ours)* / `Ctrl+n`. Our config freed `Ctrl+n` for nvim. Rex has
no default resize key; its docs show a
[resize mode for `init.lua`](https://www.superlogical.com/rex/docs/customize/key-modes#example-resize-mode).

| Action | Zellij key (ours / default) | Rex key | Rex action |
|---|---|---|---|
| Grow toward a side | `h j k l`, arrows | — | [`pane.resize`][pane.resize] (`direction`, `amount`) |
| Shrink from a side | `H J K L` | — | [`pane.resize`][pane.resize] |
| Grow / shrink on all sides | `=` `+` / `-`; `Alt+=` / `Alt+-` | — | — |
| Even out the splits | — | — | [`pane.balance`][pane.balance] |

### Move

Mode: `Ctrl+t m` or `Ctrl+; m` *(ours)* / `Ctrl+h`. Our config freed `Ctrl+h` for nvim.

| Action | Zellij key (ours / default) | Rex key | Rex action |
|---|---|---|---|
| Move pane left / down / up / right | `h j k l`, arrows | `alt+shift+cmd+left/down/up/right` | [`pane.move.left`][pane.move.left], [`.down`][pane.move.down], [`.up`][pane.move.up], [`.right`][pane.move.right] |
| Move pane, direction as argument | — | — | [`pane.move`][pane.move] |
| Rotate pane to the next slot | `n`, `Tab` | — | — |
| Rotate pane to the previous slot | `p` | — | — |
| Swap two panes | — | — (CLI `rex swap`) | — |

### Tab

Mode: `Ctrl+t` (ours and default). Ours also enters the other modes from here: `p` Pane, `m` Move,
`o` Session, `R` Resize.

| Action | Zellij key (ours / default) | Rex key | Rex action |
|---|---|---|---|
| New tab | `n` | `cmd+t` | [`client.tab.new`][client.tab.new] |
| Close tab | `x` | `alt+cmd+w` | [`client.tab.close`][client.tab.close] |
| Close other tabs | — | — | [`client.tab.close_others`][client.tab.close_others] |
| Rename tab | `r` | — | [`client.tab.rename`][client.tab.rename] |
| Next tab | `l`, `j`, `Right`, `Down` | `ctrl+tab`, `shift+cmd+]` | [`client.tab.next`][client.tab.next] |
| Previous tab | `h`, `k`, `Left`, `Up` | `ctrl+shift+tab`, `shift+cmd+[` | [`client.tab.previous`][client.tab.previous] |
| Go to tab 1…9 | `1`…`9` | `cmd+1`…`cmd+9` | [`client.tab.goto`][client.tab.goto] |
| Back to the last tab | `Tab` | — | — |
| Move tab left | `Alt+i` | `ctrl+shift+up` | [`client.tab.move.backward`][client.tab.move.backward] |
| Move tab right | `Alt+o` | `ctrl+shift+down` | [`client.tab.move.forward`][client.tab.move.forward] |
| Move tab, position as argument | — | — | [`client.tab.move`][client.tab.move] |
| Type into every pane of the tab (sync) | `s` | — | — |
| Break pane into a new tab | `b` | — | [`pane.move_to_new_tab`][pane.move_to_new_tab] |
| Break pane into the previous / next tab | `[` / `]` | — (pick a tab) | [`pane.move_to_tab`][pane.move_to_tab] |
| Next / previous swap layout | `Space` / `Shift+Space`; `Alt+]` / `Alt+[` | — | — |
| Mute the tab's attention | `u` | — | [`client.tab.mute`][client.tab.mute] |
| Mark tab as unread | — | `alt+cmd+u` | [`client.tab.unread`][client.tab.unread] |
| Tab into a new window | — | — | [`client.tab.move_to_new_window`][client.tab.move_to_new_window] |
| Tab into the previous / next session | — | — | [`client.tab.move_to_previous_session`][client.tab.move_to_previous_session], [`…next_session`][client.tab.move_to_next_session] |

### Scroll and search

Mode: `Ctrl+s` (ours and default); search is `s` inside it. Rex scrolls and finds without a mode.

| Action | Zellij key (ours / default) | Rex key | Rex action |
|---|---|---|---|
| One line down / up | `j` / `k`, `Down` / `Up` | — | [`client.scroll.lines`][client.scroll.lines] |
| Half a page down / up | `d` / `u` | — | [`client.scroll.pages`][client.scroll.pages] |
| Page down | `Ctrl+f`, `PageDown`, `l`, `Right` | `cmd+pagedown` | [`client.scroll.page_down`][client.scroll.page_down] |
| Page up | `Ctrl+b`, `PageUp`, `h`, `Left` | `cmd+pageup` | [`client.scroll.page_up`][client.scroll.page_up] |
| Scroll to the top | — (`zellij action scroll-to-top`) | `cmd+home` | [`client.scroll.top`][client.scroll.top] |
| Scroll to the bottom | `Ctrl+c` (also leaves the mode) | `cmd+end` | [`client.scroll.bottom`][client.scroll.bottom] |
| Previous / next shell prompt | `[` / `]`; `Alt+wheel` | `cmd+up` / `cmd+down` | [`client.prompt.previous`][client.prompt.previous], [`client.prompt.next`][client.prompt.next] |
| Select the command at the scroll position | `m` | — | — |
| Copy the last command's output | `c` | — | — |
| Open the scrollback in an editor | `e` (ours opens nvim) | — | — |
| Find | `s`, type, `Enter` | `cmd+f` | [`client.find.open`][client.find.open] |
| Next match | `n` | `cmd+g` | [`client.find.next`][client.find.next] |
| Previous match | `p` | `shift+cmd+g` (the docs also list it for Go to Directory) | [`client.find.previous`][client.find.previous] |
| Toggle case / wrap / whole word | `c` / `w` / `o` | — | — |

### Copy and select

Zellij has no keyboard copy mode: select with the mouse (ours copies on select). Rex has a vi-style
copy mode; its keys work only while it is on.

| Action | Zellij key (ours / default) | Rex key | Rex action |
|---|---|---|---|
| Copy on mouse select | `copy_on_select true` *(ours)* / off | setting "Copy on Selection" | [`client.setting.terminal.selection.copy_on_select`][client.setting.terminal.selection.copy_on_select] |
| Copy the selection | mouse select *(ours)*; `Alt+c` commented in the default | — | [`pane.copy`][pane.copy] |
| Paste into the pane | — (the outer terminal pastes) | — | [`pane.paste`][pane.paste] |
| Select all, scrollback included | — | — | [`pane.select_all`][pane.select_all] |
| Enter copy mode | — | `shift+cmd+c` | [`pane.copy_mode.enter`][pane.copy_mode.enter] |
| Leave copy mode | — | `esc`, `q` | [`pane.copy_mode.exit`][pane.copy_mode.exit] |
| Move the cursor | — | `h j k l`, arrows, `w b e`, `shift+w/b/e`, `0`, `home`, `shift+6`, `shift+4`, `end`, `shift+h/m/l`, `ctrl+u/d/b/f/y/e`, `pageup`, `pagedown`, `g`, `shift+g`, `shift+[`, `shift+]` | [`pane.copy_mode.move`][pane.copy_mode.move] |
| Select by char / line / block | — | `v` / `shift+v` / `ctrl+v` | [`pane.copy_mode.select`][pane.copy_mode.select] |
| Jump to the selection's other end | — | `o` | [`pane.copy_mode.swap_ends`][pane.copy_mode.swap_ends] |
| Yank and leave | — | `y`, `enter` | [`pane.copy_mode.yank`][pane.copy_mode.yank] |
| Yank to the end of the line | — | `shift+d` | [`pane.copy_mode.copy_to_line_end`][pane.copy_mode.copy_to_line_end] |
| Search | — | `/`, `shift+/` | [`pane.copy_mode.search`][pane.copy_mode.search] |
| Repeat the search | — | `n`, `shift+n` | [`pane.copy_mode.search_again`][pane.copy_mode.search_again] |
| Find a character in the line | — | `f`, `shift+f`, `t`, `shift+t` | [`pane.copy_mode.find`][pane.copy_mode.find] |
| Repeat the character find | — | `;`, `,` | [`pane.copy_mode.find_again`][pane.copy_mode.find_again] |
| Count before a motion | — | `0`…`9` | [`pane.copy_mode.count`][pane.copy_mode.count] |

### Session

Mode: `Ctrl+t o` *(ours)* / `Ctrl+o`. Our config freed `Ctrl+o` for nvim and Claude Code.

| Action | Zellij key (ours / default) | Rex key | Rex action |
|---|---|---|---|
| Switch session (session manager) | `w` | `cmd+k` | [`session.switch`][session.switch] |
| Fuzzy tree of sessions → tabs → panes | `f` *(ours, choose-tree plugin)* / — | `cmd+p` (Go to Anything, nearest) | [`pane.go_to`][pane.go_to] |
| Go to a session | — | — | [`session.select`][session.select] |
| Back to the previous session | `Tab` | — | — |
| Previous / next session | `Left` / `Right` (history) | — | [`session.previous`][session.previous], [`session.next`][session.next] |
| Jump to the next pane that needs you | `n` | — | — |
| New session | — (`zellij -s NAME`, or the session manager) | `cmd+n` | [`session.new`][session.new] |
| New session on another host | — | `alt+cmd+n` | [`session.new.on_host`][session.new.on_host] |
| Rename session | `r` | — | [`session.rename`][session.rename] |
| Close (kill) session | — (`zellij kill-session`) | — | [`session.close`][session.close] |
| Detach | `d` | — (closing the app leaves sessions on the server) | — |
| Refresh the session list | — | `cmd+r` | [`session.refresh`][session.refresh] |
| Collapse / expand a session in the sidebar | — | — | [`session.collapse`][session.collapse], [`session.expand`][session.expand], [`session.collapse_others`][session.collapse_others] |
| Session card | `i` | — | — |
| Mute the session's attention | `u` | — | — |
| Nested session: host fullscreen | — *(ours, `f` taken)* / `f` | — | — |
| Nested session: focus host / guest | `]` / `[` | — | — |
| Settings | `c` | `cmd+,` | [`client.settings`][client.settings] |
| Plugin manager | `p` | — | — |
| Layout manager | `l` | — | — |
| About | `a` | — | — |
| Share the session in a browser | `s` | — | — |

### Mouse

Zellij's default mouse bindings. Rex's docs list no mouse bindings, only the settings named here.

| Action | Zellij (default) | Rex | Rex action |
|---|---|---|---|
| Focus a pane | click | click; or setting "Focus Follows Mouse" | [`client.setting.interface.splits_focus.focus_follows_mouse`][client.setting.interface.splits_focus.focus_follows_mouse] |
| Select a word / line | double / triple click | — | — |
| Fullscreen a pane | double click on the frame | — | — |
| Resize a pane | `Ctrl`+drag the frame; `Ctrl`+wheel | — | — |
| Draw a floating pane | `Ctrl`+drag the content | — | — |
| Group / ungroup panes | `Alt`+left / `Alt`+right click | — | — |
| Context menu | right click | — | — |
| Jump between prompts | `Alt`+wheel | — | — |
| Trackpad gestures | — | setting "Use Trackpad Gestures" | [`client.setting.interface.keyboard_trackpad.use_gestures`][client.setting.interface.keyboard_trackpad.use_gestures] |

### Rex only: pane tools

| Action | Zellij key | Rex key | Rex action |
|---|---|---|---|
| Go to anything (panes, tabs, sessions) | — | `cmd+p` | [`pane.go_to`][pane.go_to] |
| Go to a directory | — | `shift+cmd+g` | [`pane.go_to_directory`][pane.go_to_directory] |
| Insert a path at the prompt | — | `ctrl+cmd+i` | [`pane.insert_path`][pane.insert_path] |
| Insert a photo / a file | — | — | [`pane.insert_photo`][pane.insert_photo], [`pane.insert_file`][pane.insert_file] |
| Quick Look the files and links on screen | — | `cmd+y` | [`client.quick_look`][client.quick_look] |
| Send a key to the program (defaults: line and word moves) | — (`zellij action send-keys`) | `cmd+backspace`, `cmd+left`, `cmd+right`, `alt+left`, `alt+right` | [`pane.send_key`][pane.send_key] |
| Send the key to a script on the server | — | — | [`client.key.forward`][client.key.forward] |
| View the pane's activity | — | — | [`pane.view_activity`][pane.view_activity] |
| Copy the block id | — | — | [`pane.copy_id`][pane.copy_id] |

### Rex only: sidebar, Activity and view

| Action | Zellij key | Rex key | Rex action |
|---|---|---|---|
| Sidebar on / off | — | `cmd+/` | [`client.sidebar.toggle`][client.sidebar.toggle] |
| Activity: what needs you | — (Zellij's inbox has no default key) | `cmd+.` | [`client.sidebar.activity.toggle`][client.sidebar.activity.toggle] |
| Activity by session / by priority | — | — | [`client.sidebar.activity.by_session`][client.sidebar.activity.by_session], [`…by_priority`][client.sidebar.activity.by_priority] |
| Filter the tabs | — | `alt+cmd+f` | [`client.sidebar.filter.focus`][client.sidebar.filter.focus] |
| Toolbar layout (tabs on top ⇄ sidebar) | — | `shift+cmd+s` | [`client.tab_style.toggle`][client.tab_style.toggle] |
| Reveal the toolbar / the pane header | — | `alt+cmd+t` / `alt+shift+cmd+t` | [`client.toolbar.reveal`][client.toolbar.reveal], [`client.pane_header.reveal`][client.pane_header.reveal] |
| Font bigger / smaller / reset | — | `cmd+=`, `shift+cmd+=` / `cmd+-` / `cmd+0` | [`client.font.increase`][client.font.increase], [`client.font.decrease`][client.font.decrease], [`client.font.reset`][client.font.reset] |
| Change theme / import a Ghostty or iTerm theme | — | — | [`client.theme.change`][client.theme.change], [`client.theme.import`][client.theme.import] |
| Switch light / dark | — (`zellij action toggle-theme`) | — | [`client.appearance.switch_mode`][client.appearance.switch_mode] |
| Reload the config | — | — | [`client.config.reload`][client.config.reload] |
| Copy the config file path | — | — | [`client.config.copy_path`][client.config.copy_path] |
| Dismiss a notice | — (`zellij action dismiss-info-popups`) | `shift+cmd+.` | [`client.notice.dismiss`][client.notice.dismiss] |

### Rex only: windows, hosts and the app

| Action | Zellij key | Rex key | Rex action |
|---|---|---|---|
| New window | — | `shift+cmd+n` | [`client.window.new`][client.window.new] |
| Close window | — | `shift+cmd+w` | [`client.window.close`][client.window.close] |
| macOS full screen | — | `ctrl+cmd+f` | [`client.window.fullscreen.toggle`][client.window.fullscreen.toggle] |
| Close pane, else tab, else window | — | `cmd+w` | [`client.close`][client.close] |
| Show / hide Rex from any app | — | — (record a key in Settings) | [`client.visibility.toggle`][client.visibility.toggle] |
| Quick terminal over any app | — | — (record a key in Settings) | [`client.quick_terminal.toggle`][client.quick_terminal.toggle] |
| Diagnostics | — | `shift+cmd+,` | [`client.diagnostics`][client.diagnostics] |
| Switch / add / remove a host | — | — | [`client.host.switch`][client.host.switch], [`client.host.add`][client.host.add], [`client.host.remove`][client.host.remove] |
| Connect / disconnect a host | — | — | [`client.host.connect`][client.host.connect], [`client.host.disconnect`][client.host.disconnect] |
| Forward a port | — | — | [`client.host.forward_port`][client.host.forward_port] |
| Pair an iPhone or iPad by QR code | — | — | [`client.pair_device`][client.pair_device] |
| Install the agent skill and hooks | — | — | [`client.agents.setup`][client.agents.setup] |
| Restart the server | — | — | [`client.server.restart`][client.server.restart] |
| Install the update / relaunch when idle | — | `shift+cmd+u` / `alt+shift+cmd+u` | [`client.update.accept`][client.update.accept], [`client.update.accept_when_idle`][client.update.accept_when_idle] |

## Features

Every Zellij feature from its [documentation](https://zellij.dev/documentation/) against what Rex
documents. "No" means the Rex docs describe nothing like it.

| Feature | Zellij (link) | Rex (link) | Notes |
|---|---|---|---|
| Modal keys | modes, presets `default` and `unlock-first` ([presets](https://zellij.dev/documentation/keybinding-presets.html)) | `cmd` keys; optional modes and sequences ([key modes](https://www.superlogical.com/rex/docs/customize/key-modes)) | Rex never takes a Ctrl key, so no lock is needed |
| Rebinding | KDL `keybinds`, `bind`, `unbind`, `shared_except` ([keybindings](https://zellij.dev/documentation/keybindings.html)) | Lua `rex.bind`, `rex.unbind` ([shortcuts](https://www.superlogical.com/rex/docs/customize/keyboard-shortcuts)) | `rex keymap` lists the result |
| Custom commands on a key | built-in actions only ([actions](https://zellij.dev/documentation/keybindings-possible-actions.html)) | Lua functions as actions ([custom actions](https://www.superlogical.com/rex/docs/customize/actions)) | ours: focus keeping zoom |
| Layout files | KDL ([layouts](https://zellij.dev/documentation/layouts.html)) | Lua `rex.layout` in a script ([Lua scripts](https://www.superlogical.com/rex/docs/automate/lua-scripts#layouts)) | Rex has no layout file to load at start |
| Swap layouts | yes ([swap layouts](https://zellij.dev/documentation/swap-layouts.html)) | no | |
| Stacked panes | yes ([creating a layout](https://zellij.dev/documentation/creating-a-layout.html)) | no | |
| Floating panes | yes, pinnable ([layouts](https://zellij.dev/documentation/layouts.html)) | yes, minimizable ([mac-actions](https://www.superlogical.com/rex/docs/reference/mac-actions#action-pane-float)) | |
| Fullscreen pane | toggle; stays while focus moves | `pane.zoom`; drops on focus move | ours keeps it ([rex.md](rex.md)) |
| Sync input to all panes | yes (`Ctrl+t s`) | no | |
| Plugins | WebAssembly, plugin manager ([plugins](https://zellij.dev/documentation/plugins.html)) | Lua scripts and server-side block plugins ([server API](https://www.superlogical.com/rex/docs/automate/server-api)) | no Rex equivalent of choose-tree; `cmd+p` comes closest |
| Pipes into plugins | `zellij pipe` ([pipes](https://zellij.dev/documentation/plugin-pipes.html)) | no | |
| Sessions outlive the UI | server per session; detach / attach ([commands](https://zellij.dev/documentation/commands.html)) | one server holds every session ([CLI](https://www.superlogical.com/rex/docs/automate/cli)) | |
| Restore after reboot | layout and commands, run after `Enter` ([resurrection](https://zellij.dev/documentation/session-resurrection.html)) | layout, history, programs that report ([session restore](https://www.superlogical.com/rex/docs/features/session-restore)) | Rex resumes Claude Code through its hook |
| Program resume | `set-resurrect-command` action | OSC 7577 and resume rules ([program resume](https://www.superlogical.com/rex/docs/build/program-resume), [rules](https://www.superlogical.com/rex/docs/customize/resume-rules)) | |
| Session suggestions | by folder and git branch ([suggestions](https://zellij.dev/documentation/session-suggestions.html)) | no | |
| What needs you | attention, inbox, markers, notifications ([inbox](https://zellij.dev/documentation/inbox.html)) | OSC 7501 status, Activity, Dock badge, sounds ([program status](https://www.superlogical.com/rex/docs/build/program-status)) | |
| Watch / mute a pane | per pane, tab, session | mute per tab ([mac-actions](https://www.superlogical.com/rex/docs/reference/mac-actions#action-client-tab-mute)) | |
| Shell integration | OSC 133 prompt marks ([shell integration](https://zellij.dev/documentation/shell-integration.html)) | prompt jumps `cmd+up/down` | |
| Scrollback in an editor | `scrollback_editor` ([options](https://zellij.dev/documentation/options.html)) | no; `rex capture` prints it ([CLI](https://www.superlogical.com/rex/docs/reference/cli)) | |
| Search scrollback | Search mode | `cmd+f` | |
| Copy | mouse, `copy_on_select`, OSC 52 ([options](https://zellij.dev/documentation/options.html)) | mouse, vi copy mode, copy on select | |
| Mouse | bindings, context menu ([mouse](https://zellij.dev/documentation/mouse-bindings.html), [menu](https://zellij.dev/documentation/context-menu.html)) | native app; focus follows mouse, gestures | |
| Themes | KDL themes, light / dark pair ([themes](https://zellij.dev/documentation/themes.html)) | GUI; imports Ghostty and iTerm themes ([settings](https://www.superlogical.com/rex/docs/reference/mac-settings)) | Rex themes are not in `init.lua` |
| Settings screen | yes ([settings screen](https://zellij.dev/documentation/settings-screen.html)) | Settings window `cmd+,` ([settings](https://www.superlogical.com/rex/docs/reference/mac-settings)) | |
| Config in a file | everything, KDL ([configuration](https://zellij.dev/documentation/configuration.html)) | keys and actions, Lua ([config](https://www.superlogical.com/rex/docs/customize/config)) | `rex config check` validates |
| CLI control | `zellij action …` ([CLI actions](https://zellij.dev/documentation/cli-actions.html)) | `rex …`, `rex do` ([CLI reference](https://www.superlogical.com/rex/docs/reference/cli)) | |
| Run a command in a pane | `zellij run`, `zellij edit` ([run](https://zellij.dev/documentation/zellij-run-and-edit.html)) | `rex run`, `rex split` | |
| Events and waiting | `zellij subscribe`, `events` ([subscribe](https://zellij.dev/documentation/zellij-subscribe.html)) | `rex events`, `rex wait`, `rex.on` ([Lua events](https://www.superlogical.com/rex/docs/automate/lua-events)) | |
| Ask the user from a script | `zellij prompt` ([prompt](https://zellij.dev/documentation/zellij-prompt.html)) | `rex.ui.input`, `rex.ui.pick` ([custom UI](https://www.superlogical.com/rex/docs/customize/custom-ui)) | |
| Agent skill | no | `rex` skill for agents ([agent skill](https://www.superlogical.com/rex/docs/automate/agent-skill)) | |
| Browser | `zellij web` with tokens ([web client](https://zellij.dev/documentation/web-client.html)) | web client origins setting only ([settings](https://www.superlogical.com/rex/docs/reference/mac-settings)) | |
| Read-only viewer | `zellij watch` ([commands](https://zellij.dev/documentation/commands.html)) | no | |
| Several people in one session | `mirror_session` ([options](https://zellij.dev/documentation/options.html)) | shared and login servers ([server modes](https://www.superlogical.com/rex/docs/linux/server-modes)) | |
| Remote machines | run Zellij there over SSH | `ssh://` hosts, Tailscale ([remote access](https://www.superlogical.com/rex/docs/linux/remote-access)) | |
| Nested sessions | host / guest ([nested](https://zellij.dev/documentation/nested-sessions.html)) | no | |
| Own terminal window | `zellij terminal`, tray icon ([Zellij terminal](https://zellij.dev/documentation/zellij-terminal.html)) | the Mac app is the terminal | |
| Quick terminal over any app | no | yes ([settings](https://www.superlogical.com/rex/docs/reference/mac-settings)) | |
| Mobile | no | iOS app ([iOS actions](https://www.superlogical.com/rex/docs/reference/ios-actions)) | iOS testers enroll |
| Platforms | Linux, macOS ([compatibility](https://zellij.dev/documentation/compatibility.html)) | Mac app; Linux, FreeBSD, Windows servers ([installation](https://www.superlogical.com/rex/docs/installation)) | |
| Source | open source | closed source | |

## Remember

- In Zellij you enter a mode, then press letters; in Rex one `cmd` chord does the action.
- Every Ctrl key reaches nvim and Claude Code in Rex, so the `Ctrl+q` lock and the five `unbind`s
  have no Rex counterpart.
- Resize, rename and balance have no default Rex key; bind them in `rex/init.lua`, as a mode if
  you miss Zellij's tapping.
- Zellij still has more pane layout (stacks, swap layouts, sync, pins); Rex has more around the
  app (copy mode, Activity, iOS, quick terminal).
- Before trusting a row, check the installed version: both tools change fast.

<!-- Rex action links: one per action id, anchors from the Mac Actions page. -->

[client.agents.setup]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-client-agents-setup
[client.appearance.switch_mode]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-client-appearance-switch-mode
[client.close]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-client-close
[client.config.copy_path]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-client-config-copy-path
[client.config.reload]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-client-config-reload
[client.diagnostics]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-client-diagnostics
[client.find.next]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-client-find-next
[client.find.open]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-client-find-open
[client.find.previous]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-client-find-previous
[client.font.decrease]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-client-font-decrease
[client.font.increase]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-client-font-increase
[client.font.reset]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-client-font-reset
[client.host.add]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-client-host-add
[client.host.connect]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-client-host-connect
[client.host.disconnect]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-client-host-disconnect
[client.host.forward_port]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-client-host-forward-port
[client.host.remove]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-client-host-remove
[client.host.switch]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-client-host-switch
[client.key.forward]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-client-key-forward
[client.mode.enter]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-client-mode-enter
[client.mode.exit]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-client-mode-exit
[client.mode.exit_all]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-client-mode-exit-all
[client.navigate.back]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-client-navigate-back
[client.navigate.forward]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-client-navigate-forward
[client.notice.dismiss]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-client-notice-dismiss
[client.pair_device]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-client-pair-device
[client.palette.toggle]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-client-palette-toggle
[client.pane_header.reveal]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-client-pane-header-reveal
[client.prompt.next]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-client-prompt-next
[client.prompt.previous]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-client-prompt-previous
[client.quick_look]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-client-quick-look
[client.quick_terminal.toggle]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-client-quick-terminal-toggle
[client.scroll.bottom]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-client-scroll-bottom
[client.scroll.lines]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-client-scroll-lines
[client.scroll.page_down]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-client-scroll-page-down
[client.scroll.page_up]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-client-scroll-page-up
[client.scroll.pages]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-client-scroll-pages
[client.scroll.top]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-client-scroll-top
[client.server.restart]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-client-server-restart
[client.setting.interface.keyboard_trackpad.use_gestures]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-client-setting-interface-keyboard-trackpad-use-gestures
[client.setting.interface.panes.density]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-client-setting-interface-panes-density
[client.setting.interface.splits_focus.focus_follows_mouse]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-client-setting-interface-splits-focus-focus-follows-mouse
[client.setting.terminal.keyboard.sequence_hints]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-client-setting-terminal-keyboard-sequence-hints
[client.setting.terminal.selection.copy_on_select]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-client-setting-terminal-selection-copy-on-select
[client.settings]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-client-settings
[client.shortcuts.edit]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-client-shortcuts-edit
[client.sidebar.activity.by_priority]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-client-sidebar-activity-by-priority
[client.sidebar.activity.by_session]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-client-sidebar-activity-by-session
[client.sidebar.activity.toggle]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-client-sidebar-activity-toggle
[client.sidebar.filter.focus]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-client-sidebar-filter-focus
[client.sidebar.toggle]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-client-sidebar-toggle
[client.tab.close]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-client-tab-close
[client.tab.close_others]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-client-tab-close-others
[client.tab.goto]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-client-tab-goto
[client.tab.move]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-client-tab-move
[client.tab.move.backward]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-client-tab-move-backward
[client.tab.move.forward]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-client-tab-move-forward
[client.tab.move_to_new_window]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-client-tab-move-to-new-window
[client.tab.move_to_next_session]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-client-tab-move-to-next-session
[client.tab.move_to_previous_session]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-client-tab-move-to-previous-session
[client.tab.mute]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-client-tab-mute
[client.tab.new]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-client-tab-new
[client.tab.next]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-client-tab-next
[client.tab.previous]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-client-tab-previous
[client.tab.rename]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-client-tab-rename
[client.tab.unread]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-client-tab-unread
[client.tab_style.toggle]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-client-tab-style-toggle
[client.theme.change]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-client-theme-change
[client.theme.import]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-client-theme-import
[client.toolbar.reveal]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-client-toolbar-reveal
[client.update.accept]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-client-update-accept
[client.update.accept_when_idle]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-client-update-accept-when-idle
[client.visibility.toggle]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-client-visibility-toggle
[client.window.close]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-client-window-close
[client.window.fullscreen.toggle]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-client-window-fullscreen-toggle
[client.window.new]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-client-window-new
[pane.balance]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-pane-balance
[pane.close]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-pane-close
[pane.close_others]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-pane-close-others
[pane.copy]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-pane-copy
[pane.copy_id]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-pane-copy-id
[pane.copy_mode.copy_to_line_end]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-pane-copy-mode-copy-to-line-end
[pane.copy_mode.count]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-pane-copy-mode-count
[pane.copy_mode.enter]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-pane-copy-mode-enter
[pane.copy_mode.exit]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-pane-copy-mode-exit
[pane.copy_mode.find]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-pane-copy-mode-find
[pane.copy_mode.find_again]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-pane-copy-mode-find-again
[pane.copy_mode.move]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-pane-copy-mode-move
[pane.copy_mode.search]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-pane-copy-mode-search
[pane.copy_mode.search_again]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-pane-copy-mode-search-again
[pane.copy_mode.select]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-pane-copy-mode-select
[pane.copy_mode.swap_ends]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-pane-copy-mode-swap-ends
[pane.copy_mode.yank]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-pane-copy-mode-yank
[pane.float]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-pane-float
[pane.focus]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-pane-focus
[pane.focus.down]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-pane-focus-down
[pane.focus.left]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-pane-focus-left
[pane.focus.right]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-pane-focus-right
[pane.focus.up]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-pane-focus-up
[pane.focus_next]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-pane-focus-next
[pane.focus_previous]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-pane-focus-previous
[pane.go_to]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-pane-go-to
[pane.go_to_directory]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-pane-go-to-directory
[pane.insert_file]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-pane-insert-file
[pane.insert_path]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-pane-insert-path
[pane.insert_photo]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-pane-insert-photo
[pane.minimize_all_floating]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-pane-minimize-all-floating
[pane.minimize_floating]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-pane-minimize-floating
[pane.move]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-pane-move
[pane.move.down]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-pane-move-down
[pane.move.left]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-pane-move-left
[pane.move.right]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-pane-move-right
[pane.move.up]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-pane-move-up
[pane.move_to_new_tab]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-pane-move-to-new-tab
[pane.move_to_tab]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-pane-move-to-tab
[pane.new_floating]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-pane-new-floating
[pane.paste]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-pane-paste
[pane.rename]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-pane-rename
[pane.resize]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-pane-resize
[pane.select_all]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-pane-select-all
[pane.send_key]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-pane-send-key
[pane.split]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-pane-split
[pane.split.auto]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-pane-split-auto
[pane.split.down]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-pane-split-down
[pane.split.left]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-pane-split-left
[pane.split.right]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-pane-split-right
[pane.split.up]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-pane-split-up
[pane.view_activity]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-pane-view-activity
[pane.zoom]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-pane-zoom
[session.close]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-session-close
[session.collapse]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-session-collapse
[session.collapse_others]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-session-collapse-others
[session.expand]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-session-expand
[session.new]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-session-new
[session.new.on_host]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-session-new-on-host
[session.next]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-session-next
[session.previous]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-session-previous
[session.refresh]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-session-refresh
[session.rename]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-session-rename
[session.select]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-session-select
[session.switch]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-session-switch
[session.undo_close]: https://www.superlogical.com/rex/docs/reference/mac-actions#action-session-undo-close
