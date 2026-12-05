"""WissenKlick Blitz-3 (ab Woche 5): 14 Shorts à 3 Runden (Mittel → Leicht → Extrem), ~15 s, Hook/CTA nur als Text im Bild.
python3 plan_blitz.py <woche>  → weeks/W<woche>/week.json + Upload-Texte + ElevenLabs (nur Antworten, optional)"""
import sys, json, random
from pathlib import Path
from pools import NAME, TWINS, HARD_TWINS, CAP, CUR
H = Path(__file__).resolve().parent; WKS = sys.argv[1]; WK = int(''.join(ch for ch in WKS if ch.isdigit())); OUT = H / 'weeks' / f'W{WKS}'; OUT.mkdir(parents=True, exist_ok=True)
rnd = random.Random(5000 + WK + 77 * (WKS != str(WK))); USEDF = H / 'used.json'
used = json.load(open(USEDF)) if USEDF.exists() else {}
for k in ('flags', 'cap', 'cur'): used.setdefault(k, [])
used.setdefault('weeks', {})
if WKS in used['weeks']:
    for k in ('flags', 'cap', 'cur'): used[k] = [x for x in used[k] if x not in used['weeks'][WKS].get(k, [])]
picked = {'flags': [], 'cap': [], 'cur': []}; wcodes = set()
# Flaggen nur mit erkennbaren Details – keine reinen Farbnuancen (Tschad/Rumänien, Monaco/Indonesien, …)
NUANCE = set('TD RO MC ID NL LU ML GN AT LV QA BH BJ MU YE RU HU BO LT GH EE BG'.split())
FL = {'m': [c for c in 'AU NZ IE CI CZ MA VN CL IS GR EG IN PE CO MX AR UA TH KR PT'.split() if c in NAME and c not in NUANCE],
      'l': [c for c in 'DE FR IT ES GB US JP CA BR CN CH TR SE NO DK FI PL'.split() if c in NAME],
      's': [c for c in 'JM CU UY VE BD LA MM KW AE SN NE NG KR'.split() if c in NAME and c not in NUANCE],
      'x': [c for c in 'SC FJ PW TV NR MH KM ST DJ LI HT SV BS LR PR CM UZ EC'.split() if c in NAME]}
TWIN = {a: b for a, b in TWINS if (a, b) not in HARD_TWINS}
SP = {'Washington, D.C.': 'Washington D.C.', 'Renminbi (Yuan)': 'Renminbi', 'Đồng': 'Dong', 'Złoty': 'Zloty', 'Kyjiw': 'Kiew', 'N’Djamena': 'Ndschamena'}
CUR_SHORT = set()
def free(kind, cands, key):
    f = [c for c in cands if key(c) not in used[kind] and key(c) not in picked[kind] and key(c) not in wcodes]
    if not f: f = [c for c in cands if key(c) not in used[kind] and key(c) not in picked[kind] and key(c) not in CUR_SHORT]
    if not f: used[kind] = []; f = [c for c in cands if key(c) not in picked[kind] and key(c) not in CUR_SHORT]
    if not f: f = [c for c in cands if key(c) not in CUR_SHORT]
    return f
def pick(cat, lvl):
    if cat == 'flag':
        c = rnd.choice(free('flags', FL[lvl], lambda x: x)); picked['flags'].append(c); wcodes.add(c); CUR_SHORT.add(c)
        tw = TWIN.get(c)
        return dict(cat='flag', code=c, name=NAME[c], note=f'Nicht {NAME[tw]}!' if tw and lvl != 'l' else '', twin=tw if lvl != 'l' else None, say=NAME[c])
    pool, kind = (CAP, 'cap') if cat == 'cap' else (CUR, 'cur')
    ok = {'m': lambda x: x[4] == 3 or (x[4] == 2 and x[2]), 'l': lambda x: x[4] <= 2 and not (cat == 'cap' and x[2]), 's': lambda x: x[4] == 4, 'x': lambda x: x[4] == 5}[lvl]
    x = rnd.choice(free(kind, [x for x in pool if ok(x)], lambda x: x[0])); picked[kind].append(x[0]); wcodes.add(x[0]); CUR_SHORT.add(x[0])
    note = '' if not x[2] else (x[2] if x[2].endswith('!') else f'Nicht {x[2]}!')
    return dict(cat=cat, code=x[0], label=NAME[x[0]], name=x[1], note=note, say=SP.get(x[1], x[1]))
