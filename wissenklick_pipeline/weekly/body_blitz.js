// ================= WissenKlick Blitz-3 (9:16): 3 Runden Mittel → Leicht → Extrem, Timer ab Frame 0, harter Schnitt nach der letzten Lösung =================
const DEFS = document.querySelector('defs'), TQ = '#19E3D1', NV = '#0A1433', R = SPEC.rounds, N = R.length;
const LVC = { MITTEL: '#19E3D1', LEICHT: '#34C759', SCHWER: '#FF9F0A', EXTREM: '#FF453A' }, LCOL = R.map(r => LVC[r.lvl]), BIG = N > 3;
const OPT = !!(R[0] && R[0].opts), Y = OPT ? { bar: 1300, num: 1330, note: 1300, cta: 1490 } : { bar: 1080, num: 1120, note: 1090, cta: 1330 };
const CATL = { flag: ['🚩', 'FLAGGE', 'Welches Land?'], cap: ['🏛️', 'HAUPTSTADT', 'Hauptstadt?'], cur: ['💰', 'WÄHRUNG', 'Welche Währung?'] };
['burger', 'refl', 'floorGlow'].forEach(id => { const e = document.getElementById(id); if (e) e.remove(); });
const box = (st) => { const d = document.createElement('div'); Object.assign(d.style, { position: 'absolute' }, st); cam.appendChild(d); gsap.set(d, { autoAlpha: 0 }); return d; };
const flagBox = (parent, code, w, left, top) => { const h = w * 2 / 3, sv = document.createElementNS(NS, 'svg'); sv.setAttribute('width', w); sv.setAttribute('height', h); Object.assign(sv.style, { position: 'absolute', left: left + 'px', top: top + 'px' }); parent.appendChild(sv); flagW(sv, code, 0, 0, w); return sv; };
// header: hook (only text, never spoken) + title
const hook = T('head', '', 0, 48, { width: '1080px', textAlign: 'center', fontSize: '46px', color: '#fff' });
hook.innerHTML = `<span style="display:inline-block;background:#FF453A;padding:10px 28px;border-radius:22px">${SPEC.hook}</span>`; gsap.set(hook, { autoAlpha: 1 });
if (SPEC.topic) { const scr = box({ left: '50px', top: '760px', width: '980px', height: '290px', borderRadius: '44px', background: 'rgba(10,20,51,.9)', boxShadow: '0 20px 60px rgba(0,0,0,.5)', zIndex: 49 }); gsap.set(scr, { autoAlpha: 1 }); tl.to(scr, { autoAlpha: 0, duration: .25 }, 1.0);
  const tp_ = T('head', SPEC.topic, 0, 790, { width: '1080px', textAlign: 'center', fontSize: '92px', color: TQ, zIndex: 51 }); gsap.set(tp_, { autoAlpha: 1 });
  tl.fromTo(tp_, { scale: 1 }, { scale: 1.08, duration: .25, yoyo: true, repeat: 1, ease: 'sine.inOut', immediateRender: false }, .05); tl.to(tp_, { autoAlpha: 0, y: -60, duration: .3 }, 1.0); }
if (SPEC.bighook) { // Stopp-Reiz: großer Text in der Bildmitte (0:00–0:01), dann klein nach oben
  gsap.set(hook, { y: 880, scale: 1.8, transformOrigin: '50% 50%', zIndex: 50 });
  tl.fromTo(hook, { scale: 1.8 }, { scale: 1.95, duration: .25, yoyo: true, repeat: 1, ease: 'sine.inOut', immediateRender: false }, 0.05);
  tl.to(hook, { y: 0, scale: 1, duration: .35, ease: 'power3.inOut' }, 1.0); }
else tl.fromTo(hook, { scale: 1 }, { scale: 1.07, duration: .18, yoyo: true, repeat: 3, ease: 'sine.inOut', transformOrigin: '50% 50%' }, 0);
// level ladder with labels
const lad = R.map((r, i) => { const w = BIG ? Math.floor(900 / N) - 12 : 290, h = BIG ? 22 : 64;
  const b = box({ left: (BIG ? 90 + i * (w + 12) + 6 : 90 + i * 306) + 'px', top: (BIG ? 160 : 150) + 'px', width: w + 'px', height: h + 'px', borderRadius: (h / 2) + 'px', boxSizing: 'border-box', border: '3px solid rgba(255,255,255,.18)', background: 'rgba(255,255,255,.05)',
  fontFamily: 'Inter Tight', fontWeight: 800, fontSize: '28px', letterSpacing: '.08em', lineHeight: '58px', textAlign: 'center', color: 'rgba(255,255,255,.45)' }); if (!BIG) b.textContent = `${i + 1} · ${r.lvl}`; gsap.set(b, { autoAlpha: 1 }); return b; });
