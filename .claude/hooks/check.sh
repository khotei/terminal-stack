#!/bin/sh
# The implementer's gate: it hands back its report only with a green scripts/check.sh in the tree
# of its cwd (an agent started with `isolation: worktree` works outside CLAUDE_PROJECT_DIR). The
# agent wires it twice: as a Stop hook (SubagentStop), which holds in manual mode, and as a
# PreToolUse hook on SubagentHandback, the tool that delivers the report in auto mode, where a
# SubagentStop block is ignored. A report that starts with "BLOCKED:", plain or behind Markdown
# markers (`**BLOCKED:**`, `## BLOCKED:`), on its first non-blank line passes, so a stuck agent
# can still say why. Red goes
# out as a JSON decision on stdout, which both events read.
input=$(cat)
report=$(printf '%s' "$input" | jq -r '.tool_input.message // .last_assistant_message // ""')
if printf '%s\n' "$report" | grep -v '^[[:space:]]*$' | head -n 1 | grep -Eq '^[#>*_`[:space:]]*BLOCKED[*_`]*:'; then
  exit 0
fi

cwd=$(printf '%s' "$input" | jq -r '.cwd // ""')
if dir=$(git -C "${cwd:-${CLAUDE_PROJECT_DIR:-.}}" rev-parse --show-toplevel 2>/dev/null) &&
  cd "$dir" && output=$(bash scripts/check.sh 2>&1); then
  exit 0
fi

[ -n "${output:-}" ] || output="no git tree found at the agent's cwd, so the check did not run"
esc=$(printf '\033')
last=$(printf '%s\n' "$output" | sed "s/${esc}\[[0-9;]*m//g" | tail -n 60)
reason="scripts/check.sh is red in '${dir:-$cwd}'. Fix it before you hand back, or start your
report with BLOCKED: and explain why the step cannot be finished. Last 60 lines:
$last"
event=$(printf '%s' "$input" | jq -r '.hook_event_name // ""')
if [ "$event" = PreToolUse ]; then
  jq -n --arg e "$event" --arg r "$reason" \
    '{hookSpecificOutput: {hookEventName: $e, permissionDecision: "deny", permissionDecisionReason: $r}}'
else
  jq -n --arg r "$reason" '{decision: "block", reason: $r}'
fi
