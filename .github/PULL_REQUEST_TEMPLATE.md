## Summary
<!-- One paragraph (WHAT + WHY). The end state in plain language: what can you now do in the
terminal that you couldn't before, and why it was worth a config change. -->

## Intent
- **Ticket:** `docs/tickets/<date>_<slug>/lab.md`, or a micro change's request quoted.
- **Steps:** each Map row, one line each on what it now does and how to see it.

## What changed (annotated — per-setting rationale)
| File | Setting | Value | Why (cite upstream doc) |
|---|---|---|---|
| `path/to/file` | `key` | `value` | … · upstream-doc-url |

<!-- Never invent a config key — every row cites where the key is documented upstream. -->

## How to use / try it
<!-- Exact steps: where the file lives (~/.config/…), the reload step (`rex config reload` /
`:Lazy sync` / `source ~/.zshrc`), and the keypress or command that demonstrates it. -->

## Keybindings / cheatsheet
<!-- Include where the change adds or moves bindings. -->
| Keys | Action | Tool |
|---|---|---|
| `…` | … | … |

## Verification
<!-- The validators that prove the config loads (`/check`), with their output. -->
- `rex config check rex/init.lua` → …
- `nvim --headless "+checkhealth" +qa` → …

## References
- Upstream docs cited above.
- The ticket's `lab.md` and the decisions it cites.

<!--
Author self-check (left out at merge — see .claude/rules/workflow/pull-requests.md):
- [ ] Every new config key cited upstream — none invented
- [ ] `/check` green for every touched tool
- [ ] No keybinding collision across macOS/Vorssaint global keys, Rex `cmd` keys and the editor leader
- [ ] Cheatsheet / README updated
- [ ] Every open `Later` item done, moved to the roadmap, or dropped
Screenshots / asciinema (optional):
-->

Refs: docs/tickets/<date>_<slug>/
