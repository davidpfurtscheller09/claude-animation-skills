"""Duell: Whoosh+Pop auf Frame 0, Ticks, Reveal-Pops, Boss-Blitz, leise Musik (+ Stimme optional). python3 pops.py <key> <out.mp4> [voice.wav]"""
import sys, json, subprocess, numpy as np, soundfile as sf
key = sys.argv[1]; spec = json.load(open(f'{key}.wb.json')); C = spec['cues']; END = spec['end']; SR = 48000; N = int(END * SR)
SFX = '/home/user/artemnovitckii/claude-animation-skills/skills/geldstapel/assets/sfx/'
def load(p): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,'<f4').astype(float)
P = {k: load(SFX + k + '.wav') for k in ['pop_soft', 'pop_mid', 'pop_deep', 'click_tiny', 'shimmer', 'whoosh_soft']}
def env(n, a, d): t = np.arange(n) / SR; return np.minimum(1, t / max(a, 1e-4)) * np.exp(-t / d)
def tick(f=2200, g=.45): n = int(.05 * SR); t = np.arange(n) / SR; return g * np.sin(2 * np.pi * f * t) * env(n, .0005, .008)
fx = np.zeros(N)
def put(t, k, g=1.):
    x = P[k] if isinstance(k, str) else k; i = int(t * SR); j = min(N, i + len(x))
    if 0 <= i < N: fx[i:j] += g * x[:j - i]
put(0.0, 'whoosh_soft', .8); put(0.0, 'pop_deep', 1.0); put(.05, 'click_tiny', .8)
NR = len(spec['rounds']); LAST = NR - 1
for i in range(NR):
    t0, tp = C[f'n{i}'], C[f'p{i}']; cd = C.get(f'c{i}', t0)
    if f'h{i}_2' in C:
        for h in (C[f'h{i}_2'], C[f'h{i}_3']): put(h, 'pop_mid', .7); put(h + .03, 'click_tiny', .6)
    if i: put(t0, 'whoosh_soft', .6); put(t0 + .05, 'pop_mid', .6); put(t0 + .11, 'pop_mid', .5)
    n = max(1, round(tp - cd))
    for k in range(n): put(cd + k * (tp - cd) / n, tick(1400 + 200 * (k + 5 - n)), 1.)
    put(tp, 'pop_deep', .9); put(tp + .05, 'shimmer', .4)
put(C[f'n{LAST}'], 'pop_deep', 1.0); put(C[f'n{LAST}'] + .05, 'whoosh_soft', .6); put(C[f'p{LAST}'] + .3, 'pop_mid', .6); put(END - .55, 'pop_soft', .5)
vo = load(sys.argv[3])[:N] if len(sys.argv) > 3 else np.zeros(N); vo = np.pad(vo, (0, N - len(vo)))
speak = np.clip(np.convolve(np.abs(vo), np.ones(int(.1 * SR)) / int(.1 * SR), 'same') / .05, 0, 1); mix = vo + fx * .6 * (1 - .2 * speak)
m = load('/home/user/el_in/cinematic_promo.mp3')[int(8 * SR):][:N]; m = np.pad(m, (0, N - len(m))); m /= np.sqrt(np.mean(m[:int(20 * SR)] ** 2)) + 1e-9; m *= .06
t = np.arange(N) / SR; m *= np.clip(t / .3, 0, 1) * np.clip((END - t) / .6, 0, 1); m *= (1 - .5 * speak); mix += m
sf.write(f'{key}.mix.wav', np.stack([mix, mix], 1).astype('float32'), SR)
L = float(subprocess.run(f"ffmpeg -i {key}.mix.wav -af ebur128 -f null - 2>&1 | grep -o 'I: *-\\?[0-9.]*' | tail -1 | grep -o '\\-\\?[0-9.]*'", shell=True, capture_output=True, text=True).stdout)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'{key}/{key}.wb.mp4', '-i', f'{key}.mix.wav', '-filter:a', f'volume={-14.6 - L}dB,alimiter=limit=0.8:level=false', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', sys.argv[2]], check=True)
print('done')
