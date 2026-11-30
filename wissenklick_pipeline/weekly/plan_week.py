"""WissenKlick Wochenplan: 14 Shorts (5 Flaggen, 5 Hauptstädte, 4 Währungen) + ElevenLabs-Volltext + Upload-Texte.
python3 plan_week.py <woche>   → weeks/W<woche>/  (Auswahl wird in used.json gemerkt, keine Wiederholung bis ein Pool leer ist)"""
import sys, json, random
from pathlib import Path
from pools import NAME, TWINS, HARD_TWINS, FLAG_TIER, FLAG_FACT, CAP, CUR
H = Path(__file__).resolve().parent; WK = int(sys.argv[1]); OUT = H / 'weeks' / f'W{WK}'; OUT.mkdir(parents=True, exist_ok=True)
rnd = random.Random(1000 + WK); USEDF = H / 'used.json'
used = json.load(open(USEDF)) if USEDF.exists() else {}
used.setdefault('twins', []); used.setdefault('flags', []); used.setdefault('cap', []); used.setdefault('cur', []); used.setdefault('weeks', {})
if str(WK) in used['weeks']:  # gleiche Woche nochmal → gleiche Auswahl wiederherstellen
    for k in ('twins', 'flags', 'cap', 'cur'): used[k] = [x for x in used[k] if x not in used['weeks'][str(WK)].get(k, [])]
picked = {'twins': [], 'flags': [], 'cap': [], 'cur': []}; week_codes = set()
def take(kind, cands, n, key=lambda x: x):
    free = [c for c in cands if key(c) not in used[kind] and key(c) not in picked[kind]]
    if len(free) < n: used[kind] = []; free = [c for c in cands if key(c) not in picked[kind]]  # Pool leer → neu beginnen
    return free
SPOKEN = {'Washington, D.C.': 'Washington D.C.', 'Renminbi (Yuan)': 'Renminbi – also Yuan', 'Đồng': 'Dong', 'Złoty': 'Zloty', 'Kyjiw': 'Kiew', 'N’Djamena': 'Ndschamena'}
sp = lambda s: SPOKEN.get(s, s)
NUMW = {3: 'drei', 4: 'vier', 5: 'fünf', 9: 'neun'}
cta = lambda n: (f'Mal ehrlich: Wer hatte {n}/{n} ohne Pause? 👇', f'[curious] Mal ehrlich: Wer hatte {NUMW[n]} von {NUMW[n]} – ohne zu pausieren?')
SHORTS = []
def add(**k): SHORTS.append(k)
# ---------------- Flaggen (5): 3× Zwillinge, 2× 3-Sekunden ----------------
TW_HOOK = ['Ohne Hilfe – erkennst du sie?', 'Das verwechseln viele!', 'Schau ganz genau hin!', 'Wette, du tippst falsch?', 'Nur Profis sehen den Unterschied!']
for s in range(3):
    norm = [t for t in take('twins', TWINS, 4, key=lambda t: '-'.join(t)) if t not in HARD_TWINS and not ({*t} & week_codes)]
    hard = [t for t in take('twins', TWINS, 1, key=lambda t: '-'.join(t)) if t in HARD_TWINS and not ({*t} & week_codes)] or [t for t in HARD_TWINS if not ({*t} & week_codes)]
    rnd.shuffle(norm); rnd.shuffle(hard); pr = norm[:3] + [hard[0]]
    for a, b in pr: week_codes |= {a, b}; picked['twins'].append(f'{a}-{b}')
    hk = TW_HOOK[(WK * 3 + s) % len(TW_HOOK)]; ct = cta(4)
    rounds = [dict(code=a, name=NAME[a], twin=b, twinName=NAME[b], hard=i == 3) for i, (a, b) in enumerate(pr)]
    lines = [('hook', f'[excited] Fast identische Flaggen! [short pause] {hk}')] + [('ans', f'[excited] {NAME[a]}! Nicht {NAME[b]}!') for a, b in pr[:3]] + \
            [('boss', '[dramatic] Die schwerste zum Schluss!'), ('ans', f'[excited] {NAME[pr[3][0]]}! Nicht {NAME[pr[3][1]]}! {ct[1]}')]
    add(key=f'f_twin{s + 1}', pl='Flaggen-Quiz & Verwechslungsgefahr', body='free', kind='free', title='Fast <span style="color:#19E3D1">identisch.</span>', hook=hk, cta=ct[0], rounds=rounds, lines=lines, think=[3, 3, 3, 5],
        yt=f'Flaggen erraten: {NAME[pr[3][0]]} oder {NAME[pr[3][1]]}?', desc=f'{NAME[pr[0][0]]} oder {NAME[pr[0][1]]}? {NAME[pr[1][0]]} oder {NAME[pr[1][1]]}? Diese Flaggen sehen sich zum Verwechseln ähnlich – und die letzte ist richtig gemein.',
        tags=['fast identische flaggen', 'ähnliche flaggen', 'flaggen verwechseln'] + [f'{NAME[a].lower()} {NAME[b].lower()} flagge' for a, b in pr])
