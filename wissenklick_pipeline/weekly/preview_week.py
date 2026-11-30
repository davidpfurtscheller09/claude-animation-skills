"""Günstige Wochen-Vorschau: geschätzte Zeiten, je Short 2 Standbilder → 1 Übersichtsbild (kein Video-Render)."""
import sys, json, base64, shutil
from pathlib import Path
from PIL import Image
H = Path(__file__).resolve().parent; WK = int(sys.argv[1]); W = H / 'weeks' / f'W{WK}'; SH = json.load(open(W / 'week.json'))
sys.path.insert(0, '/home/user/wissenklick'); import theme
sys.path.insert(0, '/home/user/claude-animation-skills/kit'); import anim
logo = 'data:image/jpeg;base64,' + base64.b64encode(Path('/home/user/wissenklick/assets/logo_sq.jpg').read_bytes()).decode()
tail = "tl.set({}, {}, END);\nwindow.__timelines = window.__timelines || {}; window.__timelines['main'] = tl;\n})();\n</script></body></html>\n"
LW = Path('/home/user/laender/wb'); tiles = []
for s in SH:
    C = {'hook_out': 2.4}; t = 0.0
    for i in range(len(s['rounds'])):
        C[f'n{i}'] = t
        if s['kind'] == 'pack': C[f'h{i}_2'] = t + 3; C[f'h{i}_3'] = t + 5.4; C[f'p{i}'] = t + 8; t += 10
        else: C[f'c{i}'] = t + .3; C[f'p{i}'] = t + 3.3 + (2 if i == len(s['rounds']) - 1 and s['think'][-1] == 5 else 0); t = C[f'p{i}'] + 2.2
    END = t + 1.5; d = W / ('pv_' + s['key']); d.mkdir(exist_ok=True)
    (d / 'template.html').write_text(theme.apply((LW / 'head.html').read_text() + f"const WKLOGO = '{logo}';\n" + (LW / 'flags.js').read_text() + (H / f"body_{s['body']}.js").read_text() + tail))
    json.dump(dict(end=END, cues=C, words=[], hook=s['hook'], title=s['title'], cta=s['cta'], rounds=s['rounds']), open(d / 'p.wb.json', 'w'), ensure_ascii=False)
    last = len(s['rounds']) - 1; ts = [1.0, C[f'p{last}'] + .8]
    sys.argv = [sys.argv[0], str(d / 'p.wb.json'), '--snap', ','.join(f'{x:.2f}' for x in ts)]
    anim.build(d / 'template.html', {'end': 30.0, 'cues': {}, 'words': [], 'hook': '', 'rounds': [], 'title': '', 'cta': ''}, duration=lambda s_: float(s_['end']))
    tiles += [Image.open(f).resize((216, 384)) for f in sorted((d / 'p.wb.snaps').glob('*.png'))[:2]]
    shutil.rmtree(d, ignore_errors=True)
sheet = Image.new('RGB', (216 * 7, 384 * 4), '#0A1433')
for k, im in enumerate(tiles): sheet.paste(im, ((k % 7) * 216, (k // 7) * 384))
sheet.save(W / f'W{WK}_Vorschau.jpg', quality=85); print('ok', W / f'W{WK}_Vorschau.jpg')
