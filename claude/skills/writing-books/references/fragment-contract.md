# Fragment contract

The markup an author writes. A fragment is an HTML file in `parts/` holding `<section>` views and
nothing else; the shell renders them, so the markup carries meaning and data, never style.
`validate.py --fragment` refuses every class and `data-*` attribute that is not in
`contract.json`, so this file and the contract are the whole vocabulary.

## Contents

- The file
- Views
- Entry pages and entry lines
- Code
- Diagrams
- Text devices
- Chapter end
- Ids and links
- What the validator refuses

## The file

- One file per chapter, `parts/ch-NN.html`, holding the chapter's `<section>` followed by the
  sections of the entry pages whose home it is. The front matter is `parts/front.html`.
- No `<html>`, `<head>`, `<body>`, `<style>` or `<script>`; no inline `style` for colour; no
  nested `<section>` inside a view (use `h2`/`h3`).
- Text in the book's language; code, identifiers and established names in the original.

## Views

```html
<section class="view" data-view="ch-03" data-kind="chapter" data-part="I"
         data-part-title="Orders" data-num="3" data-title="Payments that fail" data-core="1">
  <h1>Payments that fail</h1>
  <p>Claim of the chapter …</p>
  <h2 id="ch-03-s1">3.1 Our order meets a timeout</h2>
  <h3 id="ch-03-s1-retry">…</h3>
</section>
```

- `data-kind`: `front`, `chapter`, `entry`, `back`. `data-title`, `data-num`, `data-part` and
  `data-core` must equal the registry (`data-core="1"` only on core chapters).
- Section ids are the registry's (`ch-03-s1`); sub-section ids add a suffix.

## Entry pages and entry lines

```html
<section class="view" data-view="p-retry" data-kind="entry" data-chapter="ch-03" data-title="Retry"
         data-gloss="second attempt" data-family="resilience" data-status="should" data-status-note=""
         data-tier="S" data-intent="Try a failed call again after a pause.">
  <h2 class="pp" data-pp="question" id="p-retry-question">Question</h2>
  <p class="pp-question"><strong>How can a short outage leave the order paid?</strong></p>
  <h2 class="pp" data-pp="idea" id="p-retry-idea">Idea</h2>
  <p class="pp-solution"><strong>Call again after a pause, a fixed number of times.</strong></p>
  …
</section>
```

- Every section heading: `<h2 class="pp" data-pp="<key>" id="<view>-<key>">` with the contract's
  heading text, in the contract's order ([page-templates.md](page-templates.md)).
- In the chapter, where the reader meets the entry: `<a class="entry-card" href="#p-retry">Retry</a>`
  (the shell fills in the card).
- An entry line (tier L) sits in the chapter: `<div class="entry-line" id="p-observer"
  data-title="Observer" data-gloss="…" data-family="…" data-status="…" data-status-note=""
  data-intent="…"><p>one paragraph</p></div>`.
