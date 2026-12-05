"""WissenKlick Blitz-3 (ab Woche 5): 14 Shorts à 3 Runden (Mittel → Leicht → Extrem), ~15 s, Hook/CTA nur als Text im Bild.
python3 plan_blitz.py <woche>  → weeks/W<woche>/week.json + Upload-Texte + ElevenLabs (nur Antworten, optional)"""
import sys, json, random
from pathlib import Path
from pools import NAME, TWINS, HARD_TWINS, CAP, CUR
H = Path(__file__).resolve().parent; WK = int(sys.argv[1]); OUT = H / 'weeks' / f'W{WK}'; OUT.mkdir(parents=True, exist_ok=True)
rnd = random.Random(5000 + WK); USEDF = H / 'used.json'
used = json.load(open(USEDF)) if USEDF.exists() else {}
for k in ('flags', 'cap', 'cur'): used.setdefault(k, [])
used.setdefault('weeks', {})
if str(WK) in used['weeks']:
    for k in ('flags', 'cap', 'cur'): used[k] = [x for x in used[k] if x not in used['weeks'][str(WK)].get(k, [])]
picked = {'flags': [], 'cap': [], 'cur': []}; wcodes = set()
# Flaggen nur mit erkennbaren Details – keine reinen Farbnuancen (Tschad/Rumänien, Monaco/Indonesien, …)
NUANCE = set('TD RO MC ID NL LU ML GN AT LV QA BH BJ MU YE RU HU BO LT GH EE BG'.split())
FL = {'m': [c for c in 'AU NZ IE CI CZ MA VN CL IS GR EG IN PE CO MX AR UA TH KR PT'.split() if c in NAME and c not in NUANCE],
      'l': [c for c in 'DE FR IT ES GB US JP CA BR CN CH TR SE NO DK FI PL'.split() if c in NAME],
      'x': [c for c in 'SC FJ PW TV NR MH KM ST DJ LI HT SV BS LR PR CM UZ EC KW MM LA BD JM CU SN NE VE UY'.split() if c in NAME]}
TWIN = {a: b for a, b in TWINS if (a, b) not in HARD_TWINS}
SP = {'Washington, D.C.': 'Washington D.C.', 'Renminbi (Yuan)': 'Renminbi', 'Đồng': 'Dong', 'Złoty': 'Zloty', 'Kyjiw': 'Kiew', 'N’Djamena': 'Ndschamena'}
def free(kind, cands, key):
    f = [c for c in cands if key(c) not in used[kind] and key(c) not in picked[kind] and key(c) not in wcodes]
    if not f: used[kind] = []; f = [c for c in cands if key(c) not in picked[kind] and key(c) not in wcodes]
    return f
def pick(cat, lvl):
    if cat == 'flag':
        c = rnd.choice(free('flags', FL[lvl], lambda x: x)); picked['flags'].append(c); wcodes.add(c)
        tw = TWIN.get(c)
        return dict(cat='flag', code=c, name=NAME[c], note=f'Nicht {NAME[tw]}!' if tw and lvl != 'l' else '', twin=tw if lvl != 'l' else None, say=NAME[c])
    pool, kind = (CAP, 'cap') if cat == 'cap' else (CUR, 'cur')
    ok = {'m': lambda x: x[4] == 3 or (x[4] == 2 and x[2]), 'l': lambda x: x[4] <= 2 and not (cat == 'cap' and x[2]), 'x': lambda x: x[4] == 5}[lvl]
    x = rnd.choice(free(kind, [x for x in pool if ok(x)], lambda x: x[0])); picked[kind].append(x[0]); wcodes.add(x[0])
    note = '' if not x[2] else (x[2] if x[2].endswith('!') else f'Nicht {x[2]}!')
    return dict(cat=cat, code=x[0], label=NAME[x[0]], name=x[1], note=note, say=SP.get(x[1], x[1]))
PL = {'flag': 'Flaggen-Quiz & Verwechslungsgefahr', 'cap': 'Hauptstädte-Quiz', 'cur': 'Währungen der Welt'}
HOOKS = ['Runde 3 ist richtig gemein 😈', 'Wette, du scheiterst an Runde 3?', 'Nur Profis schaffen alle 3 🧠', 'Schaffst du alle 3 ohne Pause?', 'Runde 3 knackt fast keiner 👀']
TITLES = {'flag': ['Flagge 3 erkennt fast keiner 👀', 'Welches Land? Runde 3 ist fies 🧠', 'Nur Profis erkennen Flagge 3 🌍', 'Erkennst du alle 3 Flaggen? ⏱️'],
          'cap': ['Hauptstadt 3 weiß fast keiner 🧠', 'Kennst du alle 3 Hauptstädte? 🌍', 'Hauptstadt-Quiz: Runde 3 ist fies ⏱️', 'Nur Profis kennen Hauptstadt 3 👀'],
          'cur': ['Welche Währung? Runde 3 ist fies 💰', 'Kennst du alle 3 Währungen? 💰', 'Währung 3 weiß fast keiner 🧠'],
          'mix': ['Flagge, Hauptstadt, Währung 🧠', 'Länder-Mix: Schaffst du alle 3? 🌍', 'Geo-Mix: Runde 3 ist fies ⏱️']}
