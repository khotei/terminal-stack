# Rex: replaced Ghostty and Zellij

**Decision (2026-12-04).** Rex is the stack's terminal and multiplexer. Ghostty and Zellij are
retired: `ghostty/` and `zellij/` left the repo (they live on in git history), and both casks
left the [`Brewfile`](../../Brewfile). How to use Rex and keep its settings in git:
[`rex/README.md`](../../rex/README.md). Every Zellij key and feature next to Rex's:
[rex-vs-zellij.md](rex-vs-zellij.md).

**History.**

- 2026-12-02: kept Ghostty and Zellij. Rex would cost config in git, an open-source tool and
  several Zellij features (the table below).
- 2026-12-03: Rex 1.0.0 opened to everyone; installed beside the stack on trial.
- 2026-12-04: adopted. The `Ctrl` keys freed from the multiplexer and Activity for agents
  outweighed the losses. Two of them are now covered: theme, font and notifications are saved to
  `rex/settings.plist` by `make settings-save`, and `rex/init.lua` carries the one Zellij habit we
  missed, focus that keeps a pane zoomed.

Its first launch did two things outside this repo's control:

- installed the `rex` skill into `~/.claude/skills/rex`;
- added a `SessionStart` hook to `claude/settings.json`. That hook calls
  `rex __internal session-start` and does nothing outside Rex (`|| true`).

## What Rex is

[Rex](https://www.superlogical.com/rex/docs/reference/mac-actions) is a native Mac app that is a
terminal and a multiplexer in one.

- **Who makes it:** Superlogical, Mitchell Hashimoto's company.
- **Engine:** it draws with libghostty, Ghostty's engine.
- **Sessions:** a server owns the shells, so sessions outlive the app.
- **Cost and source:** free, no account, closed source.
- **Status:** 1.0.0, open to everyone since 2026-12-03; public testing by invite from 2026-10-05
  ([announcement](https://www.superlogical.com/updates/public-testing-beginning)).

```
was:  Ghostty ──▶ Zellij ──▶ zsh / nvim / claude
now:  Rex app + Rex server ──▶ zsh / nvim / claude
```

Neovim, zsh/Starship and Claude Code run inside it unchanged.

## Rex against what we used

Zellij here means version 0.46.1, our last config. Its column comes from `zellij --help`, `zellij action --help` and
`zellij setup --dump-config`. The Rex column comes from the linked docs pages.

| Feature | Zellij (ours) | Rex |
|---|---|---|
| Ctrl keys reach nvim and Claude | needed the manual `Ctrl+q` lock and five `unbind`s | always: Rex binds `cmd+…` ([mac-actions](https://www.superlogical.com/rex/docs/reference/mac-actions)) |
| Tab bar follows light/dark | own theme file and CSI 2031 from Ghostty, with zellij#5945 | the app draws it ([mac-settings](https://www.superlogical.com/rex/docs/reference/mac-settings)) |
| Agent needs you | `attention` block, on by default: markers, inbox, desktop notifications | OSC 7501 status, Activity `cmd+.`, notifications ([program-status](https://www.superlogical.com/rex/docs/build/program-status)) |
| Claude resumes the same conversation after a reboot | no (layout and commands only) | yes, through Rex's hook ([session-restore](https://www.superlogical.com/rex/docs/features/session-restore), [agent-skill](https://www.superlogical.com/rex/docs/automate/agent-skill)) |
| Layout as a file | KDL: `dev.kdl`, `compact-top.kdl` | none: Lua script or JSON ([lua-scripts](https://www.superlogical.com/rex/docs/automate/lua-scripts)) |
| Stacked panes, swap layouts | yes (`compact-top.swap.kdl`) | no |
| Open the scrollback in nvim | `scrollback_editor "nvim"` | no |
| Copy mode like vi | no | yes ([mac-actions](https://www.superlogical.com/rex/docs/reference/mac-actions)) |
| Remote | runs in any terminal over SSH, `zellij web`, `zellij watch` | `ssh://` and Tailscale from the app, iOS client ([remote-access](https://www.superlogical.com/rex/docs/linux/remote-access)) |
| Config in git | all of it | keys and actions in `init.lua` ([config](https://www.superlogical.com/rex/docs/customize/config)); theme, fonts and notifications copied to `rex/settings.plist` by our script |
| Worktree per agent, diff review | neither: ours are `cc-worktree` and diffview | neither |

## Revisit when

- Rex changes its business model or stops shipping: the way back is `git log -- zellij ghostty`
  and `git stash list` (the last uncommitted Zellij edits).
- Rex documents its settings keys or moves them into `init.lua`; then `scripts/app-settings.sh`
  can shrink.

## Remember

- Rex replaced exactly two layers: the terminal and the multiplexer.
- Its one big win for this stack is freeing every Ctrl key from the multiplexer.
- Its GUI settings reach git by copy (`make settings-save`), not by symlink.
- Zellij 0.46.1 already reports agent attention. Check the installed version before crediting a
  rival with a feature.
