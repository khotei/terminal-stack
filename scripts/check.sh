#!/usr/bin/env bash
# scripts/check.sh — the stack's single validation entrypoint.
# Shared verbatim by `make check`, GitHub Actions CI, and the /check skill
# (.claude/skills/check/SKILL.md) so there is no drift between local and CI.
#
# Contract: run each tool's validator IFF both the config and
# the tool are present; otherwise print a SKIP note. Exit non-zero only on a real
# validation FAILURE. Style gates (stylua/shfmt) are soft — they warn, never fail.
set -uo pipefail
cd "$(dirname "$0")/.." || exit 2

fail=0
pass()  { printf '  \033[32m✓\033[0m %s\n' "$1"; }
fault() { printf '  \033[31m✗\033[0m %s\n' "$1"; fail=1; }
skip()  { printf '  \033[33m↷\033[0m %s \033[2m(skip)\033[0m\n' "$1"; }
warn()  { printf '  \033[33m!\033[0m %s\n' "$1"; }
head()  { printf '\n\033[1m%s\033[0m\n' "$1"; }
have()  { command -v "$1" >/dev/null 2>&1; }

# ── Rex (macOS app; skipped in CI/container) ──────────────────────────
# `rex` is on PATH only inside Rex, so fall back to the binary inside the app bundle.
head "Rex"
rex_bin=$(command -v rex 2>/dev/null || true)
[ -z "$rex_bin" ] && [ -x "/Applications/Rex.app/Contents/Helpers/Rex Server.rex/Contents/MacOS/rex" ] &&
  rex_bin="/Applications/Rex.app/Contents/Helpers/Rex Server.rex/Contents/MacOS/rex"
if [ -f rex/init.lua ]; then
  if [ -n "$rex_bin" ]; then
    if "$rex_bin" config check rex/init.lua >/dev/null 2>&1; then pass "rex config check rex/init.lua"; else fault "rex config check rejected rex/init.lua"; fi
  else skip "rex not installed — macOS app, validate on a real machine"; fi
else skip "no rex/init.lua"; fi

# ── App settings (plists saved by scripts/app-settings.sh) ────────────
head "App settings (plist)"
for f in rex/settings.plist vorssaint/settings.plist; do
  if [ ! -f "$f" ]; then skip "no $f"
  elif have plutil; then plutil -lint -s "$f" && pass "plutil -lint $f" || fault "plutil -lint $f"
  elif have python3; then python3 -c 'import plistlib,sys; plistlib.load(open(sys.argv[1],"rb"))' "$f" 2>/dev/null && pass "plist parses: $f" || fault "plist does not parse: $f"
  else skip "no plutil/python3 for $f"; fi
done

# ── Neovim (full headless load; LazyVim bootstraps plugins — see docs/sandbox.md) ──
# nvim/ is an out-of-tree config: `require("config.lazy")` only resolves when nvim/
# is the XDG config dir, so we point XDG_CONFIG_HOME at a temp dir symlinking to it
# (works in CI and locally, with or without the sandbox's own symlink).
head "Neovim"
if [ -f nvim/init.lua ]; then
  if have nvim; then
    tmpcfg=$(mktemp -d); ln -s "$(pwd)/nvim" "$tmpcfg/nvim"
    # portable timeout: GNU `timeout` (Linux/CI) or `gtimeout` (macOS coreutils); skip the cap if neither
    if have timeout; then to="timeout 300"; elif have gtimeout; then to="gtimeout 300"; else to=""; fi
    out=$(XDG_CONFIG_HOME="$tmpcfg" $to nvim --headless "+qa" 2>&1); rc=$?
    rm -rf "$tmpcfg"
    case "$rc" in
      0)   pass "nvim loads (LazyVim bootstrap ok)" ;;
      124) warn "nvim load timed out — plugin bootstrap slow, not a config error (soft)" ;;
      *)   fault "nvim failed to load"; printf '%s\n' "$out" | tail -3 | sed 's/^/      /' ;;
    esac
  else skip "nvim not installed"; fi
else skip "no nvim/init.lua"; fi

