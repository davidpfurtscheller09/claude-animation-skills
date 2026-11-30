// ================= WissenKlick Challenge (free/ask) (9:16): freies Raten, Flagge ab Frame 0, N Level, optional „Zwilling“ beim Reveal =================
const DEFS = document.querySelector('defs'), TQ = '#19E3D1', NV = '#0A1433', R = SPEC.rounds, N = R.length;
const LCOL = i => i === N - 1 ? '#FF453A' : ['#19E3D1', '#34C759', '#FFD60A', '#FF9F0A'][Math.min(i, 3)];
['burger', 'refl', 'floorGlow'].forEach(id => { const e = document.getElementById(id); if (e) e.remove(); });
const box = (st) => { const d = document.createElement('div'); Object.assign(d.style, { position: 'absolute' }, st); cam.appendChild(d); gsap.set(d, { autoAlpha: 0 }); return d; };
const flagBox = (parent, code, w, left, top) => { const h = w * 2 / 3, sv = document.createElementNS(NS, 'svg'); sv.setAttribute('width', w); sv.setAttribute('height', h); Object.assign(sv.style, { position: 'absolute', left: left + 'px', top: top + 'px' }); parent.appendChild(sv); flagW(sv, code, 0, 0, w); return sv; };
// header
const hl = T('head', SPEC.title, 0, 60, { width: '1080px', textAlign: 'center', fontSize: '60px' }); gsap.set(hl, { autoAlpha: 1 });
const SW = Math.min(120, 600 / N - 16), lad = R.map((_, i) => box({ left: (540 - N * (SW + 16) / 2 + i * (SW + 16) + 8) + 'px', top: '160px', width: SW + 'px', height: '12px', borderRadius: '6px', background: 'rgba(255,255,255,.18)' }));
gsap.set(lad, { autoAlpha: 1 });
const lvl = T('eyebrow', '', 0, 188, { width: '1080px', textAlign: 'center', fontSize: '26px' }); gsap.set(lvl, { autoAlpha: 1 });
const bug = T('eyebrow', 'Wissen<span style="color:' + TQ + '">Klick</span>', 0, 1640, { width: '1080px', textAlign: 'center', fontSize: '26px', letterSpacing: '.08em', color: '#fff' }); gsap.set(bug, { autoAlpha: .85 });
const hook = T('head', '', 0, 240, { width: '1080px', textAlign: 'center', fontSize: '50px', color: '#fff' });
hook.innerHTML = `<span style="display:inline-block;background:#FF453A;padding:10px 28px;border-radius:22px">${SPEC.hook}</span>`; gsap.set(hook, { autoAlpha: 1 });
tl.fromTo(hook, { scale: 1 }, { scale: 1.08, duration: .2, yoyo: true, repeat: 3, ease: 'sine.inOut', transformOrigin: '50% 50%' }, 0);
out(hook, C.hook_out);
R.forEach((r, i) => { const t0 = C['n' + i], cd = C['c' + i], tp = C['p' + i], last = i === N - 1, tE = last ? END + 1 : C['n' + (i + 1)] - .2, col = LCOL(i), f0 = i === 0;
  const lab = last ? 'BOSS-LEVEL' : 'LEVEL ' + (i + 1);
  if (f0) { lvl.innerHTML = lab; lvl.style.color = col; gsap.set(lad[0], { background: col }); }
  else { tl.to(lad[i], { background: col, duration: .3 }, t0); tl.call(() => { lvl.innerHTML = lab; lvl.style.color = col; }, null, t0 + .01); }
  const card = box({ left: '120px', top: '330px', width: '840px', height: '600px', borderRadius: '44px', background: 'rgba(255,255,255,.07)', border: '2px solid rgba(255,255,255,.14)', boxShadow: '0 30px 80px rgba(0,0,0,.4)' });
  if (r.label) { flagBox(card, r.code, 480, 180, 40); const lb = document.createElement('div'); Object.assign(lb.style, { position: 'absolute', left: '0', top: '378px', width: '840px', textAlign: 'center', fontFamily: 'Inter Tight', fontWeight: 800, fontSize: r.label.length > 16 ? '62px' : '78px', color: '#fff', lineHeight: '1.1' }); lb.textContent = r.label; card.appendChild(lb); }
  else flagBox(card, r.code, 760, 40, 47);
  if (f0) gsap.set(card, { autoAlpha: 1 }); else tl.fromTo(card, { autoAlpha: 0, scale: .7, rotation: -5 }, { autoAlpha: 1, scale: 1, rotation: 0, duration: .45, ease: 'back.out(1.8)', immediateRender: false }, t0);
  tl.to(card, { autoAlpha: 0, x: -90, duration: .2, ease: 'power2.in' }, tE);
  const q = T('head', r.q || 'Welches Land?', 0, 975, { width: '1080px', textAlign: 'center', fontSize: '66px' }); if (f0) gsap.set(q, { autoAlpha: 1 }); else inn(q, t0 + .05, .4); out(q, tp - .05);
  // timer
  const bar = box({ left: '240px', top: '1090px', width: '600px', height: '14px', borderRadius: '7px', background: 'rgba(255,255,255,.15)', overflow: 'hidden' }); const bf = document.createElement('div'); Object.assign(bf.style, { width: '100%', height: '100%', background: col, transformOrigin: '0 50%' }); bar.appendChild(bf);
  const num = T('num', String(Math.round(tp - cd)), 475, 1130, { width: '130px', height: '130px', lineHeight: '130px', textAlign: 'center', fontSize: '76px', color: NV, background: col, borderRadius: '65px' });
  if (f0) gsap.set([bar, num], { autoAlpha: 1 }); else tl.to([bar, num], { autoAlpha: 1, duration: .15 }, cd - .1);
  tl.fromTo(bf, { scaleX: 1 }, { scaleX: 0, duration: tp - cd, ease: 'none', immediateRender: f0 }, cd);
  const NS_ = Math.max(1, Math.round(tp - cd)); for (let k = 0; k < NS_; k++) { const tk = cd + k * (tp - cd) / NS_, n = NS_ - k; tl.call(() => num.textContent = n, null, tk); tl.fromTo(num, { scale: 1.3 }, { scale: 1, duration: .3, ease: 'back.out(2.5)', immediateRender: false }, tk); }
  tl.to([bar, num], { autoAlpha: 0, duration: .15 }, tp);
  // reveal
  const ans = T('head', `<span style="color:${TQ}">✓</span> ${r.name}`, 0, 970, { width: '1080px', textAlign: 'center', fontSize: r.name.length > 20 ? '54px' : r.name.length > 13 ? '64px' : '76px' });
  tl.fromTo(ans, { autoAlpha: 0, scale: 1.4 }, { autoAlpha: 1, scale: 1, duration: .35, ease: 'back.out(2.4)', immediateRender: false }, tp); out(ans, tE);
  tl.to(card, { borderColor: TQ, boxShadow: `0 0 0 10px ${TQ}, 0 30px 80px rgba(0,0,0,.4)`, duration: .2 }, tp);
  tl.fromTo(card, { scale: 1 }, { scale: 1.04, duration: .15, yoyo: true, repeat: 1, immediateRender: false }, tp);
  tl.fromTo(cam, { x: 0 }, { x: 6, duration: .04, yoyo: true, repeat: 3, ease: 'none', immediateRender: false }, tp + .02); tl.set(cam, { x: 0 }, tp + .2);
  if (r.twin) { const tw = box({ left: '170px', top: '1100px', width: '740px', height: '170px', borderRadius: '30px', background: 'rgba(255,69,58,.12)', border: '2px solid rgba(255,69,58,.5)' });
    flagBox(tw, r.twin, 210, 24, 15);
    const tx = document.createElement('div'); Object.assign(tx.style, { position: 'absolute', left: '262px', top: '26px', width: '460px', fontFamily: 'Inter Tight', fontWeight: 800, fontSize: '40px', lineHeight: '1.15', color: '#fff' });
    tx.innerHTML = `<span style="color:#FF8A80;font-size:28px;font-weight:700">NICHT VERWECHSELN MIT</span><br>${r.twinName}`; tw.appendChild(tx);
    tl.fromTo(tw, { autoAlpha: 0, y: 30 }, { autoAlpha: 1, y: 0, duration: .3, ease: 'back.out(2)', immediateRender: false }, tp + .2); tl.to(tw, { autoAlpha: 0, duration: .2 }, tE); }
  else if (r.trap) { const tw = box({ left: '170px', top: '1100px', width: '740px', height: '120px', borderRadius: '30px', background: 'rgba(255,69,58,.12)', border: '2px solid rgba(255,69,58,.5)', fontFamily: 'Inter Tight', fontWeight: 800, fontSize: r.trap.length > 30 ? '34px' : '42px', lineHeight: '116px', textAlign: 'center', color: '#fff' });
    tw.innerHTML = `<span style="color:#FF8A80">✗</span> ${r.trap}`; tl.fromTo(tw, { autoAlpha: 0, y: 30 }, { autoAlpha: 1, y: 0, duration: .3, ease: 'back.out(2)', immediateRender: false }, tp + .2); tl.to(tw, { autoAlpha: 0, duration: .2 }, tE); }
  else if (r.fact) { const ft = T('sub', r.fact, 90, 1110, { width: '900px', textAlign: 'center', fontSize: '38px', whiteSpace: 'normal', lineHeight: '1.25', color: '#C9D2EA' }); inn(ft, tp + .15, .4); out(ft, tE); }
  if (last) {
    const fl = box({ left: '0', top: '0', width: '1080px', height: '1920px', background: 'radial-gradient(circle at 50% 45%, rgba(255,69,58,0) 30%, rgba(255,69,58,.45) 100%)' });
    tl.fromTo(fl, { autoAlpha: 0 }, { autoAlpha: 1, duration: .12, yoyo: true, repeat: 3, ease: 'none', immediateRender: false }, t0);
    const cta = T('', `<span style="display:inline-block;padding:16px 34px;border-radius:40px;background:${TQ};color:${NV};font-family:'Inter Tight';font-weight:800;font-size:38px">${SPEC.cta}</span>`, 0, 1330, { width: '1080px', textAlign: 'center' });
    tl.fromTo(cta, { autoAlpha: 0, y: 20 }, { autoAlpha: 1, y: 0, duration: .3, ease: 'back.out(2)', immediateRender: false }, tp + .45); }
});
{ const veil = box({ left: '0', top: '0', width: '1080px', height: '1920px', background: 'rgba(10,20,51,.92)' });
  const lg = box({ left: '400px', top: '700px', width: '280px', height: '280px', borderRadius: '50%', background: '#fff', border: '10px solid ' + TQ, backgroundImage: 'url(' + WKLOGO + ')', backgroundSize: '92%', backgroundPosition: 'center', backgroundRepeat: 'no-repeat' });
  tl.to(veil, { autoAlpha: 1, duration: .15 }, END - .6); tl.fromTo(lg, { autoAlpha: 0, scale: .5 }, { autoAlpha: 1, scale: 1, duration: .3, ease: 'back.out(2.4)', immediateRender: false }, END - .55);
  tl.to([veil, lg], { autoAlpha: 0, duration: .1 }, END - .1); }
tl.to({}, { duration: END, ease: 'none', onUpdate: function () { const t = this.time(); gsap.set(cam, { scale: 1 + .015 * Math.sin(t * 1.3), y: 5 * Math.sin(t * .9) }); } }, 0);
