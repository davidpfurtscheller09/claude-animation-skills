"""Woche-2-Long-Form: Spec mit geschätzten Zeiten (Vorschau ohne Stimme). 3 s Denkzeit, Level 3+4: 5 s."""
import json, sys
sys.path.insert(0, '.'); from mc_data import LEVELS, Q
NQ = len(Q); PER = NQ // 4; HALF = NQ // 2
C = {'rules': 2.6, 'lvlDur': 3.0}; t = 6.0
for i in range(NQ):
    if i == HALF: C['half'] = round(t, 2); t += 5.5; C['halfEnd'] = round(t, 2)
    if i % PER == 0: C[f'L{i // PER}'] = round(t, 2); t += C['lvlDur']
    C[f'n{i}'] = round(t, 2); C[f'q{i}_e'] = round(t + 2.4, 2); C[f'p{i}'] = round(t + 2.4 + (5.0 if i >= 2 * PER else 3.0), 2); t = C[f'p{i}'] + 4.0
C['end'] = round(t + .2, 2); C['screen'] = round(t + 9.5, 2); END = round(C['screen'] + 20, 2)
spec = {'end': END, 'cues': C, 'words': [], 'levels': LEVELS, 'teaser': [0, 9, 14, 16, 21, 22, 25, 27],
        'introTitle': 'Schaffst du<br><span style="color:#19E3D1">alle 28 Flaggen?</span>', 'introSub': '4 Antworten · 4 Level · 3 Sekunden – im Profi-Level 5',
        'tiers': [['0 – 13', 'Da geht noch was'], ['14 – 20', 'Gar nicht schlecht'], ['21 – 27', 'Respekt!'], ['28 / 28', 'Echter Flaggen-Profi']],
        'brands': [dict(code=c, name=n, capital=cap, fact=f, opts=o, ans=a) for c, n, cap, f, o, a in Q]}
json.dump(spec, open('wb/mc.wb.json', 'w'), indent=1, ensure_ascii=False); print('Länge ca.', END, f'{int(END // 60)}:{int(END % 60):02d}')
