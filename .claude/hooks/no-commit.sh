#!/bin/sh
# The implementer's commit guard: it leaves its step in the tree, and the main session commits on
# the owner's word (`/lab`, rail 5). Wired on PreToolUse for Bash in the implementer's frontmatter
# alone, since .claude/settings.json allows `git commit` for the main session.
command=$(jq -r '.tool_input.command // ""')
if printf '%s\n' "$command" | grep -Eq '(^|[;&|(]|[[:space:]])git([[:space:]]+-[^[:space:]]+([[:space:]]+[^-[:space:]][^[:space:]]*)?)*[[:space:]]+(commit|push)([[:space:]]|$)'; then
  jq -n '{hookSpecificOutput: {hookEventName: "PreToolUse", permissionDecision: "deny",
    permissionDecisionReason: "The implementer never commits or pushes: leave the step in the tree and propose its commit message in your report."}}'
fi
