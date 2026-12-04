---
paths:
  - "**/CLAUDE.md"
  - ".claude/**"
  - "docs/knowledge/**"
---

# Maintaining `CLAUDE.md`, rules and docs

A `CLAUDE.md` or rule caches what the **config cannot say**: the *why*, and the constraints that
are not local to one file. Every line is paid for in every matching session, so a line earns its
place only by changing behaviour. How a line names config:
[instruction-patterns.md](instruction-patterns.md); the toolkit's own rules: [toolkit.md](toolkit.md).

## The test, before writing any line

1. **Would Claude get this right anyway** — from the config, the tool's docs or the surrounding
   style? Yes → don't write it (restating a keybind goes stale on the next rebind).
2. **Would a reader get this wrong, or waste real time, without it?** Yes → write it.

What passes: binding decisions plus the rejected alternative · invariants the config cannot
express · cross-tool coupling · non-obvious gotchas (reloads, version quirks, macOS-only keys) ·
boundaries (which file owns which concern) · one pointer to the file where a surface lives. What
fails: a listing of keys or values, an idiom the config already shows. When in doubt, cut.

## The owner

### one-author-per-fact
- **Subject:** where a fact is written.
- **Requirement:** each fact has one author, its home by the table; every other file links it by
  name and never restates it.
- **Purpose:** a restated fact goes stale in one of its copies.

| Fact | Home |
|---|---|
| Binding constraints of one tool's folder | `<tool>/CLAUDE.md` |
| Repo-wide conventions | `.claude/rules/<domain>/*.md` |
| How a tool is used, for people | `<tool>/README.md` |
| How the stack fits together, for people | `docs/knowledge/*.md` |
| Why a boundary holds, what its reversal breaks | `docs/knowledge/decisions.md` |
| One change's intent, steps and decisions | its `lab.md` in `docs/tickets/`, or a micro's first commit |
| What changed and why | `git log` |

### only-the-binding-constraint
- **Subject:** what a `CLAUDE.md` or rule states.
- **Requirement:** only the *currently binding* constraint: no dates, superseded chains, ticket
  numbers or tombstones.
- **Purpose:** its history lives in commit `Decision:` paragraphs and the lab's Knowledge.

## The shape of a requirement

### requirement-is-a-traits-block
- **Subject:** a flat requirement of a rule.
- **Requirement:** a block as this one is: `### <kebab-name>`, then `- **Subject:**` what it
  applies to, `- **Requirement:**` what must be true, `- **Applicability:**` when, and the
  exceptions, left out when there is none, `- **Purpose:**` why; its example follows the block.
  Everything that binds is in Requirement or Applicability.
- **Applicability:** an ordered list of questions, where the first yes decides, stays a list; a
  lookup stays a table.
- **Purpose:** a reader finds what binds, when and why at the same place of every rule; the shape
  is a [traits.sh](https://traits.sh/) trait's, kept inside the rule file.

## The limits and the checks

### size-limits
- **Subject:** the length of a `CLAUDE.md` and of a rule.
- **Requirement:** a `CLAUDE.md` 40 lines, a rule 80, checked by `scripts/check.sh`.
  A rule over its limit splits into files of its folder, each with its parent's `paths:`.
- **Purpose:** a file is paid for in every session it matches, and a rule that outgrows its limit
  keeps every requirement only by splitting
  ([decision](../../../docs/knowledge/decisions.md#instructions-within-size-limits)).
