"""Woche-2-Long-Form auf die Stimme schneiden (Überschriften aus der Aufnahme werden übersprungen)."""
import json, re, subprocess, numpy as np, soundfile as sf
SR = 48000; A = json.load(open('../woche2_vo/asr.json'))['w2']; VO = '../woche2_vo/w2.mp3'
X = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', VO, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, '<f4')
clip = lambda a, b: X[int(max(0, A[a][0] - .05) * SR):int((A[b][1] + .1) * SR)]
D = lambda a, b: A[b][1] - A[a][0] + .15
txt = [s[2] for s in A]; ix = lambda pat, start=0: next(i for i in range(start, len(A)) if re.search(pat, txt[i]))
iEnd = ix(r'^Auswertung'); iT2 = ix(r'^Teil 2')
fr = [i for i in range(iEnd) if re.match(r'^Frage \d+', txt[i])]; assert len(fr) == 56, len(fr)
real = fr[1::2]  # jede Frage: Überschrift + echte Zeile
lv_head = [ix(r'^Level 1'), ix(r'^Level 2'), ix(r'^Level 3'), ix(r'^Level 4')]
LV = {k: (h + 1, fr[14 * k] - 1) for k, h in enumerate(lv_head)}
iH = ix(r'zeit!'); HALF = (iH, fr[28] - 1); LV[2] = (lv_head[2] + 1, iH - 2)  # L3 steht vor der Halbzeit in der Aufnahme
bound = sorted(set(fr + lv_head + [iH - 1, iEnd]))
def ans(k): r = real[k]; return r + 1, min(b for b in bound if b > r) - 1
INTRO, RULES, ENDV = (ix(r'Flag+en ?Quiz', 20), ix(r'drei Sekunden', 20)), (ix(r'Zähl deine'), ix(r'Zähl deine') + 1), (iEnd + 1, iT2 - 1)
out = []; C = {'lvlDur': 3.0}; t = .2
out.append((t, clip(*INTRO))); t += D(*INTRO) + .2; C['rules'] = round(t, 2); out.append((t, clip(*RULES))); t += D(*RULES) + .4
for k in range(28):
    if k == 14: C['half'] = round(t, 2); out.append((t + .2, clip(*HALF))); t += max(5.5, D(*HALF) + .6); C['halfEnd'] = round(t, 2)
    if k % 7 == 0: L = LV[k // 7]; C[f'L{k // 7}'] = round(t, 2); out.append((t + .15, clip(*L))); d = max(3.0, D(*L) + .5); C[f'L{k // 7}_d'] = round(d, 2); t += d
    q = real[k]; a0, a1 = ans(k); C[f'n{k}'] = round(t, 2); out.append((t + .1, clip(q, q)))
    cd = t + max(2.0, D(q, q) + .5); C[f'q{k}_e'] = round(cd, 2); tp = cd + (5.0 if k >= 14 else 3.0); C[f'p{k}'] = round(tp, 2)
    out.append((tp + .05, clip(a0, a1))); t = tp + D(a0, a1) + .45
C['end'] = round(t, 2); out.append((t + .1, clip(*ENDV))); C['screen'] = round(t + D(*ENDV) + .6, 2); END = round(C['screen'] + 15, 2)
N = int(END * SR); v = np.zeros(N)
for s0, x in out: i0 = int(s0 * SR); v[i0:i0 + len(x)] += x[:max(0, N - i0)]
sf.write('mc.voice.wav', v.astype('float32'), SR)
spec = json.load(open('wb/mc.wb.json')); spec['cues'] = C; spec['end'] = END; json.dump(spec, open('wb/mc.wb.json', 'w'), indent=1, ensure_ascii=False)
f = lambda s: f'{int(s // 60)}:{int(s % 60):02d}'
print('Länge', f(END))
for a, b in [('0:00', 'Intro'), (f(C['L0']), 'Level 1 – Aufwärmen'), (f(C['L1']), 'Level 2 – Jetzt wird’s knifflig'), (f(C['half']), 'Halbzeit'), (f(C['L2']), 'Level 3 – Für Geografie-Fans'), (f(C['L3']), 'Level 4 – Experten-Runde'), (f(C['end']), 'Auswertung')]: print(a, b)
print('L', {k: ' '.join(txt[j] for j in range(a, b + 1)) for k, (a, b) in LV.items()}); print('HALF', ' '.join(txt[j] for j in range(*HALF)) , txt[HALF[1]])
for k in (0, 6, 13, 14, 20, 24, 27): a0, a1 = ans(k); print(k + 1, txt[real[k]], '→', ' | '.join(txt[j] for j in range(a0, a1 + 1)))
print('END', txt[ENDV[0]], '...', txt[ENDV[1]]); print('INTRO', txt[INTRO[0]], '...', txt[INTRO[1]])