const rlab = BIG ? T('eyebrow', '', 0, 198, { width: '1080px', textAlign: 'center', fontSize: '28px', letterSpacing: '.12em' }) : null; if (rlab) gsap.set(rlab, { autoAlpha: 1 });
const bug = T('eyebrow', 'Wissen<span style="color:' + TQ + '">Klick</span>', 0, 1640, { width: '1080px', textAlign: 'center', fontSize: '26px', letterSpacing: '.08em', color: '#fff' }); gsap.set(bug, { autoAlpha: .85 });
const setLad = (i, t) => { const on = { background: LCOL[i], borderColor: LCOL[i], color: NV };
  if (t === 0) gsap.set(lad[i], on); else { tl.to(lad[i], Object.assign({ duration: .2 }, on), t); tl.fromTo(lad[i], { scale: 1.25 }, { scale: 1, duration: .35, ease: 'back.out(2.5)', immediateRender: false }, t); }
  if (i) tl.to(lad[i - 1], { background: 'rgba(25,227,209,.18)', borderColor: 'rgba(25,227,209,.5)', color: '#fff', duration: .2 }, t);
  if (rlab) { const f = () => { rlab.innerHTML = `RUNDE ${i + 1}/${N} · <span style="color:${LCOL[i]}">${R[i].lvl}</span>`; }; if (t === 0) f(); else tl.call(f, null, t + .01); } };
// mid-video re-hooks (only longer shorts): first SCHWER round + last round
if (BIG) { const iS = R.findIndex(r => r.lvl === 'SCHWER'), hs = hook.innerHTML;
  const swap = (i, txt, bg) => { const t = C['n' + i]; tl.call(() => { hook.innerHTML = `<span style="display:inline-block;background:${bg};padding:10px 28px;border-radius:22px">${txt}</span>`; }, null, t);
    tl.fromTo(hook, { scale: 1.35 }, { scale: 1, duration: .4, ease: 'back.out(2.5)', immediateRender: false, transformOrigin: '50% 50%' }, t); };
  if (iS > 0) swap(iS, 'Ab jetzt wird’s schwer 😈', '#FF9F0A');
  swap(N - 1, 'LETZTE RUNDE 🔥', '#FF453A'); }
