function flag(parent, code, x, y, w) { const h = w * 2 / 3, g = S('g', {}, parent), r = 10;
  const clip = 'fc' + code + Math.round(x) + Math.round(y) + Math.round(Math.random() * 1e6); const cp = S('clipPath', { id: clip }, DEFS); S('rect', { x, y, width: w, height: h, rx: r }, cp);
  const c = S('g', { 'clip-path': `url(#${clip})` }, g);
  const V = cols => cols.forEach((col, i) => S('rect', { x: x + i * w / cols.length, y, width: w / cols.length + .5, height: h, fill: col }, c));
  const H = (cols, wts) => { wts = wts || cols.map(() => 1); const tot = wts.reduce((a, b) => a + b); let yy = y; cols.forEach((col, i) => { const hh = h * wts[i] / tot; S('rect', { x, y: yy, width: w, height: hh + .5, fill: col }, c); yy += hh; }); };
  const X = (bg, fg) => { S('rect', { x, y, width: w, height: h, fill: bg }, c); S('rect', { x: x + w * .28, y, width: h * .18, height: h, fill: fg }, c); S('rect', { x, y: y + h * .41, width: w, height: h * .18, fill: fg }, c); };
  ({ FR: () => V(['#0055A4', '#FFFFFF', '#EF4135']), IT: () => V(['#009246', '#FFFFFF', '#CE2B37']), BE: () => V(['#000000', '#FDDA24', '#EF3340']), IE: () => V(['#169B62', '#FFFFFF', '#FF883E']),
     DE: () => H(['#000000', '#DD0000', '#FFCE00']), AT: () => H(['#ED2939', '#FFFFFF', '#ED2939']), NL: () => H(['#AE1C28', '#FFFFFF', '#21468B']), PL: () => H(['#FFFFFF', '#DC143C']),
     ES: () => H(['#AA151B', '#F1BF00', '#AA151B'], [1, 2, 1]), DK: () => X('#C8102E', '#FFFFFF'), SE: () => X('#006AA7', '#FECC00'),
     NO: () => { X('#BA0C2F', '#FFFFFF'); S('rect', { x: x + w * .28 + h * .045, y, width: h * .09, height: h, fill: '#00205B' }, c); S('rect', { x, y: y + h * .455, width: w, height: h * .09, fill: '#00205B' }, c); },
     GB: () => { S('rect', { x, y, width: w, height: h, fill: '#012169' }, c); S('path', { d: `M${x} ${y} L${x + w} ${y + h} M${x + w} ${y} L${x} ${y + h}`, stroke: '#fff', 'stroke-width': h * .2 }, c); S('path', { d: `M${x} ${y} L${x + w} ${y + h} M${x + w} ${y} L${x} ${y + h}`, stroke: '#C8102E', 'stroke-width': h * .07 }, c); S('rect', { x: x + w / 2 - h * .17, y, width: h * .34, height: h, fill: '#fff' }, c); S('rect', { x, y: y + h / 2 - h * .17, width: w, height: h * .34, fill: '#fff' }, c); S('rect', { x: x + w / 2 - h * .1, y, width: h * .2, height: h, fill: '#C8102E' }, c); S('rect', { x, y: y + h / 2 - h * .1, width: w, height: h * .2, fill: '#C8102E' }, c); },
     CZ: () => { H(['#FFFFFF', '#D7141A']); S('path', { d: `M${x} ${y} L${x + w * .5} ${y + h / 2} L${x} ${y + h} Z`, fill: '#11457E' }, c); },
     CH: () => { S('rect', { x, y, width: w, height: h, fill: '#DA291C' }, c); const cx = x + w / 2, cy = y + h / 2, a = h * .55, b = h * .18; S('rect', { x: cx - b / 2, y: cy - a / 2, width: b, height: a, fill: '#fff' }, c); S('rect', { x: cx - a / 2, y: cy - b / 2, width: a, height: b, fill: '#fff' }, c); } })[code]();
  S('rect', { x, y, width: w, height: h, rx: r, fill: 'none', stroke: 'rgba(0,0,0,.12)', 'stroke-width': 2 }, g);
  return g; }

