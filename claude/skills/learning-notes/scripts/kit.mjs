// The drawing kit: one list of items, two outputs.
//
//   flat(items, icons)          items → plain primitives (poly, geo, text, arrow)
//   mapItems(map)               a map of stops → { w, h, items }; blank: true hides the names
//   toSvg(items, w, h, o)       a self-contained hand-drawn SVG and what lint needs
//   lint(result, w, h)          findings: text that overflows, collides or sits on a line
//   board(editor, helpers)      the same items on a live tldraw board, and their export
//
// The item format is documented in references/pictures.md. This file has no imports: board.mjs
// pastes it whole into a tldraw `exec` call, and render.mjs runs it in headless Chrome.

const COLORS = {
  k: ['black', '#1d1d1d', '#e8e8e8'], g: ['grey', '#9fa8b2', '#eceef0'],
  b: ['blue', '#4465e9', '#dce1f8'], lb: ['light-blue', '#4ba1f1', '#ddedfa'],
  gr: ['green', '#099268', '#d3e9e3'], lg: ['light-green', '#4cb05e', '#dbf0e0'],
  o: ['orange', '#e16919', '#f8e2d4'], y: ['yellow', '#f1ac4b', '#f9f0e6'],
  r: ['red', '#e03131', '#f4dadb'], v: ['violet', '#ae3ec9', '#ecdcf2'], lv: ['light-violet', '#e085f4', '#f5eafa'],
}
const FILLS = { n: 'none', s: 'solid', f: 'fill', p: 'pattern' }
const GEOS = { r: 'rectangle', e: 'ellipse', d: 'diamond', t: 'triangle', c: 'cloud', st: 'star' }
const FONT = { s: 18, m: 24, l: 36, xl: 44 }
const STROKE = { s: 2, m: 3.6, l: 5, xl: 9 }
const PAPER = '#f9fafb'
const pts = (s) => s.trim().split(/\s+/).map((p) => p.split(',').map(Number))
const str = (p) => p.map((q) => q.join(',')).join(' ')

// ── items: scale and move ─────────────────────────────────────────────────────────────────────
const NUMS = { G: [2, 3, 4, 5], R: [1, 2, 3, 4], B: [1, 2, 3, 4], A: [1, 2, 3, 4], T: [1, 2, 3], M: [1, 2, 3], H: [1, 2, 3], I: [2, 3, 4], N: [2, 3], NB: [2, 3], X: [1, 2, 3], V: [1, 2, 3], E: [1, 2, 3] }
const XY = { G: [2, 3], N: [2, 3], NB: [2, 3], I: [2, 3] }
const DEFAULTS = { H: { 3: 1 }, I: { 4: 1 }, X: { 3: 12 }, V: { 3: 12 } }
function place(items, x, y, k = 1) {
  return items.map((item) => {
    const i = [...item], t = i[0]
    if (t === 'P' || t === 'L') { i[1] = str(pts(i[1]).map(([a, b]) => [a * k + x, b * k + y])); return i }
    if (!NUMS[t]) throw new Error(`unknown item "${t}"`)
    if (k !== 1) for (const n of NUMS[t]) i[n] = (i[n] ?? DEFAULTS[t]?.[n] ?? 1) * k
    if (t === 'A') { i[1] += x; i[2] += y; i[3] += x; i[4] += y; return i }
    const [a, b] = XY[t] || [1, 2]
    i[a] += x; i[b] += y
    return i
  })
}

