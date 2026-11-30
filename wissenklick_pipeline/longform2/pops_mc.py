"""Long Form: Pops, Ticks, Level-Sounds, leise Musik (+ optional Stimme). python3 pops_lf.py <spec> <video> <out.mp4> [voice.wav]"""
import sys, json, subprocess, numpy as np, soundfile as sf
spec = json.load(open(sys.argv[1])); C = spec['cues']; END = spec['end']; SR = 48000; N = int(END * SR)
SFX = '/home/user/artemnovitckii/claude-animation-skills/skills/geldstapel/assets/sfx/'
def load(p): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,'<f4').astype(float)
P = {k: load(SFX + k + '.wav') for k in ['pop_soft', 'pop_mid', 'pop_deep', 'click_tiny', 'shimmer', 'whoosh_soft']}
def env(n, a, d): t = np.arange(n) / SR; return np.minimum(1, t / max(a, 1e-4)) * np.exp(-t / d)
def tick(f=2200, g=.35): n = int(.05 * SR); t = np.arange(n) / SR; return g * np.sin(2 * np.pi * f * t) * env(n, .0005, .008)
fx = np.zeros(N)
def put(t, k, g=1.):
    x = P[k] if isinstance(k, str) else k; i = int(t * SR); j = min(N, i + len(x))
    if 0 <= i < N: fx[i:j] += g * x[:j - i]
put(.1, 'whoosh_soft', .5); put(.15, 'pop_deep', .7)
for k in range(8): put(.5 + k * .1, 'pop_soft', .45)
put(C['rules'], 'pop_mid', .6)
for k in range(4):
    t = C[f'L{k}']; put(t, 'whoosh_soft', .6); put(t + .1, 'pop_deep', .9); put(t + .15, 'shimmer', .4); put(t + .5, 'pop_mid', .6)
NQ = len(spec['brands'])
for i in range(NQ):
    t0, cd, tp = C[f'n{i}'], C[f'q{i}_e'], C[f'p{i}']
    put(t0, 'pop_mid', .6); put(t0 + .05, 'whoosh_soft', .3)
    for k in range(4): put(t0 + .25 + k * .12, 'pop_soft', .35)
    ns = max(1, round(tp - cd))
    for k in range(ns): put(cd + k * (tp - cd) / ns, tick(1400 + 200 * (k + 5 - ns), .45), 1.)
    put(tp, 'pop_deep', .8); put(tp + .05, 'shimmer', .3)
h = C['half']; put(h, 'whoosh_soft', .6); put(h + .1, 'pop_deep', .9); put(h + 1.6, 'pop_mid', .6); put(h + 3.0, 'click_tiny', .8); put(h + 3.12, 'pop_mid', .8)
e = C['end']; put(e + .1, 'pop_deep', .8)
for k in range(4): put(e + .8 + k * .45, 'pop_mid', .55)
put(C['screen'] + .1, 'pop_deep', .7); put(C['screen'] + .2, 'shimmer', .4)
vo = load(sys.argv[4])[:N] if len(sys.argv) > 4 else np.zeros(N); vo = np.pad(vo, (0, N - len(vo)))
speak = np.clip(np.convolve(np.abs(vo), np.ones(int(.1 * SR)) / int(.1 * SR), 'same') / .05, 0, 1); mix = vo + fx * .55 * (1 - .2 * speak)
m = load('/home/user/el_in/cinematic_promo.mp3'); m = np.tile(m, int(np.ceil(END / (len(m) / SR))) + 1)[int(8 * SR):][:N]; m = np.pad(m, (0, N - len(m)))
m /= np.sqrt(np.mean(m[:int(20 * SR)] ** 2)) + 1e-9; m *= .05; t = np.arange(N) / SR; m *= np.clip(t / 1.0, 0, 1) * np.clip((END - t) / 2.0, 0, 1); m *= (1 - .5 * speak); mix += m
sf.write('mix.wav', np.stack([mix, mix], 1).astype('float32'), SR)
L = float(subprocess.run("ffmpeg -i mix.wav -af ebur128 -f null - 2>&1 | grep -o 'I: *-\\?[0-9.]*' | tail -1 | grep -o '\\-\\?[0-9.]*'", shell=True, capture_output=True, text=True).stdout)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', sys.argv[2], '-i', 'mix.wav', '-filter:a', f'volume={-14.6 - L}dB,alimiter=limit=0.8:level=false', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', sys.argv[3]], check=True)
print('done')
