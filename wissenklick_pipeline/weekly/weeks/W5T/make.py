import json, sys
sys.path.insert(0, '/home/user/wissenklick/weekly'); from pools import NAME
CTA = 'Wo bist du rausgeflogen? 1, 2 oder 3 👇'; PIN = 'Bei Frage 3 hätte ich selbst kurz überlegen müssen 😅 Wie weit seid ihr gekommen?'
F = lambda c, lvl, tw=None: dict(cat='flag', code=c, name=NAME[c], note=f'Nicht {NAME[tw]}!' if tw else '', twin=tw, lvl=lvl, say=NAME[c])
X = lambda cat, c, ans, lvl, note='': dict(cat=cat, code=c, label=NAME[c], name=ans, note=note, lvl=lvl, say=ans)
V = [
 ('t1_flaggen', 'Flaggen-Quiz & Verwechslungsgefahr', 'Welches <span style="color:#19E3D1">Land?</span>', 'Erkennst du alle 3 Flaggen? 🚩',
  [F('NZ', 'MITTEL', 'AU'), F('IE', 'LEICHT', 'CI'), F('LI', 'EXTREM', 'HT')],
  'Neuseeland oder Australien? Irland oder Elfenbeinküste? Wer genau hinschaut, erkennt die Unterschiede – die letzte Flagge ist richtig fies.',
  ['flaggen quiz', 'flaggen erraten', 'australien neuseeland flagge', 'irland elfenbeinküste flagge', 'liechtenstein flagge', 'ähnliche flaggen']),
 ('t2_waehrung', 'Währungen der Welt', 'Welche <span style="color:#19E3D1">Währung?</span>', 'Kein Euro! Welche Währung? 💰',
  [X('cur', 'CZ', 'Tschechische Krone', 'MITTEL', 'Kein Euro!'), X('cur', 'DK', 'Dänische Krone', 'LEICHT', 'Kein Euro!'), X('cur', 'EC', 'US-Dollar', 'EXTREM', 'Keine eigene Währung!')],
  'Tschechien, Dänemark, Ecuador – drei Länder, bei denen fast jeder bei der Währung danebenliegt. Wie weit kommst du?',
  ['währungen der welt', 'währungs quiz', 'welche währung', 'tschechien währung', 'dänemark währung', 'ecuador währung']),
 ('t3_hauptstadt', 'Hauptstädte-Quiz', 'Hauptstadt-<span style="color:#19E3D1">Falle.</span>', 'Hauptstadt-Falle: Wer rät richtig? 🏛️',
  [X('cap', 'AU', 'Canberra', 'MITTEL', 'Nicht Sydney!'), X('cap', 'CA', 'Ottawa', 'SCHWER', 'Nicht Toronto!'), X('cap', 'MM', 'Naypyidaw', 'EXTREM', 'Nicht Rangun!')],
  'Die größte Stadt ist nicht immer die Hauptstadt: Australien, Kanada – und eine, die fast niemand kennt.',
  ['hauptstädte quiz', 'hauptstadt quiz', 'hauptstadt australien', 'hauptstadt kanada', 'hauptstadt myanmar', 'fangfragen']),
 ('t4_kombi', 'Währungen der Welt', 'Kombi-<span style="color:#19E3D1">Boss.</span>', 'Flagge, Hauptstadt, Währung 🏛️💰',
  [F('MX', 'MITTEL', 'IT'), X('cap', 'TR', 'Ankara', 'SCHWER', 'Nicht Istanbul!'), X('cur', 'LA', 'Kip', 'EXTREM')],
  'Eine Flagge, eine Hauptstadt, eine Währung – und jede Runde wird schwerer. Schaffst du den Kombi-Boss?',
  ['länder quiz', 'flaggen quiz', 'hauptstadt quiz', 'währung quiz', 'mexiko flagge', 'hauptstadt türkei', 'laos währung'])]
week, up = [], ['WISSENKLICK – TESTREIHE (16-Sekunden-Template) – 4 SHORTS', 'Tag 1–4: je 1 Short pro Tag. Nach dem Upload Kommentar unter ANPINNEN schreiben und anpinnen.', '']
for n, (key, pl, head, yt, rounds, desc, tags) in enumerate(V, 1):
    assert len(yt) <= 40, (yt, len(yt))
    week.append(dict(key=key, nr=n, kind='blitz', body='blitz', pl=pl, title=head, hook='Nur 1 % schafft alle 3', bighook=True, cta=CTA, rounds=rounds,
                     think=[3, 3, 5], rv=[1.0, 1.0, 1.0], gap=.5, lines=[('ans', f"[excited] {r['say']}!") for r in rounds], yt=yt, pin=PIN))
    up += [f'--- Test-Short {n} · {key} · Playlist: {pl} ---', f'TITEL: {yt}', f'BESCHREIBUNG: {desc}', '#quiz #geografie #allgemeinwissen #wissenklick',
           f'ANPINNEN: {PIN}', 'TAGS: ' + ', '.join(tags + ['allgemeinwissen', 'quiz deutsch', 'wissenklick']), '']
json.dump(week, open('week.json', 'w'), indent=1, ensure_ascii=False); open('W5T_Upload.txt', 'w').write('\n'.join(up))
open('W5T_ElevenLabs_NUR_EINFUEGEN.txt', 'w').write('\n\n'.join('\n'.join(l for _, l in s['lines']) for s in week) + '\n'); print('ok')