// ── items → primitives ────────────────────────────────────────────────────────────────────────
function flat(items, icons = {}) {
  const out = []
  const poly = (p, c, f, o = {}, closed = true) => out.push({ k: 'poly', p, c, f: closed ? f || 'n' : 'n', closed, ...o })
  const geo = (g, x, y, w, h, c = 'k', f = 'n', o = {}) => out.push({ k: 'geo', g, x, y, w, h, f, ...o, c })
  const text = (x, y, w, t, o = {}, cy, box) => out.push({ k: 'text', x, y, w, t: String(t), ...o, c: o.c || 'k', cy, box })
  for (const i of items) {
    const t = i[0]
    if (t === 'P') poly(pts(i[1]), i[2], i[3], i[4])
    else if (t === 'L') poly(pts(i[1]), i[2], 'n', i[4], false)
    else if (t === 'G') geo(i[1], i[2], i[3], i[4], i[5], i[6], i[7], i[8])
    else if (t === 'T') text(i[1], i[2], i[3], i[4], i[5])
    else if (t === 'M') text(i[1] - i[3] / 2, i[2], i[3], i[4], i[5], i[2])
    else if (t === 'R') {
      const [, x, y, w, h, s, c = 'k', f = 'n', o = {}] = i
      geo('r', x, y, w, h, c, f, { ...o, c: undefined })
      if (s) text(x + 4, y, w - 8, s, { c: o.c, s: o.ts, sc: o.sc, ok: o.ok }, y + h / 2, [x, y, w, h])
    } else if (t === 'A') {
      const [, x1, y1, x2, y2, c = 'k', o = {}] = i
      out.push({ k: 'arrow', x1, y1, x2, y2, c, ...o })
    } else if (t === 'H') {
      const [, x, y, k = 1, c = 'b', f = 's'] = i
      poly([[-13, 46], [-12, 24], [-5, 14], [6, 14], [12, 25], [13, 46]].map(([a, b]) => [x + a * k, y + b * k]), c, f)
      geo('e', x - 11 * k, y - 12 * k, 22 * k, 23 * k, c, f)
    } else if (t === 'B') {
      const [, x, y, w, h, s, o = {}] = i, c = o.c || 'k'
      const tail = o.r ? [[x + w - 14, y + h], [x + w - 18, y + h + 14], [x + w - 34, y + h]] : [[x + 34, y + h], [x + 18, y + h + 14], [x + 14, y + h]]
      poly([[x + 6, y], [x + w - 6, y], [x + w, y + 6], [x + w, y + h - 6], ...tail, [x, y + h - 6], [x, y + 6]], c, 'n')
      text(x + 4, y, w - 8, s, { c: o.c, sc: o.sc }, y + h / 2, [x, y, w, h])
    } else if (t === 'N' || t === 'NB') {
      const [, n, x, y, label, sub, o = {}] = i
      geo('e', x, y, 32, 32, 'y', 'f')
      text(x - 4, y, 40, n, { ok: 1 }, y + 16)
      if (t === 'NB') poly([[x + 42, y + 20], [x + 150, y + 20]], 'g', 'n', { d: 'dotted' }, false)
      else {
        text(x + 40, y - 2, o.w || 200, label, { al: 'start', s: 'm', sc: 0.92 })
        if (sub) text(x + 40, y + 28, o.w || 200, sub, { al: 'start', c: 'k', sc: 0.95, a: 0.7 })
      }
    } else if (t === 'X') {
      const [, x, y, k = 12] = i
      poly([[x - k, y - k], [x + k, y + k]], 'r', 'n', { s: 'l' }, false)
      poly([[x + k, y - k], [x - k, y + k]], 'r', 'n', { s: 'l' }, false)
    } else if (t === 'V') {
      const [, x, y, k = 12] = i
      poly([[x - k, y], [x - k * 0.2, y + k * 0.8], [x + k * 1.2, y - k]], 'gr', 'n', { s: 'l' }, false)
    } else if (t === 'E') {
      const [, x, y, r, mood = 0, c = 'k', f = 'n'] = i, q = mood === '+' ? 0.25 : mood === '-' ? -0.25 : 0
      geo('e', x - r, y - r, 2 * r, 2 * r, c, f)
      geo('e', x - r * 0.45, y - r * 0.35, r * 0.2, r * 0.25, 'k', 'f')
      geo('e', x + r * 0.25, y - r * 0.35, r * 0.2, r * 0.25, 'k', 'f')
      poly([[x - r * 0.45, y + r * (0.35 - q * 0.4)], [x, y + r * (0.35 + q)], [x + r * 0.45, y + r * (0.35 - q * 0.4)]], c, 'n', { sm: 1 }, false)
    } else if (t === 'I') {
      const [, name, x, y, k = 1] = i
      if (!icons[name]) throw new Error(`no icon "${name}"; known: ${Object.keys(icons).join(', ')}`)
      out.push(...flat(place(icons[name], x, y, k), icons).map((p) => ({ ...p, icon: name })))
    } else throw new Error(`unknown item "${t}"`)
  }
  for (const p of out) {
    if (!COLORS[p.c]) throw new Error(`unknown colour "${p.c}"; known: ${Object.keys(COLORS).join(' ')}`)
    if (p.f && !FILLS[p.f]) throw new Error(`unknown fill "${p.f}"; known: ${Object.keys(FILLS).join(' ')}`)
    if (p.k === 'geo' && !GEOS[p.g]) throw new Error(`unknown shape "${p.g}"; known: ${Object.keys(GEOS).join(' ')}`)
  }
  return out
}

