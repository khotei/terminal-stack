# Decisions

The decisions that bind the stack today, one entry each: why it holds, what it costs, what refuses
a change that breaks it, and what a reversal would undo. **Read a decision before changing what it
names, and state the consequences first.** A change to a decision rewrites it in the same commit;
a new binding decision adds one. The history and the dates stay in the ticket that made it and in
`git log`.

Each decision has seven fields: **Why**, **Sources**, **Rejected**, **Cost**, **Guarded by**, **If
reversed** and **Revisit when**. How the repo is cut: [architecture.md](architecture.md).

## The stack

### Rex as terminal and multiplexer

Rex is the terminal and the multiplexer in one app; Ghostty and Zellij are retired.

- **Why:** Rex binds `cmd` keys, and of `ctrl` only `ctrl+tab` and `ctrl+shift+tab`, so the other
  `ctrl` keys reach nvim and Claude Code with no lock mode; its Activity shows which agent waits; Claude resumes its conversation after a reboot.
- **Sources:** [rex.md](rex.md), with the feature table against Zellij 0.46.1;
  [rex-vs-zellij.md](rex-vs-zellij.md), key by key.
- **Rejected:** keeping Ghostty and Zellij (config fully in git, open source, stacked panes and
  layout files), weighed and kept on 2026-12-02, then dropped.
- **Cost:** closed source; theme, font and notifications live in a GUI plist, copied into git; no
  layout file, no stacked panes, no scrollback in nvim.
- **Guarded by:** `rex config check` in `scripts/check.sh`; the `Brewfile`'s `rex-app` cask.
- **If reversed:** `git log -- zellij ghostty` and the stash saved before retiring Zellij bring
  the old config back; the `ctrl` keys go back behind a lock.
- **Revisit when:** Rex changes its business model or stops shipping.

### Rex binds cmd keys

Rex's bindings stay on `cmd`, as
[layers.md](../../.claude/rules/config/layers.md#rex-binds-cmd-only) requires.

- **Why:** a key reaches a layer only when every layer above leaves it free, and nvim, zsh and
  Claude Code use `ctrl` keys daily.
- **Sources:** [layers.md](../../.claude/rules/config/layers.md); Rex's
  [actions](https://www.superlogical.com/rex/docs/reference/mac-actions).
- **Rejected:** a `ctrl` prefix as Zellij had, which needed a lock key and five `unbind`s.
- **Cost:** Rex's actions all take `cmd`, so macOS's and Vorssaint's `cmd` shortcuts are read
  before a bind is written.
- **Guarded by:** review alone: no validator sees a collision across layers.
- **If reversed:** a `ctrl` bind in Rex silently swallows a key in every program.
- **Revisit when:** a program the stack adds needs `cmd` keys.

### Colours in ANSI slots

nvim (`termguicolors = false`), Starship and the CLI tools paint in the terminal's 16 ANSI slots,
never in hex.

- **Why:** Rex's light and dark theme repaint the slots, so the whole stack follows the macOS
  appearance with one theme setting and no second theme per tool.
- **Sources:** `nvim/lua/config/options.lua`, `nvim/lua/plugins/colorscheme.lua`, `zsh/tools.zsh`.
- **Rejected:** a truecolor theme per tool with a light and a dark variant each.
- **Cost:** 16 colours; a plugin's hex highlight is remapped to a slot by hand.
- **Guarded by:** review alone.
- **If reversed:** each tool needs its own light/dark switch, which drifts from Rex's.
- **Revisit when:** Rex exposes its theme's colours to the programs.

### Config linked, GUI settings copied

`install.sh` links each tool's files into place; Rex's and Vorssaint's GUI settings are copied
by `make settings-save` and `make settings-restore`.

- **Why:** a link makes an edit in the repo live; a GUI app's plist cannot be linked, since
  cfprefsd rewrites Rex's, and Vorssaint never writes its own.
- **Sources:** `install.sh`, `scripts/app-settings.sh`,
  [files.md](../../.claude/rules/config/files.md#gui-settings-by-copy).
- **Rejected:** a link for the plists, which breaks or never carries a change back.
- **Cost:** a GUI change reaches git only when someone saves it and reads the diff.
- **Guarded by:** `plutil -lint` on both plists in `scripts/check.sh`.
- **If reversed:** the repo and the machine drift with no diff to read.
- **Revisit when:** Rex moves its settings into `init.lua`.

### One list of validators

`scripts/check.sh` is the only list of validators; `make check-local`, `make check`, CI, `/check`
and the implementer's hook run it as is.

- **Why:** local, CI and agent cannot drift apart when they run one script.
- **Sources:** `scripts/check.sh`, [tooling.md](../../.claude/rules/workflow/tooling.md).
- **Rejected:** a validator per tool in its own place, or in a doc.
- **Cost:** a slow section (the full Neovim load) slows every caller; a missing tool is skipped,
  which proves nothing on that machine.
- **Guarded by:** CI on every PR and every push to `main`.
- **If reversed:** a change green on a laptop fails in CI, or the reverse.
- **Revisit when:** a check needs a machine CI lacks (a keypress).

## The toolkit

### One flow, sized at intake

A change of substance runs through `/lab`, sized once as micro or macro; every commit waits for
the owner's word.

- **Why:** the owner writes the intent and the shape, the agent the config, and each piece is read
  at one sitting; the ticket loop's four files per change cost more than a config change needs.
- **Sources:** [sdd.md](sdd.md); `app-template`'s toolkit at its PR #97;
  `docs/tickets/2026-12-04-2021_lab-toolkit/`.
- **Rejected:** the `/ticket-*` loop (feature, architecture, plan, verification); `app-template`'s
  commit on green before the owner reads.
- **Cost:** one exchange per piece before its commit.
- **Guarded by:** rail 5 of `/lab`; the implementer cannot commit.
- **If reversed:** commits land unseen, or each change carries four files.
- **Revisit when:** the owner finds the exchange per commit slower than reading after.

### Instructions within size limits

A `CLAUDE.md` holds at most 40 lines and a rule 80, each requirement a trait block; the numbers
live only in the limits line of [claude-md.md](../../.claude/rules/workflow/claude-md.md).

- **Why:** a file is paid for in every session it matches, and files grow by appending; a hard
  limit keeps each to one topic a reader takes in whole.
- **Sources:** `app-template`'s decision of the same name, at its PR #97.
- **Rejected:** soft limits, which nothing refuses; the numbers in the script, which a reader of
  the rule would have to open.
- **Cost:** the check depends on one line's shape; a reworded limits line fails it.
- **Guarded by:** the instruction sizes section of `scripts/check.sh`.
- **If reversed:** files grow until no session reads them whole.
- **Revisit when:** Claude Code loads rules by more than their `paths:`.
