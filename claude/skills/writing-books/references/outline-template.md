# Outline, registry and budget

The outline says what goes where, for people; `registry.json` says the same for the scripts, with
every id, idea and budget. Both are written in phase 4, before any text, and `plan_check.py`
refuses the plan until they agree.

## Contents

- The outline's shape
- Tiers and the budget, bottom up
- The core route
- registry.json
- terms.json
- Splitting the work
- Checklist before gate 1

## The outline's shape

```markdown
# Outline: ⟨title⟩

## 0. Keys
⟨source keys used below; tier letters; status words; the core-route mark ★⟩

## 1. Parts and chapters

### Front matter ★ (≈ ⟨n⟩ words)
- Goal: set up the reader, the frame and the running example.
- Holds: imprint, how to read, the frame, the running example, the version without the idea.

### Part I. ⟨title⟩
Claim of the part: ⟨one sentence⟩.

| # | Chapter | Goal (after it the reader can…) | Sources | Entries (tier, status) | Diagrams | Words |
|---|---|---|---|---|---|---|
| 1 ★ | ⟨title⟩ | ⟨verb phrase⟩ | ⟨keys⟩ | ⟨Name (F, applied); Name (S, can)⟩ | ⟨what each shows⟩ | ⟨body + entries⟩ |

## 2. Catalogue index (a catalogue book)
⟨by family: name (chapter, tier, status) · …⟩

## 3. Duplicates across sources and how they merge
⟨topic | where it appears | merged into | how⟩ — one home per idea, every other mention a link.

## 4. Gaps: what no source covers

## 5. Word budget
⟨the table plan_check.py prints, pasted after it passes⟩
```

Each chapter title in `outline.md` must match its registry title: `plan_check.py` searches the
outline for it.

## Tiers and the budget, bottom up

A chapter's budget is computed, never assigned from above:

```
chapter budget = body words + Σ tier size of each entry whose home is the chapter
book budget    = front + Σ chapter budgets + back matter
core route     = front + Σ budgets of the chapters marked core (with their entries)
```

Tier sizes live in `contract.json` → `tiers` (`words`, `min`, `max`); the defaults:

| Tier | Meaning | Size (words) |
|---|---|---|
| F | full entry page, every section | 1,100 (900–1,300) |
| S | short entry page, the short set | 300 (200–400) |
| L | one line in its chapter, a paragraph | 80 |

In the reference run the budget was set per chapter from above, and the full pages did not fit:
four chapters ended 21–64 % over plan and the book 9 % over. With the sum computed from the
tiers, an over-full chapter shows up at gate 1, where moving an entry to tier S costs a line.

`book.json` → `budget.total` and `budget.core` hold what the owner approved; `plan_check.py`
refuses a plan whose bottom-up sums differ by more than `budget.tolerance` (default 10 %).
Reading time for the owner: about 110 words a minute for text with code, 170 for plain prose.

A single call of a model writes well up to about 2,000 words (LongWriter, arXiv 2408.07055), so
budgets are per view and per section, and no author is asked for one long piece.

## The core route

Mark ★ the chapters a reader reads in order (`"core": true`); the rest is reference, reached from
links and the catalogue. The shell shows the star, filters by it, and the word count reports the
route separately. A core route the owner can read in two or three days keeps a long book usable.

## registry.json

Every id the book will hold, written before text. Authors link only to registry ids; the
validator refuses any other.

```json
{
  "parts": [{ "key": "I", "title": "Orders" }],
  "views": [
    { "id": "front", "kind": "front", "title": "How to read this book", "core": true,
      "words": 1200, "idea": "One order runs through the whole book.", "sections": [] },
    { "id": "ch-01", "kind": "chapter", "part": "I", "num": 1, "title": "Prices that change by rule",
      "core": true, "words": 1400, "idea": "A rule behind one interface changes alone.",
      "sections": [
        { "id": "ch-01-s1", "title": "Our order at checkout", "idea": "Checkout never names the rule." }
      ],
      "exercises": [
        { "id": "ex-01-1", "goal": "predict the free rule's charge above the threshold" }
      ] },
    { "id": "p-strategy", "kind": "entry", "chapter": "ch-01", "title": "Strategy",
      "gloss": "interchangeable rule", "family": "code", "status": "applied", "tier": "F",
      "intent": "Pick a rule at run time behind one interface.", "idea": "Pass the rule, not a flag." },
    { "id": "p-observer", "kind": "line", "chapter": "ch-01", "title": "Observer", "family": "code",
      "status": "not", "tier": "L", "intent": "Notify listeners when an order changes." },
    { "id": "glossary", "kind": "generated", "title": "Glossary" },
    { "id": "sources", "kind": "generated", "title": "Sources" }
  ]
}
```

| Field | Rule |
|---|---|
| `kind` | `front`, `chapter`, `entry` (a page), `line` (an entry inside its chapter), `back` (authored back matter), `generated` (glossary and sources, made by `assemble.py`) |
| `id` | chapter `ch-NN`; section `<chapter>-sN`; exercise `ex-NN-k`; entry `p-` + the English name in kebab case; ASCII only |
| `words` | the view's own body budget (front, chapter, back); an entry's size comes from its tier |
| `idea` | one sentence the view or section must leave in the reader's head; authors copy it into their notes, the cold read is compared against it |
| `goal` | one line per exercise; two goals that ask the same thing are refused |
| `file` | optional; the default is the chapter's file for its entries, else `<id>.html` |
| `core` | the chapter is on the core route |

The order of `views` is the reading order and the order of assembly.

## terms.json

```json
{
  "terms": [
    { "term": "Order", "area": "shop", "meaning": "What a customer buys in one checkout.",
      "not": "a parcel", "source": "the shop's code", "forbidden": ["purchase*"] }
  ],
  "names": [{ "canonical": "Ada", "forbidden": ["Adah"] }]
}
```

- One entry per concept, its canonical word as `term`; the slug is `g-` + the term in kebab case,
  or `translit` (ASCII) for a term in another script: `{ "term": "Заказ", "translit": "zakaz" }`.
- `forbidden` lists the synonyms the validator refuses in prose: a whole word, or `stem*` for
  every ending (needed in inflected languages: `запуск*` catches every case form).
- `names` holds proper names and their misspellings or transliterations.
- Build it before writing, from the project's glossary and the sources. In the reference run the
  glossary was collected at the end, and reviewers replaced 38 uses of one wrong synonym by hand.

## Splitting the work

`plan_check.py <dir> --workflow-args` writes `build/workflow-args.json`:

- **authors:** contiguous files up to `budget.author_words` (default 7,000) each. Front matter
  goes with the first chapters, so the author of the running example also uses it first.
- **reviewer groups:** whole authors up to `budget.reviewer_words` (default 35,000) each, at
  least two groups when there are two authors, so no reviewer reads the whole book tired.

Adjust the defaults in `book.json` before running it; never edit the args file by hand, since the
next `plan_check.py` run overwrites it.

## Checklist before gate 1

- Every chapter has a goal the reader performs, and serves one of the brief's outcomes.
- Every entry has exactly one home; every other mention is a link.
- The running example appears in every part.
- `plan_check.py` exits 0 and its budget table is pasted into the outline.
