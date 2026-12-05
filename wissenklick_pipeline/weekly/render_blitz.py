"""Blitz-3 rendern. python3 render_blitz.py <woche> [mp3] [--only b_f1,b_h1]
Ohne MP3: Musik + Soundeffekte (sofort hochladbar). Mit MP3 (nur die Antworten, ElevenLabs-Text der Woche): Antworten gesprochen."""
import sys, json, re, subprocess, base64, shutil, difflib, numpy as np, soundfile as sf
from pathlib import Path
H = Path(__file__).resolve().parent; WKS = sys.argv[1]; WK = int(''.join(ch for ch in WKS if ch.isdigit())); W = H / 'weeks' / f'W{WKS}'
args = [a for a in sys.argv[2:] if not a.startswith('--')]; MP3 = args[0] if args and args[0].endswith(('.mp3', '.wav', '.m4a')) else None
ONLY = sys.argv[sys.argv.index('--only') + 1].split(',') if '--only' in sys.argv else None
SH = json.load(open(W / 'week.json')); SR = 48000; SP = 1.1
OUTD = Path(f'/home/user/wissenklick/final_stimme/Woche{WK}'); OUTD.mkdir(parents=True, exist_ok=True)
span = None
if MP3:
    vo = W / 'vo'; vo.mkdir(exist_ok=True)
    if Path(MP3).resolve() != (vo / 'w.mp3').resolve(): shutil.copy(MP3, vo / 'w.mp3')
    if not (vo / 'asr.json').exists():
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', 'w.mp3', '-ac', '1', '-ar', '16000', 'w.16k.wav'], cwd=vo, check=True)
        subprocess.run(['python3', '/home/user/roulette/vo/asr.py', 'w'], cwd=vo, check=True, capture_output=True)
    A = [[a / SP, b / SP, t] for a, b, t in json.load(open(vo / 'asr.json'))['w']]
    norm = lambda s: re.sub(r'[^a-zäöüß0-9]', '', re.sub(r'\[[^\]]*\]', '', s.lower()))
    LINES = [(si, t) for si, s in enumerate(SH) for _, t in s['lines']]; L, S = len(LINES), len(A); seg = [norm(x[2]) for x in A]; lin = [norm(t) for _, t in LINES]
    NEG = -1e9; dp = np.full((L + 1, S + 1), NEG); bk = np.zeros((L + 1, S + 1), int); dp[0, 0] = 0
    for i in range(1, L + 1):
        for j in range(1, S + 1):
            for k in range(1, min(4, j) + 1):
                if dp[i - 1, j - k] <= NEG / 2: continue
                sc = dp[i - 1, j - k] + difflib.SequenceMatcher(None, ''.join(seg[j - k:j]), lin[i - 1]).ratio()
                if sc > dp[i, j]: dp[i, j] = sc; bk[i, j] = k
    assert dp[L, S] > NEG / 2, 'Zuordnung unmöglich – stimmt das MP3 zum Text dieser Woche?'
    span = [None] * L; j = S
    for i in range(L, 0, -1): k = bk[i, j]; span[i - 1] = (j - k, j - 1); j -= k
    if '--plan' in sys.argv: [print(f'  {LINES[i][1][:45]:45s} ⇐ ' + ' | '.join(A[x][2] for x in range(span[i][0], span[i][1] + 1))) for i in range(L)]
    X = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', str(vo / 'w.mp3'), '-af', f'atempo={SP}', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, '<f4')
