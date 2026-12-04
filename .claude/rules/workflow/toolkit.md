---
paths:
  - "**/CLAUDE.md"
  - ".claude/**"
  - "docs/knowledge/**"
---

# The toolkit: skills, agents, rules and their changes

Why the toolkit is cut so: `docs/knowledge/sdd.md`. How a line of it is written:
[claude-md.md](claude-md.md).

### lesson-changes-a-rule
- **Subject:** a lesson learned from building.
- **Requirement:** it changes a skill, a rule or a check, never a `CLAUDE.md`, only on the owner's
  OK, and a line it adds names the line it replaces.
- **Purpose:** a file that only takes lines grows until no session reads it whole.

### procedures-are-skills
- **Subject:** a procedure of the toolkit.
- **Requirement:** it is a skill: a colon is reserved for plugin namespaces, and there is no
  `.claude/commands/`.
- **Purpose:** one kind of file holds every procedure, so a reader looks in one place.

### tool-limits-on-the-agent
- **Subject:** a limit on the tools an agent may use.
- **Requirement:** it lives on the agent (`disallowedTools`); an agent that cannot edit has its
  skill persist its output.
- **Purpose:** the limit holds whichever skill starts the agent.

### toolkit-change-gated-by-the-check
- **Subject:** a change to a skill, an agent, a hook, a rule or a `CLAUDE.md`.
- **Requirement:** it lands when `scripts/check.sh` passes; a hook is first seen working on a
  probe of each input it decides on.
- **Purpose:** a hook that never ran red proves nothing, and the check keeps the limits and the
  scripts' syntax.