R.forEach((r, i) => { const t0 = C['n' + i], cd = C['c' + i], tp = C['p' + i], last = i === N - 1, tE = last ? END + 1 : C['n' + (i + 1)] - .15, col = LCOL[i], f0 = i === 0, cl = CATL[r.cat];
  setLad(i, t0);
  const chip = T('eyebrow', `${cl[0]}&nbsp; ${cl[1]}`, 0, BIG ? 255 : 250, { width: '1080px', textAlign: 'center', fontSize: '30px', letterSpacing: '.14em', color: col });
  const card = box({ left: '120px', top: '310px', width: '840px', height: '600px', borderRadius: '44px', background: 'rgba(255,255,255,.07)', border: '2px solid rgba(255,255,255,.14)', boxShadow: '0 30px 80px rgba(0,0,0,.4)' });
  if (r.cat === 'flag') flagBox(card, r.code, 760, 40, 47);
  else { flagBox(card, r.code, 450, 195, 50);
    const nm = document.createElement('div'); Object.assign(nm.style, { position: 'absolute', left: '0', top: '400px', width: '840px', textAlign: 'center', fontFamily: 'Inter Tight', fontWeight: 800, fontSize: r.label.length > 14 ? '62px' : '78px', color: '#fff', whiteSpace: 'nowrap' });
    nm.textContent = r.label; card.appendChild(nm); }
  if (f0) gsap.set([card, chip], { autoAlpha: 1 });
  else { tl.fromTo(card, { autoAlpha: 0, scale: .7, rotation: -5 }, { autoAlpha: 1, scale: 1, rotation: 0, duration: .35, ease: 'back.out(1.8)', immediateRender: false }, t0); inn(chip, t0, .3); }
  tl.to([card, chip], { autoAlpha: 0, x: -90, duration: .15, ease: 'power2.in' }, tE);
  const q = T('head', cl[2], 0, 960, { width: '1080px', textAlign: 'center', fontSize: '70px' }); if (f0 && SPEC.bighook) inn(q, 1.15, .3); else if (f0) gsap.set(q, { autoAlpha: 1 }); else inn(q, t0 + .05, .3); out(q, tp - .05);
  // timer
  const bar = box({ left: '240px', top: Y.bar + 'px', width: '600px', height: '14px', borderRadius: '7px', background: 'rgba(255,255,255,.15)', overflow: 'hidden' }); const bf = document.createElement('div'); Object.assign(bf.style, { width: '100%', height: '100%', background: col, transformOrigin: '0 50%' }); bar.appendChild(bf);
  const num = T('num', String(Math.round(tp - cd)), 475, Y.num, { width: '130px', height: '130px', lineHeight: '130px', textAlign: 'center', fontSize: '76px', color: NV, background: col, borderRadius: '65px' });
  if (f0) gsap.set([bar, num], { autoAlpha: 1 }); else tl.to([bar, num], { autoAlpha: 1, duration: .12 }, cd - .1);
  tl.fromTo(bf, { scaleX: 1 }, { scaleX: 0, duration: tp - cd, ease: 'none', immediateRender: f0 }, cd);
  const NS_ = Math.max(1, Math.round(tp - cd)); for (let k = 0; k < NS_; k++) { const tk = cd + k * (tp - cd) / NS_, n = NS_ - k; tl.call(() => num.textContent = n, null, tk); tl.fromTo(num, { scale: 1.3 }, { scale: 1, duration: .3, ease: 'back.out(2.5)', immediateRender: false }, tk); }
  tl.to([bar, num], { autoAlpha: 0, duration: .12 }, tp);
  if (OPT) { const pills = r.opts.map((o, k) => { const pl = box({ left: (120 + (k % 2) * 430) + 'px', top: (1060 + Math.floor(k / 2) * 112) + 'px', width: '410px', height: '96px', borderRadius: '26px', boxSizing: 'border-box',
      background: 'rgba(255,255,255,.07)', border: '2px solid rgba(255,255,255,.2)', fontFamily: 'Inter Tight', fontWeight: 700, fontSize: o.length > 15 ? '31px' : o.length > 11 ? '36px' : '42px', lineHeight: '92px', color: '#fff', whiteSpace: 'nowrap', overflow: 'hidden' });
      pl.innerHTML = `<span class="lt" style="display:inline-block;width:56px;height:56px;line-height:56px;margin:0 16px 0 14px;border-radius:16px;background:rgba(255,255,255,.14);text-align:center;font-weight:800;font-size:34px;vertical-align:middle;position:relative;top:-3px">${'ABCD'[k]}</span>${o}`;
      if (f0) gsap.set(pl, { autoAlpha: 1 }); else tl.fromTo(pl, { autoAlpha: 0, x: 60 }, { autoAlpha: 1, x: 0, duration: .3, ease: 'back.out(1.6)', immediateRender: false }, t0 + .1 + k * .05);
      tl.to(pl, { autoAlpha: 0, duration: .12 }, tE); return pl; });
    const ok = pills[r.ans]; pills.forEach((pl, k) => { if (k !== r.ans) tl.to(pl, { autoAlpha: .22, duration: .2 }, tp); });
    tl.to(ok, { background: TQ, borderColor: TQ, color: NV, duration: .15 }, tp); tl.fromTo(ok, { scale: 1 }, { scale: 1.06, duration: .13, yoyo: true, repeat: 1, immediateRender: false }, tp); }
  // reveal
  const ans = T('head', `<span style="color:${TQ}">✓</span> ${r.name}`, 0, 955, { width: '1080px', textAlign: 'center', fontSize: r.name.length > 17 ? '58px' : r.name.length > 12 ? '68px' : '80px' });
  tl.fromTo(ans, { autoAlpha: 0, scale: 1.4 }, { autoAlpha: 1, scale: 1, duration: .3, ease: 'back.out(2.4)', immediateRender: false }, tp); out(ans, tE);
  tl.to(card, { borderColor: TQ, boxShadow: `0 0 0 10px ${TQ}, 0 30px 80px rgba(0,0,0,.4)`, duration: .15 }, tp);
  tl.fromTo(card, { scale: 1 }, { scale: 1.04, duration: .13, yoyo: true, repeat: 1, immediateRender: false }, tp);
  tl.fromTo(cam, { x: 0 }, { x: 6, duration: .04, yoyo: true, repeat: 3, ease: 'none', immediateRender: false }, tp + .02); tl.set(cam, { x: 0 }, tp + .2);
  if (r.note && !OPT) { const nb = box({ left: '0', top: Y.note + 'px', width: '1080px', textAlign: 'center' });
    nb.innerHTML = `<span style="display:inline-flex;align-items:center;gap:18px;padding:12px 30px;border-radius:26px;background:rgba(255,69,58,.14);border:2px solid rgba(255,69,58,.55);font-family:'Inter Tight';font-weight:800;font-size:40px;color:#fff">${r.twin ? '<svg class="tw" width="96" height="64"></svg>' : ''}<span style="color:#FF8A80">✗</span>${r.note}</span>`;
    if (r.twin) flagW(nb.querySelector('.tw'), r.twin, 0, 0, 96);
    tl.fromTo(nb, { autoAlpha: 0, y: 20 }, { autoAlpha: 1, y: 0, duration: .22, ease: 'back.out(2)', immediateRender: false }, tp + .1); tl.to(nb, { autoAlpha: 0, duration: .12 }, tE); }
  if (last) {
    const fl = box({ left: '0', top: '0', width: '1080px', height: '1920px', background: 'radial-gradient(circle at 50% 45%, rgba(255,69,58,0) 30%, rgba(255,69,58,.45) 100%)' });
    tl.fromTo(fl, { autoAlpha: 0 }, { autoAlpha: 1, duration: .1, yoyo: true, repeat: 3, ease: 'none', immediateRender: false }, t0);
    tl.fromTo(lad[i], { x: 0 }, { x: 7, duration: .05, yoyo: true, repeat: 7, ease: 'none', immediateRender: false }, t0 + .1);
    const cta = T('', `<span style="display:inline-block;padding:14px 32px;border-radius:40px;background:${TQ};color:${NV};font-family:'Inter Tight';font-weight:800;font-size:38px">${SPEC.cta}</span>`, 0, Y.cta, { width: '1080px', textAlign: 'center' });
    tl.fromTo(cta, { autoAlpha: 0, y: 20 }, { autoAlpha: 1, y: 0, duration: .3, ease: 'back.out(2)', immediateRender: false }, cd + 1.5); }
});
tl.to({}, { duration: END, ease: 'none', onUpdate: function () { const t = this.time(); gsap.set(cam, { scale: 1 + .015 * Math.sin(t * 1.3), y: 5 * Math.sin(t * .9) }); } }, 0);