// ── the map: stops on a winding path, up to four in a row ─────────────────────────────────────
function mapItems({ title, stops, blank = false, perRow = 4 }) {
  const W = 1010, TOP = 178, ROW = 206, L = 122, R = 850
  const rows = []
  for (let i = 0; i < stops.length; i += perRow) rows.push(stops.slice(i, i + perRow))
  const items = [['T', 34, 12, 940, title, { s: 'm', al: 'start' }]], path = [], put = []
  rows.forEach((row, r) => {
    const y = TOP + r * ROW, step = row.length > 1 ? (R - L) / (row.length - 1) : 0, back = r % 2 === 1
    const wave = (x) => y + 2 * Math.sin(x / 45)
    const xs = []
    for (let x = 50; x <= W - 50; x += 45) xs.push(x)
    if (back) xs.reverse()
    if (r > 0) { const side = back ? W - 14 : 14; path.push([side + (back ? -8 : 8), y - ROW + 34], [side, y - ROW / 2], [side + (back ? -8 : 8), y - 34]) }
    path.push(...xs.map((x) => [x, wave(x)]))
    row.forEach((s, i) => {
      const x = row.length > 1 ? (back ? R - i * step : L + i * step) : W / 2
      if (s.icon) put.push(['I', s.icon, x, y, s.k || 1])
      else if (s.items) put.push(...place(s.items, x, y, s.k || 1))
      else throw new Error(`stop ${s.n}: needs "icon" or "items"`)
      const w = Math.max(120, Math.min(230, (step || 300) - 50))
      put.push(blank ? ['NB', s.n, x - 80, y + 12] : ['N', s.n, x - 80, y + 12, s.name, s.q, { w }])
    })
  })
  items.push(['L', str(path.map(([a, b]) => [Math.round(a), Math.round(b * 10) / 10])), 'o', 'n', { sm: 1, d: 'dashed', s: 'm', a: 0.6 }], ...put)
  return { w: W, h: TOP + (rows.length - 1) * ROW + 74, items }
}

// ── geometry shared by both outputs ───────────────────────────────────────────────────────────
function smooth(p, closed, n = 8) {
  const at = (i) => closed ? p[(i + p.length) % p.length] : p[Math.max(0, Math.min(p.length - 1, i))], out = []
  for (let i = 0; i < (closed ? p.length : p.length - 1); i++) {
    const [a, b, c, d] = [at(i - 1), at(i), at(i + 1), at(i + 2)]
    for (let s = 0; s < n; s++) {
      const t = s / n
      out.push([0, 1].map((q) => 0.5 * (2 * b[q] + (c[q] - a[q]) * t + (2 * a[q] - 5 * b[q] + 4 * c[q] - d[q]) * t * t + (3 * b[q] - a[q] - 3 * c[q] + d[q]) * t * t * t)))
    }
  }
  out.push(closed ? out[0] : p[p.length - 1])
  return out
}

