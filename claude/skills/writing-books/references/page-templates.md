# Page templates

The fixed anatomy of each kind of page. A reader finds "trade-off" in the same place on every
entry page, and a reviewer checks a page against one list. The section keys, their order, which
tier requires which, and which status forbids which all live in `contract.json`, and
`validate.py` enforces them; this file explains them.

## Contents

- The entry page (tier F)
- The short page (tier S)
- The entry line (tier L)
- Statuses
- The chapter
- The concept section
- The front matter
- Changing the anatomy

## The entry page (tier F)

A full page on one entry: a pattern, a technique, a concept with a catalogue card. Its home is
the chapter where the reader meets it; the catalogue links to it.

| # | Key | Default heading (en) | Content | Length |
|---|---|---|---|---|
| 0 | — | the title line | the name, its gloss once, the family, the status badge, the chapter (the shell renders it from the section's data attributes) | 1 line |
| 1 | `question` | Question | the problem as one bold question (`p.pp-question`) | 1 sentence |
| 2 | `base` | Base example | a small example outside the book's main subject, in one neutral domain, told as a story: what we want, the plain way, where it hurts; no name yet | 150–300 + code |
| 3 | `idea` | Idea | the solution as one bold sentence (`p.pp-solution`), then the name (S3), then the structure diagram with numbered callouts and the numbered list of roles | 100–200 + diagram |
| 4 | `without` | Without it here | the main subject written plainly, as it would be without the entry; the pain in a scenario or a number | code + 80–150 |
| 5 | `ours` | Here | the real thing with its source, the roles of the diagram mapped to its names, and which question of the frame it answers | code + 150–300 |
| 6 | `tradeoff` | Trade-off | three lists: gives, costs, requires; each item a claim with a reason (`div.tradeoff`) | 80–150 |
| 7 | `alternatives` | Alternatives and why not | each alternative with short code or a diagram and the reason it lost here | 100–250 |
| 8 | `revisit` | When to revisit | the signals that would change the choice | 2–4 bullets |
| 9 | `mistakes` | Common mistakes | misconceptions and gotchas | 2–4 bullets |
| 10 | `relations` | Relations | each related entry: a comparison sentence and a link (`ul.relations`) | 2–6 bullets |
| 11 | `takeaway` | Takeaway | one sentence | 1 sentence |
| 12 | `source` | Source | the canonical page with a short translated quote | 1–2 lines |

**An entry not applied** (statuses "worth applying", "possible", "not applied") replaces 4 and 5
with `ifwe` ("If we had it"): the current state, the same with the entry (a sketch, labelled), what
it would touch, its cost, and the status with its reason or trigger. `validate.py` refuses
`without` or `ours` on such a page and `ifwe` on an applied one.

The headings are the contract's `headings`, in the book's language; a fragment's heading text
must equal them, so a reader sees the same words on every page.

## The short page (tier S)

For minor entries: `question`, `idea` (one paragraph and the diagram), `ours` or `ifwe` in a few
lines, `tradeoff` with one line per list, `relations`. 200–400 words.

## The entry line (tier L)

An entry the book names but does not teach: one paragraph inside its chapter,
`<div class="entry-line" id="p-…" data-title=… data-family=… data-status=… data-intent=…>`. It
gets a catalogue card that links to the paragraph.

## Statuses

The catalogue type starts with five, each with one meaning. Change them in `contract.json` →
`statuses` (key → label) and `status_sections`; the shell colours them by their order (slots 1–5)
and always prints the word, never colour alone.

| Key | Meaning |
|---|---|
| `applied` | in the subject as is; a qualifier in `data-status-note` when partial in shape |
| `partial` | a part of it is there; the qualifier says which |
| `should` | needed when a named trigger appears; the trigger is stated |
| `can` | worth considering, no trigger yet |
| `not` | not used, with the reason |

A textbook (`--type textbook`) has no statuses and usually no entry pages.

## The chapter

1. **Claim** (1–2 sentences, S1) and which outcome it serves.
2. **The running example at this chapter's depth** (S7).
3. Concept sections and entry cards (`<a class="entry-card" href="#p-…">`), in the order a reader
   needs them; no forward use.
4. **Compare** (only where the chapter covers a family): a table of the options on the same axes.
5. **Remember** (`div.remember`): 3–5 claims, each with its reason.
6. **Exercises** (`div.exercises`): see the brief's §8; ids and goals from the registry.
7. **Unverified** (`aside.callout.unverified`), only if something could not be checked.

Sections are `<h2 id="ch-NN-sK">`, numbered "N.K" in their text; each has its idea in the
registry and in the author's notes.

## The concept section

An idea that is not a catalogue entry (a timing model, a failure mode). It uses the chapter's
section form: claim, example, name, consequence; it may carry a diagram and a "without" paragraph.

## The front matter

The imprint (placeholders `{{code.sha_short}}`, `{{run.reviewed}}`, `{{run.cold_read}}`,
`{{run.words}}` inside `<p class="imprint">`, filled by `assemble.py` from the run's records);
how to read (core route, tiers, statuses, the page anatomy in miniature); the frame; the running
example; the version without the idea, its pains numbered so later chapters can cite "pain 2".

## Changing the anatomy

Edit `contract.json`: `sections` (keys in order), `headings` (key → text), `tier_sections`
(`required`, `one_of`), `pairs` (a key that requires another), `status_sections` (`forbid`). A new
key needs no shell change; an icon for it is optional (`PP_ICON` in `assets/shell.html`).
