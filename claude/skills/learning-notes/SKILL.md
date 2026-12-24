---
name: learning-notes
description: Turns a topic, guide, book or bloated note into short illustrated Obsidian notes that stay in memory - one scene and map, hand-drawn pictures, recall questions, flashcards. Use when the user asks for a learning note, a study guide, to distil or illustrate material, or to draw pictures for notes.
argument-hint: "<topic, link, book or path to notes> [→ where to save]"
---

# Learning notes

Make notes a person remembers and uses, not a summary they reread. `$SKILL` below is the folder
this file is in.

## What holds the quality

1. **One scene carries the note.** A walk through 4–11 places; each chapter lives in one object of
   the scene. The same scene is the map at the top and the blank map at the end.
2. **The reader tries first.** Questions before the text, a hook before each chapter, a folded
   recall after it, a blank map, dates to return.
3. **One chapter, one thought:** one example, one picture, one main study, one set of steps.
   Interesting extras are cut, since they compete with the thought.
4. **Pictures explain, they do not decorate.** Each shows the chapter's mechanism in a few words,
   by one hand and one palette, and somebody looked at it before it shipped.
5. **Facts are fetched, not remembered.** Every number, name and year has a source that was opened;
   an invented example says it is invented.

A finished note, its scenes file and a sheet of its pictures are in [assets/example/](assets/example/). **Read
`Искусство вопросов.md` and look at `sheet.png` there before the first note of a session:** they
fix the tone, the density and the look better than any rule. If the owner already has notes of
this kind, read one of those too and match it.

## 1. Settle the job

| Job | What comes out |
|---|---|
| one topic | one note (`note` in [note-format.md](references/note-format.md)) |
| a guide, a book, a course | a series: a start page with the map, one note per chapter, a working process, a worked case, templates, cards |
| a bloated note | the same thoughts in the short form; the long version is kept and linked |
| pictures only | a scenes file and its PNGs, the text untouched but for the embeds |

Ask only what changes the result and is not in the request, the folder or earlier notes: the
language, where the notes live, what the reader wants to be able to do. Otherwise take the
language of the request with the field's own terms left in the original, name the choice in one
line, and start.

**Done:** you can say in one sentence what the reader will do after reading that they cannot now.

### Where it goes

| The owner | Then |
|---|---|
| names a place in the request | write there |
| has a vault named in their instructions, memory or this folder | write there, in a folder for the topic; say so in the first line, so they can stop you |
| names nothing | build in `./<Topic>/` with `attachments/` beside the notes, and at the end ask once where to keep it |
| wants only the text, or to look first | the note in the reply, pictures as files; nothing is saved elsewhere |
| wants it outside Obsidian | `python3 $SKILL/scripts/plain_md.py <notes> --out <folder>`: plain Markdown with ordinary links and folded answers; then their app's own import |

The notes are made as Obsidian Markdown in every case, since the checks read that form and the plain
copy is made from it.

## 2. Gather

- Read the whole source, chapter by chapter. A fetch tool may return a digest: ask it for the
  chapter's claims, terms, examples and warnings, and ask again where the digest is thin.
- Add what the source lacks: practitioners who disagree with it, the cases where it fails, one
  piece of evidence for or against. Prefer the primary source.
- Find what comes before and after the source. A guide to a method seldom says how to recognise
  the need for it, or what to do on the first morning. Those gaps are often the most useful notes.
- Collect the reader's own ground: their projects, their clients, the notes they already have.
- Keep a list as you go: claim → source → how sure. A claim with no source is cut or marked.

**Done:** every fact you plan to use has an opened source, and you know what the source left out.

## 3. Plan the scene

Read [learning-science.md](references/learning-science.md) first: it says what each part of the format is
for, and what a study plan can honestly promise. Write the plan before any text: the thought of each chapter in one line, the scene, and the
object for each chapter.

- The scene is one real place or journey the reader can walk: building a town, a mapmaker's
  trip, a forge. The object must do what the idea does (walls ↔ boundaries, a customs house ↔ a
  translation layer). If you must explain the link, take another object.
- Two chapters with the same thought are one chapter. A thought that needs two pictures to be
  true is two chapters.
- For a series, choose one running case too, and carry it through every chapter.

**Done:** reading only the list of places and thoughts already teaches the skeleton.

## 4. Write

Follow [note-format.md](references/note-format.md). Write one chapter in full first and hold it
against the example; fix the pattern there, then write the rest. For a large series, tell the
owner that the first chapter is ready to look at, and keep going.

