"""MP3 der Woche → automatisch zuordnen, schneiden, 14 Shorts rendern.
python3 render_week.py <woche> <mp3> [--only key1,key2] [--plan]   (--plan: nur Zuordnung + Cues, kein Render)"""
import sys, json, re, subprocess, base64, shutil, difflib, numpy as np, soundfile as sf
from pathlib import Path
H = Path(__file__).resolve().parent; WK = int(sys.argv[1]); MP3 = sys.argv[2]; W = H / 'weeks' / f'W{WK}'; ONLY = None; PLAN = '--plan' in sys.argv
if '--only' in sys.argv: ONLY = sys.argv[sys.argv.index('--only') + 1].split(',')
SH = json.load(open(W / 'week.json')); SR = 48000; SP = 1.1
OUTD = Path(f'/home/user/wissenklick/final_stimme/Woche{WK}'); OUTD.mkdir(parents=True, exist_ok=True)
# ---------- 1) ASR (einmal, gecacht) ----------
vo = W / 'vo'; vo.mkdir(exist_ok=True); shutil.copy(MP3, vo / 'w.mp3')
if not (vo / 'asr.json').exists():
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', 'w.mp3', '-ac', '1', '-ar', '16000', 'w.16k.wav'], cwd=vo, check=True)
    subprocess.run(['python3', '/home/user/roulette/vo/asr.py', 'w'], cwd=vo, check=True, capture_output=True)
A = [[a / SP, b / SP, t] for a, b, t in json.load(open(vo / 'asr.json'))['w']]
# ---------- 2) Segmente den erwarteten Zeilen zuordnen (DP über zusammenhängende Spannen) ----------
norm = lambda s: re.sub(r'[^a-zäöüß0-9]', '', re.sub(r'\[[^\]]*\]', '', s.lower()))
LINES = [(si, role, txt) for si, s in enumerate(SH) for role, txt in s['lines']]
L, S = len(LINES), len(A); seg = [norm(x[2]) for x in A]; lin = [norm(t) for _, _, t in LINES]; K = 8
NEG = -1e9; dp = np.full((L + 1, S + 1), NEG); bk = np.zeros((L + 1, S + 1), int); dp[0, 0] = 0
for i in range(1, L + 1):
    for j in range(1, S + 1):
        for k in range(1, min(K, j) + 1):
            if dp[i - 1, j - k] <= NEG / 2: continue
            sc = dp[i - 1, j - k] + difflib.SequenceMatcher(None, ''.join(seg[j - k:j]), lin[i - 1]).ratio()
            if sc > dp[i, j]: dp[i, j] = sc; bk[i, j] = k
assert dp[L, S] > NEG / 2, 'Zuordnung unmöglich – stimmt das MP3 zum Text dieser Woche?'
span = [None] * L; j = S
for i in range(L, 0, -1): k = bk[i, j]; span[i - 1] = (j - k, j - 1); j -= k
weak = [(i, LINES[i][2], ' '.join(A[x][2] for x in range(span[i][0], span[i][1] + 1))) for i in range(L) if difflib.SequenceMatcher(None, ''.join(seg[span[i][0]:span[i][1] + 1]), lin[i]).ratio() < .45]
print(f'Zuordnung: {L} Zeilen ← {S} Segmente, unsicher: {len(weak)}'); [print('  ?', w[1][:60], '⇐', w[2][:60]) for w in weak]
# ---------- 3) Audio + Cues pro Short ----------
X = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', str(vo / 'w.mp3'), '-af', f'atempo={SP}', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, '<f4')
def clip(r):
    a, b = r; parts = []
    for j in range(a, b + 1):
        parts.append(X[int(max(0, A[j][0] - .03) * SR):int((A[j][1] + .06) * SR)])
        if j < b: parts.append(np.zeros(int(min(.1, max(0, A[j + 1][0] - A[j][1])) * SR)))
    return np.concatenate(parts)
D = lambda r: len(clip(r)) / SR + .05
def free(s, sp_):
    roles = [r for r, _ in s['lines']]; hook = sp_[0]; ans = [sp_[i] for i, r in enumerate(roles) if r == 'ans']; boss = sp_[roles.index('boss')] if 'boss' in roles else None; think = s['think']
    out = [(.05, clip(hook))]; he = .05 + D(hook); C = {'n0': 0.0, 'hook_out': round(he + .1, 2)}
    C['p0'] = round(max(3.0, he + .8), 2); C['c0'] = round(C['p0'] - think[0], 2)
    out.append((C['p0'] + .05, clip(ans[0]))); t = C['p0'] + max(D(ans[0]) + .1, 1.5)
    for i in range(1, len(ans)):
        C[f'n{i}'] = round(t, 2); st = t + .25
        if i == len(ans) - 1 and boss: out.append((t + .1, clip(boss))); st = t + .1 + D(boss) * .5
        C[f'c{i}'] = round(st, 2); C[f'p{i}'] = round(st + think[i], 2); out.append((C[f'p{i}'] + .05, clip(ans[i]))); t = C[f'p{i}'] + max(D(ans[i]) + .1, 1.5 if i < len(ans) - 1 else 0)
    return out, C, round(t + .05 + .6, 2)