// ── output 1: SVG ─────────────────────────────────────────────────────────────────────────────
// `measure(text, px)` returns a width; without a browser the estimate is good enough for lint.
function toSvg(items, w, h, { icons = {}, measure = (t, px) => t.length * px * 0.55 } = {}) {
  let seed = 7
  const rnd = (a) => { seed = (seed * 16807) % 2147483647; return (seed / 2147483647 - 0.5) * 2 * a }
  const n = (v) => Math.round(v * 10) / 10
  const esc = (t) => t.replace(/&/g, '&amp;').replace(/</g, '&lt;')
  const out = [], texts = [], lines = [], boxes = []
  const paint = (p) => {
    const [, line, soft] = COLORS[p.c]
    const fill = p.f === 's' ? soft : p.f === 'f' ? line : p.f === 'p' ? `url(#hatch-${p.c})` : 'none'
    const sw = STROKE[p.s || 's'] + (p.k === 'poly' && !p.d ? 0.9 : 0), d = { dashed: `${sw * 3.2} ${sw * 2.6}`, dotted: `0.1 ${sw * 2.2}` }[p.d]
    return `fill="${fill}" stroke="${line}" stroke-width="${sw}" stroke-linejoin="round" stroke-linecap="round"${d ? ` stroke-dasharray="${d}"` : ''}${p.a ? ` opacity="${p.a}"` : ''}`
  }
  // corners rounded, edges slightly bowed: the look of a steady hand, not of a ruler
  const pen = (p, closed, r = 5) => {
    const q = p.map(([x, y]) => [x + rnd(0.9), y + rnd(0.9)]), m = q.length
    const toward = (a, b, d) => { const l = Math.hypot(b[0] - a[0], b[1] - a[1]) || 1, k = Math.min(d, l / 2.2) / l; return [a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k] }
    const edge = (a, b) => { const l = Math.hypot(b[0] - a[0], b[1] - a[1]) || 1, bow = rnd(Math.min(1.4, l / 60)); return `Q${n((a[0] + b[0]) / 2 - (b[1] - a[1]) / l * bow)},${n((a[1] + b[1]) / 2 + (b[0] - a[0]) / l * bow)} ${n(b[0])},${n(b[1])}` }
    if (m === 2) return `M${n(q[0][0])},${n(q[0][1])}${edge(q[0], q[1])}`
    let s = '', at = null
    const first = closed ? 0 : 1, last = closed ? m : m - 1
    if (!closed) { at = q[0]; s = `M${n(at[0])},${n(at[1])}` }
    const open = closed ? toward(q[0], q[m - 1], r) : null
    if (closed) { at = open; s = `M${n(at[0])},${n(at[1])}` }
    for (let i = first; i < last; i++) {
      const c = q[i], a = toward(c, q[(i - 1 + m) % m], r), b = toward(c, q[(i + 1) % m], r)
      if (i > first || !closed) s += edge(at, a)
      s += `Q${n(c[0])},${n(c[1])} ${n(b[0])},${n(b[1])}`; at = b
    }
    return s + (closed ? edge(at, open) + 'Z' : edge(at, q[m - 1]))
  }
  const line = (p) => 'M' + p.map(([x, y]) => `${n(x)},${n(y)}`).join('L')
  for (const p of flat(items, icons)) {
    if (p.k === 'poly') {
      const d = p.sm ? line(smooth(p.p, p.closed)) + (p.closed ? 'Z' : '') : pen(p.p, p.closed)
      out.push(`<path d="${d}" ${paint(p)}/>`)
      if (!p.icon) lines.push(p.sm ? smooth(p.p, p.closed) : p.closed ? [...p.p, p.p[0]] : p.p)
    } else if (p.k === 'geo') {
      const { x, y, w: W, h: H } = p, cx = x + W / 2, cy = y + H / 2
      const ring = (k, f) => Array.from({ length: k }, (_, i) => f(i / k * 2 * Math.PI, i))
      const shape = { r: () => pen([[x, y], [x + W, y], [x + W, y + H], [x, y + H]], true, Math.min(6, H / 3)),
        d: () => pen([[cx, y], [x + W, cy], [cx, y + H], [x, cy]], true), t: () => pen([[cx, y], [x + W, y + H], [x, y + H]], true),
        e: () => line(smooth(ring(10, (a) => [cx + (W / 2) * Math.cos(a) + rnd(0.5), cy + (H / 2) * Math.sin(a) + rnd(0.5)]), true)) + 'Z',
        c: () => { const q = ring(9, (a) => [cx + W * 0.42 * Math.cos(a), cy + H * 0.4 * Math.sin(a)]); return `M${line(q).slice(1).split('L')[0]}` + q.map((_, i) => { const e = q[(i + 1) % 9]; const l = Math.hypot(e[0] - q[i][0], e[1] - q[i][1]) * 0.62; return `A${n(l)},${n(l)} 0 0 1 ${n(e[0])},${n(e[1])}` }).join('') + 'Z' },
        st: () => pen(ring(10, (a, i) => { const k = i % 2 ? 0.46 : 1; return [cx + (W / 2) * k * Math.sin(a), cy - (H / 2) * k * Math.cos(a)] }), true, 2) }[p.g]()
      out.push(`<path d="${shape}" ${paint(p)}/>`)
      if (p.icon) continue
      if (p.g === 'r') boxes.push([x, y, W, H])
      else if (p.g === 'e') lines.push([...ring(24, (a) => [cx + (W / 2) * Math.cos(a), cy + (H / 2) * Math.sin(a)]), [x + W, cy]])
    } else if (p.k === 'arrow') {
      const { x1, y1, x2, y2, b = 0 } = p, l = Math.hypot(x2 - x1, y2 - y1) || 1
      const m = [(x1 + x2) / 2 - (y2 - y1) / l * b, (y1 + y2) / 2 + (x2 - x1) / l * b]
      const c = [2 * m[0] - (x1 + x2) / 2, 2 * m[1] - (y1 + y2) / 2]
      const q = Array.from({ length: 21 }, (_, i) => { const t = i / 20; return [(1 - t) ** 2 * x1 + 2 * t * (1 - t) * c[0] + t * t * x2, (1 - t) ** 2 * y1 + 2 * t * (1 - t) * c[1] + t * t * y2] })
      const a = Math.atan2(y2 - q[18][1], x2 - q[18][0]), size = 7 + STROKE[p.s || 's'] * 1.6
      const wing = (s) => `${n(x2 - size * Math.cos(a + s))},${n(y2 - size * Math.sin(a + s))}`
      out.push(`<path d="${line(q)}" ${paint(p)}/><path d="M${wing(0.5)}L${n(x2)},${n(y2)}L${wing(-0.5)}" ${paint({ ...p, d: undefined })}/>`)
      if (!p.icon) lines.push(q)
    } else {
      const px = FONT[p.s || 's'] * (p.sc || 1), lh = px * 1.35, rows = []
      let wide = 0
      for (const part of p.t.split('\n')) {
        let cur = ''
        for (const word of part.split(' ')) {
          const next = cur ? `${cur} ${word}` : word
          if (cur && measure(next, px) > p.w + 0.5) { rows.push(cur); cur = word } else cur = next
        }
        rows.push(cur)
      }
      for (const r of rows) wide = Math.max(wide, measure(r, px))
      const H = rows.length * lh, y = p.cy === undefined ? p.y : p.cy - H / 2, al = p.al || 'middle'
      const x = al === 'start' ? p.x : al === 'end' ? p.x + p.w : p.x + p.w / 2
      rows.forEach((r, i) => out.push(`<text x="${n(x)}" y="${n(y + lh * (i + 0.76))}" font-size="${n(px)}" text-anchor="${al}" fill="${COLORS[p.c][1]}"${p.a ? ` opacity="${p.a}"` : ''}>${esc(r)}</text>`))
      texts.push({ t: p.t, x: al === 'start' ? x : al === 'end' ? x - wide : x - wide / 2, y: y + lh * 0.16, w: wide, h: H - lh * 0.3, px, room: p.w, box: p.box, ok: p.ok || p.icon })
    }
  }
  const hatch = Object.entries(COLORS).map(([k, [, c, s]]) => `<pattern id="hatch-${k}" width="7" height="7" patternUnits="userSpaceOnUse"><rect width="7" height="7" fill="#fff"/><circle cx="2" cy="2" r="0.9" fill="${c}" opacity=".55"/><circle cx="5.5" cy="5.5" r="0.9" fill="${c}" opacity=".55"/></pattern>`).join('')
  const svg = `<svg xmlns="http://www.w3.org/2000/svg" width="${w}" height="${h}" viewBox="0 0 ${w} ${h}" font-family="'Shantell Sans','Comic Neue',cursive" font-weight="500"><defs>${hatch}</defs><rect width="${w}" height="${h}" fill="${PAPER}"/>${out.join('')}</svg>`
  return { svg, texts, lines, boxes }
}

