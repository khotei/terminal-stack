---
paths:
  - ".github/**"
---

# Pull requests

The format is owned by [commits.md](commits.md); this file only adapts it to the PR surface.
Template: `.github/PULL_REQUEST_TEMPLATE.md`.

### pr-is-a-reference-guide
- **Subject:** a PR's body.
- **Requirement:** the template's sections, every one filled: Summary; Intent (the ticket's
  `lab.md` or a micro change's request, and each step); what changed, one row per
  key, keybind, plugin spec or alias, each citing its upstream doc; how to try it (where the file
  lives, the reload step, the keypress); the keybinding cheatsheet when binds move; the check's
  output; the references.
- **Purpose:** the body becomes the squash commit's body, so a reader of `git log` learns each
  setting the change added without opening another file.

### pr-title
- **Subject:** a PR's title.
- **Requirement:** a [commits.md](commits.md) subject line.
- **Purpose:** only the title sets the squash subject.

### squash-merge-with-the-description
- **Subject:** the merge of a PR.
- **Requirement:** a squash with the description minus its `<!-- … -->` block:

  ```sh
  gh pr view <n> --json body -q .body | perl -0pe 's/<!--.*?-->\n?//gs' > "$TMPDIR/pr-body.md"
  gh pr merge <n> --squash --body-file "$TMPDIR/pr-body.md"
  ```

  Required repo setting: *Settings → Pull Requests → Allow squash merging*, default message
  *Pull request title and description*.
- **Purpose:** each PR becomes one commit on `main` whose body is the guide; GitHub keeps HTML
  comments in that body.

### reviewer-only-block
- **Subject:** reviewer-only content (the author's self-check, screenshots).
- **Requirement:** it lives in ONE `<!-- … -->` block, which the merge leaves out. Never nest
  comments, and never write a literal `-->` inside one.
- **Purpose:** a nested comment or a literal `-->` closes the block early and leaks review notes
  into history.

### one-pr-per-change
- **Subject:** the PRs of one change.
- **Requirement:** one PR, however many topics its branch holds; the owner's word opens, pushes
  and merges it.
- **Purpose:** the change reaches `main` as one commit, and the repo is public, so nothing leaves
  the machine unasked.
