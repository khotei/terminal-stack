#!/usr/bin/env node
// Click through the assembled page in headless Chrome, as a reader would; exit 1 on any failure.
//
//   node smoke.mjs <book.html> [--chrome PATH]
//
// Checks: no script error on load; exactly one view visible; every sidebar link shows its view;
// search returns results; a tapped glossary term shows its tooltip; the theme button cycles
// system → light → dark; at 400 px every view fits without horizontal scroll and the drawer opens.
// Needs Node 22+ (global WebSocket) and Chrome or Chromium: --chrome, $CHROME, or a usual path.
// Talks the DevTools protocol directly, so it installs nothing. Exit 2 means only "no Chrome found",
// so a caller may accept it as a skipped run; a missing page is a failure (exit 1).
import { spawn } from 'node:child_process'
import { existsSync, mkdtempSync, readFileSync, rmSync } from 'node:fs'
import { tmpdir } from 'node:os'
import { join, resolve } from 'node:path'
import { pathToFileURL } from 'node:url'

const argv = process.argv.slice(2)
const book = argv.find((a) => !a.startsWith('--') && argv[argv.indexOf(a) - 1] !== '--chrome')
if (!book || !existsSync(book)) { console.error(`smoke: no page at ${book || '(none given)'}; usage: node smoke.mjs <book.html> [--chrome PATH]`); process.exit(1) }
const chrome = (argv.includes('--chrome') && argv[argv.indexOf('--chrome') + 1]) || process.env.CHROME || [
  '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
  '/Applications/Chromium.app/Contents/MacOS/Chromium',
  '/usr/bin/google-chrome', '/usr/bin/chromium', '/usr/bin/chromium-browser',
].find(existsSync)
if (!chrome) { console.error('smoke: no Chrome found; pass --chrome PATH or set CHROME'); process.exit(2) }

const sleep = (ms) => new Promise((r) => setTimeout(r, ms))
const profile = mkdtempSync(join(tmpdir(), 'book-smoke-'))
const proc = spawn(chrome, ['--headless=new', '--disable-gpu', '--no-first-run', '--no-default-browser-check',
  '--disable-extensions', `--user-data-dir=${profile}`, '--remote-debugging-port=0', 'about:blank'], { stdio: 'ignore' })
const cleanup = () => { try { proc.kill() } catch { /* gone */ } try { rmSync(profile, { recursive: true, force: true }) } catch { /* busy */ } }

const failures = []
const fail = (m) => { failures.push(m); console.log(`  ✗ ${m}`) }
const pass = (m) => console.log(`  ✓ ${m}`)

