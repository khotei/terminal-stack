# Architecture

How the repo is cut: which folder reaches which place on the machine and how, what proves a change
loads, and how the agent's toolkit is laid out. How to *use* the stack, and how a keypress travels
through the layers: [the guide](../guide.md#the-mental-model). **Why each boundary holds, what it
costs and what breaks if it is reversed: [decisions.md](decisions.md);** read the decision before
changing what it names. Each tool folder's binding rules live in its `CLAUDE.md` and in
`.claude/rules/`.

## The layers

```
macOS + Vorssaint ──global keys──▶ Rex app ──cmd keys──▶ Rex server ──▶ pane: zsh · nvim · claude
                                                     every ctrl key reaches the program in the pane
```

Rex is the terminal and the multiplexer; the programs in its panes own their `ctrl` keys and the
nvim leader. The order, and what each layer may bind:
[layers.md](../../.claude/rules/config/layers.md).

## How config reaches the machine

Three ways, chosen by what the tool can read:

| Way | What | Done by | Why this way |
|---|---|---|---|
| a symlink to a folder | `rex/` → `~/.config/rex`, `nvim/` → `~/.config/nvim`, each `claude/skills/<skill>/` → `~/.claude/skills/<skill>` | `install.sh` | the tool reads the whole folder, and an edit in the repo is live |
| a symlink per file | `zsh/*.zsh`, `.zshrc`, `starship.toml`, `git/config`, `lazygit/config.yml`, `claude/settings.json`, `claude/statusline.sh`, `claude/rules/*.md`, `claude/skills/*/agents/*.md` | `install.sh` | the target folder holds files of the machine's own beside ours |
| a copy | `rex/settings.plist`, `vorssaint/settings.plist` (Vorssaint also reads its file through a link) | `make settings-save` · `make settings-restore` | a GUI app rewrites or never writes its file, so a link cannot carry its changes back |
| a run once | fonts, Claude Code plugins and MCP servers | `install.sh` (`claude/plugins-setup.sh`, `claude/mcp-setup.sh`) | they live in the tool's own store, not a config file |

`./install.sh --prune` removes a link of ours whose target left the repo; `make update` pulls,
upgrades the `Brewfile` and prunes. `make doctor` reads what is installed and linked, and changes
nothing.

## How a change is proven

`scripts/check.sh` is the one list of validators; four callers run it as is:

```
make check-local ─┐
make check ───────┤ (the Linux sandbox image, docs/sandbox.md)
CI ───────────────┼──▶ bash scripts/check.sh ──▶ Rex · plists · Neovim · zsh -n · bash -n ·
/check · the hook ┘                              skill scripts · provenance ids · instruction sizes ·
                                                 style (soft)
```

A section whose tool is not installed says `skip`, which proves nothing on that machine. Skill
scripts are parsed, and a skill's `scripts/selftest.py` runs whole: it builds a sample and plants
the defects its scripts must refuse. What no
validator can show (a keypress, a collision across layers):
[validation.md](../../.claude/rules/config/validation.md).

## The agent's toolkit

The repo's own `.claude/` builds the repo; `claude/` is the owner's Claude Code config it installs.

| Part | Where | Holds |
|---|---|---|
| `CLAUDE.md` | `.claude/` and each tool folder | the binding constraints of the repo, then of one tool |
| rules | `.claude/rules/workflow/`, `.claude/rules/config/` | trait blocks that load by their `paths:`; `commits.md` and `commit-scope.md` always |
| skills | `.claude/skills/` | `/lab` (a change), `/review-brief`, `/check` |
| agents | `.claude/agents/` | `implementer` (writes), `reviewer` and `researcher` (read only) |
| hook | `.claude/hooks/check.sh` | the implementer's gate: `scripts/check.sh` green before it hands back |
| tickets | `docs/tickets/<date>_<slug>/lab.md` | one change's intent, steps and decisions |
| knowledge | `docs/knowledge/` | this file, the decisions, the glossary, the roadmap, how a change gets built |

How a change runs through them: [sdd.md](sdd.md). What earns a line in a `CLAUDE.md` or a rule, and
who owns each fact: [claude-md.md](../../.claude/rules/workflow/claude-md.md).
