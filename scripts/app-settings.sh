#!/usr/bin/env bash
# Save the GUI-only settings of Rex and Vorssaint into the repo, or restore them from it.
# Their keys/actions are plain files and install.sh symlinks them; these two can't be symlinked:
#   Rex       ~/Library/Preferences/com.superlogical.rex.plist — cfprefsd rewrites the file, so a
#             symlink breaks. Saved as rex/settings.plist; restore merges it via `defaults import`.
#   Vorssaint ~/.config/vorssaint/settings.plist IS read at every launch (install.sh links it), but
#             the app never writes it — save exports a snapshot and trims it.
#
# Usage:  scripts/app-settings.sh save|restore [--dry-run]     (make settings-save / settings-restore)
set -euo pipefail

REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
REX_DOMAIN="com.superlogical.rex"
REX_FILE="$REPO/rex/settings.plist"
VORS_APP="/Applications/Vorssaint.app/Contents/MacOS/Vorssaint"
VORS_FILE="$REPO/vorssaint/settings.plist"

cmd="${1:-}"; DRY_RUN=false
[ "${2:-}" = "--dry-run" ] && DRY_RUN=true
note() { printf '  %s\n' "$*"; }
[ "$(uname -s)" = Darwin ] || { echo "macOS only" >&2; exit 0; }

# Rex keeps window frames, session ids and updater state in the same domain; only the
# preferences you set in Settings are worth a commit.
rex_filter() { # rex_filter <in.plist> <out.plist>
  python3 - "$1" "$2" <<'PY'
import plistlib, sys
d = plistlib.load(open(sys.argv[1], "rb"))
volatile = {"Workspace.lastFocusedSession", "Workspace.programActivitySeen",
            "Workspace.launchKeyboardLayoutID", "Workspace.activityGroupingResetToPriority"}
keep = {k: v for k, v in d.items()
        if (k.startswith("Workspace.") and k not in volatile)
        or k in ("rex.agents.names-sessions", "rex.server.automatic-restart-enabled",
                 "rex.server.tailnet-enabled", "SUAutomaticallyUpdate", "SUEnableAutomaticChecks")}
plistlib.dump(keep, open(sys.argv[2], "wb"), sort_keys=True)
print(f"  rex: kept {len(keep)} of {len(d)} keys")
PY
}

# Vorssaint's export holds the audio device ids of this Mac and the text snippets; neither belongs
# in a public repo.
vors_filter() { # vors_filter <in.plist> <out.plist>
  python3 - "$1" "$2" <<'PY'
import plistlib, sys
d = plistlib.load(open(sys.argv[1], "rb"))
# Upstream: keep the backup version and the settings dictionary; anything else (snippets) stays local.
d = {k: v for k, v in d.items() if k == "settings" or k.startswith("vorssaintBackup")}
s = d["settings"]
for k in [k for k in s if k.startswith("audioPriority") and k.endswith(("UIDs", "DeviceNames"))]:
    del s[k]
plistlib.dump(d, open(sys.argv[2], "wb"), sort_keys=True)
print(f"  vorssaint: kept {len(s)} settings")
PY
}

save() {
  local tmp; tmp=$(mktemp -d); trap 'rm -rf "$tmp"' RETURN
  echo "• Rex → rex/settings.plist"
  defaults export "$REX_DOMAIN" "$tmp/rex.plist"
  if $DRY_RUN; then rex_filter "$tmp/rex.plist" "$tmp/rex.out"; else rex_filter "$tmp/rex.plist" "$REX_FILE"; fi
  echo "• Vorssaint → vorssaint/settings.plist"
  if [ -x "$VORS_APP" ]; then
    "$VORS_APP" --export-settings "$tmp/vors.plist" >/dev/null
    if $DRY_RUN; then vors_filter "$tmp/vors.plist" "$tmp/vors.out"; else vors_filter "$tmp/vors.plist" "$VORS_FILE"; fi
  else note "skip: Vorssaint not installed"; fi
  $DRY_RUN || echo "→ review with: git diff rex/settings.plist vorssaint/settings.plist"
}

restore() {
  echo "• Rex ← rex/settings.plist"
  [ -f "$REX_FILE" ] || { note "skip: no rex/settings.plist"; return 0; }
  # A running Rex writes its in-memory values back over the import.
  if pgrep -xq Rex; then echo "  quit Rex first (cmd+q), then re-run" >&2; exit 1; fi
  if $DRY_RUN; then note "would merge $(plutil -p "$REX_FILE" | grep -c '=>') keys into $REX_DOMAIN"; return 0; fi
  local tmp; tmp=$(mktemp -d); trap 'rm -rf "$tmp"' RETURN
  defaults export "$REX_DOMAIN" "$tmp/cur.plist" 2>/dev/null || plutil -create xml1 "$tmp/cur.plist"
  python3 - "$tmp/cur.plist" "$REX_FILE" <<'PY'
import plistlib, sys
cur = plistlib.load(open(sys.argv[1], "rb")); cur.update(plistlib.load(open(sys.argv[2], "rb")))
plistlib.dump(cur, open(sys.argv[1], "wb"))
PY
  defaults import "$REX_DOMAIN" "$tmp/cur.plist"
  note "merged; open Rex"
  echo "• Vorssaint: ./install.sh links vorssaint/settings.plist; it applies at the next launch"
}

case "$cmd" in
  save) save ;;
  restore) restore ;;
  *) echo "usage: $0 save|restore [--dry-run]" >&2; exit 2 ;;
esac
