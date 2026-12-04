# 📖 The developer's guide to terminal-stack

How the four layers combine into **one** workflow — the mental model, how the tools are wired to each
other, and the moves a developer makes to get real work done. Read it top-to-bottom once to get
oriented; come back to the [scenarios](#user-flows) and the
[essential-moves table](#the-essential-moves--and-where-the-full-keys-live) to remember a combo. The
**exhaustive keys for each layer live in that layer's own README** — this guide is the cross-tool story
that ties them together, not a key dump.

> **New here?** Install with [`docs/install.md`](install.md) (or `make try` for a no-install Docker
> sandbox of the in-terminal layers), then start at [First five minutes](#first-five-minutes).

---

## Contents

1. [The mental model](#the-mental-model)
2. [First five minutes](#first-five-minutes)
3. [How the tools work together](#how-the-tools-work-together) — the wiring + the essential-moves table
4. [User flows](#user-flows)
   - [1. Start a project session](#1-start-a-project-session)
   - [2. Find and edit code](#2-find-and-edit-code)
   - [3. Pair with Claude Code](#3-pair-with-claude-code)
   - [4. Git, the fast way](#4-git-the-fast-way)
   - [5. Run agents in parallel (worktrees)](#5-run-agents-in-parallel-worktrees)
   - [6. Move around (history, dirs, files)](#6-move-around-history-dirs-files)
   - [7. Edit a long command (vi-mode)](#7-edit-a-long-command-vi-mode)
   - [8. Tweak and reload a config](#8-tweak-and-reload-a-config)
   - [9. Check the app in the browser](#9-check-the-app-in-the-browser)
5. [A day in the life](#a-day-in-the-life)
6. [Ergonomic principles](#ergonomic-principles)
7. [Reload & troubleshoot](#reload--troubleshoot)
8. [Further reading](#further-reading)

---

## The mental model

Four layers, each owning one job, nested inside each other:

```
┌─ Rex (app + server) ─────────────────────────────────────┐   window, font · sessions · tabs · panes (⌘ keys)
│ ┌─ pane: Neovim ─────────┐ ┌─ pane: Claude Code ──┐      │   edit  ││  the agent
│ │  <Space> leader        │ │  statusline, /cmds   │      │
│ │  LSP · snacks · git    │ │  cc-worktree         │      │
│ └────────────────────────┘ └──────────────────────┘      │
│                                                          │
│ zsh + Starship + vi-mode  (the shell every pane runs)    │
└──────────────────────────────────────────────────────────┘
```

Rex is the terminal and the multiplexer in one: a native Mac app drawn with libghostty, with a server
that keeps the sessions alive when the app quits. It replaced Ghostty + Zellij; what moved where is in
[Rex vs Zellij](knowledge/rex-vs-zellij.md).

**The one rule that makes it all fit — the keyboard-layer contract.** Three layers own keyboard
input, and they never collide:

| Layer | Owns | Entry key |
|---|---|---|
| **Rex** | window, sessions, tabs, panes, copy mode | **`⌘ …`** |
| **Neovim** | editor motions, LSP, plugins | **`<Space>`** leader, then a key |
| **macOS + Vorssaint** | input source, system and global shortcuts | their own keys (`⌃Space` switches the input source) — keep off them |

So your fingers always know *which tool they're talking to*: a `⌘` key means Rex, a bare `<Space>` in
the editor means "editor command". Rex binds `⌘` keys (only `⌃Tab`/`⌃⇧Tab` cycle tabs), so the `⌃`
keys reach nvim and Claude Code with nothing to lock or unlock. (Details:
[`.claude/rules/config.md`](../.claude/rules/config.md).)

**Where Claude Code lives:** in a Rex pane next to Neovim — not an IDE sidebar. You edit on the
left, the agent works on the right, and you flick between them with `⌥⌘←`/`⌥⌘→`.

---

## First five minutes

- Open Rex. **New session:** `⌘N`. `cd ~/my-project`, then **split:** `⌘D` (right) or `⇧⌘D` (down).
  Left pane — type `nvim` to edit. Right pane — type `claude` to start the agent.
- **Switch panes:** `⌥⌘←`/`⌥⌘→`. **New tab:** `⌘T`, jump with `⌘1`…`⌘9`. **Switch session:** `⌘K`.
  Quit the app any time — the server keeps everything running, and it is all there when you reopen.
- In Neovim, press **`<Space>`** and *wait* — a menu (which-key) shows every command. In Rex, `⇧⌘P`
  opens the command palette. That's your discovery tool; you never need to memorize up front.

That's enough to be productive. The rest is muscle memory you'll build through the [flows](#user-flows).

> **Tune macOS for this workflow (optional):** `make macos` applies opinionated system defaults
> (Dock auto-hide, fast Vim key-repeat, …) — opt-in, not run by install. See
> [macos/README.md](../macos/README.md).

---

## How the tools work together

The four layers aren't just stacked — they're *wired*, so one mental model carries across all of them.
This is the synthesis; the exhaustive, upstream-cited keys for any layer live in **its own README**
(linked in the table below — that is now the single source per tool).

**1. One keyboard contract, no collisions.** `⌘` talks to Rex, `<Space>` to Neovim, and macOS and Vorssaint
keep their own keys — the contract from [the mental model](#the-mental-model). Nothing overlaps, so your
fingers always know who's listening.

**2. Keys flow OS → Rex → app.** Rex takes only its `⌘` keys; every `⌃` key goes straight to the app
in the pane — nvim, Claude Code, fzf, atuin — with no lock to press. Set Rex's **Option key** to send
Alt (Settings › Terminal › Keyboard) so Claude's `⌥P`/`⌥T` arrive.

**3. One editing model everywhere.** Vim motions in Neovim, the *same* motions on the zsh prompt
(vi-mode), and again inside Claude Code (`editorMode: vim`, plus `⌃G` to edit a prompt in nvim itself).
Learn `ciw`/`ci"`/`b`/`w`/`cs"'` once; use them in the editor, the shell, and the agent's prompt box.

**4. A session is a project, and it outlives the window.** A Rex session holds the editor │ agent
split; quit the app and Rex's server keeps builds and agents running; `⌘K` drops you back exactly
where you were. After a reboot Rex restores the sessions, tabs and panes, and Claude Code resumes its
conversation through Rex's hook ([session restore](https://www.superlogical.com/rex/docs/features/session-restore)).
For two features at once, a **worktree per agent** ([flow 5](#5-run-agents-in-parallel-worktrees)).
When an agent waits for you, its tab shows up in Rex's **Activity** (`⌘.`).

**5. The editor │ agent loop.** Navigate on the left (Neovim: `<Space>/` search, `gd`/`gr` LSP),
delegate on the right (Claude: `@file`, `!cmd`), review the diff back in the editor (`<Space>gg`
lazygit). Switch sides with `⌥⌘←`/`⌥⌘→`. Peers in adjacent panes — lower RAM, tighter loop, you keep hold
of the diff.

**6. One palette, one theme signal.** Every layer runs the *same* palette and follows the macOS
light/dark appearance in lockstep: Rex repaints with its light or dark theme, and Neovim / Starship /
Claude Code paint in its 16 ANSI slots, so they follow — your eye doesn't hitch jumping pane to pane.
Change one appearance setting, the whole stack turns with it. *Which* palette is a Rex setting: pick
the light and dark theme in Settings › Themes (Import Theme takes a Ghostty or iTerm palette), then
`make settings-save` keeps it in [`rex/settings.plist`](../rex/) — the docs stay the same whatever
palette you pick.

**7. The CLI mesh.** `fd` + `ripgrep` power Neovim's file/grep pickers *and* the shell; `fzf` + `atuin`
+ `zoxide` make history, paths, and directories a fuzzy query away; `lazygit` and `yazi` are the git
and file TUIs both the shell (`lg` / `y`) and Neovim (`<Space>gg`) reach for. Everything is a search,
not a click-path.

### The essential moves — and where the full keys live

The top combos per layer — the "remember the ergonomic move" table. For the exhaustive, upstream-cited
reference of any layer, open its README.

| Layer | The moves you'll reach for most | Full reference |
|---|---|---|
| **Rex** | `⌥⌘←`/`⌥⌘→` pane · `⌘D`/`⇧⌘D` split · `⌘T` tab, `⌘1`…`⌘9` jump · `⌘K` sessions · `⌘.` Activity · `⇧⌘P` palette | [Rex actions](https://www.superlogical.com/rex/docs/reference/mac-actions) · [`rex/init.lua`](../rex/init.lua) · [Rex vs Zellij](knowledge/rex-vs-zellij.md) |
| **Neovim** | `<Space>` which-key · `<Space>ff` / `<Space>/` find/grep · `gd`/`gr`/`K` LSP · `gpd`/`gpr` peek · `<Space>gg` lazygit | [nvim/README](../nvim/README.md) |
| **Shell** | `z` jump · `⌃R` history · `⌃T` file · `Esc` vi-mode | [zsh/README](../zsh/README.md) |
| **lazygit** | `Space` stage · `c` commit · `P` push · `s`/`f`/`r` squash/fixup/reword | [zsh/README §lazygit](../zsh/README.md#512-lazygit--git-as-a-tui) |
| **yazi** | `h`/`j`/`k`/`l` nav · `y`/`x`/`p` copy/cut/paste · `z` fzf-jump | [zsh/README §yazi](../zsh/README.md#513-yazi--a-tui-file-manager) |
| **Claude Code** | `⇧Tab` mode · `@`/`!`/`/` sigils · `⌃G` edit in nvim · `Esc` interrupt | [claude/README](../claude/README.md) |

Neovim's popups — the picker behind `gr` and `<Space>ff`, the glance peek, hover docs, the which-key
menu — each have their own keys: see
[nvim/README §5–§6](../nvim/README.md#5-the-picker-is-the-command-palette).

---

## User flows

Concrete walkthroughs. Each is "the situation → the moves".

### 1. Start a project session
*You sit down to work on `~/code/api`.*

- `⌘N` → a new Rex session; `cd ~/code/api`; `⌘D` splits it into editor │ agent.
- Left pane: `nvim` → you're editing. Right pane: `claude` → the agent is ready.
- Need a third pane for tests/logs? `⇧⌘D` splits the current pane downward; run
  `npm test --watch` there.
- Lunch? Quit Rex or just close the lid — the server keeps everything running. Back later: `⌘K`
  picks the session.

Rex has no layout file like Zellij's `dev.kdl`; a one-command editor │ agent workspace would be a
[Lua script](https://www.superlogical.com/rex/docs/automate/lua-scripts) or `rex run --split` — [TBD].

**Why this way:** one session = one project. Tabs are sub-tasks; panes are editor/agent/runner. You
never lose context, and a reboot-free week of work lives in detached sessions.

### 2. Find and edit code
*You need to change how `createUser` validates email.*

1. In Neovim: `<Space>/` → type `createUser` → Enter on the hit (live grep across the repo).
2. Land on the function. `gd` jumps to a symbol's definition; `gr` shows everywhere it's used.
3. Just want to *read* the helper, not go there? **Peek** instead: `gpd` (definition) · `gpr` (usages)
   · `gpy` (type) · `gpi` (implementations) open a floating glance window under the line — code on the
   left, the list of locations on the right, your own line still in view. `Enter` jumps there, `q`
   closes — the rest of its keys: [nvim/README §6](../nvim/README.md#6-inside-the-floats--each-embedded-tool-is-its-own-app).
4. Edit with Vim motions (`ci(` to replace args, `cit` inside a tag, `<Space>cr` to LSP-rename the
   symbol everywhere).
5. `K` for hover docs, `]d` to hop to the next error, `<Space>ca` to apply a quick-fix.
6. `<Space>ff` to open a sibling file by name; `⌃h`/`⌃l` to move between editor splits.

**Why this way:** The picker (`<Space>ff` / `<Space>/`) replaces the JetBrains "search everywhere"; the LSP
keys (`gd`/`gr`/`cr`) replace "go to / find usages / rename", and `gp…` is "Peek Definition". Hands
stay on the home row.

### 3. Pair with Claude Code
*You want the agent to implement a function while you keep reading code.*

1. `⌥⌘→` → focus the Claude pane. Describe the task (`@` to attach a file path, `!` to run a quick
   bash check inline).
2. `⌥⌘←` → back to Neovim; keep navigating while it works. The status line shows context % so you
   know when to `/compact`.
3. When it edits files, Neovim shows the changes (`:e` to reload, or it auto-reloads); review with
   `gd`/`<Space>gg`.
4. Big task with many parallel pieces? Hand it off to a worktree → [flow 5](#5-run-agents-in-parallel-worktrees).

**Why this way:** the agent and the editor are *peers in adjacent panes* — lower RAM and a tighter
loop than an embedded IDE agent, and you stay in control of the diff. Claude's own `Ctrl`-shortcuts
and nvim's always arrive — Rex keeps to `⌘`. When Claude stops to ask you something, its tab shows up
in Rex's **Activity** (`⌘.`).

### 4. Git, the fast way
*You're ready to review and commit.*

- Quick status: `gs` (alias) in any shell pane.
- Full TUI: `lg` (or `<Space>gg` inside Neovim) → **lazygit**. Stage hunks with `Space`, commit with
  `c`, push with `P`, rebase interactively with `s`/`f`/`r`. It's the fastest staging UI there is.
- Per-line history: `<Space>gb` (git blame) in Neovim.
- Sane git defaults (`zdiff3` conflicts, moved-line colouring, fast-forward-only pulls) come from the
  **additive** `~/.config/git/config` (it never touches your `~/.gitconfig` identity — see
  [`git/README.md`](../git/README.md)).

**Why this way:** lazygit turns "stage exactly these hunks, write a message, push" into a few
keystrokes without leaving the terminal; `<Space>gg` opens it docked to the file you're on.

### 5. Run agents in parallel (worktrees)
*Two independent tasks; you want an agent on each without them colliding.*

```sh
cc-worktree feat/email-validation     # makes ../api-feat-email-validation + a Rex session
cc-worktree fix/rate-limit origin/main
```
- Each command creates a **git worktree** (a separate checkout of the same repo on its own branch)
  and opens a Rex session in it. Run a `claude` in each — they never step on each other's files.
- Bounce between them with `⌘K` (change session); `⌘.` shows which agent waits for you.
- **Merge back** by pushing each branch and opening a PR per branch — the squash-merge reunites them
  ([`pull-requests.md`](../.claude/rules/pull-requests.md)).

**Why this way:** worktrees give each agent an isolated working tree, so "two features at once" is
real parallelism, not branch-switch thrashing. The full model — *why* a shared tree collides, when to
split by file instead, native `claude --worktree`, and the merge-back — is
[`docs/working-with-agents.md` §4](working-with-agents.md#4-run-many-without-collisions).

### 6. Move around (history, dirs, files)
*You need that `docker run …` from yesterday and a deeply-nested folder.*

- **History:** `⌃R` → fuzzy-search every command you've run (atuin), even across machines if you sync.
- **Jump dirs:** `z api` → teleport to `~/code/api` (zoxide ranks by frecency); `zi` to pick from a
  list.
- **Fuzzy file → command:** `⌃T` drops a picked path into the current command; `⌥C` `cd`s into a
  fuzzy-picked subdir.
- **Browse visually:** `y` → **Yazi**, a Vim-keyed file manager (`h/j/k/l` to navigate, `Enter` to
  open, `q` to quit back to the shell).

**Why this way:** `z` + `⌃R` kill 90% of `cd ../../..` and re-typing long commands. Everything is a
fuzzy search away.

### 7. Edit a long command (vi-mode)
*You typed a 200-char `ffmpeg`/`curl` line and need to fix a flag in the middle.*

1. `Esc` → normal mode (the cursor block tells you).
2. `b`/`w` to hop by word, `0`/`$` to jump to start/end, `ci"` to replace a quoted value, `cs"'` to
   swap the quote style.
3. `i`/`a` back to insert, or just `Enter` to run.

**Why this way:** the command line now has the *same* modal editing as Neovim — no reaching for arrow
keys or `⌃A`/`⌃E` emacs chords. One editing model everywhere. (See [`zsh/README.md`](../zsh/README.md).)

### 8. Tweak and reload a config
*You want a new Rex key / a new nvim plugin / a new alias.*

- **Rex keys and actions:** edit `rex/init.lua` → `rex config reload`. Validate:
  `rex config check rex/init.lua`. Theme, fonts and notifications are Rex GUI settings (`⌘,`) —
  `make settings-save` copies them into `rex/settings.plist`.
- **Neovim:** add a spec under `nvim/lua/plugins/` → `:Lazy sync`. Validate: `nvim --headless +qa`.
- **Shell:** edit `zsh/aliases.zsh` → `source ~/.zshrc` (or new shell). Validate: `zsh -n`.
- **Anything:** `make check` runs every validator at once (and it's what CI runs).

**Why this way:** the repo *is* the config (symlinks), so an edit is live immediately; `git pull` +
`./install.sh --prune` syncs a new machine, `make update` upgrades the tools. Each change should still
pass `/check`.

### 9. Check the app in the browser
*You changed the signup form and want to see it work — without leaving the keyboard.*

1. Chrome on the left two thirds, Rex on the right third (Vorssaint Window layout
   *Left 2/3* / *Right 1/3*).
2. Start the agent with the browser attached: `claude --chrome`.
3. Ask it to check, not just to open: *"Open localhost:3000/signup, submit it with an invalid email,
   and tell me which errors appear."* It works in a visible tab; a console error goes straight back
   into the fix.

**Why this way:** the agent that wrote the code also clicks through it and reads the console, so the
loop closes without copy-pasting traces. Keep `--chrome` per session — enabled by default, its tools
cost context in every session. Layouts, Vimium, the word-lookup ladder and the side panel:
[`chrome/README.md`](../chrome/README.md).

---

## A day in the life

> Open Rex: `⌘K` → the `api` session, still split as you left it. Left: `nvim`. Right: `claude`.
>
> `<Space>/` "parseToken" → land in the auth module, `gd` into the helper, spot the bug. `⌥⌘→` →
> tell Claude "write a failing test for an expired token, then fix `parseToken`". `⌥⌘←` → back to
> nvim, keep reading while it works; the statusline ticks to *31% ctx*.
>
> It's done. `<Space>gg` → lazygit, stage the two files (`Space`), commit (`c`), and — because a
> second idea struck — `cc-worktree feat/refresh-rotation` spins a parallel session to chase it
> later. Close the laptop. Nothing lost.

That's the loop: **navigate by search, edit by motion, delegate to the pane next door, commit in
seconds, walk away without fear.**

---

## Ergonomic principles

The *why* behind the combos — the reasons this stack is fast once it's yours:

- **One entry per layer.** `⌘` = Rex, `<Space>` = editor, and every `⌃` key belongs to the app in
  the pane. Your hands always know who's listening; nothing overlaps.
- **Search, don't browse.** `<Space>ff` / `<Space>/`, `⌃R`, `z`, lazygit — reaching a file / command / commit
  is a fuzzy query, not a click-path. Fewer keystrokes, no mouse.
- **Stay on the home row.** Vim motions in the editor *and* the shell (vi-mode) mean you almost never
  reach for arrows or the mouse — less travel, less strain.
- **Modal discovery beats memorization.** which-key (`<Space>`) and Rex's command palette (`⇧⌘P`)
  *show* you the next key, so you learn by using, not by studying.
- **Panes are peers.** Editor and agent sit side by side; switching is one chord, and the work in each
  is independent (and parallel, via worktrees).
- **Quit, don't lose.** Sessions live in Rex's server, not the window. Quit mid-task; reopen Rex and
  you're exactly where you were.
- **One palette, low friction.** One shared palette across every layer — its light variant in light,
  dark in dark, following the macOS appearance in lockstep — so there's less visual context-switching
  when your eyes jump pane to pane.

---

## Reload & troubleshoot

| Symptom / want | Do this |
|---|---|
| "Is my setup healthy?" | `make doctor` — checks tools, symlinks, fonts, `$PATH` (read-only) |
| Changed `rex/init.lua`, no effect | `rex config reload` |
| Changed a Rex theme or font | it applies at once; `make settings-save` keeps it in `rex/settings.plist` |
| Changed an nvim plugin spec | `:Lazy sync` (or restart nvim) |
| Changed a shell file | `source ~/.zshrc` or open a new shell |
| "Does my config even load?" | `make check` (all validators) — or per-tool, see below |
| A keybind seems dead | check the layer. A Rex key: `rex keymap` lists what Rex loaded and the `init.lua` line behind each. A `⌃` key dead in nvim or Claude: macOS or Vorssaint may take it first (`⌃Space` is the input-source switch) |
| fzf/atuin `⌃R` stopped working | vi-mode must load *before* them — it does in `zsh/.zshrc`; check your `~/.zshrc.local` overrides |
| New machine / new files added | `git pull && ./install.sh --prune` |
| Update all the tools | `make update` (then `:Lazy update` + commit `lazy-lock.json`) |

| Validator | Proves |
|---|---|
| `rex config check rex/init.lua` | Rex config loads |
| `nvim --headless +qa` | Neovim + plugins load |
| `zsh -n <file>` | a shell file is syntactically valid |

---

## Further reading

### Official docs — the authoritative reference per tool

When the per-tool README isn't enough, go to the source (and remember the repo rule: **never invent a
config key — cite these**).

| Layer / tool | Docs | Reach for it when |
|---|---|---|
| **Rex** | <https://www.superlogical.com/rex/docs> · [config](https://www.superlogical.com/rex/docs/customize/config) · [actions + default keys](https://www.superlogical.com/rex/docs/reference/mac-actions) · [settings](https://www.superlogical.com/rex/docs/reference/mac-settings) | a new key or action, sessions, a GUI setting |
| **Neovim** | <https://neovim.io/doc/> · in-editor `:help` | core editor, Lua API, `:help lua-guide` |
| **LazyVim** | <https://www.lazyvim.org> · [keymaps](https://www.lazyvim.org/keymaps) · [extras](https://www.lazyvim.org/extras) | enabling language/feature extras, default keys |
| **lazy.nvim** | <https://github.com/folke/lazy.nvim> | the plugin-spec format, lazy-loading |
| **Starship** | <https://starship.rs/config> | prompt modules, palettes, format strings |
| **zsh-vi-mode** | <https://github.com/jeffreytse/zsh-vi-mode> | ZVM options, surround, `zvm_after_init` |
| **zoxide** | <https://github.com/ajeetdsouza/zoxide> | `z`/`zi` usage, init flags |
| **atuin** | <https://docs.atuin.sh> | history search, optional sync, key bindings |
| **fzf** | <https://github.com/junegunn/fzf> | shell integration, `FZF_DEFAULT_*` env, previews |
| **lazygit** | <https://github.com/jesseduffield/lazygit> | staging/rebase keys, custom commands |
| **yazi** | <https://yazi-rs.github.io> | the file-manager keymap + plugins |
| **Claude Code** | <https://code.claude.com/docs> · [interactive mode](https://code.claude.com/docs/en/interactive-mode) · [statusline](https://code.claude.com/docs/en/statusline) | slash commands, shortcuts, settings, hooks |
| **Homebrew** | <https://brew.sh> · [bundle](https://github.com/Homebrew/homebrew-bundle) | the package manager + `brew bundle` |
| **Terminal theme** | Rex Settings › Themes · [settings](https://www.superlogical.com/rex/docs/reference/mac-settings) | the palette every layer follows — a light and a dark theme, saved to `rex/settings.plist` |

### Video intros (community)

Optional, for learning passively — **community-made, so quality and recency vary** (the official docs
above stay the source of truth). Pick one that fits; skim, don't memorize.

- **Neovim / LazyVim**
  - [Zero to IDE with LazyVim](https://www.youtube.com/watch?v=N93cTbtLCIM) — getting started from the starter.
  - [typecraft — configure Neovim, complete tutorial](https://www.youtube.com/watch?v=J9yqSdvAKXY) — how the config fits together.
  - [How I set up Neovim to make it amazing (2024 guide)](https://www.youtube.com/watch?v=6pAG3BHurdM) — a from-scratch walkthrough.

> Searching YouTube for "**LazyVim 2026**" or "**Neovim Claude Code**" surfaces
> fresher material than any fixed link — treat the above as a starting point.

### Going deeper in this repo

- Per-layer references (the single source of keys per tool): [rex](../rex/init.lua) ·
  [Rex vs Zellij](knowledge/rex-vs-zellij.md) · [nvim](../nvim/README.md) · [zsh](../zsh/README.md) ·
  [claude](../claude/README.md) · [fonts](../fonts/README.md)
- The browser beside the stack: [chrome](../chrome/README.md)
- Setup + ops: [install](install.md) · [sandbox](sandbox.md)
- Working with agents (the loop, review, parallel worktrees): [working-with-agents](working-with-agents.md)
- How the repo is built (the SDD loop + commands): [`.claude/commands/README.md`](../.claude/commands/README.md)

---

<div align="center">
<sub>Built keyboard-first. When in doubt: <code>&lt;Space&gt;</code> in the editor, <code>⇧⌘P</code>
in Rex, and <code>make check</code> when something won't load.</sub>
</div>
