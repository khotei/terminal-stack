# Glossary

The words this repo's config, docs and rules use for their own shape. Each word means only what its
entry says, everywhere in the repo. Where a tool uses the word in another sense, the entry's last
sentence names that sense. How the repo is cut: [architecture.md](architecture.md); why each
boundary holds: [decisions.md](decisions.md).

## The stack

- **Layer.** One owner of keyboard input, in the order a key meets them: macOS and Vorssaint, Rex,
  then the program in the pane. A key reaches a layer only if every layer above leaves it free.
  _Avoid:_ level, tier.
- **Collision.** Two layers wanting one key, so the lower never gets it. No validator sees one.
- **Session, tab, pane.** Rex's project, its tabs, and the splits of a tab. Rex's CLI and Lua API
  call a tab a *window* and a pane a *block* (`session.zoom_block`); the docs say tab and pane.
- **Leader.** nvim's `<Space>`, which opens its own key space.
- **ANSI slot.** One of the terminal's 16 colours, which Rex's theme repaints; the stack paints in
  slots, never in hex.
- **GUI settings.** A tool's settings kept only in its app (Rex's theme, Vorssaint's shortcuts),
  copied into git by `make settings-save`. _Avoid:_ preferences, prefs.

## Proof

- **The check.** `bash scripts/check.sh`, the one list of validators. _Avoid:_ the tests, CI (CI
  is one caller of the check).
- **Validator.** One section of the check that loads or parses one tool's config.
- **Red.** A behaviour seen failing before the change: a validator turned red by the break, a
  probe, or a keypress.
- **Probe.** A command that fails before a piece and passes after, run by hand and reverted.
- **Keypress.** Evidence only the owner can give: the key pressed and the result seen.
- **Skip.** A validator whose tool is not installed; it proves nothing on that machine.

## The way of working

- **Owner.** The person who decides: the intent, each shape, each commit, each push.
- **Lab.** One change of substance run through `/lab`; a macro lab has a `lab.md`.
- **Micro, macro.** A change that fits one session with every choice settled, and every other.
- **Intent.** The owner's few lines on what becomes visible, at the top of `lab.md`.
- **Step.** One row of a lab's Map, `L<n>`, with one goal and its visible check.
- **Shape.** The owner's design of a step: the files and keys it touches, the layer that owns each
  key, the red it starts from.
- **Round.** One commit of a step, `L<n>.<r>`; `(OWNER)` or `(REVIEW)` names its source past the
  first pass.
- **Later.** A lab's open list of edge cases and polish; each item is done, moved to the roadmap
  or dropped before the PR.
- **Pass.** One reviewer's look at a range: Intent, Hunt, Rules or Design. Also one of a feature's
  three runs: minimal, right, hard; the context tells which.
- **Rule.** A file of `.claude/rules/`, made of trait blocks. **Trait block:** one requirement,
  as Subject, Requirement, Applicability and Purpose.