HK = {}
if '--hooks' in sys.argv:
    hm = sys.argv[sys.argv.index('--hooks') + 1]; hv = W / 'vo_hooks'; hv.mkdir(exist_ok=True)
    if Path(hm).resolve() != (hv / 'w.mp3').resolve(): shutil.copy(hm, hv / 'w.mp3')
    if not (hv / 'asr.json').exists():
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', 'w.mp3', '-ac', '1', '-ar', '16000', 'w.16k.wav'], cwd=hv, check=True)
        subprocess.run(['python3', '/home/user/roulette/vo/asr.py', 'w'], cwd=hv, check=True, capture_output=True)
    HA = [[a / SP, b / SP, t] for a, b, t in json.load(open(hv / 'asr.json'))['w']]
    HX = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', str(hv / 'w.mp3'), '-af', f'atempo={SP}', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, '<f4')
    nm = lambda x: re.sub(r'[^a-zäöüß0-9]', '', re.sub(r'\[[^\]]*\]', '', x.lower()))
    hl = list(dict.fromkeys(x['hook2'] for x in SH if x.get('hook2'))); hs = [nm(x[2]) for x in HA]; M, Q = len(hl), len(HA)
    dp2 = np.full((M + 1, Q + 1), -1e9); b2 = np.zeros((M + 1, Q + 1), int); dp2[0, 0] = 0
    for i in range(1, M + 1):
        for j in range(1, Q + 1):
            for k in range(1, min(4, j) + 1):
                v = dp2[i - 1, j - k] + difflib.SequenceMatcher(None, ''.join(hs[j - k:j]), nm(hl[i - 1])).ratio()
                if v > dp2[i, j]: dp2[i, j] = v; b2[i, j] = k
    j = Q
    for i in range(M, 0, -1):
        k = b2[i, j]; a_, z_ = j - k, j - 1; j -= k
        HK[hl[i - 1]] = np.concatenate([HX[int(max(0, HA[q][0] - .03) * SR):int((HA[q][1] + .06) * SR)] for q in range(a_, z_ + 1)])
        print('  Hook:', hl[i - 1][:50], '⇐', ' | '.join(HA[q][2] for q in range(a_, z_ + 1)))
def first_phrase(x):  # nur das Lösungswort: an der ersten deutlichen Pause nach 0,4 s abschneiden
    w = int(.02 * SR); r = np.array([np.sqrt(np.mean(x[k:k + w] ** 2)) for k in range(0, len(x) - w, w)]); thr = .06 * r.max(); run = 0
    for k in range(int(.4 / .02), len(r)):
        run = run + 1 if r[k] < thr else 0
        if run >= 2: e = (k - run + 2) * w; return x[:e] * np.minimum(1, np.linspace(8, 0, e) ** 1)[:e].clip(0, 1) if False else np.concatenate([x[:e - 480], x[e - 480:e] * np.linspace(1, 0, 480)])
    return x
def clip(r):
    a, b = r; return np.concatenate([X[int(max(0, A[j][0] - .03) * SR):int((A[j][1] + .06) * SR)] for j in range(a, b + 1)])
