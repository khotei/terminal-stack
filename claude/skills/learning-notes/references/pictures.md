# Pictures

## Contents

- What makes one work
- The scenes file
- Items
- Composition that has worked
- Icons
- Review

## What makes one work

- **It shows the chapter's mechanism.** Cover the text: does the picture still say the thought?
  A picture of a brain beside a chapter on memory says nothing.
- **Its title is the thought, not the topic:** "A hole is visible only on a map", not "Knowledge".
- **It has a shape that means something:** left → right is time or cause; two sides are a contrast;
  inside/outside is a boundary; size is weight. Choose the shape first, then the things.
- **Few words:** up to 30, in labels of 1–4 words. A sentence belongs in the note.
- **Colour has a job:** green right, red wrong or pain, orange the important one, blue neutral or
  people, grey secondary or the closing remark. The same thing keeps its colour through a series.
- **No invented measurements.** Numbers on a picture near a study are read as its result. Use sizes
  without numbers, or write "for example".
- **One hand:** the same people, strokes and font everywhere. Never mix in stock art or generated
  images.

Each note has a map, its blank twin, and one picture per chapter. All of them are drawn, not only
the map: a chapter with no picture is the one that is forgotten.

## The scenes file

```json
{ "pages": [
  { "page": "Map", "map": {
    "name": "topic-karta", "title": "…", "blank": "topic-karta-pustaya", "blankTitle": "…",
    "stops": [ { "n": 1, "icon": "map", "name": "Map", "q": "what is vague?" } ] } },
  { "page": "Chapters", "pictures": [
    { "name": "topic-1-object", "title": "The thought", "items": [ ["H", 80, 150, 1.5, "b"] ] } ] }
], "icons": { "own": [ ["G", "r", -30, -60, 60, 60, "o", "s"] ] } }
```

`page` becomes the board's page. Names are latin, lower case, unique in the vault, with the note's
prefix. A map lays itself out, up to four stops a row, winding back and forth; `name` and `q` stay
under about 14 and 22 characters. A stop takes an `icon`, or `items` drawn around its ground point
as an icon is. Keep the scenes file: pictures are changed there and drawn again, never retouched.

A picture is 800 × 294 (`w`, `h` change it). The title sits at the top left by itself; use
x 20–780, y 60–280. Leave the bottom line, y ≈ 262, for a grey closing remark or for nothing.

## Items

Colours: `k` black, `g` grey, `b` blue, `lb` light blue, `gr` green, `lg` light green, `o` orange,
`y` yellow, `r` red, `v` violet, `lv` light violet. Fills: `n` none, `s` soft tint, `f` full, `p`
pattern. Options, last in the list: `s` stroke or text size `s m l xl`; `d` `dashed` or `dotted`;
`a` opacity; `sm:1` a smooth curve; `c` text colour; `sc` text scale; `al` `start`, `middle`, `end`.

| Item | Draws |
|---|---|
| `["R", x, y, w, h, "text", c, f, {}]` | a box with centred text; `c` is the border, `{c}` the text, `{ts}` the text's size |
| `["G", kind, x, y, w, h, c, f, {}]` | `r` rectangle, `e` ellipse, `d` diamond, `t` triangle, `c` cloud, `st` star |
| `["M", cx, cy, w, "text", {}]` | text centred on a point: labels |
| `["T", x, y, w, "text", {}]` | text from its top left corner: lists, with `{"al":"start"}` |
| `["A", x1, y1, x2, y2, c, {"b": 40}]` | an arrow; `b` bends it: going right, + is down; going left, + is up |
| `["L", "x,y x,y …", c, "n", {}]` · `["P", "x,y …", c, f, {}]` | an open line · a closed shape |
| `["H", x, y, k, c]` | a person, `x, y` the head's centre; the feet are at `y + 46·k` |
| `["B", x, y, w, h, "text", {"r":1}]` | a speech bubble, tail at the lower left, or right with `r` |
| `["E", x, y, r, "+", c, f]` | a face: `+`, `-` or `0` |
| `["X", x, y]` · `["V", x, y]` | a red cross · a green tick |
| `["N", n, x, y, "name", "question"]` | a numbered label, as on the map |
| `["I", "icon", x, y, k]` | an icon, `x` its middle, `y` the ground it stands on |

An item with `"ok": 1` in its text options is left out of the lint; use it only for a mark that is
meant to overlap.

Text is 18 px and about 9 px wide a letter: "согласование" needs a box of 120. A one-line box is 40–64
high, a two-line one 64 or more. Leave 30 px between things and 20 around an arrow's label; put the
label above or below the arrow, never on it.

## Composition that has worked

| The thought | The picture |
|---|---|
| one thing, two views | the same object in the middle, a beam to each side |
| wrong against right | left red with a cross, right green with a tick, same layout |
| a chain with a gap | boxes in a row, the missing one dashed red with "?" |
| a loop | boxes in a row, one bent arrow back below them |
| a boundary | walls or a dashed frame; what crosses it goes through a gate |
| depth | an iceberg, or levels one under another |
| a choice | a road that forks, the outcome drawn at each end |
| a process with pain | events on a line, red bubbles where it hurts |
| parts of a whole | three things side by side, the main one larger and orange |

## Icons

`assets/icons.json` holds them; `node $SKILL/scripts/render.mjs` lists the names when one is wrong.
Draw a new one from the same items around (0, 0): the middle of its foot is the origin, up to 90 high
and 150 wide, 3–8 items, main outline `"s":"m"`. A note's own icon goes in its scenes file; one that
several notes would use goes in the library. Do not draw logos, brands or known characters.

## Review

Run with `--sheet` and look. Reject a picture when:

- the thought is unclear with the text covered, or it says two thoughts;
- an arrow points the wrong way, or nobody can tell what it carries;
- the eye does not know where to start; there is a large hole on one side;
- the words repeat the note instead of labelling the picture;
- it looks like the one before it: three pictures of boxes in a row are two too many;
- at a third of its size (a phone) the labels cannot be read.
