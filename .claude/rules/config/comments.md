---
paths:
  - "rex/**"
  - "vorssaint/**"
  - "nvim/**"
  - "zsh/**"
  - "git/**"
  - "lazygit/**"
  - "claude/**"
  - "cursor/**"
  - "jetbrains/**"
  - "macos/**"
  - "chrome/**"
  - "scripts/**"
  - "*.sh"
  - "Makefile"
  - "Brewfile"
  - "Dockerfile"
  - ".github/workflows/**"
---

# Config comments

The default is no comment: config is read far more than written, and an agent acts on a stale
comment with full confidence, so a bad comment is worse than none. The rule is the same in every
syntax: `#` in zsh, TOML and shell, `--` in Lua.

### comment-says-what-config-cannot
- **Subject:** a comment in config.
- **Requirement:** it exists only as one of four: a non-obvious **decision** with the rejected
  alternative; a **gotcha** or cross-tool coupling; an **invariant** the config cannot express; a
  **usage constraint** (an order, a reload). A short section header is structure, not narration.
- **Applicability:** first write it, then delete it and re-read the config; if the config still
  tells the same thing, it stays deleted.
- **Purpose:** a comment is read-cost on every visit, and one that restates its line goes stale
  on the next change.

```diff
- alias ll='ls -la'           # alias ll to ls -la          ← the alias is the sentence
+ -- zoom = true, not a toggle: pane.zoom toggles and would unzoom on a no-op move at an edge.
```

### no-provenance-tags
- **Subject:** a feature, acceptance or task id in config (`F-NVIM-001`, `AC-2`, `T03`).
- **Requirement:** none; `scripts/check.sh` refuses them outside Markdown and `.claude/`.
- **Purpose:** traceability lives in the commit's `Refs:`, not on each line.

### one-line-at-the-line
- **Subject:** a comment that earns its place.
- **Requirement:** one line at the exact line it warns about, leading with the why; an upstream
  URL or a `see` pointer only when the reader must open it to act.
- **Purpose:** the note is read where the mistake would be made.

### directives-are-config
- **Subject:** a shebang, a tool pragma, a `stylua: ignore` or `shellcheck disable`.
- **Requirement:** it stays, whatever the rules above say.
- **Purpose:** it changes what a tool does, so it is config, not prose.
