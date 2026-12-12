# Style and markup models

A model is a book or a site whose moves the brief turns into checkable rules. This file holds the
models the skill has already read, each as observations with short quotes, and the rules they
produce. Pick one style model and one markup model at intake; a new model is read the same way
and added here.

## Contents

- How to turn a model into rules
- SICP: the style model
- refactoring.guru: the entry page and the catalogue
- Software Architecture Guild: trade-offs and decision signals
- Enterprise Integration Patterns: the question and the solution
- A talk's "Takeaway"
- What is evidence and what is experience

## How to turn a model into rules

1. Read three sections of the model itself, not a summary of it. Note each move as a claim with a
   short quote and where it is ("1.1 opens: …").
2. Turn each move into a rule a reviewer can check by search, count or position. "Write clearly"
   is not a rule; "the name first appears after a code block or a scenario" is.
3. Put the rules into the brief's §3.2 with their "how to check" column, and the moves into §3.1.
4. Quote at most two sentences of a source, with attribution; rewrite the rest in the book's
   language. Draw your own diagrams; a site's illustrations are its own.

## SICP: the style model

*Structure and Interpretation of Computer Programs*, 2nd edition (Abelson and Sussman), read in
sections 1.1, 1.3 and 2.1 of the HTML edition.

| # | Observation | Rule it gives |
|---|---|---|
| 1 | A section opens with a claim about the idea, not a list of contents. 1.1: "A powerful programming language is more than just a means for instructing a computer to perform tasks." | S1: first sentence is a claim |
| 2 | A small fixed frame is set once and reused: "primitive expressions", "means of combination", "means of abstraction". | S8: the frame |
| 3 | A concrete interaction comes before any definition: "Imagine that you are sitting at a computer terminal." | S2: example first |
| 4 | The name comes after the reader has seen the thing: "We have here a compound procedure, which has been given the name square." | S3: name by pointing |
| 5 | Patterns are noticed in several cases, then extracted: three procedures, then "These three procedures clearly share a common underlying pattern", then a template with slots. | S5: side by side, template, name |
| 6 | The version without the abstraction is shown and its cost said: without `cube`, "our language would lack the ability to express the concept of cubing." | S4: the plain version and its pain |
| 7 | An alternative representation is built and compared (two `make-rat`s), and the barrier that makes the swap cheap is named. | S6: alternatives with code |
| 8 | Strategies get names too: "a powerful strategy of synthesis: wishful thinking." | name the method, not only the result |
| 9 | Short sentences, present tense, "we", a reason right after the claim. | S11 |
| 10 | Foreshadowing with content: "(Later we will discover that they are really not so distinct.)" | S9 |
| 11 | One running example returns deeper each time: square roots in 1.1.7, as a fixed point in 1.3.3, by Newton's method in 1.3.4. | S7: the running example |
| 12 | Figures show decomposition and barriers, not boxes with names. | diagrams show a mechanism |
| 13 | Exercises sit right after the subsection they test and build on each other (1.31 → 1.32 → 1.33). | S12, exercise kinds |

Asides and history go into footnotes, so the main line stays on the idea (S10).

## refactoring.guru: the entry page and the catalogue

The pattern pages of refactoring.guru follow one order: the intent in a sentence with an
illustration; **Problem** as a story that grows until the plain code hurts; **Solution** in prose
and a captioned diagram; an analogy; **Structure** as a diagram with numbered callouts and a
numbered list of roles; pseudocode; **Applicability** as "Use when …" items; implementation steps;
pros and cons; relations with other patterns, each a comparison and a link. The catalogue groups
patterns by family, each card a small illustration, the name and the intent.

Taken: the fixed section order; the story-shaped problem; numbered callouts matching a list of
roles; applicability as "when" items; relations as comparisons; the family-grouped catalogue.

## Software Architecture Guild: trade-offs and decision signals

The guide's style pages open with a definition, then intent and forces, structure, dependency
rules, an example; then "where it fits / where it struggles"; trade-offs in three labelled lists,
**Optimizes**, **Sacrifices**, **Requires**; misconceptions; an evolution path; and **decision
signals to revisit** the choice. Navigation is a sidebar tree, breadcrumbs and an on-page table
of contents.

Taken: trade-offs as three lists (gives, costs, requires); "when to revisit" as signals;
"common mistakes"; the three-column navigation of the shell.

## Enterprise Integration Patterns: the question and the solution

Each pattern page states the problem as one bold question and the solution as one bold sentence,
then a sketch and related patterns, inside a map of pattern groups.

Taken: the entry page opens with the question in bold (`p.pp-question`) and the idea with the
solution in bold (`p.pp-solution`).

## A talk's "Takeaway"

Conference talks on design patterns often close each part with a one-sentence takeaway and flag
gotchas in a callout. Taken: the entry page's last prose section is one sentence; gotchas go into
`<aside class="callout gotcha">`.

## What is evidence and what is experience

The SICP moves (example before definition, exercises right after the section) are presented here
as one book's practice that worked for one reader, not as proven pedagogy; no study of
multi-agent textbook writing was found. What has evidence, for model-written long text in general:

- planning from several perspectives before writing improves the organisation of long articles
  (STORM, arXiv 2402.14207);
- a detailed outline and a check that the text follows it improve coherence (DOC, arXiv
  2212.10077);
- a model rates its own output higher than others' (arXiv 2404.13076), hence non-author review;
- facts checked by separate questions answered without the draft are more often right
  (Chain-of-Verification, arXiv 2309.11495), hence reviewers read the source, not the author.
