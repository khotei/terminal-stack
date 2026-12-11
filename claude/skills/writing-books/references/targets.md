# Output targets

Where the assembled book goes, and the limits each place puts on the page. `book.json` →
`target` picks one; `assemble.py --target` overrides it for one build.

## Contents

- claude-artifact (default)
- standalone
- What the shell gives every target
- Theme and fonts
- Not supported

## claude-artifact (default)

One claude.ai artifact page holding every view; one view shows at a time.

- **No doctype, `<html>`, `<head>` or `<body>`:** the platform wraps the page. The shell starts
  with `<title>` and the viewport-fit meta; `assemble.py` keeps it so.
- **Routing by plain `#name` only** (ASCII letters, digits, hyphens). A hash like `#/ch/14` does
  not reach the page. The shell routes `#<view>` to a view and `#<element-id>` to the view that
  holds it, scrolled there. Avoid ids the host reserves (`settings`, `sidebar`, `customize`,
  `upgrade`, `downloads`, `comment-*`).
- **16 MB** for the page; `assemble.py` refuses more. A 60,000-word book with 130 inline SVGs
  is about 1–2 MB.
- **External resources:** stylesheets only from Google Fonts; scripts only from the allowed CDNs
  with an exact version. The shell needs none: its highlighter is inline.
- **Browser storage** (`localStorage`) only inside try/catch, for per-viewer conveniences: last
  position, read marks, the core-route filter, the theme. The page works without it.
- **Phone width:** 16 px side gutters, no horizontal page scroll; code, tables and diagrams
  scroll inside their own boxes. `smoke.mjs` checks 400 px and adds the viewport meta the host
  supplies.
- **Publishing:** load the `artifact-design` skill's contract first if the session has it (the
  shell already meets it: tokens on `:root`, a dark theme under both selectors, a body
  background); then publish `build/book.html` with the Artifact tool, and keep the same file path
  for every update so the URL stays. Copy the book to a stable path the owner names if the
  scratchpad may be cleared.

## standalone

`assemble.py --target standalone` adds a doctype, `<html lang>`, the charset and the viewport
meta: a page that opens from a file or any static host. Everything else is the same.

## What the shell gives every target

From the fragments' data attributes, at load: the sidebar tree (parts, chapters, their entry
pages, ★ on the core route, a core-only filter); breadcrumbs; the "on this page" list; previous
and next in book order; the catalogue (cards by family, filters by status, family and core
route, a family × status matrix) when the book has entries; search over entries, terms, chapters
and sections; glossary tooltips; side notes in the margin on wide screens and tap-to-open on
phones; the status badge with its word; figure and exercise numbers; read marks; light, dark
and system themes. Every visible string comes from `contract.json` → `ui`, in the book's
language.

## Theme and fonts

- `book.json` → `theme.light` and `theme.dark` override any CSS token (`accent`, `bg`, `surface`,
  `fg`, …) without editing the shell: `"theme": { "light": { "accent": "#1f5a85" }, "dark":
  { "accent": "#8cc3ee" } }`. Pick an accent specific to the subject; keep the status colours.
- `book.json` → `fonts.href` is a Google Fonts URL; the default (Literata, IBM Plex Sans
  Condensed, JetBrains Mono) covers Latin and Cyrillic. For another script, pick families that
  cover it and set `--font-body`, `--font-ui`, `--font-mono` through `theme`.

## Not supported

- **Markdown files or a document service** as a target. The reader's devices (catalogue, search,
  tooltips, side notes) need the HTML page, and a second renderer would drift from the shell.
  For a document the owner will keep editing, publish the page and export from it by hand.
- Print layout. The browser's find-in-page searches one view at a time.
