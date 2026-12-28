import QRCode from 'qrcode';

export const PAGES = {
  A3: [420, 297],
  A2: [594, 420],
  A1: [841, 594],
  A0: [1189, 841],
};

const PALETTE = [
  '#4F6D8F',
  '#8E3B3B',
  '#5E7A3A',
  '#B0782A',
  '#7A4E7E',
  '#3E7F86',
  '#9A5B3C',
  '#6B6B9A',
];
const NEUTRAL = '#5B4636';
const LINE_COLOR = '#8C7660';
const FONT = "Georgia, 'Times New Roman', serif";
const SYM = "'Segoe UI Symbol', 'DejaVu Sans', 'Noto Sans Symbols', sans-serif";

const DATE_RX = /^((?:asi|kolem|cca|před|po|mezi)\s+)?(\d{1,2}\.\s*\d{1,2}\.\s*)?\d{4}(?:\s*[–-]\s*\d{4})?/;

const GEN_WORD = {
  1: 'jedné generaci',
  2: 'dvou generacích',
  3: 'třech generacích',
  4: 'čtyřech generacích',
  5: 'pěti generacích',
  6: 'šesti generacích',
  7: 'sedmi generacích',
  8: 'osmi generacích',
  9: 'devíti generacích',
  10: 'deseti generacích',
};

const GEN_NAME = {
  0: '',
  1: 'rodiče',
  2: 'prarodiče',
  3: 'praprarodiče',
  4: 'prapraprarodiče',
};

function esc(s) {
  return String(s ?? '')
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;');
}

function stripParen(s) {
  return String(s ?? '')
    .replace(/\s*\([^)]*\)/g, '')
    .replace(/^[\s,]+|[\s,]+$/g, '');
}

function splitEvent(text) {
  const t = String(text ?? '').trim();
  const m = t.match(DATE_RX);
  if (!m) return ['', t];
  return [m[0].trim(), t.slice(m[0].length).replace(/^[\s,]+|[\s,]+$/g, '')];
}

function isEstimatedRange(date) {
  return /\d{4}\s*[–-]\s*\d{4}/.test(date);
}

function formatEvent(fact) {
  const [rawDate, place] = splitEvent(fact);
  if (isEstimatedRange(rawDate)) return '';
  const date = rawDate.replace(/^cca\b/, 'asi');
  return [date, stripParen(place)].filter(Boolean).join(' ');
}

function shortJob(p) {
  const raw = stripParen(p.details?.job || '');
  if (!raw) return '';
  const firstPart = raw.split(';')[0];
  const parts = [];
  for (let part of firstPart.split(', ')) {
    part = part.replace(/\s+(v|ve|na|u)\s+[A-ZÁČĎÉĚÍŇÓŘŠŤÚŮÝŽ].*$/, '').trim();
    part = part.replace(/\s+čp\..*$/, '').trim();
    if (part) parts.push(part);
  }
  return parts.join(', ');
}

function placeLine(p) {
  const puvod = stripParen(p.details?.origin || '');
  const bydl = stripParen((p.details?.home || '').split(';')[0].split(',')[0]);
  if (puvod && !bydl.startsWith(puvod)) return puvod;
  return bydl || puvod;
}

function personInfo(p) {
  let birth = '';
  let death = '';
  for (const raw of p.facts || []) {
    const f = raw.trim();
    if (f.startsWith('*') && !birth) {
      birth = formatEvent(f.slice(1));
    } else if (f.startsWith('†') && !death) {
      death = formatEvent(f.slice(1));
    }
  }
  const hasPlace = Boolean(
    (birth && splitEvent(birth)[1]) || (death && splitEvent(death)[1])
  );
  return {
    name: p.name || '',
    roz: p.roz || p.details?.roz || '',
    job: shortJob(p),
    birth: birth ? `* ${birth}` : '',
    death: death ? `† ${death}` : '',
    place: hasPlace ? '' : placeLine(p),
  };
}

function marriageText(father, mother) {
  for (const [p, other] of [
    [father, mother],
    [mother, father],
  ]) {
    if (!p) continue;
    for (const raw of p.facts || []) {
      const f = raw.trim();
      if (!f.startsWith('×')) continue;
      const cleaned = f.replace(/^×\s*(\d\.\s*)?/, '');
      const [date, restRaw] = splitEvent(cleaned);
      if (!date || isEstimatedRange(date)) continue;
      let rest = restRaw;
      if (other) {
        const names = (other.name || '').split(/\s+/).filter((w) => !w.endsWith('.'));
        const cands = [names[0], other.roz || other.details?.roz || ''].filter(Boolean);
        for (const cand of cands) {
          const idx = rest.indexOf(cand);
          if (idx !== -1) {
            rest = rest.slice(0, idx);
            break;
          }
        }
      }
      return `⚭ ${date} ${stripParen(rest)}`.trim();
    }
  }
  return '';
}