try {
  let port = null
  for (let i = 0; i < 100 && !port; i++) {
    const f = join(profile, 'DevToolsActivePort')
    if (existsSync(f)) port = readFileSync(f, 'utf8').split('\n')[0].trim()
    else await sleep(100)
  }
  if (!port) throw new Error('Chrome did not open a DevTools port')
  const target = await (await fetch(`http://127.0.0.1:${port}/json/new?about:blank`, { method: 'PUT' })).json()
  const ws = new WebSocket(target.webSocketDebuggerUrl)
  await new Promise((r, j) => { ws.onopen = r; ws.onerror = j })
  let seq = 0
  const pending = new Map()
  const errors = []
  let loaded = null
  ws.onmessage = (ev) => {
    const m = JSON.parse(ev.data)
    if (m.id && pending.has(m.id)) { pending.get(m.id)(m); pending.delete(m.id); return }
    if (m.method === 'Runtime.exceptionThrown') errors.push(m.params.exceptionDetails.exception?.description || m.params.exceptionDetails.text)
    if (m.method === 'Runtime.consoleAPICalled' && m.params.type === 'error') errors.push(m.params.args.map((a) => a.value ?? a.description).join(' '))
    if (m.method === 'Page.loadEventFired' && loaded) loaded()
  }
  const send = (method, params = {}) => new Promise((r) => { const id = ++seq; pending.set(id, r); ws.send(JSON.stringify({ id, method, params })) })
  const ev = async (expr) => {
    const r = await send('Runtime.evaluate', { expression: `(async () => { ${expr} })()`, awaitPromise: true, returnByValue: true })
    if (r.result?.exceptionDetails) throw new Error(r.result.exceptionDetails.exception?.description || 'evaluate failed')
    return r.result?.result?.value
  }
  const frame = 'await new Promise((r) => requestAnimationFrame(() => requestAnimationFrame(r)));'
  await send('Runtime.enable'); await send('Page.enable')
  const url = pathToFileURL(resolve(book)).href
  const onLoad = new Promise((r) => { loaded = r })
  await send('Page.navigate', { url })
  await Promise.race([onLoad, sleep(15000)])
  await sleep(300)

  // load
  if (errors.length) fail(`script errors on load: ${errors.join(' | ').slice(0, 300)}`); else pass('no script error on load')
  const visible = await ev('return [...document.querySelectorAll("section.view")].filter((s) => !s.hidden).map((s) => s.dataset.view)')
  if (visible.length === 1) pass(`one view visible at load (${visible[0]})`); else fail(`views visible at load: ${JSON.stringify(visible)}`)

  // every sidebar link
  const navs = await ev('return [...document.querySelectorAll("#sidebar [data-nav]")].map((a) => a.dataset.nav)')
  const wrong = []
  for (const id of navs) {
    const shown = await ev(`location.hash = ${JSON.stringify(id)}; ${frame} return [...document.querySelectorAll("section.view")].filter((s) => !s.hidden).map((s) => s.dataset.view)`)
    if (shown.length !== 1 || shown[0] !== id) wrong.push(`${id} → ${JSON.stringify(shown)}`)
  }
  if (!navs.length) fail('the sidebar has no links')
  else if (wrong.length) fail(`sidebar links that show the wrong view: ${wrong.join(', ')}`)
  else pass(`all ${navs.length} sidebar links show their view`)

  // search
  const hits = await ev(`const i = document.getElementById('search-input');
    const t = (document.querySelector('section.view[data-kind="chapter"]')?.dataset.title || 'a').split(/\\s+/)[0];
    i.value = t; i.dispatchEvent(new Event('input', { bubbles: true })); ${frame}
    return { t, n: document.querySelectorAll('#search-results a').length }`)
  if (hits.n > 0) pass(`search for "${hits.t}" returns ${hits.n} result(s)`); else fail(`search for "${hits.t}" returns nothing`)
  await ev("document.getElementById('search-input').value = ''; document.getElementById('search-input').dispatchEvent(new Event('input')); document.body.click()")

  // glossary tooltip
  const tip = await ev(`const d = document.querySelector('dfn.term[data-g]'); if (!d) return null;
    location.hash = d.closest('section.view').dataset.view; ${frame}
    d.click(); ${frame}
    const t = document.getElementById('tip'); return { shown: !t.hidden, text: t.textContent.slice(0, 60) }`)
  if (tip === null) pass('no glossary term in the text (tooltip not tested)')
  else if (tip.shown && tip.text) pass(`a tapped term shows its tooltip ("${tip.text}…")`)
  else fail('tapping a glossary term shows no tooltip')

  // theme
  const themes = await ev(`const b = document.getElementById('theme-btn'); const out = [];
    for (let i = 0; i < 3; i++) { b.click(); out.push(document.documentElement.dataset.theme || 'system') } return out`)
  if (JSON.stringify(themes) === JSON.stringify(['light', 'dark', 'system'])) pass('theme cycles light → dark → system')
  else fail(`theme cycle was ${JSON.stringify(themes)}`)

  // phone width; an artifact page gets its viewport meta from the host, so add it as the host does
  await ev(`if (!document.querySelector('meta[name="viewport"]')) { const m = document.createElement('meta');
    m.name = 'viewport'; m.content = 'width=device-width, initial-scale=1'; document.head.append(m) }`)
  await send('Emulation.setDeviceMetricsOverride', { width: 400, height: 800, deviceScaleFactor: 2, mobile: true })
  await sleep(200)
  const ids = await ev('return [...document.querySelectorAll("section.view")].map((s) => s.dataset.view)')
  const wide = []
  for (const id of ids) {
    const w = await ev(`location.hash = ${JSON.stringify(id)}; ${frame} return document.documentElement.scrollWidth`)
    if (w > 401) wide.push(`${id} (${w}px)`)
  }
  if (wide.length) fail(`views wider than 400px: ${wide.join(', ')}`); else pass(`all ${ids.length} views fit 400px`)
  const drawer = await ev(`document.getElementById('menu-btn').click(); ${frame} const open = document.body.classList.contains('nav-open'); document.getElementById('menu-btn').click(); return open`)
  if (drawer) pass('the menu opens the drawer at 400px'); else fail('the menu button does not open the drawer at 400px')

  if (errors.length) fail(`script errors while clicking: ${errors.join(' | ').slice(0, 300)}`)
  ws.close()
} catch (e) {
  fail(`smoke run broke: ${e.message}`)
} finally {
  cleanup()
}
console.log(failures.length ? `\nsmoke: ${failures.length} failure(s)` : '\nsmoke: clean')
process.exit(failures.length ? 1 : 0)
