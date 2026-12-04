---
paths:
  - "**/CLAUDE.md"
  - ".claude/**"
  - "docs/knowledge/**"
---

# Instruction files: the pattern, not the instance

What earns a line and who owns a fact: [claude-md.md](claude-md.md).

### pattern-not-instance
- **Subject:** how a line names config.
- **Requirement:** the pattern, not the instance: placeholders (`<tool>/CLAUDE.md`,
  `<leader><letter>`) and a short neutral snippet in a fence.
- **Applicability:** a live name only for a stable anchor: a tool's folder, a `make` target, a
  tool's documented key or action, the repo's own infrastructure (`scripts/check.sh`,
  `install.sh`, the hook).
- **Purpose:** a rebind leaves the line true.

### link-the-owner
- **Subject:** a fact about to be stated.
- **Requirement:** grep for it first: when another file owns it, link there. Never list what `ls`,
  `grep` or `rex keymap` reproduces. If a rebind forces a doc edit, delete the line, don't update
  it.
- **Purpose:** a line a rebind breaks held *what*, not *why*, and the config already says what.

### one-example-per-ambiguous-line
- **Subject:** a line a reader could apply two ways.
- **Requirement:** it carries one example: inline `wrong → right`, or a fenced `diff` whose `-`
  line ends in a comment saying why and whose `+` line passes; its keys are checked like config.
- **Applicability:** none where a check prints the fix.
- **Purpose:** the example shows which of the two readings is meant.