- Trade-off: `<div class="tradeoff"><div><h3>Gives</h3><ul>…</ul></div><div><h3>Costs</h3>…</div><div><h3>Requires</h3>…</div></div>`
  (the headings in the book's language).
- Relations: `<ul class="relations"><li><a href="#p-x">Name</a> — comparison sentence</li></ul>`.

## Code

```html
<figure class="code" data-label="ours" data-src="src/orders/checkout.ts:12-30"></figure>
<figure class="code" data-label="sketch" data-checked="tsc">
  <figcaption>checkout with a retry around the charge</figcaption>
  <pre><code class="language-ts">…HTML-escaped…</code></pre></figure>
<figure class="code" data-label="base"><figcaption>a parcel priced by weight</figcaption>
  <pre><code class="language-py">…</code></pre></figure>
```

- `data-label`: `ours` (verbatim from the pinned source), `sketch` (changed to show an idea),
  `base` (the neutral-domain example). The shell prints the label.
- **Our code is never pasted:** `data-src="path:start-end"` makes `assemble.py` insert the lines
  from the pinned commit and the caption link. A reference in prose is `<a data-src="path:12"></a>`.
- A sketch carries `data-checked="<checker>"` once it typechecked in `probe/`, else
  `data-checked="none"`; the owner sees the count, and `checks.compile_sketches` makes it an error.
- `language-diff` shows a before → after with `+`/`-` lines. Snippets carry only the lines that
  make the point, `…` for the rest.

## Diagrams

```html
<figure class="diagram">
  <svg viewBox="0 0 640 200" role="img" aria-label="CLAIM">
    <defs><marker id="m-ch-03-1" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7"
      markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" class="d-head"/></marker></defs>
    <rect class="d-box" x="10" y="20" width="120" height="40"/><text x="70" y="45" text-anchor="middle">checkout</text>
    <line class="d-arrow" x1="130" y1="40" x2="250" y2="40" marker-end="url(#m-ch-03-1)"/>
    <text x="190" y="32" text-anchor="middle">charge()</text>
  </svg>
  <figcaption>CLAIM, as a sentence</figcaption>
</figure>
```

- Inline SVG drawn for the book. Colour only through `currentColor` and the classes `d-box`,
  `d-fill`, `d-accent`, `d-muted`, `d-warn`, `d-arrow`, `d-dash`, `d-head`, `d-num`; a literal
  colour (`#hex`, `rgb()`, a colour name) is refused, since it breaks one of the two themes.
- Marker ids are `m-<view>-<n>`, unique on the page.
- Every arrow has a label; the caption is a claim. Two figures side by side: `<div class="pair">`.
- Keep the `viewBox` width under about 700 so the figure scrolls inside its box on a phone.

## Text devices

- Glossary term at its first use per chapter: `<dfn class="term" data-g="g-order">order</dfn>`
  (`data-g` is the term's slug in `terms.json`).
- Side note: `<span class="sn"><span class="sn-body">…</span></span>` right after the word it
  notes.
- Callouts: `<aside class="callout gotcha|unverified|note"><p>…</p></aside>`; the shell prints the
  label in the book's language.
- Quote: `<q data-source="gof">…</q>` or `<blockquote data-source="gof">`; a translated quote adds
  `data-original="the original text"`; one that could not be checked adds `data-unverified="1"`.
- Table: `<div class="table-wrap"><table>…</table></div>`, so it scrolls inside its box.
- Lead paragraph: `<p class="lede">`. Imprint (front only): `<p class="imprint">`.

## Chapter end

```html
<div class="remember"><h2 id="ch-03-remember">Remember</h2><ul><li>claim, because reason</li></ul></div>
<div class="exercises"><h2 id="ch-03-exercises">Exercises</h2><ol>
  <li id="ex-03-1"><p><span class="ex-kind">Predict</span> … <span class="ex-ref">to 3.1</span></p>
    <details><summary>Answer</summary><p>…</p></details></li>
</ol></div>
```

Exercise ids and their goals come from the registry; every registry exercise must be there.

## Ids and links

- Ids are ASCII letters, digits and hyphens, unique on the page.
- Link inside the book with `href="#<id>"`: a view, a section, an exercise, an entry line or a
  glossary slug. Only plain `#name` works on an artifact page; `#/path` does not.
- Link only to ids in the registry or in your own fragment; another author's page is linked by its
  registry id before it exists.
- External links: `target="_blank" rel="noopener"`.

## What the validator refuses

A class or `data-*` outside the contract · a link with no target · a duplicate or non-ASCII id ·
a view or exercise missing from or absent in the registry · an entry heading off the contract,
out of order, missing, or forbidden by its status · a chapter without remember, exercises or a
diagram · a marker id off the pattern, a literal colour · a sentence over the limit · dates, PR
numbers, commit hashes outside the front · emoji · a synonym from `terms.json` · a view over its
budget · notes without an `idea:` line per view and section · a quote without a known source ·
an unfilled placeholder in the page · (`--final`) a view no non-author reviewed.
