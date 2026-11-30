// ================= WissenKlick Long Form 16:9 – flag quiz, 4 answers (A–D), 4 levels =================
const NAVY = '#0A1433', TQ = '#19E3D1', BR = SPEC.brands, LV = SPEC.levels, NQ = BR.length, PER = Math.round(NQ / LV.length), HALF = Math.round(NQ / 2);
root.style.background = 'radial-gradient(90% 90% at 0% 0%, #0F2A55 0%, rgba(10,20,51,0) 55%), radial-gradient(90% 90% at 100% 100%, #0D3A55 0%, rgba(10,20,51,0) 55%), ' + NAVY;
document.body.style.background = NAVY; root.style.color = '#fff';
const st = document.createElement('style'); st.textContent = '.eyebrow{color:#8D97B8}.sub{color:#AEB8D6}'; document.head.appendChild(st);
['burger', 'refl', 'floorGlow'].forEach(id => { const e = document.getElementById(id); if (e) e.remove(); });
const div = (st2) => { const d = document.createElement('div'); Object.assign(d.style, { position: 'absolute' }, st2); cam.appendChild(d); gsap.set(d, { autoAlpha: 0 }); return d; };
const flagSvg = (parent, code, w, left, top, blur) => { const h = w * (code === 'MC' ? .8 : 2 / 3), sv = document.createElementNS(NS, 'svg'); sv.setAttribute('width', w); sv.setAttribute('height', h);
  Object.assign(sv.style, { position: 'absolute', left: left + 'px', top: top + 'px' }, blur ? { filter: `blur(${blur}px)` } : {}); parent.appendChild(sv); flagW(sv, code, 0, 0, w); return h; };
// ---- header ----
const bug = T('eyebrow', 'Wissen<span style="color:' + TQ + '">Klick</span>', 70, 46, { fontSize: '30px', letterSpacing: '.08em', color: '#fff' }); gsap.set(bug, { autoAlpha: 1 });
const ladder = LV.map((l, i) => div({ left: (760 + i * 104) + 'px', top: '60px', width: '92px', height: '10px', borderRadius: '5px', background: 'rgba(255,255,255,.18)' }));
const lvlT = T('eyebrow', '', 0, 84, { width: '1920px', textAlign: 'center', fontSize: '22px' });
const cnt = T('num', '', 1560, 40, { width: '290px', textAlign: 'right', fontSize: '44px', color: '#fff' });
// ---- intro: visible from frame 0 ----
const iT = T('head', SPEC.introTitle, 0, 230, { width: '1920px', textAlign: 'center', fontSize: '110px', lineHeight: '1.02' });
const iS = T('sub', SPEC.introSub, 0, 500, { width: '1920px', textAlign: 'center', fontSize: '40px' });
const iR = T('num', 'Zähl deine Punkte mit!', 0, 580, { width: '1920px', textAlign: 'center', fontSize: '44px', color: TQ });
const teaser = SPEC.teaser.map((bi, k) => { const card = div({ left: (240 + k * 190) + 'px', top: '720px', width: '170px', height: '170px', borderRadius: '28px', background: 'rgba(255,255,255,.08)', border: '2px solid rgba(255,255,255,.16)', boxShadow: '0 16px 40px rgba(0,0,0,.35)' });
  flagSvg(card, BR[bi].code, 140, 13, 38, 6); return card; });