PL = {'flag': 'Flaggen-Quiz & Verwechslungsgefahr', 'cap': 'Hauptstädte-Quiz', 'cur': 'Währungen der Welt'}
LV = {3: 'mlx', 5: 'mlssx', 8: 'mlmsssxx'}; LVN = dict(m='MITTEL', l='LEICHT', s='SCHWER', x='EXTREM')
THINK = lambda n: [3] * (n - 1) + [5]
HOOK3 = ['Runde 3 ist richtig gemein 😈', 'Wette, du scheiterst an Runde 3?', 'Nur Profis schaffen alle 3 🧠', 'Schaffst du alle 3 ohne Pause?', 'Runde 3 knackt fast keiner 👀']
HOOKN = ['Schaffst du alle {n}? 🧠', 'Wie weit kommst du? 👀', 'Bis Runde {n} schaffst du es nie 😈', 'Alle {n} ohne Pause? ⏱️']
WORD = {'flag': 'Flaggen', 'cap': 'Hauptstädte', 'cur': 'Währungen', 'mix': 'Länder-Fragen'}
EMO = {'flag': '🌍', 'cap': '🌍', 'cur': '💰', 'mix': '🧠'}
TITLES = {'flag': ['Flagge 3 erkennt fast keiner 👀', 'Welches Land? Runde 3 ist fies 🧠', 'Nur Profis erkennen Flagge 3 🌍', 'Erkennst du alle 3 Flaggen? ⏱️'],
          'cap': ['Hauptstadt 3 weiß fast keiner 🧠', 'Kennst du alle 3 Hauptstädte? 🌍', 'Hauptstadt-Quiz: Runde 3 ist fies ⏱️', 'Nur Profis kennen Hauptstadt 3 👀'],
          'cur': ['Welche Währung? Runde 3 ist fies 💰', 'Kennst du alle 3 Währungen? 💰', 'Währung 3 weiß fast keiner 🧠'],
          'mix': ['Flagge, Hauptstadt, Währung 🧠', 'Länder-Mix: Schaffst du alle 3? 🌍', 'Geo-Mix: Runde 3 ist fies ⏱️']}
TN = ['{n} {w}: Wo scheiterst du? {e}', '{n} {w} – wie weit kommst du? {e}', 'Schaffst du alle {n} {w}? {e}', '{n} {w}: Die letzte ist fies ⏱️']
PIN = ['Mal ehrlich: Wer hat bei der letzten Runde gezögert? 😅', 'Bei welcher Runde bist du rausgeflogen? 👇', 'Wer hatte alle? Ehrlich bleiben 😄', 'Letzte Runde: Gewusst oder geraten? 🤔']
HEAD = {'flag': 'Welches <span style="color:#19E3D1">Land?</span>', 'cap': 'Hauptstadt-<span style="color:#19E3D1">Blitz.</span>', 'cur': 'Welche <span style="color:#19E3D1">Währung?</span>', 'mix': 'Länder-<span style="color:#19E3D1">Mix.</span>'}
MIXC = ['flag', 'cap', 'cur']
def cats_for(th, n, off):
    return [th] * n if th != 'mix' else [MIXC[(i + off) % 3] for i in range(n)]
