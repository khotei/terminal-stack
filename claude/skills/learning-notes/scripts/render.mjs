#!/usr/bin/env node
// Turn pictures into PNG files with headless Chrome. Installs nothing: Node 22+ and Chrome.
//
//   node render.mjs <scenes.json> --out DIR [--only a,b] [--sheet FILE] [--icons FILE]
//       draw every picture of the scenes file, lint it, save DIR/<name>.png at 1.6×
//   node render.mjs --export RESULT.json --out DIR [--sheet FILE]
//       save the pictures a live tldraw board returned (board.mjs --export)
//   common: [--chrome PATH] [--scale 1.6]
//
// --sheet puts all the pictures on one image: look at it before delivering anything.
// Exit 0 clean, 1 on a finding or a bad file, 2 when no Chrome was found.
import { spawn } from 'node:child_process'
import { existsSync, mkdirSync, mkdtempSync, readFileSync, rmSync, writeFileSync } from 'node:fs'
import { tmpdir } from 'node:os'
import { dirname, join, resolve } from 'node:path'
import { fileURLToPath } from 'node:url'
import * as kit from './kit.mjs'

const HERE = dirname(fileURLToPath(import.meta.url)), ASSETS = join(HERE, '..', 'assets')
const argv = process.argv.slice(2)
const opt = (name, fallback) => { const i = argv.indexOf(`--${name}`); return i < 0 ? fallback : argv[i + 1] }
const stop = (code, message) => { console.error(`render: ${message}`); process.exit(code) }
const file = argv[0] && !argv[0].startsWith('--') ? argv[0] : null
const exported = opt('export'), out = opt('out'), scale = Number(opt('scale', 1.6))
if ((!file && !exported) || !out) stop(1, 'usage: node render.mjs <scenes.json> --out DIR [--only a,b] [--sheet FILE], or --export RESULT.json --out DIR')
if (typeof WebSocket === 'undefined') stop(1, `Node 22 or newer is needed, this is ${process.version}`)
const chrome = opt('chrome') || process.env.CHROME || [
  '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
  '/Applications/Chromium.app/Contents/MacOS/Chromium',
  '/usr/bin/google-chrome', '/usr/bin/chromium', '/usr/bin/chromium-browser',
].find(existsSync)
if (!chrome) stop(2, 'no Chrome found; pass --chrome PATH or set CHROME')

const read = (path) => { try { return JSON.parse(readFileSync(path, 'utf8')) } catch (e) { return stop(1, `${path}: ${e.message}`) } }
const font = (part, range) => `@font-face{font-family:"Shantell Sans";font-weight:500;src:url(data:font/woff2;base64,${readFileSync(join(ASSETS, 'fonts', `shantell-sans-${part}-500-normal.woff2`)).toString('base64')}) format("woff2");unicode-range:${range}}`
const css = `${font('latin', 'U+0000-024F,U+2000-2BFF')}${font('cyrillic', 'U+0400-052F,U+2116')}body{margin:0;background:#fff}svg{display:block}`