// ── lint: what the eye would call broken ──────────────────────────────────────────────────────
function lint({ texts, lines, boxes }, w, h, { maxWords = 30 } = {}) {
  const found = [], say = (t) => t.t.replace(/\n/g, ' ').slice(0, 40)
  const cut = (a, b) => Math.min(a.x + a.w, b.x + b.w) - Math.max(a.x, b.x) > 2 && Math.min(a.y + a.h, b.y + b.h) - Math.max(a.y, b.y) > 2
  texts.forEach((a, i) => {
    if (a.ok) return
    if (a.x < 4 || a.y < 2 || a.x + a.w > w - 4 || a.y + a.h > h - 2) found.push(`text leaves the picture: "${say(a)}"`)
    if (a.w > a.room + 1) found.push(`a word is wider than its room: "${say(a)}" (${Math.round(a.w)} > ${Math.round(a.room)})`)
    if (a.px < 15) found.push(`text under 15 px is unreadable on a phone: "${say(a)}"`)
    if (a.box && a.h > a.box[3] - 4) found.push(`text is taller than its box: "${say(a)}"`)
    texts.slice(i + 1).forEach((b) => { if (!b.ok && cut(a, b)) found.push(`texts overlap: "${say(a)}" and "${say(b)}"`) })
    const inner = { x: a.x + 2, y: a.y + 3, w: a.w - 4, h: a.h - 6 }
    for (const l of lines) {
      let hit = false
      for (let j = 1; j < l.length && !hit; j++) for (let s = 0; s <= 12 && !hit; s++) {
        const x = l[j - 1][0] + (l[j][0] - l[j - 1][0]) * s / 12, y = l[j - 1][1] + (l[j][1] - l[j - 1][1]) * s / 12
        hit = x > inner.x && x < inner.x + inner.w && y > inner.y && y < inner.y + inner.h
      }
      if (hit) { found.push(`a line crosses the text: "${say(a)}"`); break }
    }
    for (const [x, y, bw, bh] of boxes) {
      const b = { x, y, w: bw, h: bh }
      const inside = a.x >= x - 1 && a.y >= y - 1 && a.x + a.w <= x + bw + 1 && a.y + a.h <= y + bh + 1
      if (!inside && cut(a, b) && !a.box) { found.push(`text sits on the edge of a box: "${say(a)}"`); break }
    }
  })
  const words = texts.filter((t) => !t.ok).reduce((k, t) => k + t.t.split(/\s+/).filter((q) => /[\p{L}\p{N}]/u.test(q)).length, 0)
  if (words > maxWords) found.push(`${words} words in one picture, the limit is ${maxWords}: say one thing`)
  return found
}

