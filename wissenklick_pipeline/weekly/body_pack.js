// ================= WissenKlick Länder-Paket (9:16): Währung → Hauptstadt → Flagge, je früher desto mehr Punkte =================
const DEFS = document.querySelector('defs'), TQ = '#19E3D1', NV = '#0A1433', R = SPEC.rounds, N = R.length;
const LC = ['#19E3D1', '#FF9F0A', '#FF453A'], PC = ['#34C759', '#FFD60A', '#FF9F0A'];
['burger', 'refl', 'floorGlow'].forEach(id => { const e = document.getElementById(id); if (e) e.remove(); });
const box = (st) => { const d = document.createElement('div'); Object.assign(d.style, { position: 'absolute' }, st); cam.appendChild(d); gsap.set(d, { autoAlpha: 0 }); return d; };
const hl = T('head', SPEC.title, 0, 60, { width: '1080px', textAlign: 'center', fontSize: '60px' }); gsap.set(hl, { autoAlpha: 1 });
const lad = R.map((_, i) => box({ left: (540 - N * 70 + i * 140 + 10) + 'px', top: '160px', width: '120px', height: '12px', borderRadius: '6px', background: 'rgba(255,255,255,.18)' })); gsap.set(lad, { autoAlpha: 1 });
const lvl = T('eyebrow', '', 0, 188, { width: '1080px', textAlign: 'center', fontSize: '26px' }); gsap.set(lvl, { autoAlpha: 1 });
const bug = T('eyebrow', 'Wissen<span style="color:' + TQ + '">Klick</span>', 0, 1640, { width: '1080px', textAlign: 'center', fontSize: '26px', letterSpacing: '.08em', color: '#fff' }); gsap.set(bug, { autoAlpha: .85 });
const hook = T('head', '', 0, 236, { width: '1080px', textAlign: 'center', fontSize: '46px', color: '#fff' });
hook.innerHTML = `<span style="display:inline-block;background:#FF453A;padding:10px 28px;border-radius:22px">${SPEC.hook}</span>`; gsap.set(hook, { autoAlpha: 1 });
tl.fromTo(hook, { scale: 1 }, { scale: 1.07, duration: .2, yoyo: true, repeat: 3, ease: 'sine.inOut', transformOrigin: '50% 50%' }, 0); out(hook, C.hook_out);
const clue = (y, h, icon, label) => { const c = box({ left: '120px', top: y + 'px', width: '840px', height: h + 'px', borderRadius: '34px', background: 'rgba(255,255,255,.07)', border: '2px solid rgba(255,255,255,.16)', boxSizing: 'border-box' });
  c.innerHTML = `<div style="position:absolute;left:34px;top:22px;font-family:'Inter Tight';font-weight:700;font-size:26px;letter-spacing:.12em;color:#8D97B8">${icon}&nbsp; ${label}</div>`; return c; };