For a series, hand the other chapters to agents: see [Agents](#agents).

## 5. Draw

Follow [pictures.md](references/pictures.md): describe the pictures in one `scenes.json`, then

```sh
node $SKILL/scripts/render.mjs scenes.json --out <notes>/attachments --sheet <scratch>/sheet.png
```

It draws, and refuses text that overflows, collides, sits on a line or is too small. **Then look
at the sheet yourself.** The script cannot see a wrong arrow, an unclear metaphor or an ugly gap.
Fix and rerun until you would show it. `--only a,b` redraws some.

When the owner wants to draw on them, or a tldraw board can open in this chat, put the same scenes
on a board and export from it: [delivery.md](references/delivery.md#a-live-tldraw-board). Without
Chrome that is the only way; say so.

## 6. Check

```sh
python3 $SKILL/scripts/check_notes.py <notes> --also <the vault's other folders>
python3 $SKILL/scripts/make_cards.py <notes> --out "<notes>/<Topic>. <Cards>.md" --tag flashcards/<Topic>
python3 $SKILL/scripts/check_notes.py <notes> --also <…>      # again: the cards' links
```

Reread what the checker marks `~`. A check that fails is fixed in the note, never by loosening the
check. Then two readings by eyes that did not write the text: `note-reviewer` with the Facts pass and
another with the Reader pass. Judge each finding against the source and the note, fix the true ones,
run the scripts again. Without agents, do both passes yourself, in that agent file's order.

**Done:** both scripts exit 0, you have seen every picture, every fact matches its source, and each
finding is fixed or refused with a reason.

## 7. Deliver

Follow [delivery.md](references/delivery.md): back up before replacing, never overwrite what the
owner changed, verify on the place where the notes live. Then report in a few lines: what is
there, where to start, what was added beyond the source, what is invented, what is unverified.

## Agents

Four definitions in `agents/`. A note on one topic needs only the reviewer; a series uses them all.

| Agent | Gets | Returns |
|---|---|---|
| `note-researcher`, one per chapter, in parallel (step 2) | the part, its sources, the reader | claims with sources, limits, disagreement, examples |
| `note-author`, 1–3 chapters each, in parallel (step 4) | the sample chapter, the plan, its facts, picture names, a word limit | chapter files; what each picture must show |
| `note-illustrator`, one for the whole series (step 5) | the notes, the authors' picture lines, where files go | the scenes file, the PNGs, the sheet |
| `note-reviewer`, one per pass (step 6) | the pass, the files, the reader; the sources for Facts only | findings, worst first |

- **Yours alone:** the scope, the plan and the scene, the sample chapter, the start page, judging
  findings, delivery. An author started before the sample chapter is good copies its faults.
- Every brief holds the owner's request word for word, the skill's folder as an absolute path, and
  absolute paths to its inputs and outputs. An agent sees nothing of this conversation.
- Keep the researchers' claims in one file in the scratch folder: the authors write from it, and the
  Facts pass checks against its sources.
- Look at the illustrator's sheet yourself before the review.
- If the session does not list these agent types, start a general agent whose brief opens with "Read
  `$SKILL/agents/<name>.md` and work as it says". If there are no agents at all, do the parts in the
  same order yourself.
- An agent that fails or returns nothing is started again once; then do its part yourself and say so.

## Files

| File | Read or run |
|---|---|
| [note-format.md](references/note-format.md) | before writing: anatomy of each kind of note, limits, language |
| [learning-science.md](references/learning-science.md) | before planning: fourteen findings, their limits, an evening plan |
| [pictures.md](references/pictures.md) | before drawing: what makes a picture work, the item format, icons |
| [delivery.md](references/delivery.md) | before links, cards, a board or writing into a vault |
| [lessons.md](references/lessons.md) | before changing this skill: past defects and what stops each |
| `scripts/render.mjs` | scenes → PNG, lint, contact sheet; `--export` turns a board's SVG into PNG |
| `scripts/board.mjs` | prints the code that draws or exports the scenes on a tldraw board |
| `scripts/check_notes.py`, `scripts/make_cards.py` | links, pictures, structure, limits; flashcards |
| `scripts/plain_md.py` | the notes as plain Markdown, for anywhere but Obsidian |
| `agents/*.md` | the four agents; Claude Code sees them once they are linked into `~/.claude/agents/` |
| `scripts/selftest.py` | after any change to the scripts, the agents or the example |

Needs Python 3.9+, Node 22+ and Chrome or Chromium. Nothing is installed.