// Titelbild (Cover) für Feed/FYP: nur die ersten Frames, danach direkt das Quiz
if (SPEC.cover) { const cv = document.createElement('div'); Object.assign(cv.style, { position: 'absolute', left: '0', top: '0', width: '1080px', height: '1920px', zIndex: 200,
    background: 'radial-gradient(circle at 50% 42%, #16306E 0%, #0A1433 62%)', fontFamily: 'Inter Tight', color: '#fff', textAlign: 'center' }); root.appendChild(cv);
  cv.innerHTML = `<div style="position:absolute;left:390px;top:190px;width:300px;height:300px;border-radius:50%;background:#fff url(${WKLOGO}) center/92% no-repeat;border:12px solid ${TQ}"></div>
    <div style="position:absolute;left:0;top:560px;width:1080px;font-size:230px;line-height:1">${SPEC.cover_icon || ''}</div>
    <div style="position:absolute;left:0;top:860px;width:1080px;font-weight:900;font-size:${SPEC.topic.length > 13 ? 128 : 150}px;line-height:1.02;color:${TQ};text-shadow:0 8px 40px rgba(25,227,209,.35)">${SPEC.topic.replace('-', '-<br>')}</div>
    <div style="position:absolute;left:0;top:1250px;width:1080px"><span style="display:inline-block;background:#FF453A;padding:20px 46px;border-radius:36px;font-weight:800;font-size:72px">${SPEC.hook}</span></div>
    <div style="position:absolute;left:0;top:1420px;width:1080px;font-weight:800;font-size:56px;letter-spacing:.12em;color:#C9D2EA">3 RUNDEN · ⏱️ 3 SEKUNDEN</div>`;
  tl.set(cv, { autoAlpha: 0 }, SPEC.cover); }