# ── Shell (zsh syntax check, no execution) ────────────────────────────
head "Shell (zsh -n)"
shell_files=$(ls zsh/.zshrc zsh/*.zsh 2>/dev/null || true)
if [ -n "$shell_files" ]; then
  if have zsh; then
    for f in $shell_files; do
      if zsh -n "$f" 2>/dev/null; then pass "zsh -n $f"; else fault "zsh -n $f — syntax error"; fi
    done
  else skip "zsh not installed"; fi
else skip "no zsh files yet"; fi

# ── Shell scripts (bash -n syntax check) ──────────────────────────────
head "Shell scripts (bash -n)"
sh_count=0
while IFS= read -r f; do
  [ -f "$f" ] || continue
  sh_count=$((sh_count + 1))
  if bash -n "$f" 2>/dev/null; then pass "bash -n $f"; else fault "bash -n $f — syntax error"; fi
done < <(git ls-files --cached --others --exclude-standard -- '*.sh' 2>/dev/null ||
  find . -name '*.sh' -not -path './.git/*' -not -path './.claude/worktrees/*')
[ "$sh_count" -gt 0 ] || skip "no shell scripts"

# ── Skill scripts (syntax of every script; a skill's selftest.py when it has one) ──
head "Skill scripts"
skill_py=$(ls claude/skills/*/scripts/*.py 2>/dev/null || true)
skill_js=$(ls claude/skills/*/scripts/*.mjs 2>/dev/null || true)
skill_wf=$(ls claude/skills/*/assets/*.workflow.template.js 2>/dev/null || true)
if [ -z "$skill_py$skill_js$skill_wf" ]; then skip "no skill scripts"
else
  if [ -n "$skill_py" ]; then
    if have python3; then
      for f in $skill_py; do
        if python3 -c 'import ast,sys; ast.parse(open(sys.argv[1]).read(), sys.argv[1])' "$f" 2>/dev/null; then pass "python3 parses $f"; else fault "python3 cannot parse $f"; fi
      done
      for t in claude/skills/*/scripts/selftest.py; do
        [ -f "$t" ] || continue
        if out=$(PYTHONDONTWRITEBYTECODE=1 python3 "$t" 2>&1); then pass "$t: $(printf '%s\n' "$out" | tail -1)"
        else fault "$t failed"; printf '%s\n' "$out" | grep -v '^  ok ' | tail -15 | sed 's/^/      /'; fi
      done
    else skip "python3 not installed"; fi
  fi
  if [ -n "$skill_js$skill_wf" ]; then
    if have node; then
      for f in $skill_js; do
        if node --check "$f" 2>/dev/null; then pass "node --check $f"; else fault "node --check $f — syntax error"; fi
      done
      # a workflow script is the body of an async function after its `export const meta`, as the Workflow tool runs it
      for f in $skill_wf; do
        if node -e 'const s = require("fs").readFileSync(process.argv[1], "utf8").replace(/^export const meta/m, "const meta");
          new (Object.getPrototypeOf(async function () {}).constructor)("args", "agent", "parallel", "pipeline", "phase", "log", "budget", "workflow", s)' "$f" 2>/dev/null
        then pass "workflow script parses: $f"; else fault "workflow script does not parse: $f"; fi
      done
    else skip "node not installed"; fi
  fi
fi

# ── Provenance ids (requirement and step ids belong in docs/tickets/) ──
# -w, not \b: git grep -E on macOS ignores \b, so the check would never fail.
head "Provenance ids"
if have git && git rev-parse --git-dir >/dev/null 2>&1; then
  out=$(git grep --untracked -nwE 'F-[A-Z]+-[0-9]{3}|AC-[0-9]+|T0[0-9]' -- . ':!*.md' ':!.claude/')
  if [ -z "$out" ]; then pass "no feature/AC/task ids in config or scripts"; else fault "feature/AC/task ids in config or scripts — move them to the commit's Refs:"; printf '%s\n' "$out" | sed 's/^/    /'; fi
else skip "not a git checkout"; fi

# ── Instruction sizes (the limits' one author is the claude-md rule) ──
head "Instruction sizes"
limits_rule=.claude/rules/workflow/claude-md.md
limits=$(grep -E '^- \*\*Requirement:\*\* a `CLAUDE\.md` [0-9]+ lines, a rule [0-9]+,' "$limits_rule" 2>/dev/null | grep -oE '[0-9]+')
if [ "$(printf '%s\n' "$limits" | grep -c .)" -ne 2 ]; then
  fault "$limits_rule needs one size-limits line naming two numbers"
elif have git && git rev-parse --git-dir >/dev/null 2>&1; then
  md_limit=$(printf '%s\n' "$limits" | sed -n 1p)
  rule_limit=$(printf '%s\n' "$limits" | sed -n 2p)
  over=0
  while IFS= read -r f; do
    [ -f "$f" ] || continue
    case "$f" in .claude/rules/*) limit=$rule_limit ;; *) limit=$md_limit ;; esac
    n=$(wc -l <"$f" | tr -d ' ')
    if [ "$n" -gt "$limit" ]; then fault "$f: $n lines, over $limit — cut, never append"; over=1; fi
  done < <(git ls-files --cached --others --exclude-standard -- '*CLAUDE.md' '.claude/rules/*.md')
  [ "$over" -eq 1 ] || pass "every CLAUDE.md ≤ $md_limit lines, every rule ≤ $rule_limit"
else skip "not a git checkout"; fi

# ── Style gates (soft — warn, never fail the run) ─────────────────────
head "Style (soft)"
if [ -d nvim ] && [ -n "$(find nvim -name '*.lua' 2>/dev/null | head -1)" ]; then
  if have stylua; then stylua --check nvim/ >/dev/null 2>&1 && pass "stylua --check nvim/" || warn "stylua: formatting diff (run: stylua nvim/)"; else skip "stylua not installed"; fi
else skip "no Lua files"; fi
if [ -n "${shell_files:-}" ]; then
  if have shfmt; then shfmt -d zsh/ >/dev/null 2>&1 && pass "shfmt -d zsh/" || warn "shfmt: formatting diff (zsh syntax may not be fully supported)"; else skip "shfmt not installed"; fi
else skip "no shell files"; fi

# ── Verdict ───────────────────────────────────────────────────────────
if [ "$fail" -eq 0 ]; then printf '\n\033[32m✓ check: all present configs valid\033[0m\n'; else printf '\n\033[31m✗ check: a validator failed\033[0m\n'; fi
exit "$fail"