gsap.set([iT], { autoAlpha: 1 }); inn(iS, .3); teaser.forEach((c, k) => { tl.fromTo(c, { autoAlpha: 0, y: 60 }, { autoAlpha: 1, y: 0, duration: .5, ease: 'back.out(2)', immediateRender: false }, .5 + k * .1); tl.to(c, { y: -12, duration: 1.4, yoyo: true, repeat: 3, ease: 'sine.inOut' }, 1.6 + k * .1); });
tl.fromTo(iT, { scale: 1 }, { scale: 1.04, duration: .25, yoyo: true, repeat: 1, ease: 'sine.inOut', immediateRender: false }, .05);
inn(iR, C.rules); tl.fromTo(iR, { scale: 1 }, { scale: 1.08, duration: .3, yoyo: true, repeat: 3, ease: 'sine.inOut', immediateRender: false }, C.rules + .6);
out([iT, iS, iR, ...teaser], C.L0 - .4);
// ---- level cards ----
const veil = div({ left: '0', top: '0', width: '1920px', height: '1080px', background: 'rgba(10,20,51,.94)' });
LV.forEach(([sub, col], k) => { const t = C['L' + k];
  const big = T('head', 'LEVEL ' + (k + 1), 0, 330, { width: '1920px', textAlign: 'center', fontSize: '190px', color: col });
  const s2 = T('sub', sub + (k >= 2 ? ' · 5 Sekunden' : ' · 3 Sekunden'), 0, 560, { width: '1920px', textAlign: 'center', fontSize: '54px', color: '#fff' });
  tl.to(veil, { autoAlpha: 1, duration: .25 }, t); tl.fromTo(big, { autoAlpha: 0, scale: 1.5 }, { autoAlpha: 1, scale: 1, duration: .5, ease: 'back.out(2.2)', immediateRender: false }, t + .1); inn(s2, t + .4);
  tl.to(ladder[k], { background: col, duration: .3 }, t + .5); tl.fromTo(ladder[k], { scaleY: 1 }, { scaleY: 2.4, duration: .2, yoyo: true, repeat: 1, immediateRender: false }, t + .5);
  tl.call(() => { lvlT.innerHTML = `LEVEL ${k + 1} · ${sub.toUpperCase()}`; lvlT.style.color = col; }, null, t + .5);
  if (k === LV.length - 1) { const fl = div({ left: '0', top: '0', width: '1920px', height: '1080px', background: 'radial-gradient(circle at 50% 50%, rgba(255,69,58,0) 35%, rgba(255,69,58,.4) 100%)' });
    tl.fromTo(fl, { autoAlpha: 0 }, { autoAlpha: 1, duration: .12, yoyo: true, repeat: 3, ease: 'none', immediateRender: false }, t + .1); }
  const ld = C['L' + k + '_d'] || C.lvlDur; out([big, s2], t + ld - .25); tl.to(veil, { autoAlpha: 0, duration: .3 }, t + ld - .15); });
