---
name: writing-books
description: Builds a long teaching book with parallel authors, non-author review and validated assembly
disable-model-invocation: true
argument-hint: "<topic, or a path to the sources>"
---

# Writing books

Write a long teaching book (5,000 to 100,000 words) in any language: a catalogue of entries plus
chapters, or chapters alone, published as one page. Many authors write in parallel, reviewers who
did not write a part fix it in place, and scripts refuse what breaks the book's contract.

## What holds the quality

A run of this process produced a 64,000-word book its owner called very good. Three things made it
good, and the process exists to make them happen every time:

1. **A brief whose rules can be checked.** Each style rule has a "how to check" column; each
   sentence passes a checklist; a before → after table shows the rule on real sentences.
2. **Shared material, identical for every author:** one running example, the version without the
   idea (a naive design with numbered pains), and a small frame of questions every chapter
   answers. Authors who share them write one book, not eight.
3. **Reviewers who are not the authors,** who fix what they find instead of listing it. A model
   rates its own text higher than other text, so the author is the wrong reviewer.

Its defects came from shared data that lived in eight heads instead of a file (link ids, terms,
CSS classes, word budgets) and from steps nothing enforced (a reviewer that crashed and was
skipped, an imprint that claimed a check before it ran). So, throughout:

- **Shared data is written to files before any text:** `registry.json` (every id, idea, budget),
  `terms.json` (one word per concept), `contract.json` (markup, sections, statuses, limits).
- **Every check is a script that exits non-zero.** Run the scripts; never write another counter,
  validator or assembler. Why each script exists: [lessons.md](references/lessons.md).
- **Every brief carries the owner's words verbatim,** above any summary of them.
- **A failed agent is retried, then stops the run;** nothing assembles while a review is missing.

## Invocation

`/writing-books <topic or path>`. The run takes hours and millions of tokens, so it starts only by
hand. The skill's folder is `$SKILL` below: the directory this file is in.

## Phases

Each phase ends on its done-criterion. Two of them end on the owner's word: the plan and the
pilot chapter. A full hand-off without those gates costs days of rework, because eight authors
multiply one wrong choice of style or markup.

```
intake ──questions──▶ owner ──answers──▶ book.json
research ──fetch──▶ sources/cache/ + sources/index.json
design ──brief, outline, registry, terms, contract──▶ plan_check.py ──▶ GATE 1: the plan
pilot ──one chapter, full cycle──▶ GATE 2: the style on the page
workflow ──writers ‖ per group ──▶ reviewers ──barrier──▶ assemble ──▶ validate --final
         ──▶ cold read ──▶ finish: validate, smoke, word count
publish ──▶ report: words against budget, fixes, open findings, unverified
```

### 1. Intake

Restate the request in one or two sentences: the goal, what you will make, what the owner must
decide. Then ask only what changes the result; for everything else propose a default and name it.

| # | Question | Default when unanswered |
|---|---|---|
| 1 | Topic and sources: a repository and the commit to pin, URLs, documents | ask |
| 2 | The reader: who, what they know, how they read | one expert reader who reads fast: first lines and paragraph openings |
| 3 | What the reader can do after the book: 3–6 outcomes | ask |
| 4 | Language and form of address | the language of the request; the polite form |
| 5 | Length: the whole book and its core route | ask; offer two sizes with reading time at 110–170 words a minute |
| 6 | A model for style and one for markup | SICP for style; a catalogue site for markup ([style-models.md](references/style-models.md)) |
| 7 | Output target | one claude.ai artifact page ([targets.md](references/targets.md)) |
| 8 | How deep the checks go: typecheck sketches, fetch every quote | both on for a code book; quotes on for any book |
| 9 | Token and time budget | an estimate of about 60,000 tokens per 1,000 words, from one earlier run; say it is unverified |

Write the remaining gaps as a table "what is missing → what I propose", mark the few that change
the result **ask**, and ask those. Put the answers into the brief's "Owner's decisions".

**Done:** the owner answered every **ask** item.

### 2. Initialise

```
python3 $SKILL/scripts/init_book.py <dir> --title "…" --lang <en|ru> [--type catalogue|textbook] \
  [--repo <path> --sha <commit> --repo-url https://github.com/<owner>/<repo>]
```

Put the book folder where the owner says; else in the scratchpad, since it is a working folder,
not project content. Fill `book.json` from the intake: `owner_words` (verbatim, every requirement
in it), `reader`, `outcomes`, `address`, `budget.total`, `budget.core`, `home`, `checks`. A new
language is one more file in `$SKILL/assets/lang/`; copy `en.json` and translate it.

**Done:** `book.json` holds every intake answer.

### 3. Research

Read the sources before the plan, from several angles: what each source claims, what it leaves
out, where two sources disagree. Fetch each page you will quote or rely on into
`sources/cache/<id>.txt` and list it in `sources/index.json` (`id`, `title`, `url`); the quote
check reads the cache, not memory. A version, an API name or a behaviour is checked, never
remembered. For a book about code, read [codebase-books.md](references/codebase-books.md) first.

**Done:** every source the outline will cite has a cache file, or is listed as unverified.

### 4. Design

Write, in this order, each from its reference:

1. `brief.md` from [brief-template.md](references/brief-template.md): the reader, outcomes,
   sources ranked, the style rules with "how to check", the sentence checklist with before →
   after examples in the book's language, the running example, the version without the idea, the
   frame, the page anatomy, diagrams, exercises, words, what to drop from the sources.