function predkuWord(n) {
  if (n === 1) return 'předek';
  if (n >= 2 && n <= 4) return 'předkové';
  return 'předků';
}

// Measure text width using an offscreen canvas in the browser (exact Georgia metrics)
let _ctx = null;
function textWidth(text, size, style = 'r') {
  if (typeof document !== 'undefined') {
    if (!_ctx) {
      const canvas = document.createElement('canvas');
      _ctx = canvas.getContext('2d');
    }
    if (_ctx) {
      const weight = style === 'b' ? 'bold ' : '';
      const slant = style === 'i' ? 'italic ' : '';
      _ctx.font = `${slant}${weight}100px Georgia, "Times New Roman", serif`;
      return (_ctx.measureText(text).width * size) / 100;
    }
  }
  return text.length * size * (style === 'b' ? 0.58 : 0.52);
}

function wrapText(text, size, width, style = 'r', maxLines = 3) {
  const norm = String(text ?? '')
    .replace(/\b(čp\.|č\.) (?=\d)/g, '$1\u00a0')
    .replace(/(\d{1,2}\.) (?=\d)/g, '$1\u00a0');
  const words = norm.split(' ').filter((w) => w.length > 0);
  const lines = [];
  let cur = '';
  for (const w of words) {
    const t = cur ? `${cur} ${w}` : w;
    if (textWidth(t, size, style) <= width || !cur) {
      cur = t;
    } else {
      lines.push(cur);
      cur = w;
    }
  }
  if (cur) lines.push(cur);
  if (lines.length > maxLines) {
    lines.length = maxLines;
    let last = lines[lines.length - 1];
    while (last && textWidth(`${last}…`, size, style) > width) {
      last = last.slice(0, -1);
    }
    lines[lines.length - 1] = `${last.replace(/[ ,]+$/, '')}…`;
  }
  return lines;
}

function qrSvgPath(url, x, y, size, fill = '#2E241C') {
  try {
    const qr = QRCode.create(url, { errorCorrectionLevel: 'M' });
    const n = qr.modules.size;
    const s = size / n;
    const parts = [];
    for (let r = 0; r < n; r++) {
      for (let c = 0; c < n; c++) {
        if (qr.modules.get(r, c)) {
          const rx = x + c * s;
          const ry = y + r * s;
          parts.push(`M${rx.toFixed(2)},${ry.toFixed(2)}h${s.toFixed(2)}v${s.toFixed(2)}h${(-s).toFixed(2)}z`);
        }
      }
    }
    return `<path d="${parts.join('')}" fill="${fill}"/>`;
  } catch {
    return '';
  }
}

/**
 * Build a local tree of ancestor nodes starting from rootSlug (without bitwise overflow).
 */
export function buildAncestorTree(rootSlug, peopleMap, maxGen = null) {
  let nextId = 1;
  function build(slug, g, branchPath) {
    const p = peopleMap[slug];
    if (!p) return null;
    const node = {
      id: nextId++,
      slug,
      g,
      person: p,
      parents: [],
      branchPath,
    };
    if (maxGen === null || g < maxGen) {
      if (p.father && peopleMap[p.father]) {
        node.parents.push(build(p.father, g + 1, [...branchPath, 0]));
      }
      if (p.mother && peopleMap[p.mother]) {
        node.parents.push(build(p.mother, g + 1, [...branchPath, 1]));
      }
    }
    return node;
  }
  return build(rootSlug, 0, []);
}

export function treeStats(rootNode) {
  let count = 0;
  let maxG = 0;
  let leaves = 0;
  function walk(n) {
    if (!n) return;
    count++;
    if (n.g > maxG) maxG = n.g;
    if (!n.parents.length) {
      leaves += n.g <= 3 ? 1.7 : 1.0;
    } else {
      for (const p of n.parents) walk(p);
    }
  }
  walk(rootNode);
  return { totalNodes: count, ancestorCount: Math.max(0, count - 1), maxGen: maxG, leafUnits: leaves };
}

export function recommendedPaper(leafUnits) {
  if (leafUnits <= 10) return 'A3';
  if (leafUnits <= 28) return 'A2';
  if (leafUnits <= 56) return 'A1';
  return 'A0';
}

/**
 * Render the ancestor poster SVG for a given root person.
 * Returns { svg, widthMm, heightMm, paper, stats }.
 */
