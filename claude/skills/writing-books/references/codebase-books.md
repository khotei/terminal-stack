# Books about a code repository

A book that teaches through a real codebase is checked against that code, at one commit, for its
whole run. This file adds what such a book needs beyond the general process.

## Contents

- Pin one commit
- Code by construction, never pasted
- Sketches that compile
- Links to the code
- Facts that change while you write
- Exercises in the code

## Pin one commit

`init_book.py --repo <path> --sha <commit> --repo-url https://github.com/<owner>/<repo>` records the
commit in `book.json` → `code`. Every fact is read there:

```
git -C <repo> show <sha>:<path>                 # a file
git -C <repo> grep -n '<pattern>' <sha> -- <dir> # a search
```

Never from a working tree: in the reference run a reviewer checked against a worktree whose HEAD
had moved two commits ahead, and line numbers drifted. A pending change the book must describe is
merged first, then pinned; a chapter written before the merge is re-read line by line.

## Code by construction, never pasted

```html
<figure class="code" data-label="ours" data-src="src/orders/checkout.ts:12-30"></figure>
… as <a data-src="src/orders/checkout.ts:18"></a> shows …
```

`assemble.py` inserts the lines from the pinned commit and the caption link; `validate.py
--fragment` checks the path exists there and the range fits. A copied snippet goes stale the day a
line moves, and a generator kept beside the book becomes a second source of truth that reviewers
must edit twice; with the directive, the fragment is the only source.

## Sketches that compile

A sketch is our code changed to show an entry or an alternative. Typecheck it in `probe/` against
the repository's packages at the pinned commit, outside the repository's tree:

```
mkdir -p <book>/probe/tree
git -C <repo> archive <sha> | tar -x -C <book>/probe/tree   # a copy at the pin; the repo is untouched
ln -s <repo>/node_modules <book>/probe/tree/node_modules     # installed dependencies, if the checker needs them
# write the sketch next to the files it imports, then run the repo's typechecker on it
```

`git archive` reads the repository and writes nothing into it, unlike `git worktree add`, which
records the worktree in the repository's `.git`. A sketch that
typechecked carries `data-checked="tsc"` (or the checker's name); one that could not carries
`data-checked="none"`, and the report gives the owner the count. Setting `checks.compile_sketches`
makes an unchecked sketch an error. In the reference run almost no sketch was compiled; the one
author who compiled found a real type defect in the code the book described, so the book doubled
as an audit.

## Links to the code

With `code.url` set, every `path:line` becomes a link to that commit
(`<url>/blob/<sha>/<path>#L12-L30`); the validator refuses a link to another commit, a missing
path, a range past the file's end, or visible text that is not `path:line`. Without a URL the
text alone appears.

## Facts that change while you write

- Versions come from the manifest at the pinned commit, never from memory.
- An API name or a behaviour is checked in the library's source at the version the manifest pins
  (a vendored copy, or the package's repository at that tag).
- Statuses ("applied", "partial") are checked against the pinned code, and re-checked when the pin
  moves.

## Exercises in the code

An exercise that needs code is tried in `probe/` the same way, on a copy named after the chapter
(`probe/ch-14`), never on a branch of the repository.