R.forEach((r, i) => { const t0 = C['n' + i], h2 = C['h' + i + '_2'], h3 = C['h' + i + '_3'], tp = C['p' + i], last = i === N - 1, tE = last ? END + 1 : C['n' + (i + 1)] - .2, col = last ? LC[2] : LC[Math.min(i, 1)], f0 = i === 0;
  const lab = last ? 'BOSS-LEVEL' : 'LEVEL ' + (i + 1);
  if (f0) { lvl.innerHTML = lab; lvl.style.color = col; gsap.set(lad[0], { background: col }); } else { tl.to(lad[i], { background: col, duration: .3 }, t0); tl.call(() => { lvl.innerHTML = lab; lvl.style.color = col; }, null, t0 + .01); }
  const c1 = clue(320, 170, '💰', 'WÄHRUNG'), c2 = clue(510, 170, '🏛️', 'HAUPTSTADT'), c3 = clue(700, 430, '🚩', 'FLAGGE');
  const v1 = document.createElement('div'), v2 = document.createElement('div');
  [[v1, r.currency, c1], [v2, r.capital, c2]].forEach(([v, s, c]) => { Object.assign(v.style, { position: 'absolute', left: '34px', top: '64px', fontFamily: 'Inter Tight', fontWeight: 800, fontSize: s.length > 16 ? '56px' : '70px', color: '#fff', whiteSpace: 'nowrap' }); v.textContent = s; c.appendChild(v); });
  const sv = document.createElementNS(NS, 'svg'); sv.setAttribute('width', 480); sv.setAttribute('height', 320); Object.assign(sv.style, { position: 'absolute', left: '180px', top: '78px' }); c3.appendChild(sv); flagW(sv, r.code, 0, 0, 480);
  const pop = (el, t) => f0 && t === 0 ? gsap.set(el, { autoAlpha: 1 }) : tl.fromTo(el, { autoAlpha: 0, x: 80 }, { autoAlpha: 1, x: 0, duration: .4, ease: 'back.out(1.6)', immediateRender: false }, t);
  pop(c1, t0); pop(c2, t0 + (f0 ? 0 : .06)); pop(c3, t0 + (f0 ? 0 : .12));
  // locked placeholders until each hint unlocks
  const lk2 = document.createElement('div'), lk3 = document.createElement('div');
  Object.assign(lk2.style, { position: 'absolute', left: '34px', top: '64px', fontFamily: 'Inter Tight', fontWeight: 800, fontSize: '70px', color: 'rgba(255,255,255,.35)' }); lk2.textContent = '🔒 ???'; c2.appendChild(lk2);
  Object.assign(lk3.style, { position: 'absolute', left: '0', top: '78px', width: '840px', height: '320px', lineHeight: '320px', textAlign: 'center', fontFamily: 'Inter Tight', fontWeight: 800, fontSize: '160px', color: 'rgba(255,255,255,.3)' }); lk3.textContent = '🔒'; c3.appendChild(lk3);
  gsap.set([v2, sv], { opacity: 0 });
  [[h2, lk2, v2, c2], [h3, lk3, sv, c3]].forEach(([t, lk, v, c]) => { tl.to(lk, { opacity: 0, duration: .15 }, t); tl.fromTo(v, { opacity: 0, scale: .8 }, { opacity: 1, scale: 1, duration: .35, ease: 'back.out(2)', immediateRender: false }, t + .05);
    tl.fromTo(c, { borderColor: 'rgba(255,255,255,.16)' }, { borderColor: col, duration: .15, yoyo: true, repeat: 1, immediateRender: false }, t); }); tl.to([c1, c2, c3], { autoAlpha: 0, x: -80, duration: .2, stagger: .04 }, tE);
  const q = T('head', 'Welches Land?', 0, 1160, { width: '1080px', textAlign: 'center', fontSize: '62px' }); if (f0) gsap.set(q, { autoAlpha: 1 }); else inn(q, t0 + .05, .4); out(q, tp - .05);
  // timer over the whole round + points badge
  const bar = box({ left: '240px', top: '1262px', width: '600px', height: '14px', borderRadius: '7px', background: 'rgba(255,255,255,.15)', overflow: 'hidden' }); const bf = document.createElement('div'); Object.assign(bf.style, { width: '100%', height: '100%', background: col, transformOrigin: '0 50%' }); bar.appendChild(bf);
  const pts = T('num', '', 0, 1300, { width: '1080px', textAlign: 'center', fontSize: '42px' });
  const setP = (n) => { pts.innerHTML = `<span style="display:inline-block;padding:10px 30px;border-radius:30px;background:${PC[3 - n]};color:${NV}">Jetzt raten = ${n} ${n === 1 ? 'Punkt' : 'Punkte'}</span>`; };
  setP(3); if (f0) gsap.set([bar, pts], { autoAlpha: 1 }); else tl.to([bar, pts], { autoAlpha: 1, duration: .15 }, t0 + .1);
  tl.fromTo(bf, { scaleX: 1 }, { scaleX: 0, duration: tp - t0, ease: 'none', immediateRender: f0 }, t0);
  [[h2, 2], [h3, 1]].forEach(([t, n]) => { tl.call(() => setP(n), null, t); tl.fromTo(pts, { scale: 1.25 }, { scale: 1, duration: .3, ease: 'back.out(2.5)', immediateRender: false }, t); });
  tl.to([bar, pts], { autoAlpha: 0, duration: .15 }, tp);
  const ans = T('head', `<span style="color:${TQ}">✓</span> ${r.name}`, 0, 1155, { width: '1080px', textAlign: 'center', fontSize: '80px' });
  tl.fromTo(ans, { autoAlpha: 0, scale: 1.4 }, { autoAlpha: 1, scale: 1, duration: .35, ease: 'back.out(2.4)', immediateRender: false }, tp); out(ans, tE);
  tl.to([c1, c2, c3], { borderColor: TQ, duration: .2 }, tp); tl.fromTo(c3, { scale: 1 }, { scale: 1.03, duration: .15, yoyo: true, repeat: 1, immediateRender: false }, tp);
  tl.fromTo(cam, { x: 0 }, { x: 6, duration: .04, yoyo: true, repeat: 3, ease: 'none', immediateRender: false }, tp + .02); tl.set(cam, { x: 0 }, tp + .2);
  if (last) { const fl = box({ left: '0', top: '0', width: '1080px', height: '1920px', background: 'radial-gradient(circle at 50% 45%, rgba(255,69,58,0) 30%, rgba(255,69,58,.45) 100%)' });
    tl.fromTo(fl, { autoAlpha: 0 }, { autoAlpha: 1, duration: .12, yoyo: true, repeat: 3, ease: 'none', immediateRender: false }, t0);
    const cta = T('', `<span style="display:inline-block;padding:16px 34px;border-radius:40px;background:${TQ};color:${NV};font-family:'Inter Tight';font-weight:800;font-size:38px">${SPEC.cta}</span>`, 0, 1300, { width: '1080px', textAlign: 'center' });
    tl.fromTo(cta, { autoAlpha: 0, y: 20 }, { autoAlpha: 1, y: 0, duration: .3, ease: 'back.out(2)', immediateRender: false }, tp + .4); }
});
{ const veil = box({ left: '0', top: '0', width: '1080px', height: '1920px', background: 'rgba(10,20,51,.92)' });
  const lg = box({ left: '400px', top: '700px', width: '280px', height: '280px', borderRadius: '50%', background: '#fff', border: '10px solid ' + TQ, backgroundImage: 'url(' + WKLOGO + ')', backgroundSize: '92%', backgroundPosition: 'center', backgroundRepeat: 'no-repeat' });
  tl.to(veil, { autoAlpha: 1, duration: .15 }, END - .6); tl.fromTo(lg, { autoAlpha: 0, scale: .5 }, { autoAlpha: 1, scale: 1, duration: .3, ease: 'back.out(2.4)', immediateRender: false }, END - .55);
  tl.to([veil, lg], { autoAlpha: 0, duration: .1 }, END - .1); }
tl.to({}, { duration: END, ease: 'none', onUpdate: function () { const t = this.time(); gsap.set(cam, { scale: 1 + .015 * Math.sin(t * 1.3), y: 5 * Math.sin(t * .9) }); } }, 0);
