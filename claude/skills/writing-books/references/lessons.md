# Lessons: why each script and rule exists

Read this before changing the skill: each script and rule answers a defect a real run showed, or a
finding with a source. A change that removes one should say which defect it lets back in.

## Contents

- The reference run
- Defects and what fixes each
- What the reference run got right
- Evidence behind the process
- Adding a lesson

## The reference run

One book: about 64,000 words in Russian, 27 chapters with a pattern catalogue, one claude.ai
artifact page, written by 8 author agents with 2 non-author reviewers and one assembler. The
orchestrator's own summary put it at about 2 hours 50 minutes and about 4 million tokens; those
two numbers were not recounted. The owner called the book very good and asked for the same
quality every time.

## Defects and what fixes each

| Defect in the run | Cause | Fix in this skill |
|---|---|---|
| Book 9 % over plan; four chapters 21–64 % over | budget set per chapter from above; full pages did not fit it (all 8 authors said so) | budget summed bottom up from tiers; `plan_check.py` refuses a plan whose sum misses the total; `validate.py` refuses a view over its budget |
| Three word counters gave three totals | each agent wrote its own | `bookcore.py` holds the one counter; `wordcount.py` and `validate.py` import it |
| A reviewer crashed and assembly went on without it | the workflow's step returned nothing and the script continued | `must()` retries with the reason, then throws; a barrier refuses assembly while a review is missing; `validate.py --final` refuses a view with no reviewer in `status.json` |
| The imprint claimed a check before it ran | an author wrote the imprint | the imprint is placeholders `assemble.py` fills from `status.json` |
| One concept, several words (38 replacements of one synonym; two spellings of one name) | the glossary was collected at the end | `terms.json` before text, with forbidden synonyms and name variants; `validate.py` refuses them; the glossary view is generated from it |
| 12 of 51 classes used in fragments had no style in the shell | the contract described markup but did not close it | `contract.json` lists every class and data attribute; anything else is refused |
| Link ids to other authors' pages were guessed | a slug rule but no list | `registry.json` holds every id before text; links only to registry ids |
| Quotes "from memory" | fetching was not required | `sources/cache/`; `check_quotes.py` finds each quote there or requires `data-unverified` |
| Sketches did not compile, almost everywhere | no typecheck step | `probe/` and `data-checked`; the owner sees the count; `checks.compile_sketches` makes it an error |
| Nobody clicked through the page (search, tooltips, theme, phone) | the check was "one view visible" | `smoke.mjs` in headless Chrome |
| The artifact router's limit (plain `#name`) had to be told mid-run | platform limits were not written down | `targets.md`; the shell routes plain hashes |
| Generators beside the fragments: reviewers edited two sources | two sources of truth for code | `data-src` directives; `assemble.py` inserts code from the pinned commit |
| Weak cold read: notes without idea lines; the assembler chose the pages and had read the contract | notes had no required form; the reader was not fresh | `idea:` per view and section, refused when missing; `pick_cold_read.py` picks at random and extracts the page alone; a separate agent reads it |
| Two exercises asked the same thing | authors could not see each other's exercises | exercise goals in the registry; `plan_check.py` refuses near-duplicates |
| A reviewer checked against a worktree whose HEAD had moved | no pinned snapshot | `book.json` → `code.sha`; every read through `git show <sha>:<path>` |

## What the reference run got right

Kept as defaults, because they produced the quality:

1. The owner's request verbatim in every brief.
2. Style rules with a "how to check" column; reviewers applied them by search and fixed 41 places.
3. The sentence checklist and a before → after table of real sentences.
4. Shared material, word for word: a running example, the naive version with numbered pains, a
   frame of three questions, one neutral domain for base examples.
5. Sources ranked, "checked, never remembered", and the «unverified» callout.
6. A fixed page template with lengths, assembled from refactoring.guru, the Architecture Guild,
   EIP and SICP; statuses with one meaning each.
7. The validator tested on planted defects before the text (here: `selftest.py`).
8. Reviewers who did not write the part, fixing in place; among their fixes were facts (an order
   of two events, a count, a missing file path, a misquote).
9. Code that matched the repository by construction where an author cut it by line range at the
   pinned commit; and one author's compiled sketches found a real defect in the code.

## Evidence behind the process

- Skills: `SKILL.md` under 500 lines, references one level deep, a contents list in files over
  100 lines, scripts over generated code, a validate–fix loop, plan–validate–execute for batch
  work (Anthropic, Agent Skills best practices,
  platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices).
- Multi-agent briefs need an objective, an output format, tools and sources, and task boundaries;
  minor failures cascade, so retries and checkpoints are deterministic; agents write their output
  to files (Anthropic, "How we built our multi-agent research system").
- Long-running agents declare victory early; a task list with a status per item and an end-to-end
  check as a user would make it help (Anthropic, "Effective harnesses for long-running agents").
- Long-text research: planning first (STORM, arXiv 2402.14207); outline control (DOC, arXiv
  2212.10077); output length per call is limited, so split (LongWriter, arXiv 2408.07055); models
  prefer their own text (arXiv 2404.13076); verification by independent questions
  (Chain-of-Verification, arXiv 2309.11495); information in the middle of a long context is used
  worse (Lost in the Middle, arXiv 2307.03172), so briefs are short and point to references.
- Not found: a study of multi-agent textbook writing. The pedagogy (example before definition,
  exercises after each section) is SICP's practice, kept as experience, not as evidence.

## Adding a lesson

After a run, the report proposes one line for the table above: the defect, its cause, the fix.
The fix changes a script, the contract or a reference, and the line names what it replaces; it
lands on the owner's OK, with `selftest.py` extended by a planted defect that the change catches.