// ── output 2: a live tldraw board ─────────────────────────────────────────────────────────────
function board(editor, helpers) {
  const f32 = new Float32Array(1), u32 = new Uint32Array(f32.buffer)
  const half = (v) => {
    f32[0] = v
    const x = u32[0], s = (x >> 16) & 0x8000, e = ((x >> 23) & 255) - 112, m = x & 0x7fffff
    if (e <= 0) return e < -10 ? s : s | (((m | 0x800000) >> (14 - e)) + (((m | 0x800000) >> (13 - e)) & 1))
    return e >= 31 ? s | 0x7c00 : (s | (e << 10) | (m >> 13)) + ((m >> 12) & 1)
  }
  const unhalf = (h) => { const s = h & 0x8000 ? -1 : 1, e = (h >> 10) & 31, m = h & 1023; return s * (e ? 2 ** (e - 15) * (1 + m / 1024) : m * 2 ** -24) }
  // a draw segment's path: base64 of the first point as three Float32, then Float16 deltas
  const encode = (p) => {
    const b = new Uint8Array(12 + (p.length - 1) * 6), d = new DataView(b.buffer)
    d.setFloat32(0, p[0][0], true); d.setFloat32(4, p[0][1], true); d.setFloat32(8, 0.5, true)
    let [px, py] = p[0]
    for (let i = 1; i < p.length; i++) {
      const o = 12 + (i - 1) * 6, hx = half(p[i][0] - px), hy = half(p[i][1] - py)
      d.setUint16(o, hx, true); d.setUint16(o + 2, hy, true); d.setUint16(o + 4, 0, true)
      px += unhalf(hx); py += unhalf(hy)
    }
    let s = ''
    b.forEach((c) => { s += String.fromCharCode(c) })
    return btoa(s)
  }
  const page = (name) => {
    let p = editor.getPages().find((q) => q.name === name)
    if (!p) { editor.createPage({ name }); p = editor.getPages().find((q) => q.name === name) }
    editor.setCurrentPage(p.id)
  }
  // Redrawing replaces only the shapes this kit made for the picture; the owner's own stay.
  const draw = (name, items, icons, ox = 0, oy = 0) => {
    editor.deleteShapes(editor.getCurrentPageShapes().filter((s) => s.meta?.picture === name).map((s) => s.id))
    const make = (type, x, y, props, p) => {
      const id = helpers.createShapeId()
      editor.createShape({ id, type, x: x + ox, y: y + oy, opacity: p.a ?? 1, props, meta: { picture: name } })
      return id
    }
    for (const p of flat(items, icons)) {
      const color = COLORS[p.c][0], size = p.s || 's', dash = p.d || 'draw', fill = FILLS[p.f || 'n']
      if (p.k === 'poly') {
        const [x0, y0] = p.p[0], q = p.p.map(([a, b]) => [a - x0, b - y0])
        const ring = p.closed ? [...q, q[0]] : q
        const segments = p.sm ? [{ type: 'free', path: encode(smooth(q, p.closed)) }] : ring.slice(1).map((b, i) => ({ type: 'straight', path: encode([ring[i], b]) }))
        make('draw', x0, y0, { segments, isClosed: p.closed, isComplete: true, color, fill, dash, size }, p)
      } else if (p.k === 'geo') make('geo', p.x, p.y, { geo: GEOS[p.g], w: p.w, h: p.h, color, fill, dash, size }, p)
      else if (p.k === 'arrow') make('arrow', p.x1, p.y1, { start: { x: 0, y: 0 }, end: { x: p.x2 - p.x1, y: p.y2 - p.y1 }, color, size, dash, bend: p.b || 0 }, p)
      else {
        const scale = p.sc || 1
        const id = make('text', p.x, p.y, { richText: helpers.toRichText(p.t), w: p.w / scale, autoSize: false, textAlign: p.al || 'middle', size, scale, color, font: 'draw' }, p)
        if (p.cy !== undefined) editor.updateShape({ id, type: 'text', y: p.cy + oy - editor.getShapePageBounds(id).h / 2 })
      }
    }
  }
  // Everything inside the rectangle, the owner's additions included, as SVG text.
  const svg = async ([name, x, y, w, h]) => {
    const bounds = editor.getViewportPageBounds().clone()
    Object.assign(bounds, { x, y, w, h })
    const ids = [...editor.getCurrentPageShapeIds()].filter((id) => { const q = editor.getShapePageBounds(id); return q && q.x < x + w && q.maxX > x && q.y < y + h && q.maxY > y })
    return [name, (await editor.getSvgString(ids, { background: true, bounds, padding: 0, darkMode: false })).svg]
  }
  return { page, draw, svg }
}

// ── a scenes file → the pictures it describes, laid out in a column per page ──────────────────
const PIC = { w: 800, h: 294 }
function pictures(scenes) {
  const out = []
  for (const pg of scenes.pages || []) {
    let y = 0
    const add = (name, w, h, items, maxWords) => { out.push({ page: pg.page, name, x: 0, y, w, h, items, maxWords }); y += h + 46 }
    if (pg.map) {
      for (const [name, blank, title] of [[pg.map.name, false, pg.map.title], [pg.map.blank, true, pg.map.blankTitle]]) {
        if (!name) continue
        const m = mapItems({ ...pg.map, title, blank })
        add(name, m.w, m.h, m.items, 12 + pg.map.stops.length * 7) // a map says one thing per stop
      }
    }
    for (const p of pg.pictures || []) add(p.name, p.w || PIC.w, p.h || PIC.h, [['T', 30, 12, (p.w || PIC.w) - 50, p.title, { s: 'm', sc: 0.9, al: 'start' }], ...p.items])
  }
  return out
}

export { COLORS, FILLS, GEOS, board, flat, lint, mapItems, pictures, place, toSvg }
