#!/usr/bin/env bash
# cc-worktree.sh <branch> [base] — spin up a git worktree for a PARALLEL Claude Code
# agent and open a Rex session in it. Worktrees let several agents
# work the same repo on different branches at once without colliding.
# Install: symlink onto $PATH (e.g. ~/.local/bin/cc-worktree). See ./README.md.
set -euo pipefail

branch=${1:?usage: cc-worktree <branch> [base-ref]}
base=${2:-HEAD}

repo=$(git rev-parse --show-toplevel)
name=$(basename "$repo")
slug=${branch//\//-}
dir="${repo}/../${name}-${slug}"
session="${name}-${slug}"

git worktree add -b "$branch" "$dir" "$base"
echo "✓ worktree: $dir  ·  branch: $branch"

# `rex` is on PATH only inside Rex (REX_BIN_DIR); the session shows up in Rex's sidebar.
if command -v rex >/dev/null 2>&1; then
  rex session new "$session" --cwd "$dir"
  echo "✓ Rex session: $session — switch to it in the sidebar"
else
  echo "→ cd \"$dir\" and start your editor │ agent split"
fi
