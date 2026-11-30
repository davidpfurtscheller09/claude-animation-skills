"""WissenKlick-Theme: Navy + Türkis (dunkler Apple-Look) auf ein fertiges Quiz-Template anwenden."""
TEAL, NAVY = '#19E3D1', '#0A1433'
R = [
 ('html,body{width:1080px;height:1920px;overflow:hidden;background:#FFFFFF}', 'html,body{width:1080px;height:1920px;overflow:hidden;background:' + NAVY + '}'),
 ('overflow:hidden;background:#FFFFFF;font-family:\'Inter\',sans-serif;color:#1D1D1F}', "overflow:hidden;background:radial-gradient(120% 70% at 0% 0%,#0F2A55 0%,rgba(10,20,51,0) 55%),radial-gradient(120% 70% at 100% 100%,#0D3A55 0%,rgba(10,20,51,0) 55%)," + NAVY + ";font-family:'Inter',sans-serif;color:#FFFFFF}"),
 ('.eyebrow{font-weight:700;font-size:30px;letter-spacing:.12em;color:#6E6E73;', '.eyebrow{font-weight:700;font-size:30px;letter-spacing:.12em;color:#8D97B8;'),
 ('.sub{font-weight:600;font-size:38px;color:#6E6E73;', '.sub{font-weight:600;font-size:38px;color:#AEB8D6;'),
 ('color:#8E8E93', 'color:' + TEAL),
 ("fontSize: '24px', color: '#8E8E93' }); inn(cT", "fontSize: '24px', color: '" + TEAL + "' }); inn(cT"),
 ("background: '#1D1D1F', borderColor: '#1D1D1F', color: '#fff'", "background: '" + TEAL + "', borderColor: '" + TEAL + "', color: '" + NAVY + "'"),
 ("background: '#fff', border: '2px solid #E5E5EA', boxShadow: '0 10px 30px rgba(0,0,0,.08)'", "background: 'rgba(255,255,255,.06)', border: '2px solid rgba(255,255,255,.14)', boxShadow: '0 10px 30px rgba(0,0,0,.25)'"),
 ("fontFamily: 'Inter Tight', fontWeight: 800, color: '#1D1D1F' }", "fontFamily: 'Inter Tight', fontWeight: 800, color: '#FFFFFF' }"),
 ("color: '#fff', background: '#1D1D1F', borderRadius: '65px'", "color: '" + NAVY + "', background: '" + TEAL + "', borderRadius: '65px'"),
 ("background: '#D5D6DB'", "background: 'rgba(255,255,255,.18)'"),
 ("tl.to(prog[i], { background: '#1D1D1F'", "tl.to(prog[i], { background: '" + TEAL + "'"),
 ("background: '#E5E5EA', overflow: 'hidden'", "background: 'rgba(255,255,255,.15)', overflow: 'hidden'"),
 ("background: '#1D1D1F', transformOrigin: '0 50%'", "background: '" + TEAL + "', transformOrigin: '0 50%'"),
 ("color: '#1D1D1F' }); gsap.set(gridS", "color: '#FFFFFF' }); gsap.set(gridS"),
 ("color: '#6E6E73', fontWeight: 600 });", "color: '#8D97B8', fontWeight: 600 });"),
 ("color: '#1D1D1F' }); inn(endC", "color: '#FFFFFF' }); inn(endC"),
 ('<stop offset=".5" stop-color="#fff" stop-opacity=".55"/>', '<stop offset=".5" stop-color="#fff" stop-opacity=".06"/>'),
]
import re
CENTER = [
 (r"const hl = T\('head', SPEC.title, 60, 70, \{ fontSize: '64px' \}\); gsap.set\(hl, \{ autoAlpha: 1 \}\);\nconst hl2 = [^\n]*\n",
  "const hl = T('head', SPEC.title + ' <span style=\"color:#8E8E93\">' + N + (SPEC.unit || (SPEC.icon ? ' Fragen.' : ' Flaggen.')) + '</span>', 0, 70, { width: '1080px', textAlign: 'center', fontSize: '60px' }); gsap.set(hl, { autoAlpha: 1 });\nconst hl2 = T('head', '', 0, 0, {});\n"),
 (r"const gridT = T\('head', [^\n]*?gsap.set\(gridT, \{ autoAlpha: 1 \}\);",
  "const gridT = T('head', 'Schaffst du<br><span style=\"color:#8E8E93\">' + N + '/' + N + '?</span>', 0, 930, { width: '1080px', textAlign: 'center', fontSize: '96px', lineHeight: '1.0' }); gsap.set(gridT, { autoAlpha: 1 });"),
 (r"const gridS = T\('sub', [^\n]*?\{ fontSize: '32px', color: '#1D1D1F' \}\);",
  "const gridS = T('sub', (SPEC.q ? SPEC.q + ' ' : SPEC.what ? 'Welche ' + SPEC.what + '? ' : '') + '5 Sekunden pro Frage.', 0, 1150, { width: '1080px', textAlign: 'center', fontSize: '34px', color: '#1D1D1F' });"),
 (r"left: \(140 \+ i \* 102\)", "left: (546 - R.length * 51 + i * 102)"),
 (r"T\('eyebrow', 'Frage 1 von ' \+ N, 140, 150, \{ fontSize: '22px' \}\)", "T('eyebrow', 'Frage 1 von ' + N, 0, 150, { width: '1080px', textAlign: 'center', fontSize: '22px' })"),
 (r"x = 450, y = 950 \+ k \* 100;", "x = 250, y = 950 + k * 100;"),
 (r"left: '452px', top: '1360px', width: '576px'", "left: '252px', top: '1355px', width: '576px'"),
 (r"const num = T\('num', '5', 900, 300,", "const num = T('num', '5', 475, 1395,"),
 (r"'Wie viele<br><span style=\"color:#8E8E93\">hattest du\?</span>', 450, 960, \{ fontSize: '72px', lineHeight: '1.05' \}",
  "'Wie viele<br><span style=\"color:#8E8E93\">hattest du?</span>', 0, 930, { width: '1080px', textAlign: 'center', fontSize: '84px', lineHeight: '1.03' }"),
 (r"'Schreib’s in die Kommentare.', 452, 1140, \{ fontSize: '34px', color: '#1D1D1F' \}",
  "'Welche war am schwersten? Schreib’s in die Kommentare.', 0, 1150, { width: '1080px', textAlign: 'center', fontSize: '34px', color: '#1D1D1F' }"),
 (r"0, 1545, \{ width: '1080px', textAlign: 'center', fontSize: '26px'", "0, 1600, { width: '1080px', textAlign: 'center', fontSize: '26px'"),
 (r"(SPEC.foot \|\| ''|'Allgemeinwissen · vereinfachte Antworten, Richtwerte mit „ca.“'), 60, 1610,", r"\1, 60, 1652,"),
]
def apply(t):
    for a, b in CENTER:
        t2 = re.sub(a, (lambda m, b=b: m.expand(b)) if '\\1' in b else (lambda m, b=b: b), t)
        if t2 == t: print('center rule not applied:', a[:60])
        t = t2
    for a, b in R:
        t = t.replace(a, b)
    return t
