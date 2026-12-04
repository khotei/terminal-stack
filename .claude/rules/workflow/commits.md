# Commit messages

### commit-format
- **Subject:** every commit's message.
- **Requirement:** the format below, its parts as the blocks after it say; what one commit holds
  and what its body may state: [commit-scope.md](commit-scope.md).
- **Purpose:** `git log -p` rebuilds the context without the session.

```
<gitmoji> <type>(<scope>): <Subject>

<body: what and why, wrapped at 72 chars>

Decision: <non-obvious choice: trade-off, rejected alternative, or downstream implication>

Refs: <the ticket folder, or the upstream doc the change follows>
```

### subject-line
- **Subject:** a commit's subject.
- **Requirement:** imperative, capitalised, no trailing period, ≤ 50 characters past the prefix,
  round id and source; the gitmoji as its emoji character, as the history has it.
- **Purpose:** `git log --oneline` lists what each commit does.

### scope-of-the-subject
- **Subject:** the `<scope>` of a subject.
- **Requirement:** the lab's slug (`lab-toolkit`), else the tool or area (`rex`, `nvim`, `zsh`,
  `claude`, `meta`, `ci`).
- **Purpose:** a lab's commits are found by its slug, any other commit by its tool.

### decision-paragraph
- **Subject:** a non-obvious choice a commit makes: this key over that one, a setting kept off.
- **Requirement:** a `Decision:` paragraph, one per decision.
- **Purpose:** a constraint's history lives in these paragraphs, so a reader of `git log` learns
  why without the session.

### refs-paragraph
- **Subject:** the last paragraph before the trailers.
- **Requirement:** `Refs:` names the ticket folder for a lab's commit, else the upstream doc of
  the key or tool the change follows.
- **Purpose:** the commit leads back to its ticket, or to the doc that makes its keys citable.

### lab-round-id
- **Subject:** a lab's commit.
- **Requirement:** it opens its subject with its round: `.claude/skills/lab/SKILL.md › Rounds`.
- **Purpose:** `git log --oneline` shows the step and the round a change belongs to.

## Vocabulary

### gitmoji-and-type
- **Subject:** a commit's gitmoji and type.
- **Requirement:** only the pairs of this table.
- **Purpose:** a closed list keeps the kinds of change few, so a search by type finds them all.

| Gitmoji | Type | Use |
|---|---|---|
| ✨ | `feat` | a new capability, keybind, plugin or tool |
| 🐛 | `fix` | a broken config, a collision |
| ♻️ | `refactor` | restructuring without a behaviour change |
| 🔥 | `chore` | removing config or files |
| 🔧 | `config` | a setting in a config file |
| 🔨 | `chore` | scripts, `Makefile`, `install.sh` |
| 📝 | `docs` | docs, READMEs and rules |
| 💄 | `feat` | theme and appearance |
| 🔒 | `fix` | security |
| 👷 | `ci` | CI |
| ⏪ | `revert` | a revert of a rejected round |
| 🎉 | `chore` | the initial commit only |