function star(p, cx, cy, r, n, ri, attrs) { let d = ''; for (let i = 0; i < n * 2; i++) { const a = -Math.PI / 2 + i * Math.PI / n, rr = i % 2 ? r * ri : r; d += (i ? 'L' : 'M') + (cx + Math.cos(a) * rr).toFixed(2) + ' ' + (cy + Math.sin(a) * rr).toFixed(2); } return S('path', Object.assign({ d: d + 'Z' }, attrs), p); }
function ujack(c, x, y, w, h) { S('rect', { x, y, width: w, height: h, fill: '#012169' }, c);
  S('path', { d: `M${x} ${y} L${x + w} ${y + h} M${x + w} ${y} L${x} ${y + h}`, stroke: '#fff', 'stroke-width': h * .2 }, c); S('path', { d: `M${x} ${y} L${x + w} ${y + h} M${x + w} ${y} L${x} ${y + h}`, stroke: '#C8102E', 'stroke-width': h * .07 }, c);
  S('rect', { x: x + w / 2 - h * .17, y, width: h * .34, height: h, fill: '#fff' }, c); S('rect', { x, y: y + h / 2 - h * .17, width: w, height: h * .34, fill: '#fff' }, c);
  S('rect', { x: x + w / 2 - h * .1, y, width: h * .2, height: h, fill: '#C8102E' }, c); S('rect', { x, y: y + h / 2 - h * .1, width: w, height: h * .2, fill: '#C8102E' }, c); }

const Vs = (c, x, y, w, h, cols, wts) => { wts = wts || cols.map(() => 1); const t = wts.reduce((a, b) => a + b); let xx = x; cols.forEach((col, i) => { const ww = w * wts[i] / t; S('rect', { x: xx, y, width: ww + .5, height: h, fill: col }, c); xx += ww; }); };
const Hs = (c, x, y, w, h, cols, wts) => { wts = wts || cols.map(() => 1); const t = wts.reduce((a, b) => a + b); let yy = y; cols.forEach((col, i) => { const hh = h * wts[i] / t; S('rect', { x, y: yy, width: w, height: hh + .5, fill: col }, c); yy += hh; }); };
const Xs = (c, x, y, w, h, bg, fg, inner) => { S('rect', { x, y, width: w, height: h, fill: bg }, c); const bx = x + w * .28, b = h * .2; S('rect', { x: bx, y, width: b, height: h, fill: fg }, c); S('rect', { x, y: y + h / 2 - b / 2, width: w, height: b, fill: fg }, c);
  if (inner) { const b2 = h * .1; S('rect', { x: bx + (b - b2) / 2, y, width: b2, height: h, fill: inner }, c); S('rect', { x, y: y + h / 2 - b2 / 2, width: w, height: b2, fill: inner }, c); } };