tl.to([cnt, lvlT, ...ladder], { autoAlpha: 1, duration: .3 }, C.L0 + .3);
// ---- questions ----
const lvOf = i => Math.min(LV.length - 1, Math.floor(i / PER));
BR.forEach((b, i) => { const t0 = C['n' + i], cd = C['q' + i + '_e'], tp = C['p' + i], col = LV[lvOf(i)][1];
  const tE = i === HALF - 1 ? C.half - .25 : i === NQ - 1 ? C.end - .25 : C['n' + (i + 1)] - .25;
  // flag card (left)
  const card = div({ left: '140px', top: '250px', width: '720px', height: '560px', borderRadius: '44px', background: 'rgba(255,255,255,.07)', border: '2px solid rgba(255,255,255,.14)', boxShadow: '0 30px 80px rgba(0,0,0,.45)' });
  const fw = b.code === 'MC' ? 520 : 620, fh = flagSvg(card, b.code, fw, (720 - fw) / 2, 0); card.lastChild.style.top = (560 - fh) / 2 + 'px';
  const nr = T('eyebrow', 'FRAGE ' + (i + 1), 140, 190, { width: '720px', textAlign: 'center', fontSize: '30px', color: col });
  tl.fromTo(card, { autoAlpha: 0, scale: .7, rotation: -5 }, { autoAlpha: 1, scale: 1, rotation: 0, duration: .55, ease: 'back.out(1.8)', immediateRender: false }, t0); inn(nr, t0 + .1);
  tl.to(card, { x: -60, autoAlpha: 0, duration: .3, ease: 'power2.in' }, tE); out(nr, tE);
  tl.call(() => cnt.textContent = (i + 1) + ' / ' + NQ, null, t0);
  // question + 4 answer pills (right)
  const q = T('head', 'Welches Land ist das?', 980, 205, { fontSize: '62px' }); inn(q, t0 + .1);
  const pills = b.opts.map((o, k) => { const p = div({ left: '980px', top: (320 + k * 118) + 'px', width: '800px', height: '98px', borderRadius: '26px', background: 'rgba(255,255,255,.07)', border: '2px solid rgba(255,255,255,.18)', boxSizing: 'border-box',
      fontFamily: 'Inter Tight', fontWeight: 700, fontSize: o.length > 16 ? '38px' : '44px', lineHeight: '94px', color: '#fff', whiteSpace: 'nowrap' });
    p.innerHTML = `<span class="lt" style="display:inline-block;width:62px;height:62px;line-height:62px;margin:0 26px 0 18px;border-radius:18px;background:rgba(255,255,255,.14);text-align:center;font-weight:800;vertical-align:middle;position:relative;top:-3px">${'ABCD'[k]}</span>${o}`;
    tl.fromTo(p, { autoAlpha: 0, x: 80 }, { autoAlpha: 1, x: 0, duration: .4, ease: EXPO, immediateRender: false }, t0 + .25 + k * .12); return p; });
  // timer: ring (top right of the question) + bar under the pills
  const ring = div({ left: '1650px', top: '170px', width: '130px', height: '130px', borderRadius: '65px', border: '8px solid ' + col, boxSizing: 'border-box', fontFamily: 'Inter Tight', fontWeight: 800, fontSize: '68px', lineHeight: '114px', textAlign: 'center', color: '#fff' });
  const bar = div({ left: '980px', top: '808px', width: '800px', height: '14px', borderRadius: '7px', background: 'rgba(255,255,255,.15)', overflow: 'hidden' }); const bf = document.createElement('div'); Object.assign(bf.style, { width: '100%', height: '100%', background: col, transformOrigin: '0 50%' }); bar.appendChild(bf);
  const NS_ = Math.max(1, Math.round(tp - cd));
  tl.to([ring, bar], { autoAlpha: 1, duration: .2 }, cd - .15); tl.fromTo(bf, { scaleX: 1 }, { scaleX: 0, duration: tp - cd, ease: 'none', immediateRender: false }, cd);
  tl.call(() => ring.textContent = NS_, null, cd - .2);
  for (let k = 0; k < NS_; k++) { const tk = cd + k * (tp - cd) / NS_, n = NS_ - k; tl.call(() => ring.textContent = n, null, tk); tl.fromTo(ring, { scale: 1.18 }, { scale: 1, duration: .35, ease: 'back.out(2.5)', immediateRender: false }, tk); }
  tl.to([ring, bar], { autoAlpha: 0, duration: .2 }, tp - .05);
  // reveal: correct pill teal + ✓, others fade, capital + fact
  const ok = pills[b.ans];
  pills.forEach((p, k) => { if (k !== b.ans) tl.to(p, { autoAlpha: .28, duration: .3 }, tp); });
  tl.to(ok, { background: TQ, borderColor: TQ, color: NAVY, duration: .25 }, tp);
  tl.call(() => { ok.querySelector('.lt').style.background = 'rgba(10,20,51,.18)'; }, null, tp + .01);
  const chk = T('head', '✓', 1700, 320 + b.ans * 118, { fontSize: '60px', lineHeight: '98px', color: NAVY }); tl.fromTo(chk, { autoAlpha: 0, scale: 2 }, { autoAlpha: 1, scale: 1, duration: .35, ease: 'back.out(2.5)', immediateRender: false }, tp + .05);
  tl.fromTo(ok, { scale: 1 }, { scale: 1.04, duration: .18, yoyo: true, repeat: 1, ease: 'power2.out', immediateRender: false }, tp);
  const cap = T('num', `<span style="color:#8D97B8;font-weight:600">Hauptstadt:</span> ${b.capital}`, 980, 800, { fontSize: '44px', color: '#fff' });
  const ft = T('sub', b.fact, 980, 866, { fontSize: '34px', width: '820px', whiteSpace: 'normal', lineHeight: '1.25' });
  inn(cap, tp + .2); inn(ft, tp + .4);
  out([q, ...pills, chk, cap, ft], tE);
  tl.fromTo(card, { borderColor: 'rgba(255,255,255,.14)' }, { borderColor: TQ, duration: .3, immediateRender: false }, tp);
  tl.fromTo(card, { boxShadow: '0 30px 80px rgba(0,0,0,.45)' }, { boxShadow: `0 0 0 10px ${TQ}, 0 30px 80px rgba(0,0,0,.45)`, duration: .3, immediateRender: false }, tp);
  tl.fromTo(cam, { x: 0 }, { x: 5, duration: .04, yoyo: true, repeat: 3, ease: 'none', immediateRender: false }, tp + .02); tl.set(cam, { x: 0 }, tp + .2); });