export function renderPosterSvg(rootSlug, peopleMap, options = {}) {
  const maxGen = options.maxGen ?? null;
  const rootNode = buildAncestorTree(rootSlug, peopleMap, maxGen);
  if (!rootNode) {
    return { svg: '', widthMm: 594, heightMm: 420, paper: 'A2', stats: { ancestorCount: 0, maxGen: 0, leafUnits: 1 } };
  }

  const stats = treeStats(rootNode);
  const paper = (options.paper && PAGES[options.paper] ? options.paper : recommendedPaper(stats.leafUnits));
  const [W, H] = PAGES[paper];
  const S = W / 594;
  const dedication = (options.dedication || '').trim();
  const qrUrl = options.qrUrl ?? 'https://rodokmen.mensik.cz';
  const today = options.date || new Date();
  const dateStr = `${today.getDate()}. ${today.getMonth() + 1}. ${today.getFullYear()}`;

  const MARGIN = 16 * S;
  const LABELW = stats.maxGen > 0 ? 30 * S : 0;
  const FRAME = 7 * S;
  const NGEN = stats.maxGen + 1;

  // Flatten nodes
  const allNodes = [];
  function collect(n) {
    allNodes.push(n);
    for (const p of n.parents) collect(p);
  }
  collect(rootNode);

  // Horizontal layout
  function units(n) {
    if (!n.parents.length) return n.g <= 3 ? 1.7 : 1.0;
    return n.parents.reduce((sum, p) => sum + units(p), 0);
  }

  const TOTAL_U = Math.max(units(rootNode), 1);
  const X0 = MARGIN + LABELW;
  const usableW = W - 2 * MARGIN - LABELW;
  const UNIT = usableW / TOTAL_U;

  function place(n, left) {
    if (!n.parents.length) {
      n.x = left + (units(n) * UNIT) / 2;
      return;
    }
    let cur = left;
    for (const p of n.parents) {
      place(p, cur);
      cur += units(p) * UNIT;
    }
    n.x = n.parents.reduce((s, p) => s + p.x, 0) / n.parents.length;
  }
  place(rootNode, X0);

  // Determine branch coloring level (3rd gen if tree reaches gen 3+, else 2nd or 1st)
  const branchLevel = Math.min(3, stats.maxGen);
  const nodeById = new Map(allNodes.map((n) => [n.id, n]));

  function assignBranch(n, inheritedBranchId) {
    if (branchLevel === 0) {
      n.branchId = null;
      return;
    }
    let bid = inheritedBranchId;
    if (n.g === branchLevel) {
      bid = n.id;
    } else if (n.g > 0 && n.g < branchLevel && !n.parents.length) {
      // Short branch that ends before branchLevel
      bid = n.id;
    }
    n.branchId = bid;
    for (const p of n.parents) assignBranch(p, bid);
  }
  assignBranch(rootNode, null);

  const branches = [];
  const sortedByX = [...allNodes].sort((a, b) => a.x - b.x);
  for (const n of sortedByX) {
    if (n.branchId !== null && !branches.includes(n.branchId)) {
      branches.push(n.branchId);
    }
  }
  const COLOR = new Map(branches.map((b, i) => [b, PALETTE[i % PALETTE.length]]));
  const colorOf = (n) => (n.branchId !== null ? COLOR.get(n.branchId) || NEUTRAL : NEUTRAL);

  // Group by generation
  const rows = new Map();
  for (const n of allNodes) {
    if (!rows.has(n.g)) rows.set(n.g, []);
    rows.get(n.g).push(n);
  }
  for (const list of rows.values()) list.sort((a, b) => a.x - b.x);

  // Density scaling for very wide trees
  const minStep = (() => {
    let m = Infinity;
    for (const list of rows.values()) {
      for (let i = 1; i < list.length; i++) {
        m = Math.min(m, list[i].x - list[i - 1].x);
      }
    }
    return m;
  })();
  const densityScale = minStep < 22 * S ? Math.max(0.35, minStep / (22 * S)) : 1;

  const NAME_SIZES = { 0: 7.0, 1: 4.7, 2: 4.2, 3: 4.0, 4: 3.5, 5: 2.7, 6: 2.5 };
  const MAXW = { 0: 120, 1: 96, 2: 74, 3: 66, 4: 60 };

  function nameSize(g) {
    const base = (NAME_SIZES[g] ?? 2.3) * S;
    return g >= 4 ? base * Math.max(0.5, densityScale) : base;
  }

  function bodySize(g) {
    if (g === 0) return 3.4 * S;
    if (g >= 5) return 2.15 * S * Math.max(0.5, densityScale);
    if (g === 4) return 2.45 * S * Math.max(0.55, densityScale);
    return Math.max(2.6 * S, nameSize(g) * 0.7);
  }

  // Build cards with guaranteed non-overlapping widths and optional vertical scale
  let cards = new Map();
  let rowH = new Map();

  function buildCards(vScale = 1) {
    cards = new Map();
    rowH = new Map();
    for (const [g, list] of rows.entries()) {
      for (let i = 0; i < list.length; i++) {
        const n = list[i];
        const room = [];
        if (i > 0) room.push(n.x - list[i - 1].x);
        if (i < list.length - 1) room.push(list[i + 1].x - n.x);
        const minDist = room.length ? Math.min(...room) : 1e6;
        const baseGap = (g >= 5 ? 1.6 : 2.2) * S * Math.max(0.45, densityScale);
        const gapX = Math.min(baseGap, minDist * 0.14);
        let avail = minDist - gapX;
        avail = Math.min(avail, 2 * (n.x - X0 + 1.5 * S), 2 * (W - MARGIN - n.x));
        const w = Math.max(1.5 * S, Math.min((MAXW[g] ?? 52) * S, avail));

        const d = personInfo(n.person);
        const wScale = g >= 4 ? Math.min(1, w / (18 * S)) : 1;
        const fScale = Math.max(0.32, Math.min(1, wScale) * vScale);
        const ns = nameSize(g) * fScale;
        const bs = bodySize(g) * fScale;
        const pad = Math.min(w * 0.12, (g >= 5 ? 1.5 : g === 4 ? 2.2 : 3.2) * S * fScale);
        const inner = Math.max(w * 0.65, w - 2 * pad);
        const compact = g >= 5 && w < 12 * S;
        const lines = [];

        for (const t of wrapText(d.name, ns, inner, 'b', g >= 4 ? 3 : 2)) {
          lines.push({ t, sz: ns, st: 'b', fc: '#2E241C', gap: 0 });
        }
        if (d.roz) {
          for (const t of wrapText(`roz. ${d.roz}`, bs * 1.02, inner, 'i', compact ? 1 : 2)) {
            lines.push({ t, sz: bs * 1.02, st: 'i', fc: '#5A4A3E', gap: 0 });
          }
        }
        if (compact) {
          const yr = n.person.years || '';
          if (yr) {
            for (const t of wrapText(yr, bs, inner, 'r', 2)) {
              lines.push({ t, sz: bs, st: 'r', fc: '#3D3229', gap: 0.7 * S * fScale });
            }
          }
        } else {
          let first = true;
          for (const key of ['birth', 'death']) {
            if (d[key]) {
              for (const t of wrapText(d[key], bs, inner, 'r', g >= 5 ? 3 : 2)) {
                lines.push({ t, sz: bs, st: 'r', fc: '#3D3229', gap: first ? 1.2 * S * fScale : 0 });
                first = false;
              }
            }
          }
          if (d.place) {
            for (const t of wrapText(d.place, bs, inner, 'r', 2)) {
              lines.push({ t, sz: bs, st: 'r', fc: '#3D3229', gap: first ? 1.2 * S * fScale : 0 });
              first = false;
            }
          }
          if (d.job) {
            const jobLines = wrapText(d.job, bs, inner, 'i', 3);
            jobLines.forEach((t, idx) => {
              lines.push({ t, sz: bs, st: 'i', fc: colorOf(n), gap: idx === 0 ? 1.2 * S * fScale : 0 });
            });
          }
        }
        const accentH = 1.6 * S * Math.min(1, fScale);
        const h =
          pad +
          accentH +
          lines.reduce((sum, l) => sum + l.sz * 1.22 + l.gap, 0) +
          pad * 0.7;
        cards.set(n.id, { w, h, lines, g, pad, accentH });
      }
      rowH.set(g, Math.max(...list.map((n) => cards.get(n.id).h)));
    }
  }

  buildCards(1);

  // Vertical layout
  const HEADER = (dedication ? 62 : 54) * S;

  // Legend items
  const legendItems = branches.map((bid) => {
    const bn = nodeById.get(bid);
    const p = bn.person;
    const sur = p.roz || p.details?.roz || (p.name || '').split(/\s+/).slice(-1)[0] || '';
    const desc = placeLine(p) || '';
    return { col: COLOR.get(bid), title: sur, desc };
  });

  function computeVertical(legendH) {
    const availH = H - HEADER - legendH - 2 * FRAME;
    const minGap = Math.max(2.8 * S, 5 * S * Math.min(1, densityScale));
    let totalRowH = Array.from(rowH.values()).reduce((a, b) => a + b, 0);
    const maxRowBudget = Math.max(20 * S, availH - minGap * Math.max(0, NGEN - 1));
    if (totalRowH > maxRowBudget) {
      const vScale = Math.max(0.35, (maxRowBudget / totalRowH) * 0.94);
      buildCards(vScale);
      totalRowH = Array.from(rowH.values()).reduce((a, b) => a + b, 0);
    }
    let gap = NGEN > 1 ? (availH - totalRowH) / (NGEN - 1) : 0;
    gap = Math.max(minGap, Math.min(gap, 18 * S));
    const need = totalRowH + gap * Math.max(0, NGEN - 1);
    const ry = new Map();
    let y = HEADER + FRAME + Math.max(0, (availH - need) / 2);
    for (let g = NGEN - 1; g >= 0; g--) {
      ry.set(g, y);
      y += (rowH.get(g) || 0) + gap;
    }
    return { gap, ry, tooTall: need > availH };
  }

  const LEG_ITEM_H = 10.5 * S;
  const LEG_W = 88 * S;
  let vLayout = computeVertical(12 * S);
  const legH = 9 * S + LEG_ITEM_H * legendItems.length;
  const legY0 = vLayout.ry.get(NGEN - 1) ?? HEADER + FRAME;
  const blocking = allNodes
    .filter((n) => {
      const ny = vLayout.ry.get(n.g);
      return ny < legY0 + legH + 3 * S && ny + rowH.get(n.g) > legY0;
    })
    .map((n) => n.x - cards.get(n.id).w / 2);
  const LEGEND_LEFT =
    legendItems.length > 0 &&
    legendItems.length <= 7 &&
    (blocking.length ? Math.min(...blocking) : W) - X0 >= LEG_W + 6 * S;
  if (!LEGEND_LEFT && legendItems.length > 0) {
    vLayout = computeVertical(30 * S);
  }
  const { gap: GAP, ry: rowY } = vLayout;

  function cardBox(n) {
    const c = cards.get(n.id);
    return { x: n.x - c.w / 2, y: rowY.get(n.g), w: c.w, h: rowH.get(n.g) };
  }

  // Render SVG
  const out = [];
  const a = (s) => out.push(s);

  a(
    `<svg xmlns="http://www.w3.org/2000/svg" width="${W}mm" height="${H}mm" viewBox="0 0 ${W} ${H}" font-family="${FONT}">`
  );
  a(
    `<defs><filter id="sh" x="-10%" y="-10%" width="120%" height="130%">` +
      `<feDropShadow dx="0" dy="${(0.35 * S).toFixed(2)}" stdDeviation="${(0.45 * S).toFixed(2)}" flood-color="#5B4636" flood-opacity="0.18"/>` +
      `</filter>` +
      `<radialGradient id="paper" cx="50%" cy="45%" r="75%"><stop offset="0" stop-color="#FDFAF3"/>` +
      `<stop offset="1" stop-color="#F3EBDC"/></radialGradient></defs>`
  );
  a(`<rect width="${W}" height="${H}" fill="url(#paper)"/>`);

  // Ornate border
  if (options.border !== false) {
    a(
      `<rect x="${FRAME}" y="${FRAME}" width="${W - 2 * FRAME}" height="${H - 2 * FRAME}" fill="none" stroke="#A88B6A" stroke-width="${0.6 * S}"/>`
    );
    a(
      `<rect x="${FRAME + 1.6 * S}" y="${FRAME + 1.6 * S}" width="${W - 2 * FRAME - 3.2 * S}" height="${H - 2 * FRAME - 3.2 * S}" fill="none" stroke="#A88B6A" stroke-width="${0.25 * S}"/>`
    );
    for (const [cx, cy] of [
      [FRAME, FRAME],
      [W - FRAME, FRAME],
      [FRAME, H - FRAME],
      [W - FRAME, H - FRAME],
    ]) {
      a(
        `<rect x="${cx - 2 * S}" y="${cy - 2 * S}" width="${4 * S}" height="${4 * S}" fill="#F7F1E5" stroke="#A88B6A" stroke-width="${0.4 * S}" transform="rotate(45 ${cx} ${cy})"/>`
      );
    }
  }

  // Header
  const rd = personInfo(rootNode.person);
  const ty = FRAME + 17 * S;
  a(
    `<text x="${W / 2}" y="${ty}" text-anchor="middle" font-size="${4.2 * S}" letter-spacing="${1.6 * S}" fill="#8C6E4F">RODOKMEN</text>`
  );
  a(
    `<text x="${W / 2}" y="${ty + 13 * S}" text-anchor="middle" font-size="${13 * S}" fill="#2E241C">${esc(rd.name)}</text>`
  );

  const nAnc = stats.ancestorCount;
  const maxG = stats.maxGen;
  const subParts = [];
  if (rd.roz) subParts.push(`roz. ${rd.roz}`);
  if (nAnc > 0) {
    subParts.push(
      `${nAnc} ${predkuWord(nAnc)} v ${GEN_WORD[maxG] || `${maxG} generacích`}`
    );
  } else if (rootNode.person.years) {
    subParts.push(rootNode.person.years);
  }
  a(
    `<text x="${W / 2}" y="${ty + 22 * S}" text-anchor="middle" font-size="${4.6 * S}" font-style="italic" fill="#5A4A3E">${esc(subParts.join('  ·  '))}</text>`
  );

  const oy = ty + 27.5 * S;
  a(
    `<g stroke="#A88B6A" stroke-width="${0.3 * S}" fill="none">` +
      `<line x1="${W / 2 - 40 * S}" y1="${oy}" x2="${W / 2 - 4 * S}" y2="${oy}"/>` +
      `<line x1="${W / 2 + 4 * S}" y1="${oy}" x2="${W / 2 + 40 * S}" y2="${oy}"/>` +
      `<rect x="${W / 2 - 1.6 * S}" y="${oy - 1.6 * S}" width="${3.2 * S}" height="${3.2 * S}" fill="#A88B6A" transform="rotate(45 ${W / 2} ${oy})"/></g>`
  );
  if (dedication) {
    a(
      `<text x="${W / 2}" y="${oy + 8 * S}" text-anchor="middle" font-size="${4.4 * S}" font-style="italic" fill="#8C6E4F">${esc(dedication)}</text>`
    );
  }

  // Generation labels (left)
  for (let g = 1; g < NGEN; g++) {
    const cy = rowY.get(g) + rowH.get(g) / 2;
    const lx = FRAME + 6 * S;
    a(
      `<text x="${lx}" y="${cy - 1 * S}" font-size="${8 * S}" fill="#C9B79F" font-style="italic">${g}.</text>`
    );
    a(
      `<text x="${lx}" y="${cy + 4.2 * S}" font-size="${2.5 * S}" letter-spacing="${0.35 * S}" fill="#8C6E4F">${esc((GEN_NAME[g] || 'generace').toUpperCase())}</text>`
    );
    if (g >= 5) {
      a(
        `<text x="${lx}" y="${cy + 7.6 * S}" font-size="${2.5 * S}" letter-spacing="${0.35 * S}" fill="#8C6E4F">PŘEDKŮ</text>`
      );
    }
  }

  // Connectors & marriage pills
  const labels = [];
  const lw = 0.42 * S;
  for (const n of allNodes) {
    if (!n.parents.length) continue;
    const cb = cardBox(n);
    if (n.parents.length === 2) {
      const fb = cardBox(n.parents[0]);
      const mb = cardBox(n.parents[1]);
      const pg = n.parents[0].g;
      const barY = rowY.get(pg) + rowH.get(pg) / 2;
      a(
        `<line x1="${fb.x + fb.w}" y1="${barY}" x2="${mb.x}" y2="${barY}" stroke="${LINE_COLOR}" stroke-width="${lw}"/>`
      );
      const midx = (n.parents[0].x + n.parents[1].x) / 2;
      a(
        `<path d="M${midx},${barY} V${cb.y}" stroke="${LINE_COLOR}" stroke-width="${lw}" fill="none"/>`
      );
      a(
        `<circle cx="${midx}" cy="${barY}" r="${0.9 * S}" fill="#F7F1E5" stroke="${LINE_COLOR}" stroke-width="${lw}"/>`
      );
      const m = marriageText(n.parents[0].person, n.parents[1].person);
      if (m && pg <= 4) {
        labels.push({
          x: midx,
          y: rowY.get(pg) + rowH.get(pg) + Math.min(GAP * 0.45, 5.5 * S),
          t: m,
          sz: bodySize(pg) * 0.96,
        });
      }
    } else {
      const pb = cardBox(n.parents[0]);
      a(
        `<line x1="${n.parents[0].x}" y1="${pb.y + pb.h}" x2="${n.parents[0].x}" y2="${cb.y}" stroke="${LINE_COLOR}" stroke-width="${lw}"/>`
      );
    }
  }

  for (const lb of labels) {
    const sym = lb.t.slice(0, 1);
    const rest = lb.t.slice(2);
    const tw = textWidth(rest, lb.sz, 'i') + lb.sz * 1.3;
    a(
      `<rect x="${lb.x - tw / 2 - 1.4 * S}" y="${lb.y - lb.sz * 0.95}" width="${tw + 2.8 * S}" height="${lb.sz * 1.45}" rx="${lb.sz * 0.7}" fill="#F8F2E6" stroke="#D8C7AE" stroke-width="${0.2 * S}"/>`
    );
    a(
      `<text x="${lb.x}" y="${lb.y}" text-anchor="middle" font-size="${lb.sz}" fill="#6B5644" font-style="italic"><tspan font-family="${SYM}" font-style="normal">${sym}</tspan> ${esc(rest)}</text>`
    );
  }

  // Cards
  for (const n of allNodes) {
    const { x, y, w, h } = cardBox(n);
    const c = cards.get(n.id);
    const col = colorOf(n);
    const isRoot = n.id === rootNode.id;
    const r = Math.min(1.6 * S, w / 3, h / 3);
    const fill = isRoot ? '#5B4636' : '#FFFDF8';
    a(
      `<g filter="url(#sh)"><rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${r}" fill="${fill}" stroke="${isRoot ? '#3F2F23' : col}" stroke-opacity="0.55" stroke-width="${0.3 * S}"/></g>`
    );
    if (!isRoot) {
      a(
        `<path d="M${x},${y + r} a${r},${r} 0 0 1 ${r},${-r} h${w - 2 * r} a${r},${r} 0 0 1 ${r},${r} v${Math.min(0.6 * S, h * 0.12)} h${-w} z" fill="${col}"/>`
      );
    }
    let tyCard = y + c.pad + c.accentH + (h - c.h) / 2;
    for (const line of c.lines) {
      tyCard += line.gap + line.sz * 0.95;
      const attrs =
        line.st === 'b'
          ? ' font-weight="bold"'
          : line.st === 'i'
          ? ' font-style="italic"'
          : '';
      const fc = isRoot ? (line.st !== 'i' ? '#FFF8EC' : '#E9D9C2') : line.fc;
      a(
        `<text x="${n.x}" y="${tyCard.toFixed(2)}" text-anchor="middle" font-size="${line.sz.toFixed(2)}"${attrs} fill="${fc}">${esc(line.t)}</text>`
      );
      tyCard += line.sz * 0.27;
    }
  }

  // Side panels flanking root card (summary left, QR + URL right)
  const rb = cardBox(rootNode);
  const panelW = 92 * S;
  const panelH = Math.max(rb.h, 24 * S);
  const panelY = rb.y + (rb.h - panelH) / 2;

  if (qrUrl) {
    const qx = Math.min(W - MARGIN - panelW - 2 * S, rootNode.x + rb.w / 2 + 16 * S);
    if (qx >= rootNode.x + rb.w / 2 + 6 * S) {
      const qrSz = 17.5 * S;
      const qrx = qx + 4.0 * S;
      const qry = panelY + (panelH - qrSz) / 2;
      const cleanUrl = qrUrl.replace(/^https?:\/\//, '').replace(/\/$/, '');
      a(`<a href="${esc(qrUrl)}" target="_blank" style="text-decoration:none;">`);
      a(
        `<g filter="url(#sh)"><rect x="${qx}" y="${panelY}" width="${panelW}" height="${panelH}" rx="${1.6 * S}" fill="#FFFDF8" stroke="#A88B6A" stroke-opacity="0.65" stroke-width="${0.35 * S}"/></g>`
      );
      a(
        `<rect x="${qrx - 1.2 * S}" y="${qry - 1.2 * S}" width="${qrSz + 2.4 * S}" height="${qrSz + 2.4 * S}" rx="${1.0 * S}" fill="#FFFFFF" stroke="#D8C7AE" stroke-width="${0.25 * S}"/>`
      );
      a(qrSvgPath(qrUrl, qrx, qry, qrSz, '#2E241C'));
      const tx = qx + qrSz + 7.8 * S;
      a(
        `<text x="${tx}" y="${panelY + panelH * 0.3}" font-size="${2.6 * S}" letter-spacing="${0.4 * S}" fill="#8C6E4F">RODINNÝ WEB</text>`
      );
      a(
        `<text x="${tx}" y="${panelY + panelH * 0.55}" font-size="${3.5 * S}" font-weight="bold" fill="#2E241C">${esc(cleanUrl)}</text>`
      );
      a(
        `<text x="${tx}" y="${panelY + panelH * 0.78}" font-size="${2.45 * S}" font-style="italic" fill="#5A4A3E">Příběhy rodu · fotografie · matriky</text>`
      );
      a('</a>');
    }
  }

  const bx = Math.max(X0 + 2 * S, rootNode.x - rb.w / 2 - 16 * S - panelW);
  if (bx + panelW <= rootNode.x - rb.w / 2 - 6 * S) {
    const btx = bx + panelW / 2 + 1.2 * S;
    a(
      `<g filter="url(#sh)"><rect x="${bx}" y="${panelY}" width="${panelW}" height="${panelH}" rx="${1.6 * S}" fill="#FFFDF8" stroke="#A88B6A" stroke-opacity="0.65" stroke-width="${0.35 * S}"/></g>`
    );
    a(
      `<path d="M${bx},${panelY + 1.6 * S} a${1.6 * S},${1.6 * S} 0 0 1 ${1.6 * S},${-1.6 * S} h${2.0 * S} v${panelH} h${-2.0 * S} a${1.6 * S},${1.6 * S} 0 0 1 ${-1.6 * S},${-1.6 * S} z" fill="#8C6E4F"/>`
    );
    a(
      `<text x="${btx}" y="${panelY + panelH * 0.3}" text-anchor="middle" font-size="${2.6 * S}" letter-spacing="${0.4 * S}" fill="#8C6E4F">PŘÍMÁ LINIE PŘEDKŮ</text>`
    );
    const summaryMain =
      nAnc > 0
        ? `${nAnc} ${predkuWord(nAnc)} v ${maxG} generacích`
        : 'Výchozí osoba';
    a(
      `<text x="${btx}" y="${panelY + panelH * 0.55}" text-anchor="middle" font-size="${3.5 * S}" font-weight="bold" fill="#2E241C">${esc(summaryMain)}</text>`
    );
    a(
      `<text x="${btx}" y="${panelY + panelH * 0.78}" text-anchor="middle" font-size="${2.45 * S}" font-style="italic" fill="#5A4A3E">Sestaveno z matrik a rodinného archivu</text>`
    );
  }

  // Legend
  if (legendItems.length > 0) {
    if (LEGEND_LEFT) {
      const lx = X0 + 2 * S;
      const ly = legY0 + 3 * S;
      a(
        `<text x="${lx}" y="${ly}" font-size="${2.8 * S}" letter-spacing="${0.5 * S}" fill="#8C6E4F">RODY A VĚTVE</text>`
      );
      a(
        `<line x1="${lx}" y1="${ly + 2 * S}" x2="${lx + 40 * S}" y2="${ly + 2 * S}" stroke="#C9B79F" stroke-width="${0.25 * S}"/>`
      );
      legendItems.forEach((it, i) => {
        const iy = ly + 9 * S + i * LEG_ITEM_H;
        a(
          `<rect x="${lx}" y="${iy - 3.2 * S}" width="${4 * S}" height="${4 * S}" rx="${0.7 * S}" fill="${it.col}"/>`
        );
        a(
          `<text x="${lx + 6.5 * S}" y="${iy}" font-size="${3.8 * S}" font-weight="bold" fill="#2E241C">${esc(it.title)}</text>`
        );
        if (it.desc) {
          const line = wrapText(it.desc, 2.9 * S, LEG_W - 8 * S, 'i', 1)[0] || '';
          a(
            `<text x="${lx + 6.5 * S}" y="${iy + 4.2 * S}" font-size="${2.9 * S}" font-style="italic" fill="#5A4A3E">${esc(line)}</text>`
          );
        }
      });
    } else {
      const ly = H - FRAME - 26 * S + 7 * S;
      const cell = (W - 2 * MARGIN) / legendItems.length;
      const titleSz = Math.min(3.6, Math.max(2.6, (cell / S) * 0.055)) * S;
      legendItems.forEach((it, i) => {
        const cx = MARGIN + cell * i + cell / 2;
        const tw = textWidth(it.title, titleSz, 'b');
        a(
          `<rect x="${cx - tw / 2 - 5.5 * S}" y="${ly - titleSz * 0.85}" width="${3.4 * S}" height="${3.4 * S}" rx="${0.6 * S}" fill="${it.col}"/>`
        );
        a(
          `<text x="${cx}" y="${ly}" text-anchor="middle" font-size="${titleSz}" font-weight="bold" fill="#2E241C">${esc(it.title)}</text>`
        );
        if (it.desc) {
          wrapText(it.desc, 2.6 * S, cell - 6 * S, 'i', 2).forEach((t, j) => {
            a(
              `<text x="${cx}" y="${ly + 4.2 * S + j * 3.3 * S}" text-anchor="middle" font-size="${2.6 * S}" font-style="italic" fill="#5A4A3E">${esc(t)}</text>`
            );
          });
        }
      });
    }
  }

  // Footer
  const foot = `Sestaveno z matričních zápisů státních oblastních archivů a rodinných vzpomínek  ·  stav k ${dateStr}`;
  a(
    `<text x="${W / 2}" y="${H - FRAME - 4.2 * S}" text-anchor="middle" font-size="${2.6 * S}" fill="#8C6E4F" letter-spacing="${0.15 * S}">${esc(foot)}</text>`
  );
  a('</svg>');

  return {
    svg: out.join('\n'),
    widthMm: W,
    heightMm: H,
    paper,
    stats,
  };
}
