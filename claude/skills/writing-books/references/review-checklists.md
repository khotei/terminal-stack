# Review checklists

How a reviewer, the cold read, the smoke run and the two owner gates judge the book. A reviewer is
never the author of what they review, and fixes what they find in place: a list of findings for
someone else to apply loses half of them.

## Contents

- The reviewer's passes (a)–(g)
- The rubric for facts
- What a reviewer leaves alone
- The cold read
- The smoke run
- Gate 1: the plan
- Gate 2: the pilot chapter
- The final report

## The reviewer's passes (a)–(g)

Run them in this order on every view; the cheap mechanical ones last, after the prose settles.

**(a) Facts.** Every number, version, API name, behaviour and `path:line`: open the source (the
code at the pinned commit, the cached page, the official doc) and check the claim there. Read the
source, not the author's sentence about it: a fact checked against the draft repeats the draft's
error. Fix the claim or the reference; move what cannot be checked into an «unverified» callout.
Check every status against the subject.

**(b) Sentences.** Every sentence through the brief's §4.1: one job; the deletion test; no
sentence about the book; no dates, numbers of tickets, hashes, branch names or owner quotes;
terms defined before use; verbs, not nominalisations; no jargon in place of a fact. Hunt first
for the sentence that is read but whose idea and fit are unclear: read the section's idea in the
notes, then each paragraph, and ask what the paragraph does for that idea. A paragraph serving
another idea moves or goes.

**(c) Terms.** One concept, one word, from `terms.json`. The validator catches the listed
synonyms; you catch the unlisted ones, and add them to `terms.json` → `forbidden` so the next
author is refused too.

**(d) Diagrams.** Every arrow labelled; a mechanism, not a list of names; the caption a claim;
generic and ours side by side where the page has both; numbered callouts match the list of roles.

**(e) Exercises.** Answerable from the text before them; answers correct; each tests its
registry goal; kinds rise in difficulty.

**(f) Markup.** `validate.py --fragment` exits 0; entry headings in the contract's order; links by
registry id.

**(g) Style rules.** The brief's §3.2, each by its "how to check": example before the name, the
plain version with its cost, alternatives with code, foreshadowing with content, the running
example present, the frame named.

Then: keep each view within its budget's tolerance (`wordcount.py --files …`); cutting below it
loses what the plan promised. Record the review with `mark.py reviewed … --fixed N --open M`.

## The rubric for facts

For each view, four grades, the shape Anthropic uses to judge research agents by their final
state: factual accuracy (claims match sources), citation accuracy (each quote or `path:line`
says what the text claims), completeness (the registry's idea and the section's facts are all
there), source quality (rank 1–2 sources for claims about the subject). A view below "good" on any
grade is rewritten in that respect before it is marked reviewed.

## What a reviewer leaves alone

The plan: chapter order, entry homes, tiers. A change there is a finding for the owner, reported
under `open`, because it moves budgets and links of other authors.

## The cold read

`pick_cold_read.py` picks full pages at random across parts and writes each alone to
`build/coldread/<id>.html`. A fresh agent, given that file and nothing else (no notes, sources,
brief or other pages), writes the one-sentence idea it understood and the passages it could not
follow. A second agent compares that idea with the author's `idea:` line in the notes:

- the same idea → `mark.py cold_read <id> --matched yes`;
- a different idea → rewrite the passages that carry the idea (an entry page's Idea section and
  the paragraph after it, a chapter's opening) and the unclear passages, validate, then
  `--matched no` with the reader's idea as the note.

A limit of the platform: a subagent gets the working folder's `CLAUDE.md` and rules, so the cold
reader is not quite cold when the book sits inside a repository whose `CLAUDE.md` explains the
subject. Run the book from a folder without one, or treat a match on such a book as weaker
evidence.

The picker is a script because the reader must not choose: the assembler who chose the pages in
the reference run had read the contract, and two of three pages had no idea line to compare with.

## The smoke run

`node smoke.mjs build/book.html` in headless Chrome: no script error on load; one view visible;
every sidebar link shows its view; search returns results; a tapped term shows its tooltip; the
theme cycles; at 400 px every view fits without horizontal scroll and the drawer opens. In the
reference run nobody clicked through the page; a static check of "one view visible" passed while
search and tooltips were never tried.

## Gate 1: the plan

Show, and ask the owner to approve:

- the outcomes, each a verb the reader performs;
- the outline table: chapter, goal, entries with tier and status, words;
- the budget bottom up against `budget.total` and `budget.core`, with reading time;
- the running example and the version without the idea, three lines each;
- the cost estimate and the **ask** items still open.

## Gate 2: the pilot chapter

Before showing it, read the pilot yourself:

- the first sentence of each section, alone: is each a claim about the subject?
- three random paragraphs against their section's idea;
- every name's first use: is the thing shown before it?
- the entry page's sections against [page-templates.md](page-templates.md);
- the page at 400 px (`smoke.mjs`).

Show the owner the assembled page and three sentences you would still change, with the rule each
breaks. Every correction becomes a rule or a before → after row in the brief, so all authors
apply it.

## The final report

Words against the budget, total and core route; the reviewers' fixes by kind (fact, sentence,
term, diagram, exercise, markup); the open findings; the count of unverified quotes and
callouts; the cold-read verdicts; the smoke result; what this run taught, proposed as a line of
`lessons.md`. Numbers come from the scripts' output, not from the agents' summaries.