2. `outline.md` and `registry.json` from [outline-template.md](references/outline-template.md):
   parts, chapters, entries with tiers, every section's one-sentence idea, every exercise's goal,
   the budget bottom up, the core route.
3. `terms.json`: each term's canonical word, meaning and forbidden synonyms (`stem*` matches any
   ending), plus names with their variants.
4. `contract.json`: the families of entries (key, label, about) and, if the defaults do not fit,
   the statuses, tiers and sections ([page-templates.md](references/page-templates.md)).

Then run `python3 $SKILL/scripts/plan_check.py <dir>` and fix until it exits 0.

**Done:** `plan_check.py` exits 0.

### 5. Gate 1: the plan

Show the owner, in one message: the outcomes; the outline as a table (chapter, goal, entries,
words); the budget bottom up against the total and the core route; the running example and the
version without the idea in three lines each; the cost estimate; the open **ask** items. Wait
for the word. A change goes into the files, then `plan_check.py` runs again.

**Done:** the owner approved the plan.

### 6. Pilot chapter

Run `python3 $SKILL/scripts/plan_check.py <dir> --workflow-args`, then the workflow in pilot mode
(below) on one fragment file: a chapter with its entry pages, run through the whole cycle with
one cold read on its pages. Read the result yourself against
[review-checklists.md](references/review-checklists.md), then show the owner the assembled page
and three sentences you would still change.

**Gate 2.** The owner judges the style on the page. Each correction goes into `brief.md` (a rule,
or a before → after row) or `contract.json`, never only into the pilot chapter; the full run then
rewrites the pilot chapter with the rest.

**Done:** the owner approved the pilot.

### 7. The full run

```
Workflow({ scriptPath: "$SKILL/assets/book.workflow.template.js",
           args: <the JSON of <dir>/build/workflow-args.json> })           # full run
           args: { …the same, mode: "pilot", pilot: "ch-03.html" }          # the pilot
```

Pass `args` as a JSON object, not a string. The script runs: writers in parallel, each group's
reviewer as soon as its writers finish; a barrier; assembly with `validate.py --final`; a cold
read by fresh agents that see one page and nothing else; then a finish pass with the smoke run in
headless Chrome. Authors hold about `budget.author_words` (7,000) each, a reviewer group at most
`budget.reviewer_words` (35,000); `plan_check.py --workflow-args` cuts them. To resume after a
failure, relaunch with the same script, the same args and `resumeFromRunId`.

**Done:** the workflow returns `validate_exit` 0 and `smoke_exit` 0 (or 2 with no Chrome, said
in the report), every view has a reviewer in `status.json`, and every cold-read pick has a
verdict.

### 8. Publish and report

Publish per [targets.md](references/targets.md). Report to the owner: the link; words against the
budget, total and core route (`wordcount.py`); the reviewers' fixes by kind; the open findings;
the unverified count; the cold-read verdicts; what this run taught, as a proposed line for
[lessons.md](references/lessons.md).

**Done:** the owner has the link and the report.

## Scripts

Run them; read one only to change it. The Python scripts print `--help`; all but `selftest.py`
take the book folder first, and `smoke.mjs` takes the page, `build/book.html`.

| Script | Does | Exit 1 when |
|---|---|---|
| `init_book.py` | creates the folder and its JSON files | the folder already has a book |
| `plan_check.py` | checks the plan; `--workflow-args` splits authors and reviewers | an id, idea, goal, budget sum or outline title is wrong |
| `validate.py` | `--fragment` for an author; plain for the page; `--allow-missing` for a pilot page; `--final` adds the review record | any finding is an error |
| `assemble.py` | fragments into the shell; code from the pinned commit; glossary, sources, imprint | a fragment, a code range or a placeholder is wrong |
| `check_quotes.py` | finds each quote in its cached source | a quote is not found and not marked unverified |
| `wordcount.py` | the one prose-word counter, against the budget | never; it reports |
| `mark.py` | records written, reviewed, cold read in `status.json` | a reviewer is the author |
| `pick_cold_read.py` | picks pages at random across parts, extracts each alone | the page is not assembled |
| `smoke.mjs` | clicks through the page in headless Chrome at desktop and 400 px | a view, link, search, tooltip, theme or width fails |
| `selftest.py` | builds a sample book and plants defects | a defect passes |

## References

Read each when its phase starts; they are one level deep and each opens with its contents.

| File | Read when |
|---|---|
| [brief-template.md](references/brief-template.md) | writing the brief (phase 4) |
| [outline-template.md](references/outline-template.md) | writing the outline, registry and budget (phase 4) |
| [style-models.md](references/style-models.md) | choosing the style and markup models (phases 1, 4) |
| [page-templates.md](references/page-templates.md) | fixing the page anatomy and statuses (phase 4) |
| [fragment-contract.md](references/fragment-contract.md) | authors and reviewers, before the first fragment |
| [review-checklists.md](references/review-checklists.md) | reviewing, the pilot, the gates |
| [codebase-books.md](references/codebase-books.md) | a book about a code repository |
| [targets.md](references/targets.md) | publishing (phase 8) and the shell's limits |
| [lessons.md](references/lessons.md) | changing this skill: why each script and rule exists |

## When a check fails

Fix the cause, then the symptom. A synonym that three authors used means `terms.json` or the brief
did not say it; a class the contract lacks means the fragment contract did not cover a real need.
Change the brief, the contract or the registry first, then the fragments. A class or a section
is added to the contract and the shell together, never to one fragment.