def pack(s, sp_):
    out = []; C = {}; t = 0.0
    for i in range(3):
        cu, ca, fl, an = sp_[4 * i:4 * i + 4]; C[f'n{i}'] = round(t, 2); out.append((t + .05, clip(cu))); e = t + .05 + D(cu)
        if i == 0: C['hook_out'] = round(e - .8, 2)
        C[f'h{i}_2'] = round(e + .7, 2); out.append((C[f'h{i}_2'] + .05, clip(ca))); e = C[f'h{i}_2'] + .05 + D(ca)
        C[f'h{i}_3'] = round(e + .7, 2); out.append((C[f'h{i}_3'] + .05, clip(fl))); e = C[f'h{i}_3'] + .05 + D(fl)
        C[f'p{i}'] = round(e + 1.2, 2); out.append((C[f'p{i}'] + .05, clip(an))); t = C[f'p{i}'] + D(an) + .15
    return out, C, round(t + .05 + .6, 2)
logo = 'data:image/jpeg;base64,' + base64.b64encode(Path('/home/user/wissenklick/assets/logo_sq.jpg').read_bytes()).decode()
sys.path.insert(0, '/home/user/wissenklick'); import theme
sys.path.insert(0, '/home/user/claude-animation-skills/kit'); import anim
tail = "tl.set({}, {}, END);\nwindow.__timelines = window.__timelines || {}; window.__timelines['main'] = tl;\n})();\n</script></body></html>\n"
LW = Path('/home/user/laender/wb'); rep = []
for si, s in enumerate(SH):
    key = s['key']
    if ONLY and key not in ONLY: continue
    sp_ = [span[i] for i in range(L) if LINES[i][0] == si]
    out, C, END = (pack if s['kind'] == 'pack' else free)(s, sp_)
    N = int(END * SR); v = np.zeros(N)
    for s0, x in out: i0 = int(s0 * SR); v[i0:i0 + len(x)] += x[:max(0, N - i0)]
    sf.write(W / f'{key}.voice.wav', v.astype('float32'), SR)
    json.dump(dict(end=END, cues=C, words=[], hook=s['hook'], title=s['title'], cta=s['cta'], rounds=s['rounds']), open(W / f'{key}.wb.json', 'w'), ensure_ascii=False)
    print(f'{s["nr"]:2d} {key:10s} {END:5.1f}s', flush=True)
    if PLAN: continue
    d = W / key; d.mkdir(exist_ok=True)
    t = (LW / 'head.html').read_text() + f"const WKLOGO = '{logo}';\n" + (LW / 'flags.js').read_text() + (H / f"body_{s['body']}.js").read_text() + tail
    (d / 'template.html').write_text(theme.apply(t)); shutil.copy(W / f'{key}.wb.json', d / f'{key}.wb.json')
    mp4 = d / f'{key}.wb.mp4'
    if mp4.exists(): mp4.unlink()
    sys.argv = [sys.argv[0], str(d / f'{key}.wb.json')]
    anim.build(d / 'template.html', {'end': 30.0, 'cues': {}, 'words': [], 'hook': '', 'rounds': [], 'title': '', 'cta': ''}, duration=lambda s_: float(s_['end']))
    for w in d.glob('work-*'): shutil.rmtree(w, ignore_errors=True)
    fin = OUTD / f'WissenKlick_W{WK}_{s["nr"]:02d}_{key}.mp4'
    subprocess.run(['python3', str(H / 'pops.py'), key, str(fin), f'{key}.voice.wav'], cwd=W, check=True, capture_output=True)
    lufs = subprocess.run(f"ffmpeg -i '{fin}' -af ebur128 -f null - 2>&1 | grep -E '^ +I:' | tail -1", shell=True, capture_output=True, text=True).stdout.split()[1]
    rep.append(f'{fin.name}  {END:.1f}s  {lufs} LUFS'); print('  ✓', rep[-1], flush=True)
shutil.copy(W / f'W{WK}_Upload.txt', OUTD); print('\n'.join(['FERTIG'] + rep))
