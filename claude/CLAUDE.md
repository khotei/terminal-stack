# claude

The user-level Claude Code config, installed to `~/.claude/`; not the repo's own `.claude/`, the
toolkit that builds this repo. How to use Claude Code here: [README.md](README.md).

- **`settings.json` is linked live,** so Claude Code writes into it: `/model`, `/config` and Rex's
  first launch change the committed file. Before a commit, read `git diff claude/settings.json`
  and keep only the changes meant; a stray `"model"` or effort change is reverted.
- **`rules/*.md` are the owner's global rules**, linked one by one into `~/.claude/rules/`, so they
  bind every project on this machine, not only this repo.
- No validator parses the JSON here: before a commit that touches it, run
  `jq . claude/settings.json claude/keybindings.json` from the repo root.