logo = 'data:image/jpeg;base64,' + base64.b64encode(Path('/home/user/wissenklick/assets/logo_sq.jpg').read_bytes()).decode()
sys.path.insert(0, '/home/user/wissenklick'); import theme
sys.path.insert(0, '/home/user/claude-animation-skills/kit'); import anim
tail = "tl.set({}, {}, END);\nwindow.__timelines = window.__timelines || {}; window.__timelines['main'] = tl;\n})();\n</script></body></html>\n"
LW = Path('/home/user/laender/wb'); rep = []; li = 0
for si, s in enumerate(SH):
    key = s['key']; sp_ = [span[li + k] for k in range(len(s['lines']))] if span else None; li += len(s['lines'])
    if ONLY and key not in ONLY: continue
    AI = [k for k, (r, _) in enumerate(s['lines']) if r == 'ans']
    C = {}; t = 0.0; out = []
    NR = len(s['rounds'])
    for i in range(NR):
        C[f'n{i}'] = round(t, 2); C[f'c{i}'] = round(t + (0 if i == 0 else s.get('gap', .35)), 2); C[f'p{i}'] = round(C[f'c{i}'] + s['think'][i], 2)
        rv = s['rv'][i] if 'rv' in s else (1.2 if i < NR - 1 else 1.3)
        if sp_: x = clip((sp_[AI[i]][0], sp_[AI[i]][0])) if s.get('voice_min') else clip(sp_[AI[i]]); x = first_phrase(x) if s.get('voice_min') and ',' in A[sp_[AI[i]][0]][2] else x; out.append((C[f'p{i}'] + .05, x)); rv = max(rv, min(1.8, len(x) / SR + .1))
        t = C[f'p{i}'] + rv
    # extra lines (stinging comments): hook at 0, tn<i> at round start, tm<i> mid-countdown – never extend the video
    if sp_:
        for lj, (role, _) in enumerate(s['lines']):
            if role == 'hook': out.append((.05, HK[s['hook2']] if s.get('hook2') in HK else clip(sp_[lj])))
            elif s.get('voice_min'): continue
            elif role[:2] == 'tn': i = int(role[2:]); out.append((C[f'n{i}'] + .12, clip(sp_[lj])))
            elif role[:2] == 'tm': i = int(role[2:]); out.append((C[f'c{i}'] + s['think'][i] * .45, clip(sp_[lj])))
        out.sort(key=lambda o: o[0])
        for k in range(1, len(out)):  # Stichelei überlappt → direkt nach dem vorigen Satz einsetzen
            pe = out[k - 1][0] + len(out[k - 1][1]) / SR
            if pe > out[k][0]: out[k] = (pe + .05, out[k][1])
        for a, b in zip(out, out[1:]):
            if a[0] + len(a[1]) / SR > b[0] + .05: print(f'  ! {key}: Überlappung bei {b[0]:.2f}s ({a[0] + len(a[1]) / SR - b[0]:.2f}s)')
    END = round(t, 2); N = int(END * SR); v = np.zeros(N)
    for s0, x in out: i0 = int(s0 * SR); v[i0:i0 + len(x)] += x[:max(0, N - i0)]
    sf.write(W / f'{key}.voice.wav', v.astype('float32'), SR)
    d = W / key; d.mkdir(exist_ok=True)
    json.dump(dict(end=END, cues=C, words=[], bighook=s.get('bighook', False), topic=s.get('topic', ''), cover=s.get('cover', 0), cover_icon=s.get('cover_icon', ''), hook=s['hook'], title=s['title'], cta=s['cta'], rounds=s['rounds']), open(d / f'{key}.wb.json', 'w'), ensure_ascii=False)
    shutil.copy(d / f'{key}.wb.json', W / f'{key}.wb.json')
    (d / 'template.html').write_text(theme.apply((LW / 'head.html').read_text() + f"const WKLOGO = '{logo}';\n" + (LW / 'flags.js').read_text() + (H / 'body_blitz.js').read_text() + tail))
    if '--snap' in sys.argv:
        sys.argv = [sys.argv[0], str(d / f'{key}.wb.json'), '--snap', f"0.0,0.2,{C['p0'] + .4},{C['n' + str(NR // 2)] + 1.5},{C['n' + str(NR - 1)] + 2},{END - .1}"]
        anim.build(d / 'template.html', {'end': 15.0, 'cues': {}, 'words': [], 'hook': '', 'rounds': [], 'title': '', 'cta': '', 'bighook': False, 'topic': '', 'cover': 0, 'cover_icon': ''}, duration=lambda s_: float(s_['end'])); continue
    mp4 = d / f'{key}.wb.mp4'
    if mp4.exists(): mp4.unlink()
    sys.argv = [sys.argv[0], str(d / f'{key}.wb.json')]
    anim.build(d / 'template.html', {'end': 15.0, 'cues': {}, 'words': [], 'hook': '', 'rounds': [], 'title': '', 'cta': '', 'bighook': False, 'topic': '', 'cover': 0, 'cover_icon': ''}, duration=lambda s_: float(s_['end']))
    for w in d.glob('work-*'): shutil.rmtree(w, ignore_errors=True)
    fin = OUTD / f'WissenKlick_W{WK}_{s["nr"]:02d}_{key}{"_stimme" if MP3 else ""}{"_" + WKS if WKS != str(WK) else ""}.mp4'
    subprocess.run(['python3', str(H / 'pops_blitz.py'), key, str(fin), f'{key}.voice.wav'], cwd=W, check=True, capture_output=True)
    lufs = subprocess.run(f"ffmpeg -i '{fin}' -af ebur128 -f null - 2>&1 | grep -E '^ +I:' | tail -1", shell=True, capture_output=True, text=True).stdout.split()[1]
    rep.append(f'{fin.name}  {END:.1f}s  {lufs} LUFS'); print('  ✓', rep[-1], flush=True)
shutil.copy(W / f'W{WKS}_Upload.txt', OUTD); print('\n'.join(['FERTIG'] + rep))
