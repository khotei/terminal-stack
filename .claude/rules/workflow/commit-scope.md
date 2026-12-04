# A commit's scope

The message's format: [commits.md](commits.md).

### one-change-per-commit
- **Subject:** what one commit holds.
- **Requirement:** one change a reader can judge alone, green under `scripts/check.sh`.
  Independent parts of a step are separate commits; a part that cannot be green alone joins the
  one it needs.
- **Purpose:** the owner reviews by commit, and parts landed in one diff cannot be judged part by
  part.

### body-says-what-and-why
- **Subject:** a commit's body.
- **Requirement:** it says what and why. A fact (a key that collides, a setting that "fails") is
  written only when a command's output or a keypress showed it, naming it. A `Decision:`
  paragraph states the choice and its trade-off without a run, but a fact inside it follows the
  same rule.
- **Purpose:** a later reader trusts the body without rerunning anything, so it holds only what
  was seen.

### main-only-through-a-pr
- **Subject:** a change to `main`.
- **Requirement:** it lands only as a squash-merged PR of one branch `<type>/<slug>` cut from
  `main`; commit on that branch, never on `main`
  ([pull-requests.md](pull-requests.md)).
- **Purpose:** each change reaches `main` as one reviewed commit whose body is its guide.