// what to draw: [{ name, w, h, svg } or { name, w, h, items }]
let todo, icons = {}
if (exported) {
  // the svg strings sit in the tool's result, wherever its envelope put them
  const found = {}
  const walk = (v) => { if (typeof v === 'string') { if (/^\s*[[{]/.test(v)) try { walk(JSON.parse(v)) } catch { /* plain text */ } } else if (v && typeof v === 'object') for (const [k, q] of Object.entries(v)) { if (typeof q === 'string' && q.trimStart().startsWith('<svg')) found[k] = q; else walk(q) } }
  walk(read(exported))
  todo = Object.entries(found).map(([name, svg]) => ({
    name, w: +svg.match(/width="([\d.]+)"/)[1], h: +svg.match(/height="([\d.]+)"/)[1],
    svg: svg.replace(/visibility: hidden/g, 'visibility: visible').replace(/@font-face \{[^}]*\}/g, '').replace(/(&quot;|")?tldraw_draw(&quot;|")?/g, "'Shantell Sans'"),
  }))
  if (!todo.length) stop(1, `${exported} holds no <svg> strings`)
} else {
  const scenes = read(file)
  icons = { ...read(opt('icons', join(ASSETS, 'icons.json'))), ...scenes.icons }
  try { todo = kit.pictures(scenes) } catch (e) { stop(1, e.message) }
}
const only = opt('only')?.split(',')
if (only) todo = todo.filter((p) => only.includes(p.name))
if (!todo.length) stop(1, 'nothing to draw')
const names = todo.map((p) => p.name), twice = names.filter((n, i) => names.indexOf(n) !== i)
if (twice.length) stop(1, `one name, two pictures: ${twice.join(', ')}`)
mkdirSync(out, { recursive: true })

const sleep = (ms) => new Promise((r) => setTimeout(r, ms))
const profile = mkdtempSync(join(tmpdir(), 'notes-render-'))
const proc = spawn(chrome, ['--headless=new', '--disable-gpu', '--no-first-run', '--no-default-browser-check', '--disable-extensions',
  ...(process.getuid?.() === 0 ? ['--no-sandbox'] : []), `--user-data-dir=${profile}`, '--remote-debugging-port=0', 'about:blank'], { stdio: 'ignore' })
const cleanup = () => { try { proc.kill() } catch { /* gone */ } try { rmSync(profile, { recursive: true, force: true, maxRetries: 5 }) } catch { /* busy */ } }

let findings = 0
try {
  let port = null
  for (let i = 0; i < 150 && !port; i++) {
    const f = join(profile, 'DevToolsActivePort')
    if (existsSync(f)) port = readFileSync(f, 'utf8').split('\n')[0].trim()
    if (!port) await sleep(100)
  }
  if (!port) throw new Error('Chrome did not open a DevTools port')
  const target = await (await fetch(`http://127.0.0.1:${port}/json/new?about:blank`, { method: 'PUT' })).json()
  const ws = new WebSocket(target.webSocketDebuggerUrl)
  await new Promise((r, j) => { ws.onopen = r; ws.onerror = () => j(new Error('no DevTools connection')) })
  let seq = 0
  const pending = new Map()
  ws.onmessage = (e) => { const m = JSON.parse(e.data); if (pending.has(m.id)) { pending.get(m.id)(m); pending.delete(m.id) } }
  const send = (method, params = {}) => new Promise((r, j) => { const id = ++seq; pending.set(id, (m) => m.error ? j(new Error(m.error.message)) : r(m.result)); ws.send(JSON.stringify({ id, method, params })) })
  const run = async (expression) => {
    const r = await send('Runtime.evaluate', { expression: `(async()=>{${expression}})()`, awaitPromise: true, returnByValue: true })
    if (r.exceptionDetails) throw new Error((r.exceptionDetails.exception?.description || 'evaluate failed').split('\n')[0])
    return r.result.value
  }
  const shot = async (w, h, k, path) => {
    await send('Emulation.setDeviceMetricsOverride', { width: Math.round(w), height: Math.round(h), deviceScaleFactor: k, mobile: false })
    await run('await document.fonts.ready;await new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)))')
    const { data } = await send('Page.captureScreenshot', { format: 'png' })
    writeFileSync(path, Buffer.from(data, 'base64'))
    return data
  }
  await send('Page.enable')
  await send('Emulation.setScrollbarsHidden', { hidden: true })
  const kitSource = readFileSync(join(HERE, 'kit.mjs'), 'utf8').replace(/^export \{.*$/m, '')
  await run(`document.head.innerHTML=${JSON.stringify(`<style>${css}</style>`)};
    document.body.innerHTML='<p style="font:500 18px Shantell Sans">Aa Яя</p>';
    await Promise.all(['Aa','Яя'].map(t=>document.fonts.load('500 18px "Shantell Sans"',t)));
    const s=document.createElement('script');s.textContent=${JSON.stringify(`window.kit=(()=>{${kitSource}\nreturn {toSvg,lint}})()`)};document.head.append(s);
    const c=document.createElement('canvas').getContext('2d');
    window.measure=(t,px)=>{c.font='500 '+px+'px "Shantell Sans"';return c.measureText(t).width}`)

  const tiles = []
  for (const p of todo) {
    let bad = []
    if (p.svg) await run(`document.body.innerHTML=${JSON.stringify(p.svg)}`)
    else bad = await run(`const r=kit.toSvg(${JSON.stringify(p.items)},${p.w},${p.h},{icons:${JSON.stringify(icons)},measure});document.body.innerHTML=r.svg;return kit.lint(r,${p.w},${p.h},${JSON.stringify(p.maxWords ? { maxWords: p.maxWords } : {})})`)
    tiles.push({ ...p, data: await shot(p.w, p.h, scale, join(out, `${p.name}.png`)) })
    findings += bad.length
    console.log(`${bad.length ? '✗' : '✓'} ${p.name}.png`)
    for (const b of bad) console.log(`    ${b}`)
  }
  const sheet = opt('sheet')
  if (sheet) {
    const img = (t) => `<figure style="margin:0;width:${t.w > 800 ? 1212 : 600}px"><figcaption style="font:12px sans-serif;color:#fff">${t.name}</figcaption><img style="width:100%;display:block" src="data:image/png;base64,${t.data}"></figure>`
    await send('Emulation.setDeviceMetricsOverride', { width: 1236, height: 800, deviceScaleFactor: 1, mobile: false })
    const h = await run(`document.body.innerHTML=${JSON.stringify(`<div id="s" style="display:flex;flex-wrap:wrap;gap:12px;padding:12px;background:#777;width:1212px">${tiles.map(img).join('')}</div>`)};
      await Promise.all([...document.images].map(i=>i.decode()));return document.getElementById('s').offsetHeight`)
    mkdirSync(dirname(resolve(sheet)), { recursive: true })
    await shot(1236, h, 1, sheet)
    console.log(`sheet: ${sheet} (${tiles.length} pictures)`)
  }
  ws.close()
} catch (e) {
  console.error(`render: ${e.message}`)
  findings = findings || 1
} finally { cleanup() }
if (findings) console.error(`render: ${findings} finding(s)`)
process.exit(findings ? 1 : 0)