EL_HOOK = ['Falsch – und du bist raus!', 'Nur drei Sekunden pro Flagge!']
for s in range(2):
    fl = []
    for tier in range(1, 6):
        c = [x for x in take('flags', FLAG_TIER[tier], 1) if x not in week_codes and x not in fl]; rnd.shuffle(c); fl.append(c[0]); week_codes.add(c[0]); picked['flags'].append(c[0])
    hk = EL_HOOK[(WK + s) % 2]; ct = cta(5)
    rounds = [dict(code=c, name=NAME[c], fact=FLAG_FACT.get(c, '')) for c in fl]
    lines = [('hook', f'[excited] Drei-Sekunden-Challenge! [short pause] {hk}')] + [('ans', f'[excited] {NAME[c]}!') for c in fl[:4]] + [('boss', '[dramatic] Letztes Level!'), ('ans', f'[excited] {NAME[fl[4]]}! {ct[1]}')]
    add(key=f'f_3sek{s + 1}', pl='Flaggen-Quiz & Verwechslungsgefahr', body='free', kind='free', title='3-Sekunden-<span style="color:#19E3D1">Challenge.</span>', hook='Falsch = raus!' if s == 0 else '3 Sekunden pro Flagge!', cta=ct[0], rounds=rounds, lines=lines, think=[3] * 5,
        yt='3 Sekunden pro Flagge – Schaffst du alle 5? ⏱️', desc=f'Fünf Flaggen, fünf Level, jeweils nur drei Sekunden – von {NAME[fl[0]]} bis {NAME[fl[4]]}.', tags=['3 sekunden challenge', 'flaggen challenge', 'welches land ist das'] + [f'{NAME[c].lower()} flagge' for c in fl])
# ---------------- Hauptstädte (5): 1× Fangfragen, 4× Regionen ----------------
def pick5(kind, pool, region=None, traps=None):
    c = [x for x in take(kind, pool, 5, key=lambda x: x[0]) if (region is None or x[3] == region) and (traps is None or bool(x[2]) == traps)]
    c.sort(key=lambda x: (x[4], rnd.random())); n = len(c)
    sel = [c[min(n - 1, round(i * (n - 1) / 4))] for i in range(5)] if n >= 5 else c
    sel = list(dict.fromkeys(sel)); i = 0
    while len(sel) < 5 and i < n:
        if c[i] not in sel: sel.append(c[i])
        i += 1
    sel.sort(key=lambda x: x[4]); [week_codes.add(x[0]) or picked[kind].append(x[0]) for x in sel]; return sel
def note(x): return '' if not x[2] else (x[2] if x[2].endswith('!') else f'Nicht {x[2]}!')
GEN = {'Europa': 'Europas', 'Asien': 'Asiens', 'Afrika': 'Afrikas', 'Amerika': 'Amerikas', 'Ozeanien': 'Ozeaniens'}
REG = ['Europa', 'Asien', 'Afrika', 'Amerika']
def capshort(key, sel, title, hookspoken, hk, yt, desc):
    ct = cta(5); rounds = [dict(code=x[0], label=NAME[x[0]], name=x[1], trap=note(x), q='Hauptstadt?', hard=i == 4) for i, x in enumerate(sel)]
    al = lambda x: f'[excited] {sp(x[1])}!' + (f' Nicht {x[2]}!' if x[2] and not x[2].endswith('!') else '')
    lines = [('hook', f'[excited] {hookspoken}')] + [('ans', al(x)) for x in sel[:4]] + [('boss', '[dramatic] Boss-Level!'), ('ans', al(sel[4]) + ' ' + ct[1])]
    add(key=key, pl='Hauptstädte-Quiz', body='free', kind='free', title=title, hook=hk, cta=ct[0], rounds=rounds, lines=lines, think=[3, 3, 3, 3, 5], yt=yt, desc=desc,
        tags=['hauptstädte quiz', 'hauptstadt quiz', 'hauptstädte der welt'] + [f'hauptstadt {NAME[x[0]].lower()}' for x in sel])