// ---- half time ----
{ const t = C.half; const h1 = T('head', 'Halbzeit!', 0, 250, { width: '1920px', textAlign: 'center', fontSize: '150px', color: TQ });
  const h2 = T('sub', `Wie viele von ${HALF} hast du bis jetzt?`, 0, 450, { width: '1920px', textAlign: 'center', fontSize: '56px', color: '#fff' });
  const btn = T('num', 'Abonnieren', 760, 600, { width: '400px', height: '100px', lineHeight: '100px', textAlign: 'center', fontSize: '42px', color: NAVY, background: TQ, borderRadius: '50px' });
  tl.to(veil, { autoAlpha: 1, duration: .25 }, t); tl.fromTo(h1, { autoAlpha: 0, scale: 1.4 }, { autoAlpha: 1, scale: 1, duration: .5, ease: 'back.out(2)', immediateRender: false }, t + .1); inn(h2, t + .5);
  tl.fromTo(btn, { autoAlpha: 0, scale: .8 }, { autoAlpha: 1, scale: 1, duration: .45, ease: 'back.out(2)', immediateRender: false }, t + 1.6);
  tl.to(btn, { scale: .92, duration: .12, yoyo: true, repeat: 1 }, t + 3.0); tl.call(() => { btn.textContent = 'Abonnieren'; btn.style.background = TQ; }, null, t + 3.05);
  tl.call(() => { btn.textContent = 'Abonniert ✓'; btn.style.background = '#fff'; }, null, t + 3.12);
  out([h1, h2, btn], C.halfEnd - .25); tl.to(veil, { autoAlpha: 0, duration: .3 }, C.halfEnd - .15); }
// ---- end: score tiers ----
{ const t = C.end; out([cnt, lvlT, ...ladder], t);
  const e1 = T('head', 'Wie viele hattest du?', 0, 150, { width: '1920px', textAlign: 'center', fontSize: '110px' }); inn(e1, t + .1);
  const tiers = SPEC.tiers.map(([a, b2], k) => { const col = LV[k][1];
    const d = div({ left: '560px', top: (340 + k * 120) + 'px', width: '800px', height: '100px', borderRadius: '26px', background: 'rgba(255,255,255,.06)', border: '2px solid ' + col, fontFamily: 'Inter Tight', fontWeight: 800, fontSize: '44px', lineHeight: '96px', color: '#fff' });
    d.innerHTML = `<span style="position:absolute;left:36px;color:${col}">${a}</span><span style="position:absolute;right:36px">${b2}</span>`;
    tl.fromTo(d, { autoAlpha: 0, x: -60 }, { autoAlpha: 1, x: 0, duration: .45, ease: EXPO, immediateRender: false }, t + .8 + k * .45); return d; });
  const e2 = T('num', 'Schreib deine Punktzahl in die Kommentare 👇', 0, 850, { width: '1920px', textAlign: 'center', fontSize: '48px', color: TQ }); inn(e2, t + 3.0);
  out([e1, e2, ...tiers], C.screen - .3); }
// ---- end screen (room for YouTube end cards on the right) ----
{ const t = C.screen; const lg = div({ left: '230px', top: '330px', width: '360px', height: '360px', borderRadius: '50%', background: '#fff', border: '12px solid ' + TQ, backgroundImage: 'url(' + LOGOSRC['__wk'] + ')', backgroundSize: '92%', backgroundPosition: 'center', backgroundRepeat: 'no-repeat' });
  const n1 = T('head', 'Wissen<span style="color:' + TQ + '">Klick</span>', 140, 740, { width: '540px', textAlign: 'center', fontSize: '76px' });
  const n2 = T('sub', 'Danke fürs Mitraten!', 140, 840, { width: '540px', textAlign: 'center', fontSize: '38px' });
  tl.fromTo(lg, { autoAlpha: 0, scale: .6 }, { autoAlpha: 1, scale: 1, duration: .6, ease: 'back.out(2)', immediateRender: false }, t + .1); inn(n1, t + .4); inn(n2, t + .6);
  tl.to(lg, { y: -12, duration: 1.6, yoyo: true, repeat: 5, ease: 'sine.inOut' }, t + 1); out(bug, t); }
// gentle ambient motion (no still frames)
tl.to({}, { duration: SPEC.full || END, ease: 'none', onUpdate: function () { const t = this.time(); gsap.set(cam, { scale: 1 + .012 * Math.sin(t * .9), y: 4 * Math.sin(t * .6) }); } }, 0);
