# Delivery: Obsidian, cards, a tldraw board

## Contents

- Links and embeds
- Cards
- Writing into a vault
- A live tldraw board

## Links and embeds

- A link to a chapter is `[[Note#Heading|label]]`. In the heading, `: # | ^ \` are written as one
  space: `### 5. Vise: a limit holds` → `[[Forge#5. Vise a limit holds|Vise]]`.
- Inside a table the bar is escaped: `[[Note\|label]]`.
- Pictures: `![[name.png|680]]`, files in `attachments/` beside the notes.
- Link a note to a chapter, not to a whole note, when one chapter is meant, and say in words why to go
  there. Links that only prove the notes are related are noise.
- A folder opened as its own vault cannot see its neighbours: links from it lead nowhere there. Ask, or
  look for a second `.obsidian` folder.
- File names: letters of any language, digits, spaces and `. _ -`.

## Cards

`make_cards.py` writes for the Spaced Repetition community plugin: a deck tag, then question, `?`,
answer. The plugin stores its schedule as `<!--SR:…-->` comments **in the same file**, so the file is
only added to; never regenerate it over the owner's. The cards also work as plain text without the
plugin. Offer the plugin, do not switch it on: community plugins are the owner's decision.

## Writing into a vault

1. Build and check in a scratch folder first, not in the vault.
2. Look at what is there. Copy whatever will be replaced to a dated folder outside the vault, and
   check the copy opens.
3. A file changed since you last wrote or read it is the owner's work: read the change, keep it, add
   yours around it. Deleting needs their word, even when they asked for a clean start; moving into the
   backup is enough.
4. Leave `.obsidian/` alone unless asked.
5. Afterwards run `check_notes.py` on the vault's own folder, not on the scratch copy.

An iCloud vault on macOS is
`~/Library/Mobile Documents/iCloud~md~obsidian/Documents/<vault>`. The app that runs the agent needs
permission for it (System Settings → Privacy & Security → Files and Folders). When it is refused, do
not look for a way round: say it plainly, put the finished folder where you can write, and give the
owner both ways to finish: the permission, or the copy command.

## A live tldraw board

Optional. It gives the owner pictures they can move and draw on. It needs the tldraw MCP server and
a chat that can show a board; a terminal usually cannot, and then `render.mjs` is the way.

1. Create a board for the topic, or open the one the notes already use. Never draw on a board of the
   owner's own unless asked.
2. Run the output of each command with the server's `exec` tool, in this order:

   ```sh
   node $SKILL/scripts/board.mjs --install                       # once per opened view
   node $SKILL/scripts/board.mjs scenes.json --draw "<page>"
   node $SKILL/scripts/board.mjs scenes.json --export "<page>"   # save this result to a file
   node $SKILL/scripts/render.mjs --export <that file> --out <notes>/attachments --sheet <scratch>/sheet.png
   ```

3. A redraw replaces only the shapes this kit drew for that picture; what the owner added stays and
   is in the export. Once they have drawn on a board, export from it, since `scenes.json` no longer
   holds everything.
4. "notesKit is not defined" means the view reloaded: install again.