sel = pick5('cap', CAP, traps=True)
capshort('h_fang', sel, 'Hauptstadt-<span style="color:#19E3D1">Fangfragen.</span>', 'Hauptstadt-Fangfragen! [short pause] Schaffst du fünf von fünf?', 'Fast jeder tippt hier falsch!' if False else 'Schaffst du 5/5?',
         'Hauptstadt-Fangfragen: Schaffst du 5/5? 🏛️', f'Die größte Stadt ist nicht immer die Hauptstadt – von {NAME[sel[0][0]]} bis {NAME[sel[4][0]]}.')
regs = [REG[(WK + i) % 4] for i in range(4)]
for i, rg in enumerate(regs):
    sel = pick5('cap', CAP, region=rg)
    capshort(f'h_{rg.lower()}', sel, f'Hauptstädte <span style="color:#19E3D1">{GEN[rg]}.</span>', f'Hauptstädte {GEN[rg]}! [short pause] Schaffst du fünf von fünf?', 'Schaffst du 5/5?',
             f'Hauptstädte {GEN[rg]}: Schaffst du 5/5? 🌍', f'Fünf Länder aus {rg}, jeweils drei Sekunden – die letzte Frage ist die schwerste.')
# ---------------- Währungen (4): 3× Regionen, 1× Länder-Paket ----------------
CREG = [['Europa', 'Asien', 'Amerika'], ['Afrika', 'Europa', 'Ozeanien'], ['Asien', 'Amerika', 'Europa'], ['Amerika', 'Afrika', 'Asien']][WK % 4]
for rg in CREG:
    pool = CUR if rg != 'Ozeanien' else CUR
    sel = pick5('cur', pool, region=rg) if rg != 'Ozeanien' else pick5('cur', [x for x in CUR if x[3] in ('Ozeanien', 'Amerika')], None)
    ct = cta(5); rounds = [dict(code=x[0], label=NAME[x[0]], name=x[1], trap=x[2], q='Welche Währung?', hard=i == 4) for i, x in enumerate(sel)]
    lines = [('hook', f'[excited] Welche Währung? [short pause] {rg}-Quiz! Schaffst du fünf von fünf?')] + [('ans', f'[excited] {sp(x[1])}!') for x in sel[:4]] + \
            [('boss', '[dramatic] Boss-Level!'), ('ans', f'[excited] {sp(sel[4][1])}! {ct[1]}')]
    add(key=f'w_{rg.lower()}', pl='Währungen der Welt', body='free', kind='free', title='Welche <span style="color:#19E3D1">Währung?</span>', hook=f'{rg}-Quiz: 5/5?', cta=ct[0], rounds=rounds, lines=lines, think=[3, 3, 3, 3, 5],
        yt=f'Welche Währung? {rg}-Quiz: Schaffst du 5/5? 💰', desc=f'Von {NAME[sel[0][0]]} bis {NAME[sel[4][0]]} – erkennst du alle fünf Währungen?', tags=['währungen der welt', 'währungs quiz', 'welche währung'] + [f'{NAME[x[0]].lower()} währung' for x in sel])
capd = {x[0]: x for x in CAP}; pk = []
for x in sorted([x for x in take('cur', CUR, 3, key=lambda x: x[0]) if x[0] in capd and x[0] not in picked['cur'] and x[1] not in ('Euro', 'US-Dollar', 'CFA-Franc')], key=lambda x: (x[4], rnd.random())):
    if len(pk) < 3 and (not pk or x[4] > pk[-1][4]): pk.append(x)
