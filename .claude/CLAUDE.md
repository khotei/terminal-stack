# terminal-stack

A public, terminal-first dev environment as config, for macOS: Rex (terminal and multiplexer),
Neovim with LazyVim, zsh with Starship, and Claude Code in a Rex pane. There is no application
code; each tool's config lives in its own top-level folder, linked into place by `install.sh`.

## Map

How config reaches the machine, what proves a change, and the toolkit's layout:
[architecture.md](../docs/knowledge/architecture.md); how to use the stack:
[docs/guide.md](../docs/guide.md). Each tool folder's binding constraints: its own `CLAUDE.md`.

## Working here

- `bash scripts/check.sh` (`/check`) passes before work is reported; it is the one list of
  validators, which CI and `make check` run too. A section that says `skip` proved nothing.
- **Never invent a config key:** every key, action or option is cited upstream and present in the
  installed version (`.claude/rules/config/keys.md`).
- **No keybinding collisions** across macOS and Vorssaint, Rex's `cmd` keys, and the programs'
  `ctrl` keys and leader: before writing a bind, read `.claude/rules/config/layers.md`.
- Update the tool's `README.md`, `docs/` and `.claude/` in the commit that changes what they
  describe.
- **A change of substance runs through the lab, `.claude/skills/lab/SKILL.md`: micro on a branch
  alone, macro with a `lab.md` in `docs/tickets/`.** The owner starts it with `/lab`; asked for
  such a change without it, read that file and follow it as if `/lab <request>` had been typed. A
  typo, a version bump and a doc fix are no change of substance. Why it is cut so:
  [sdd.md](../docs/knowledge/sdd.md).
- **`main` changes only through a squash-merged PR** of one branch `<type>/<slug>`; commit on that
  branch, never on `main`. Before opening or pushing to a PR, read
  `.claude/rules/workflow/pull-requests.md`: every PR is a reference guide.
- **The glossary is `docs/knowledge/glossary.md`.** Never create `GLOSSARY.md`, `CONTEXT.md` or
  `docs/adr/`, even when a skill asks for them.
- **The decisions are `docs/knowledge/decisions.md`.** Asked to change a layer, a tool, how config
  is installed, the check or a recorded decision, read that decision first and state what breaks
  and what it costs before changing anything; the change rewrites it.
- Code, docs and rules are written in English. The repo is public: nothing secret is committed.