# Woche: 6× 3 Runden (~15 s), 5× 5 Runden (~25 s), 3× 8 Runden (~38 s) – alles unter 45 s
SET = [(3, 'flag'), (3, 'cap'), (3, 'cur'), (3, 'mix'), (3, 'flag'), (3, 'cap'), (5, 'flag'), (5, 'cap'), (5, 'cur'), (5, 'mix'), (5, 'mix'), (8, 'mix'), (8, 'flag'), (8, 'mix')]
if '--n' in sys.argv: SET = [tuple(x.split(':')) for x in sys.argv[sys.argv.index('--n') + 1].split(',')]; SET = [(int(a), b) for a, b in SET]
SH = {}; ti = {}
for n, (nr, th) in enumerate(SET):
    CUR_SHORT.clear(); cats = cats_for(th, nr, WK + n); rounds = [pick(c, l) for c, l in zip(cats, LV[nr])]
    for r, l in zip(rounds, LV[nr]): r['lvl'] = LVN[l]
    k = (nr, th); ti[k] = ti.get(k, 0) + 1
    if nr == 3: t = TITLES[th][(WK + ti[k]) % len(TITLES[th])]; hk = HOOK3[(WK + n) % len(HOOK3)]; cta = '1, 2 oder 3 – wo bist du rausgeflogen? 👇'
    else:
        cand = [x.format(n=nr, w=WORD[th], e=EMO[th]) for x in TN]; cand = [x for x in cand if len(x) <= 40] or [f'{nr} {WORD[th]} – schaffst du alle? {EMO[th]}']
        t = cand[(WK + n) % len(cand)]; hk = HOOKN[(WK + n) % len(HOOKN)].format(n=nr); cta = f'Wie viele von {nr}? Schreib’s rein 👇'
    ans = lambda r: r['name'] if r['cat'] == 'flag' else f"{r['label']} → {r['name']}"
    tags = {'flag': ['flaggen quiz', 'flaggen erraten', 'welches land ist das'], 'cap': ['hauptstädte quiz', 'hauptstadt quiz', 'hauptstädte der welt'],
            'cur': ['währungen der welt', 'währungs quiz', 'welche währung'], 'mix': ['länder quiz', 'flaggen quiz', 'hauptstadt quiz', 'währung quiz']}[th]
    tags += [(f"{r['name'].lower()} flagge" if r['cat'] == 'flag' else f"{'hauptstadt' if r['cat'] == 'cap' else 'währung'} {r['label'].lower()}") for r in rounds][:6]
    key = f"b{nr}_{ {'flag': 'f', 'cap': 'h', 'cur': 'w', 'mix': 'm'}[th] }{ti[k]}".replace(' ', '')
    SH[key] = dict(key=key, kind='blitz', body='blitz', pl=PL[cats[-1]], theme=th, title=HEAD[th], hook=hk, cta=cta, rounds=rounds, think=THINK(nr),
                   lines=[('ans', f"[excited] {r['say']}!") for r in rounds], yt=t, pin=PIN[(WK + n) % len(PIN)],
                   desc=f'{nr} Runden, kaum Zeit: ' + ' · '.join(ans(r) for r in rounds[:2]) + ' – und es wird immer schwerer. Wie weit bist du gekommen?', tags=tags)
keys = list(SH); order = []
by = {3: [k for k in keys if k.startswith('b3')], 5: [k for k in keys if k.startswith('b5')], 8: [k for k in keys if k.startswith('b8')]}
pat = [3, 5, 3, 8, 3, 5, 3, 5, 8, 3, 5, 3, 8, 5] if len(keys) == 14 else []
for x in pat: order.append(by[x].pop(0))
order += [k for k in keys if k not in order]
for n, k in enumerate(order, 1): SH[k]['nr'] = n
week = [SH[k] for k in order]
json.dump(week, open(OUT / 'week.json', 'w'), indent=1, ensure_ascii=False)
el = '\n\n'.join('\n'.join(l for _, l in s['lines']) for s in week); (OUT / f'W{WKS}_ElevenLabs_NUR_EINFUEGEN.txt').write_text(el + '\n')
up = [f'WISSENKLICK – WOCHE {WKS} – {len(week)} BLITZ-SHORTS (3/5/8 Runden, 15–40 s) – UPLOAD-TEXTE', 'Reihenfolge = Upload-Plan (2 Shorts pro Tag, Mo–So).',
      'Nach dem Veröffentlichen: den Kommentar unter „ANPINNEN“ selbst schreiben und oben anpinnen.', '']
for s in week:
    tags = list(dict.fromkeys(s['tags'] + ['allgemeinwissen', 'geografie quiz', 'quiz deutsch', 'wissenklick']))
    assert len(s['yt']) <= 40, s['yt']
    up += [f'--- Short {s["nr"]:02d} · {s["key"]} · Playlist: {s["pl"]} ---', f'TITEL: {s["yt"]}', f'BESCHREIBUNG: {s["desc"]}', '#quiz #geografie #allgemeinwissen #wissenklick',
           f'ANPINNEN: {s["pin"]}', 'TAGS: ' + ', '.join(tags), '']
(OUT / f'W{WKS}_Upload.txt').write_text('\n'.join(up))
used['weeks'][WKS] = picked
for k in picked: used[k] = list(dict.fromkeys(used[k] + picked[k]))
json.dump(used, open(USEDF, 'w'), indent=1, ensure_ascii=False)
print(f'Woche {WKS}: {len(week)} Blitz-Shorts, ElevenLabs ≈ {len(el)} Zeichen')
for s in week: print(f'{s["nr"]:2d} {s["key"]:6s} {s["yt"]:38s}', ' | '.join(f"{r['lvl'][0]}:{r.get('label', '') + '→' if r['cat'] != 'flag' else ''}{r['name']}" for r in s['rounds']))