const FX2 = {
  HU: (c, x, y, w, h) => Hs(c, x, y, w, h, ['#CD2A3E', '#FFFFFF', '#436F4D']),
  MM: (c, x, y, w, h) => { Hs(c, x, y, w, h, ['#FECB00', '#34B233', '#EA2839']); star(c, x + w / 2, y + h * .55, h * .36, 5, .38, { fill: '#FFFFFF' }); },
  LA: (c, x, y, w, h) => { Hs(c, x, y, w, h, ['#CE1126', '#002868', '#CE1126'], [1, 2, 1]); S('circle', { cx: x + w / 2, cy: y + h / 2, r: h * .2, fill: '#FFFFFF' }, c); },
  MU: (c, x, y, w, h) => Hs(c, x, y, w, h, ['#EA2839', '#1A206D', '#FFD500', '#00A551']),
  BJ: (c, x, y, w, h) => { S('rect', { x, y, width: w, height: h / 2 + .5, fill: '#FCD116' }, c); S('rect', { x, y: y + h / 2, width: w, height: h / 2, fill: '#E8112D' }, c); S('rect', { x, y, width: w * .4, height: h, fill: '#008751' }, c); },
  MC: (c, x, y, w, h) => Hs(c, x, y, w, h, ['#CE1126', '#FFFFFF']),
  GR: (c, x, y, w, h) => { for (let k = 0; k < 9; k++) S('rect', { x, y: y + k * h / 9, width: w, height: h / 9 + .5, fill: k % 2 ? '#FFFFFF' : '#0D5EAF' }, c); const q = h * 5 / 9; S('rect', { x, y, width: q, height: q, fill: '#0D5EAF' }, c); S('rect', { x: x + q * .4, y, width: q * .2, height: q, fill: '#fff' }, c); S('rect', { x, y: y + q * .4, width: q, height: q * .2, fill: '#fff' }, c); },
  LU: (c, x, y, w, h) => Hs(c, x, y, w, h, ['#EF3340', '#FFFFFF', '#00A3E0']),
  BD: (c, x, y, w, h, R) => { R('#006A4E'); S('circle', { cx: x + w * .45, cy: y + h / 2, r: h * .3, fill: '#F42A41' }, c); },
  CI: (c, x, y, w, h) => Vs(c, x, y, w, h, ['#F77F00', '#FFFFFF', '#009E60']),
  TD: (c, x, y, w, h) => Vs(c, x, y, w, h, ['#002664', '#FECB00', '#C60C30']),
  GH: (c, x, y, w, h) => { Hs(c, x, y, w, h, ['#CE1126', '#FCD116', '#006B3F']); star(c, x + w / 2, y + h / 2, h * .16, 5, .38, { fill: '#000' }); },
  SN: (c, x, y, w, h) => { Vs(c, x, y, w, h, ['#00853F', '#FDEF42', '#E31B23']); star(c, x + w / 2, y + h / 2, h * .14, 5, .38, { fill: '#00853F' }); },
  ML: (c, x, y, w, h) => Vs(c, x, y, w, h, ['#14B53A', '#FCD116', '#CE1126']),
  GN: (c, x, y, w, h) => Vs(c, x, y, w, h, ['#CE1126', '#FCD116', '#009460']),
  IL: (c, x, y, w, h, R) => { R('#FFFFFF'); S('rect', { x, y: y + h * .1, width: w, height: h * .15, fill: '#0038B8' }, c); S('rect', { x, y: y + h * .75, width: w, height: h * .15, fill: '#0038B8' }, c);
    const cx = x + w / 2, cy = y + h / 2, r = h * .2; [0, Math.PI].forEach(o => S('path', { d: [0, 1, 2].map(k => { const a = o - Math.PI / 2 + k * 2 * Math.PI / 3; return (k ? 'L' : 'M') + (cx + Math.cos(a) * r) + ' ' + (cy + Math.sin(a) * r); }).join(' ') + 'Z', fill: 'none', stroke: '#0038B8', 'stroke-width': h * .035 }, c)); },
  BS: (c, x, y, w, h) => { Hs(c, x, y, w, h, ['#00778B', '#FFC72C', '#00778B']); S('path', { d: `M${x} ${y} L${x + w * .43} ${y + h / 2} L${x} ${y + h} Z`, fill: '#000' }, c); },
  CM: (c, x, y, w, h) => { Vs(c, x, y, w, h, ['#007A5E', '#CE1126', '#FCD116']); star(c, x + w / 2, y + h / 2, h * .14, 5, .38, { fill: '#FCD116' }); },
  SC: (c, x, y, w, h, R) => { R('#FFFFFF'); const ox = x, oy = y + h; const pts = [[x, y, x + w / 3, y, '#003F87'], [x + w / 3, y, x + w * 2 / 3, y, '#FCD856'], [x + w * 2 / 3, y, x + w, y, '#D62828'], [x + w, y, x + w, y + h / 3, '#FFFFFF'], [x + w, y + h / 3, x + w, y + h * 2 / 3, '#007A3D'], [x + w, y + h * 2 / 3, x + w, y + h, '#007A3D']];
    [[x, y, x + w / 3, y, '#003F87'], [x + w / 3, y, x + w * 2 / 3, y, '#FCD856'], [x + w * 2 / 3, y, x + w, y + h / 3, '#D62828'], [x + w, y + h / 3, x + w, y + h * 2 / 3, '#FFFFFF'], [x + w, y + h * 2 / 3, x + w, y + h, '#007A3D']].forEach(([x1, y1, x2, y2, col]) => S('path', { d: `M${ox} ${oy} L${x1} ${y1} L${x2} ${y2} Z`, fill: col }, c));
    S('path', { d: `M${ox} ${oy} L${x + w * 2 / 3} ${y} L${x + w} ${y} L${x + w} ${y + h / 3} Z`, fill: '#D62828' }, c); },
  PW: (c, x, y, w, h, R) => { R('#4AADD6'); S('circle', { cx: x + w * .45, cy: y + h / 2, r: h * .3, fill: '#FFDE00' }, c); },
  HT: (c, x, y, w, h) => { Hs(c, x, y, w, h, ['#00209F', '#D21034']); S('rect', { x: x + w * .36, y: y + h * .3, width: w * .28, height: h * .4, fill: '#FFFFFF' }, c); S('path', { d: `M${x + w / 2} ${y + h * .36} L${x + w / 2} ${y + h * .6}`, stroke: '#2E7D32', 'stroke-width': h * .03 }, c); S('ellipse', { cx: x + w / 2, cy: y + h * .38, rx: w * .06, ry: h * .05, fill: '#2E7D32' }, c); S('rect', { x: x + w * .42, y: y + h * .58, width: w * .16, height: h * .06, fill: '#1B5E20' }, c); },
  LI: (c, x, y, w, h) => { Hs(c, x, y, w, h, ['#002B7F', '#CE1126']); const cx = x + w * .22, cy = y + h * .24, s = h * .16; S('path', { d: `M${cx - s} ${cy + s * .5} L${cx - s} ${cy - s * .4} L${cx - s * .5} ${cy} L${cx} ${cy - s * .7} L${cx + s * .5} ${cy} L${cx + s} ${cy - s * .4} L${cx + s} ${cy + s * .5} Z`, fill: '#FFD83D', stroke: '#7A5C00', 'stroke-width': h * .008 }, c); S('circle', { cx, cy: cy - s * .85, r: s * .14, fill: '#FFD83D' }, c); },
  QA: (c, x, y, w, h, R) => { R('#8A1538'); let d = `M${x} ${y} L${x + w * .36} ${y}`; for (let k = 0; k < 9; k++) { const y0 = y + k * h / 9; d += ` L${x + w * .44} ${y0 + h / 18} L${x + w * .36} ${y0 + h / 9}`; } d += ` L${x} ${y + h} Z`; S('path', { d, fill: '#FFFFFF' }, c); },
  BH: (c, x, y, w, h, R) => { R('#CE1126'); let d = `M${x} ${y} L${x + w * .25} ${y}`; for (let k = 0; k < 5; k++) { const y0 = y + k * h / 5; d += ` L${x + w * .38} ${y0 + h / 10} L${x + w * .25} ${y0 + h / 5}`; } d += ` L${x} ${y + h} Z`; S('path', { d, fill: '#FFFFFF' }, c); },
  AE: (c, x, y, w, h) => { Hs(c, x, y, w, h, ['#00732F', '#FFFFFF', '#000000']); S('rect', { x, y, width: w * .25, height: h, fill: '#FF0000' }, c); },
  KW: (c, x, y, w, h) => { Hs(c, x, y, w, h, ['#007A3D', '#FFFFFF', '#CE1126']); S('path', { d: `M${x} ${y} L${x + w * .25} ${y + h / 3} L${x + w * .25} ${y + h * 2 / 3} L${x} ${y + h} Z`, fill: '#000000' }, c); },
  NE: (c, x, y, w, h) => { Hs(c, x, y, w, h, ['#E05206', '#FFFFFF', '#0DB02B']); S('circle', { cx: x + w / 2, cy: y + h / 2, r: h * .12, fill: '#E05206' }, c); },
  LR: (c, x, y, w, h) => { for (let k = 0; k < 11; k++) S('rect', { x, y: y + k * h / 11, width: w, height: h / 11 + .5, fill: k % 2 ? '#FFFFFF' : '#BF0A30' }, c); const q = h * 5 / 11; S('rect', { x, y, width: q, height: q, fill: '#002868' }, c); star(c, x + q / 2, y + q / 2, q * .32, 5, .38, { fill: '#fff' }); },
  PR: (c, x, y, w, h) => { for (let k = 0; k < 5; k++) S('rect', { x, y: y + k * h / 5, width: w, height: h / 5 + .5, fill: k % 2 ? '#FFFFFF' : '#ED0000' }, c); S('path', { d: `M${x} ${y} L${x + w * .43} ${y + h / 2} L${x} ${y + h} Z`, fill: '#0050F0' }, c); star(c, x + w * .15, y + h / 2, h * .13, 5, .38, { fill: '#fff' }); },
  UY: (c, x, y, w, h) => { for (let k = 0; k < 9; k++) S('rect', { x, y: y + k * h / 9, width: w, height: h / 9 + .5, fill: k % 2 ? '#0038A8' : '#FFFFFF' }, c); const q = h * 5 / 9; S('rect', { x, y, width: q, height: q, fill: '#FFFFFF' }, c); star(c, x + q / 2, y + q / 2, q * .36, 16, .62, { fill: '#FCD116', stroke: '#7B3F00', 'stroke-width': h * .004 }); S('circle', { cx: x + q / 2, cy: y + q / 2, r: q * .16, fill: '#FCD116', stroke: '#7B3F00', 'stroke-width': h * .004 }, c); },
  VE: (c, x, y, w, h) => { Hs(c, x, y, w, h, ['#FFCC00', '#00247D', '#CF142B']); for (let k = 0; k < 8; k++) { const a = Math.PI * (1.15 + k * .7 / 7); star(c, x + w / 2 + Math.cos(a) * h * .3, y + h * .66 + Math.sin(a) * h * .3, h * .035, 5, .38, { fill: '#fff' }); } },
  YE: (c, x, y, w, h) => Hs(c, x, y, w, h, ['#CE1126', '#FFFFFF', '#000000']),
  BO: (c, x, y, w, h) => Hs(c, x, y, w, h, ['#D52B1E', '#F9E300', '#007934']),
  ID: (c, x, y, w, h) => Hs(c, x, y, w, h, ['#CE1126', '#FFFFFF']),
  UZ: (c, x, y, w, h) => { Hs(c, x, y, w, h, ['#0099B5', '#CE1126', '#FFFFFF', '#CE1126', '#1EB53A'], [10, 1, 8, 1, 10]); S('circle', { cx: x + w * .12, cy: y + h * .17, r: h * .1, fill: '#fff' }, c); S('circle', { cx: x + w * .145, cy: y + h * .17, r: h * .085, fill: '#0099B5' }, c);
    for (let r = 0; r < 3; r++) for (let k = 0; k < 4; k++) if (r > 0 || k > 1) star(c, x + w * (.22 + k * .065), y + h * (.08 + r * .09), h * .025, 5, .38, { fill: '#fff' }); },
  FJ: (c, x, y, w, h, R) => { R('#68BFE5'); ujack(c, x, y, w / 2, h / 2); const sx = x + w * .75, sy = y + h * .5; S('path', { d: `M${sx - h * .15} ${sy - h * .2} L${sx + h * .15} ${sy - h * .2} L${sx + h * .15} ${sy + h * .05} Q${sx} ${sy + h * .28} ${sx - h * .15} ${sy + h * .05} Z`, fill: '#fff', stroke: '#C8102E', 'stroke-width': h * .01 }, c); S('rect', { x: sx - h * .15, y: sy - h * .2, width: h * .3, height: h * .07, fill: '#C8102E' }, c); S('rect', { x: sx - h * .012, y: sy - h * .13, width: h * .024, height: h * .3, fill: '#C8102E' }, c); },
  PY: (c, x, y, w, h) => { Hs(c, x, y, w, h, ['#D52B1E', '#FFFFFF', '#0038A8']); S('circle', { cx: x + w / 2, cy: y + h / 2, r: h * .1, fill: '#fff', stroke: '#1B5E20', 'stroke-width': h * .012 }, c); star(c, x + w / 2, y + h / 2, h * .04, 5, .38, { fill: '#FCD116' }); },
  TV: (c, x, y, w, h, R) => { R('#5B97B1'); ujack(c, x, y, w / 2, h / 2); [[.55, .3], [.62, .6], [.7, .2], [.72, .45], [.8, .75], [.85, .3], [.9, .55], [.6, .85], [.92, .15]].forEach(([a, b]) => star(c, x + w * a, y + h * b, h * .045, 5, .38, { fill: '#FFCE00' })); },
  DJ: (c, x, y, w, h) => { Hs(c, x, y, w, h, ['#6AB2E7', '#12AD2B']); S('path', { d: `M${x} ${y} L${x + w * .43} ${y + h / 2} L${x} ${y + h} Z`, fill: '#FFFFFF' }, c); star(c, x + w * .14, y + h / 2, h * .1, 5, .38, { fill: '#D7141A' }); },
  NR: (c, x, y, w, h, R) => { R('#002B7F'); S('rect', { x, y: y + h * .46, width: w, height: h * .08, fill: '#FFC61E' }, c); star(c, x + w * .25, y + h * .73, h * .1, 12, .55, { fill: '#fff' }); },
  MH: (c, x, y, w, h, R) => { R('#003893'); S('path', { d: `M${x} ${y + h} L${x + w} ${y + h * .05} L${x + w} ${y + h * .2} Z`, fill: '#DD7500' }, c); S('path', { d: `M${x} ${y + h} L${x + w} ${y + h * .2} L${x + w} ${y + h * .35} Z`, fill: '#FFFFFF' }, c); star(c, x + w * .2, y + h * .28, h * .13, 24, .55, { fill: '#fff' }); },
  KM: (c, x, y, w, h) => { Hs(c, x, y, w, h, ['#FFC61E', '#FFFFFF', '#CE1126', '#3A75C4']); S('path', { d: `M${x} ${y} L${x + w * .43} ${y + h / 2} L${x} ${y + h} Z`, fill: '#3D8E33' }, c); S('circle', { cx: x + w * .11, cy: y + h / 2, r: h * .14, fill: '#fff' }, c); S('circle', { cx: x + w * .145, cy: y + h / 2, r: h * .125, fill: '#3D8E33' }, c); [-.12, -.04, .04, .12].forEach(o => star(c, x + w * .19, y + h * (.5 + o), h * .022, 5, .38, { fill: '#fff' })); },
  ST: (c, x, y, w, h) => { Hs(c, x, y, w, h, ['#12AD2B', '#FFCE00', '#12AD2B'], [2, 3, 2]); S('path', { d: `M${x} ${y} L${x + w * .3} ${y + h / 2} L${x} ${y + h} Z`, fill: '#D21034' }, c); star(c, x + w * .5, y + h / 2, h * .11, 5, .38, { fill: '#000' }); star(c, x + w * .72, y + h / 2, h * .11, 5, .38, { fill: '#000' }); },
  RU: (c, x, y, w, h) => Hs(c, x, y, w, h, ['#FFFFFF', '#0039A6', '#D52B1E']),
  UA: (c, x, y, w, h) => Hs(c, x, y, w, h, ['#0057B7', '#FFD700']),
  JP: (c, x, y, w, h, R) => { R('#FFFFFF'); S('circle', { cx: x + w / 2, cy: y + h / 2, r: h * .3, fill: '#BC002D' }, c); },
  CN: (c, x, y, w, h, R) => { R('#EE1C25'); star(c, x + w * .17, y + h * .25, h * .15, 5, .38, { fill: '#FFFF00' }); [[.33, .1], [.4, .2], [.4, .35], [.33, .45]].forEach(([a, b]) => star(c, x + w * a, y + h * b, h * .05, 5, .38, { fill: '#FFFF00' })); },
  IN: (c, x, y, w, h) => { Hs(c, x, y, w, h, ['#FF9933', '#FFFFFF', '#138808']); const cx = x + w / 2, cy = y + h / 2, r = h * .13; S('circle', { cx, cy, r, fill: 'none', stroke: '#000080', 'stroke-width': h * .02 }, c);
    for (let k = 0; k < 12; k++) { const a = k * Math.PI / 12; S('path', { d: `M${cx - Math.cos(a) * r} ${cy - Math.sin(a) * r} L${cx + Math.cos(a) * r} ${cy + Math.sin(a) * r}`, stroke: '#000080', 'stroke-width': h * .008 }, c); } },
  TH: (c, x, y, w, h) => Hs(c, x, y, w, h, ['#A51931', '#F4F5F8', '#2D2A4A', '#F4F5F8', '#A51931'], [1, 1, 2, 1, 1]),
  EG: (c, x, y, w, h) => { Hs(c, x, y, w, h, ['#CE1126', '#FFFFFF', '#000000']); const cx = x + w / 2, cy = y + h / 2, s = h * .1; S('path', { d: `M${cx} ${cy - s} L${cx + s * .9} ${cy + s * .9} L${cx} ${cy + s * .5} L${cx - s * .9} ${cy + s * .9} Z`, fill: '#C09300' }, c); },
  NG: (c, x, y, w, h) => Vs(c, x, y, w, h, ['#008751', '#FFFFFF', '#008751']),
  US: (c, x, y, w, h) => { for (let k = 0; k < 13; k++) S('rect', { x, y: y + k * h / 13, width: w, height: h / 13 + .5, fill: k % 2 ? '#FFFFFF' : '#B22234' }, c);
    const cw = w * .4, ch = h * 7 / 13; S('rect', { x, y, width: cw, height: ch, fill: '#3C3B6E' }, c);
    for (let r = 0; r < 9; r++) for (let k = 0; k < (r % 2 ? 5 : 6); k++) star(c, x + cw * ((r % 2 ? 2 : 1) + k * 2) / 12, y + ch * (r + 1) / 10, h * .022, 5, .4, { fill: '#fff' }); },
  MX: (c, x, y, w, h) => { Vs(c, x, y, w, h, ['#006847', '#FFFFFF', '#CE1126']); const cx = x + w / 2, cy = y + h / 2; S('ellipse', { cx, cy: cy + h * .02, rx: h * .1, ry: h * .12, fill: '#8C5A2B' }, c); S('path', { d: `M${cx - h * .13} ${cy + h * .1} Q${cx} ${cy + h * .2} ${cx + h * .13} ${cy + h * .1}`, stroke: '#3B7A3B', 'stroke-width': h * .025, fill: 'none' }, c); },
  AR: (c, x, y, w, h) => { Hs(c, x, y, w, h, ['#74ACDF', '#FFFFFF', '#74ACDF']); star(c, x + w / 2, y + h / 2, h * .13, 16, .6, { fill: '#F6B40E' }); S('circle', { cx: x + w / 2, cy: y + h / 2, r: h * .065, fill: '#F6B40E', stroke: '#85340A', 'stroke-width': h * .006 }, c); },
  CL: (c, x, y, w, h) => { Hs(c, x, y, w, h, ['#FFFFFF', '#D52B1E']); S('rect', { x, y, width: h / 2, height: h / 2, fill: '#0039A6' }, c); star(c, x + h / 4, y + h / 4, h * .1, 5, .38, { fill: '#fff' }); },
  CO: (c, x, y, w, h) => Hs(c, x, y, w, h, ['#FCD116', '#003893', '#CE1126'], [2, 1, 1]),
  PE: (c, x, y, w, h) => Vs(c, x, y, w, h, ['#D91023', '#FFFFFF', '#D91023']),
  CU: (c, x, y, w, h) => { for (let k = 0; k < 5; k++) S('rect', { x, y: y + k * h / 5, width: w, height: h / 5 + .5, fill: k % 2 ? '#FFFFFF' : '#002A8F' }, c);
    S('path', { d: `M${x} ${y} L${x + w * .43} ${y + h / 2} L${x} ${y + h} Z`, fill: '#CF142B' }, c); star(c, x + w * .15, y + h / 2, h * .13, 5, .38, { fill: '#fff' }); },
  JM: (c, x, y, w, h, R) => { R('#009B3A'); S('path', { d: `M${x} ${y} L${x + w / 2} ${y + h / 2} L${x} ${y + h} Z M${x + w} ${y} L${x + w / 2} ${y + h / 2} L${x + w} ${y + h} Z`, fill: '#000' }, c);
    S('path', { d: `M${x} ${y} L${x + w} ${y + h} M${x + w} ${y} L${x} ${y + h}`, stroke: '#FED100', 'stroke-width': h * .13 }, c); },
  FI: (c, x, y, w, h) => Xs(c, x, y, w, h, '#FFFFFF', '#003580'),
  IS: (c, x, y, w, h) => Xs(c, x, y, w, h, '#02529C', '#FFFFFF', '#DC1E35'),
  RO: (c, x, y, w, h) => Vs(c, x, y, w, h, ['#002B7F', '#FCD116', '#CE1126']),
  BG: (c, x, y, w, h) => Hs(c, x, y, w, h, ['#FFFFFF', '#00966E', '#D62612']),
  EE: (c, x, y, w, h) => Hs(c, x, y, w, h, ['#0072CE', '#000000', '#FFFFFF']),
  LT: (c, x, y, w, h) => Hs(c, x, y, w, h, ['#FDB913', '#006A44', '#C1272D']),
  LV: (c, x, y, w, h) => Hs(c, x, y, w, h, ['#9E3039', '#FFFFFF', '#9E3039'], [2, 1, 2]),
  EC: (c, x, y, w, h) => { Hs(c, x, y, w, h, ['#FFDD00', '#034EA2', '#ED1C24'], [2, 1, 1]); S('ellipse', { cx: x + w / 2, cy: y + h / 2, rx: h * .09, ry: h * .12, fill: '#6D9BC3', stroke: '#8C5A2B', 'stroke-width': h * .015 }, c); },
  SV: (c, x, y, w, h) => { Hs(c, x, y, w, h, ['#0047AB', '#FFFFFF', '#0047AB']); S('path', { d: `M${x + w / 2} ${y + h * .4} L${x + w / 2 + h * .08} ${y + h * .56} L${x + w / 2 - h * .08} ${y + h * .56} Z`, fill: '#FFCC00', stroke: '#2E7D32', 'stroke-width': h * .008 }, c); },
};
const FRATIO = { MC: .8 };
function flagW(parent, code, x, y, w) { const h = w * (FRATIO[code] || 2 / 3), g = S('g', {}, parent), r = Math.max(10, w * .04);
  const clip = 'fw' + code + Math.round(Math.random() * 1e7); const cp = S('clipPath', { id: clip }, DEFS); S('rect', { x, y, width: w, height: h, rx: r }, cp);
  const c = S('g', { 'clip-path': `url(#${clip})` }, g), R = (col) => S('rect', { x, y, width: w, height: h, fill: col }, c);
  if (code === 'AU' || code === 'NZ') { R('#012169'); ujack(c, x, y, w / 2, h / 2);
    if (code === 'AU') { star(c, x + w / 4, y + h * .75, h * .15, 7, .45, { fill: '#fff' }); [[.75, .82, .07], [.62, .45, .07], [.75, .2, .07], [.88, .38, .07], [.81, .55, .035]].forEach(([a, b, s]) => star(c, x + w * a, y + h * b, h * s, a === .81 ? 5 : 7, .45, { fill: '#fff' })); }
    else [[.75, .8, .09], [.63, .42, .08], [.75, .2, .075], [.87, .36, .07]].forEach(([a, b, s]) => star(c, x + w * a, y + h * b, h * s, 5, .4, { fill: '#C8102E', stroke: '#fff', 'stroke-width': h * .018 })); }
  else if (code === 'CA') { R('#fff'); S('rect', { x, y, width: w * .25, height: h, fill: '#D52B1E' }, c); S('rect', { x: x + w * .75, y, width: w * .25, height: h, fill: '#D52B1E' }, c);
    const s = h / 100, cx = x + w / 2, cy = y + h / 2; const P = [[0,-38],[7,-24],[14,-28],[11,-6],[25,-20],[28,-12],[40,-14],[35,0],[40,4],[20,18],[24,26],[4,22],[4,40],[-4,40],[-4,22],[-24,26],[-20,18],[-40,4],[-35,0],[-40,-14],[-28,-12],[-25,-20],[-11,-6],[-14,-28],[-7,-24]];
    S('path', { d: 'M' + P.map(([a, b]) => (cx + a * s).toFixed(1) + ' ' + (cy + b * s).toFixed(1)).join(' L') + 'Z', fill: '#D52B1E' }, c); }
  else if (code === 'TR') { R('#E30A17'); S('circle', { cx: x + w * .36, cy: y + h / 2, r: h * .25, fill: '#fff' }, c); S('circle', { cx: x + w * .4, cy: y + h / 2, r: h * .2, fill: '#E30A17' }, c);
    star(c, x + w * .53, y + h / 2, h * .125, 5, .38, { fill: '#fff', transform: `rotate(-18 ${x + w * .53} ${y + h / 2})` }); }
  else if (code === 'BR') { R('#009B3A'); const m = w * .085; S('path', { d: `M${x + w / 2} ${y + m} L${x + w - m} ${y + h / 2} L${x + w / 2} ${y + h - m} L${x + m} ${y + h / 2} Z`, fill: '#FEDF00' }, c);
    S('circle', { cx: x + w / 2, cy: y + h / 2, r: h * .25, fill: '#002776' }, c); S('path', { d: `M${x + w / 2 - h * .25} ${y + h * .47} Q${x + w / 2} ${y + h * .38} ${x + w / 2 + h * .25} ${y + h * .55}`, stroke: '#fff', 'stroke-width': h * .04, fill: 'none' }, c); }
  else if (code === 'MA') { R('#C1272D'); star(c, x + w / 2, y + h / 2, h * .3, 5, .382, { fill: 'none', stroke: '#006233', 'stroke-width': h * .045, 'stroke-linejoin': 'miter' }); }
  else if (code === 'VN') { R('#DA251D'); star(c, x + w / 2, y + h / 2, h * .3, 5, .382, { fill: '#FFFF00' }); }
  else if (code === 'NEW') {}
  else if (FX2[code]) { FX2[code](c, x, y, w, h, R); }
  else { g.remove(); return flag(parent, code, x, y, w); }
  S('rect', { x, y, width: w, height: h, rx: r, fill: 'none', stroke: 'rgba(0,0,0,.16)', 'stroke-width': 3 }, g); return g; }
