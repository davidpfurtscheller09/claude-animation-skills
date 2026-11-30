"""Long Form (4 Antworten) in 60-s-Stücken rendern und verlustfrei zusammenfügen. python3 build_chunks.py mc.wb.json [--snap t1,t2]"""
import sys, json, shutil, subprocess, base64
from pathlib import Path
H = Path(__file__).resolve().parent; SPECF = sys.argv[1]; TAG = Path(SPECF).stem.split('.')[0]; base = json.load(open(H / SPECF)); FULL = base['end']; CH = 60.0
SNAP = sys.argv[2:]
src = {'__wk': 'data:image/jpeg;base64,' + base64.b64encode(open('/home/user/wissenklick/assets/logo_sq.jpg', 'rb').read()).decode()}
tpl = (H / 'head16.html').read_text() + 'const LOGOSRC = ' + json.dumps(src) + ";\nconst DEFS = document.querySelector('defs');\n" + Path('/home/user/laender/wb/flags.js').read_text() + (H / 'longform_mc.js').read_text() + (H / 'tail16.html').read_text()
sys.path.insert(0, '/home/user/claude-animation-skills/kit'); import anim
D = {'end': 30.0, 'cues': {}, 'words': [], 'brands': [], 'levels': [], 'offset': 0, 'full': 0, 'teaser': [], 'tiers': [], 'introTitle': '', 'introSub': ''}
if SNAP:  # snapshots straight from the full timeline
    d = H / f'{TAG}_snap'; d.mkdir(exist_ok=True); (d / 'template.html').write_text(tpl); json.dump(dict(base, offset=0, full=FULL), open(d / 'c.wb.json', 'w'), ensure_ascii=False)
    sys.argv = [sys.argv[0], str(d / 'c.wb.json')] + SNAP; anim.build(d / 'template.html', D, duration=lambda s: float(s['end'])); sys.exit()
parts = []; k = 0; off = 0.0
while off < FULL - 1e-6:
    d = H / f'{TAG}_chunk{k}'; d.mkdir(exist_ok=True); (d / 'template.html').write_text(tpl)
    json.dump(dict(base, end=round(min(CH, FULL - off), 3), offset=off, full=FULL), open(d / 'c.wb.json', 'w'), ensure_ascii=False)
    out = d / 'c.wb.mp4'
    if not out.exists():
        sys.argv = [sys.argv[0], str(d / 'c.wb.json')]; anim.build(d / 'template.html', D, duration=lambda s: float(s['end']))
        for w in d.glob('work-*'): shutil.rmtree(w, ignore_errors=True)
    parts.append(out); print('chunk', k, 'ok', flush=True); k += 1; off += CH
(H / f'{TAG}_list.txt').write_text(''.join(f"file '{p}'\n" for p in parts))
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', str(H / f'{TAG}_list.txt'), '-c', 'copy', str(H / f'{TAG}_full.mp4')], check=True)
print('FULL OK')