for x in pk: week_codes.add(x[0]); picked['cur'].append(x[0])
ct = cta(9); hide = lambda x: (x[1].split('-')[-1] if '-' in x[1] else x[1].split()[-1]) if NAME[x[0]][:4].lower() in x[1].lower() else x[1]
rounds = [dict(code=x[0], name=NAME[x[0]], currency=hide(x), capital=capd[x[0]][1]) for x in pk]
lines = []
for i, x in enumerate(pk):
    pre = 'Länder-Paket! [short pause] Errate das Land – so früh wie möglich!' if i == 0 else ('Boss-Level!' if i == 2 else 'Nächstes!')
    lines += [('cur', f'[excited] {pre} Währung: {sp(hide(x))}.'), ('cap', f'[curious] Hauptstadt: {sp(capd[x[0]][1])}.'), ('flag', '[curious] Die Flagge!'), ('ans', f'[excited] {NAME[x[0]]}!' + (' ' + ct[1] if i == 2 else ''))]
add(key='w_paket', pl='Währungen der Welt', body='pack', kind='pack', title='Länder-<span style="color:#19E3D1">Paket.</span>', hook='Errate das Land – so früh wie möglich!', cta=ct[0], rounds=rounds, lines=lines,
    yt='Errate das Land: Währung, Hauptstadt, Flagge 💰🏛️🚩', desc='Erst die Währung, dann die Hauptstadt, zum Schluss die Flagge – je früher du das Land weißt, desto mehr Punkte.', tags=['errate das land', 'länder quiz', 'währung quiz', 'hauptstadt quiz'] + [f'{NAME[x[0]].lower()} währung' for x in pk])
# ---------------- Ausgabe ----------------
order = ['f_twin1', 'h_fang', 'w_' + CREG[0].lower(), 'f_3sek1', 'h_' + regs[0].lower(), 'f_twin2', 'w_paket', 'h_' + regs[1].lower(), 'f_3sek2', 'w_' + CREG[1].lower(), 'h_' + regs[2].lower(), 'f_twin3', 'w_' + CREG[2].lower(), 'h_' + regs[3].lower()]
S = {s['key']: s for s in SHORTS}; assert sorted(order) == sorted(S), (order, list(S))
for n, k in enumerate(order, 1): S[k]['nr'] = n
json.dump([S[k] for k in order], open(OUT / 'week.json', 'w'), indent=1, ensure_ascii=False)
el = '\n\n'.join('\n'.join(l for _, l in S[k]['lines']) for k in order)
(OUT / f'W{WK}_ElevenLabs_NUR_EINFUEGEN.txt').write_text(el + '\n')
TAGB = {'Flaggen-Quiz & Verwechslungsgefahr': ['flaggen quiz', 'flaggen erraten'], 'Hauptstädte-Quiz': ['geografie quiz'], 'Währungen der Welt': ['geld', 'geografie quiz']}
up = [f'WISSENKLICK – WOCHE {WK} – 14 SHORTS – UPLOAD-TEXTE', 'Reihenfolge = Upload-Plan (2 Shorts pro Tag, Mo–So). Playlist steht jeweils dabei.', '']
for k in order:
    s = S[k]; tags = list(dict.fromkeys(s['tags'] + TAGB[s['pl']] + ['allgemeinwissen', 'quiz deutsch', 'wissenklick', 'shorts']))
    up += [f'--- Short {s["nr"]:02d} · {s["key"]} · Playlist: {s["pl"]} ---', f'TITEL: {s["yt"]} #shorts',
           f'BESCHREIBUNG: {s["desc"]} {s["cta"].replace(" ohne Pause", " ohne zu pausieren")}', '#quiz #geografie #allgemeinwissen #wissenklick #shorts', 'TAGS: ' + ', '.join(tags), '']
(OUT / f'W{WK}_Upload.txt').write_text('\n'.join(up))
used['weeks'][str(WK)] = picked
for k in picked: used[k] = list(dict.fromkeys(used[k] + picked[k]))
json.dump(used, open(USEDF, 'w'), indent=1, ensure_ascii=False)
chars = len(el); print(f'Woche {WK}: {len(order)} Shorts, ElevenLabs ≈ {chars} Zeichen')
for k in order: print(f'{S[k]["nr"]:2d} {k:10s}', ' → '.join(r.get('label') or r['name'] for r in S[k]['rounds']))
