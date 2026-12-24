#!/usr/bin/env node
// Print the code to run with the tldraw MCP's `exec` on a board that is open in this chat.
//
//   node board.mjs --install                       once per opened view: puts the kit on globalThis
//   node board.mjs <scenes.json> --draw "<page>"   draw or redraw one page of the scenes file
//   node board.mjs <scenes.json> --export "<page>" return that page's pictures as SVG
//
// Run the export with the tool's option to save its result to a file, then
// `render.mjs --export <that file> --out DIR`. A view that reloads loses the kit: install again.
import { readFileSync } from 'node:fs'
import { dirname, join } from 'node:path'
import { fileURLToPath } from 'node:url'
import { pictures } from './kit.mjs'

const HERE = dirname(fileURLToPath(import.meta.url))
const argv = process.argv.slice(2)
const opt = (name) => { const i = argv.indexOf(`--${name}`); return i < 0 ? undefined : argv[i + 1] }
const stop = (message) => { console.error(`board: ${message}`); process.exit(1) }

if (argv.includes('--install')) {
  const source = readFileSync(join(HERE, 'kit.mjs'), 'utf8')
    .replace(/\/\/ ── output 1[\s\S]*?(?=\/\/ ── output 2)/, '').replace(/\/\/ ── the map[\s\S]*?(?=\/\/ ── geometry)/, '')
    .replace(/\/\/ ── a scenes file[\s\S]*$/, '').replace(/^const (FONT|STROKE|PAPER) .*$/gm, '').replace(/^\s*\/\/.*$/gm, '').replace(/^\s+/gm, '').replace(/\n+/g, '\n')
  console.log(`globalThis.notesKit=(()=>{${source}return {board}})();return Object.keys(notesKit)`)
} else {
  const file = argv[0], name = opt('draw') ?? opt('export')
  if (!file || file.startsWith('--') || !name) stop('usage: node board.mjs --install | <scenes.json> --draw PAGE | <scenes.json> --export PAGE')
  const scenes = JSON.parse(readFileSync(file, 'utf8'))
  const list = pictures(scenes).filter((p) => p.page === name)
  if (!list.length) stop(`no page "${name}"; pages: ${(scenes.pages || []).map((p) => p.page).join(', ')}`)
  const j = JSON.stringify, open = `const b=notesKit.board(editor,helpers);b.page(${j(name)});`
  if (opt('draw') !== undefined) {
    const all = { ...JSON.parse(readFileSync(join(HERE, '..', 'assets', 'icons.json'), 'utf8')), ...scenes.icons }
    const used = [...new Set(list.flatMap((p) => p.items.filter((i) => i[0] === 'I').map((i) => i[1])))]
    console.log(`${open}const icons=${j(Object.fromEntries(used.map((k) => [k, all[k]])))};\n${list.map((p) => `b.draw(${j(p.name)},${j(p.items)},icons,${p.x},${p.y});`).join('\n')}\nreturn ${list.length}`)
  } else console.log(`${open}const o={};for(const r of ${j(list.map((p) => [p.name, p.x, p.y, p.w, p.h]))}){const [n,s]=await b.svg(r);o[n]=s}return o`)
}