PIN = ['Mal ehrlich: Wer hat bei Runde 3 kurz gezögert? 😅', '1, 2 oder 3 – wo bist du rausgeflogen? 👇', 'Wer hatte alle 3? Ehrlich bleiben 😄', 'Runde 3: Gewusst oder geraten? 🤔']
HEAD = {'flag': 'Welches <span style="color:#19E3D1">Land?</span>', 'cap': 'Hauptstadt-<span style="color:#19E3D1">Blitz.</span>', 'cur': 'Welche <span style="color:#19E3D1">Währung?</span>', 'mix': 'Länder-<span style="color:#19E3D1">Mix.</span>'}
PLAN = [('flag',) * 3] * 4 + [('cap',) * 3] * 4 + [('cur',) * 3] * 3 + [('flag', 'cap', 'cur'), ('cur', 'flag', 'cap'), ('cap', 'cur', 'flag')]
KEYS = ['f1', 'f2', 'f3', 'f4', 'h1', 'h2', 'h3', 'h4', 'w1', 'w2', 'w3', 'm1', 'm2', 'm3']
SH = {}; ti = {k: 0 for k in TITLES}
for n, (key, cats) in enumerate(zip(KEYS, PLAN)):
    rounds = [pick(c, l) for c, l in zip(cats, 'mlx')]
    for r, l in zip(rounds, ('MITTEL', 'LEICHT', 'EXTREM')): r['lvl'] = l
    th = 'mix' if len(set(cats)) > 1 else cats[0]; t = TITLES[th][(WK + ti[th]) % len(TITLES[th])]; ti[th] += 1
    ans = lambda r: r['name'] if r['cat'] == 'flag' else f"{r['label']} → {r['name']}"
    tags = {'flag': ['flaggen quiz', 'flaggen erraten', 'welches land ist das'], 'cap': ['hauptstädte quiz', 'hauptstadt quiz', 'hauptstädte der welt'],
            'cur': ['währungen der welt', 'währungs quiz', 'welche währung'], 'mix': ['länder quiz', 'flaggen quiz', 'hauptstadt quiz', 'währung quiz']}[th]
    tags += [(f"{r['name'].lower()} flagge" if r['cat'] == 'flag' else f"{'hauptstadt' if r['cat'] == 'cap' else 'währung'} {r['label'].lower()}") for r in rounds]
    SH[key] = dict(key=key, kind='blitz', body='blitz', pl=PL[cats[2]], theme=th, title=HEAD[th], hook=HOOKS[(WK + n) % len(HOOKS)], cta='1, 2 oder 3 – wo bist du rausgeflogen? 👇',
                   rounds=rounds, think=[3, 3, 5], lines=[('ans', f"[excited] {r['say']}!") for r in rounds], yt=t, pin=PIN[(WK + n) % len(PIN)],
                   desc='Drei Runden, kaum Zeit: ' + ' · '.join(ans(r) for r in rounds[:2]) + ' – und Runde 3 ist richtig schwer. Wie weit bist du gekommen?', tags=tags)
order = ['f1', 'h1', 'm1', 'w1', 'f2', 'h2', 'm2', 'w2', 'f3', 'h3', 'm3', 'w3', 'f4', 'h4']
for n, k in enumerate(order, 1): SH[k]['nr'] = n; SH[k]['key'] = f'b_{k}'
week = [SH[k] for k in order]
json.dump(week, open(OUT / 'week.json', 'w'), indent=1, ensure_ascii=False)
el = '\n\n'.join('\n'.join(l for _, l in s['lines']) for s in week); (OUT / f'W{WK}_ElevenLabs_NUR_EINFUEGEN.txt').write_text(el + '\n')
up = [f'WISSENKLICK – WOCHE {WK} – 14 BLITZ-SHORTS (3 Runden, ~15 s) – UPLOAD-TEXTE', 'Reihenfolge = Upload-Plan (2 Shorts pro Tag, Mo–So).',
      'Nach dem Veröffentlichen: den Kommentar unter „ANPINNEN“ selbst schreiben und oben anpinnen.', '']
for s in week:
    tags = list(dict.fromkeys(s['tags'] + ['allgemeinwissen', 'geografie quiz', 'quiz deutsch', 'wissenklick']))
    assert len(s['yt']) <= 40, s['yt']
    up += [f'--- Short {s["nr"]:02d} · {s["key"]} · Playlist: {s["pl"]} ---', f'TITEL: {s["yt"]}', f'BESCHREIBUNG: {s["desc"]}', '#quiz #geografie #allgemeinwissen #wissenklick',
           f'ANPINNEN: {s["pin"]}', 'TAGS: ' + ', '.join(tags), '']
(OUT / f'W{WK}_Upload.txt').write_text('\n'.join(up))
used['weeks'][str(WK)] = picked
for k in picked: used[k] = list(dict.fromkeys(used[k] + picked[k]))
json.dump(used, open(USEDF, 'w'), indent=1, ensure_ascii=False)
print(f'Woche {WK}: 14 Blitz-Shorts, ElevenLabs ≈ {len(el)} Zeichen')
for s in week: print(f'{s["nr"]:2d} {s["key"]:6s} {s["yt"]:38s}', ' | '.join(f"{r['lvl'][0]}:{r.get('label', '') + '→' if r['cat'] != 'flag' else ''}{r['name']}" for r in s['rounds']))
