"""WissenKlick Wochen-Pools. Nur Länder, deren Flagge in flags.js gezeichnet ist."""
# ---------- Flaggen: Zwillinge (zeigen, Zwilling) ----------
NAME = dict(AE='VAE', AR='Argentinien', AT='Österreich', AU='Australien', BD='Bangladesch', BE='Belgien', BG='Bulgarien', BH='Bahrain', BJ='Benin', BO='Bolivien', BR='Brasilien', BS='Bahamas',
  CA='Kanada', CH='Schweiz', CI='Elfenbeinküste', CL='Chile', CM='Kamerun', CN='China', CO='Kolumbien', CU='Kuba', CZ='Tschechien', DE='Deutschland', DJ='Dschibuti', DK='Dänemark', EC='Ecuador',
  EE='Estland', EG='Ägypten', ES='Spanien', FI='Finnland', FJ='Fidschi', FR='Frankreich', GB='Großbritannien', GH='Ghana', GN='Guinea', GR='Griechenland', HT='Haiti', HU='Ungarn', ID='Indonesien',
  IE='Irland', IN='Indien', IS='Island', IT='Italien', JM='Jamaika', JP='Japan', KM='Komoren', KW='Kuwait', LA='Laos', LI='Liechtenstein', LR='Liberia', LT='Litauen', LU='Luxemburg', LV='Lettland',
  MA='Marokko', MC='Monaco', MH='Marshallinseln', ML='Mali', MM='Myanmar', MU='Mauritius', MX='Mexiko', NE='Niger', NG='Nigeria', NL='Niederlande', NO='Norwegen', NR='Nauru', NZ='Neuseeland',
  PE='Peru', PL='Polen', PR='Puerto Rico', PW='Palau', PY='Paraguay', QA='Katar', RO='Rumänien', RU='Russland', SC='Seychellen', SE='Schweden', SN='Senegal', ST='São Tomé und Príncipe',
  SV='El Salvador', TD='Tschad', TH='Thailand', TR='Türkei', TV='Tuvalu', UA='Ukraine', US='USA', UY='Uruguay', UZ='Usbekistan', VE='Venezuela', VN='Vietnam', YE='Jemen')
_P = [('TD', 'RO'), ('ID', 'MC'), ('IE', 'CI'), ('ML', 'GN'), ('LV', 'AT'), ('LU', 'NL'), ('NL', 'PY'), ('SN', 'ML'), ('AU', 'NZ'), ('US', 'LR'), ('CU', 'PR'), ('CO', 'EC'), ('EG', 'YE'),
      ('LT', 'BO'), ('NO', 'IS'), ('QA', 'BH'), ('AE', 'KW'), ('NE', 'IN'), ('HT', 'LI'), ('GR', 'UY'), ('JP', 'BD'), ('PW', 'BD'), ('BE', 'DE'), ('IT', 'MX'), ('IT', 'IE'), ('FR', 'NL'),
      ('PL', 'ID'), ('CO', 'VE'), ('CM', 'SN'), ('SE', 'FI'), ('DK', 'CH'), ('AR', 'UY'), ('GH', 'BO'), ('RU', 'NL'), ('HU', 'IT'), ('TV', 'FJ'), ('DJ', 'KM'), ('MH', 'NR')]
TWINS = [(a, b) for a, b in _P] + [(b, a) for a, b in _P]          # beide Richtungen → lange Rotation
HARD_TWINS = {('TD', 'RO'), ('RO', 'TD'), ('ID', 'MC'), ('MC', 'ID'), ('QA', 'BH'), ('BH', 'QA'), ('LU', 'NL'), ('NL', 'LU'), ('GN', 'ML'), ('ML', 'GN'), ('LV', 'AT'), ('AT', 'LV'), ('NR', 'MH'), ('KM', 'DJ')}
# ---------- Flaggen: Schwierigkeit 1–5 (Elimination) ----------
FLAG_TIER = {1: 'DE FR IT ES GB US JP CA BR CN CH TR'.split(), 2: 'MX AR SE NO DK FI GR PL IE AT BE NL IN KR'.split(), 3: 'PT CZ HU UA RU EG MA VN TH CL CO PE NZ AU ID IS'.split(),
             4: 'EE LV LT RO BG NG GH SN JM CU UY VE BD LA MM KW QA AE IL BO PY EC UZ'.split(), 5: 'BJ MU SC FJ PW TV NR MH KM ST DJ ML GN NE TD LI MC HT SV BS BH LR PR YE CM CI'.split()}
FLAG_TIER = {k: [c for c in v if c in NAME] for k, v in FLAG_TIER.items()}
FLAG_FACT = dict(DE='Schwarz, Rot, Gold!', FR='Bleu, blanc, rouge!', IT='Grün, Weiß, Rot!', ES='Mit Wappen auf Gelb!', GB='Der Union Jack!', US='50 Sterne!', JP='Die rote Sonne!', CA='Das Ahornblatt!',
  BR='Der Sternenhimmel über Rio!', CN='Fünf gelbe Sterne!', CH='Im Original quadratisch!', TR='Halbmond und Stern!', MX='Adler mit Schlange!', AR='Mit der Maisonne!', SE='Gelbes Kreuz auf Blau!',
  NO='Rot mit blauem Kreuz!', DK='Eine der ältesten Flaggen!', FI='Blaues Kreuz auf Weiß!', GR='Neun Streifen!', PL='Weiß oben, Rot unten!', IE='Grün, Weiß, Orange!', AT='Rot, Weiß, Rot!',
  BE='Senkrecht gestreift!', NL='Rot, Weiß, Blau!', IN='Mit dem Ashoka-Rad!', CZ='Der blaue Keil!', HU='Rot, Weiß, Grün!', UA='Himmel über Weizenfeld!', RU='Weiß, Blau, Rot!',
  EG='Mit dem Adler!', MA='Grünes Pentagramm!', VN='Gelber Stern auf Rot!', TH='Blau doppelt so breit!', CL='Ein Stern!', CO='Gelb doppelt so breit!', PE='Rot, Weiß, Rot!',
  NZ='Vier rote Sterne!', AU='Kreuz des Südens!', ID='Rot über Weiß!', IS='Blau mit rotem Kreuz!', EE='Blau, Schwarz, Weiß!', LV='Dunkles Karminrot!', LT='Gelb, Grün, Rot!',
  RO='Blau, Gelb, Rot!', BG='Weiß, Grün, Rot!', NG='Grün, Weiß, Grün!', GH='Der schwarze Stern!', SN='Grüner Stern!', JM='Kein Rot, Weiß oder Blau!', CU='Stern im roten Dreieck!',
  UY='Die Maisonne!', VE='Bogen aus Sternen!', BD='Roter Kreis auf Grün!', LA='Weißer Kreis auf Blau!', MM='Großer weißer Stern!', KW='Schwarzes Trapez!', QA='Neun Zacken!',
  AE='Roter Balken links!', BO='Rot, Gelb, Grün!', PY='Zwei verschiedene Seiten!', EC='Mit Wappen!', UZ='Halbmond und zwölf Sterne!', BJ='Grün, Gelb, Rot!', MU='Vier Farben!',
  SC='Fünf schräge Strahlen!', FJ='Hellblau mit Wappen!', PW='Gelber Mond!', TV='Neun Sterne!', NR='Der Äquator als Streifen!', MH='Stern mit 24 Zacken!', KM='Vier Sterne!',
  ST='Zwei schwarze Sterne!', DJ='Roter Stern im weißen Dreieck!', ML='Grün, Gelb, Rot!', GN='Rot, Gelb, Grün!', NE='Oranger Kreis!', TD='Fast wie Rumänien!', LI='Mit goldener Krone!',
  MC='Fast quadratisch!', HT='Blau über Rot!', SV='Blau, Weiß, Blau!', BS='Schwarzes Dreieck!', BH='Fünf Zacken!', LR='Ein Stern, elf Streifen!', PR='Rote Streifen!', YE='Rot, Weiß, Schwarz!',
  CM='Gelber Stern!', CI='Orange vorne!')
# ---------- Hauptstädte: (code, Hauptstadt, Falle oder '', Region, Schwierigkeit) ----------
CAP = [('AU', 'Canberra', 'Sydney', 'Ozeanien', 3), ('CA', 'Ottawa', 'Toronto', 'Amerika', 2), ('TR', 'Ankara', 'Istanbul', 'Europa', 2), ('BR', 'Brasília', 'Rio', 'Amerika', 2),
  ('MA', 'Rabat', 'Casablanca', 'Afrika', 3), ('VN', 'Hanoi', 'Ho-Chi-Minh-Stadt', 'Asien', 3), ('NZ', 'Wellington', 'Auckland', 'Ozeanien', 3), ('NG', 'Abuja', 'Lagos', 'Afrika', 4),
  ('CI', 'Yamoussoukro', 'Abidjan', 'Afrika', 5), ('US', 'Washington, D.C.', 'New York', 'Amerika', 1), ('IN', 'Neu-Delhi', 'Mumbai', 'Asien', 2), ('MM', 'Naypyidaw', 'Rangun', 'Asien', 5),
  ('BO', 'Sucre', 'La Paz ist nur Regierungssitz!', 'Amerika', 5), ('BJ', 'Porto-Novo', 'Cotonou', 'Afrika', 5), ('EC', 'Quito', 'Guayaquil', 'Amerika', 4), ('CN', 'Peking', 'Shanghai', 'Asien', 1),
  ('CM', 'Jaunde', 'Douala', 'Afrika', 5), ('AE', 'Abu Dhabi', 'Dubai', 'Asien', 3), ('PW', 'Ngerulmud', 'Koror', 'Ozeanien', 5), ('CH', 'Bern', 'Offiziell „Bundesstadt“ – nicht Zürich!', 'Europa', 2),
  ('JP', 'Tokio', '', 'Asien', 1), ('FR', 'Paris', '', 'Europa', 1), ('ES', 'Madrid', '', 'Europa', 1), ('IT', 'Rom', '', 'Europa', 1), ('DE', 'Berlin', '', 'Europa', 1),
  ('GB', 'London', '', 'Europa', 1), ('AT', 'Wien', '', 'Europa', 1), ('PL', 'Warschau', '', 'Europa', 2), ('CZ', 'Prag', '', 'Europa', 2), ('HU', 'Budapest', '', 'Europa', 2),
  ('RO', 'Bukarest', '', 'Europa', 3), ('BG', 'Sofia', '', 'Europa', 3), ('GR', 'Athen', '', 'Europa', 1), ('UA', 'Kyjiw', '', 'Europa', 2), ('RU', 'Moskau', '', 'Europa', 1),
  ('EE', 'Tallinn', '', 'Europa', 3), ('LV', 'Riga', '', 'Europa', 3), ('LT', 'Vilnius', '', 'Europa', 3), ('FI', 'Helsinki', '', 'Europa', 2), ('SE', 'Stockholm', '', 'Europa', 1),
  ('NO', 'Oslo', '', 'Europa', 1), ('DK', 'Kopenhagen', '', 'Europa', 1), ('IS', 'Reykjavík', '', 'Europa', 3), ('IE', 'Dublin', '', 'Europa', 1), ('BE', 'Brüssel', '', 'Europa', 1),
  ('LU', 'Luxemburg', '', 'Europa', 3), ('LI', 'Vaduz', '', 'Europa', 4), ('TH', 'Bangkok', '', 'Asien', 2), ('BD', 'Dhaka', '', 'Asien', 4), ('LA', 'Vientiane', '', 'Asien', 5),
  ('UZ', 'Taschkent', '', 'Asien', 4), ('QA', 'Doha', '', 'Asien', 3), ('KW', 'Kuwait-Stadt', '', 'Asien', 3), ('BH', 'Manama', '', 'Asien', 4), ('EG', 'Kairo', '', 'Afrika', 1),
  ('SN', 'Dakar', '', 'Afrika', 3), ('GH', 'Accra', '', 'Afrika', 3), ('LR', 'Monrovia', '', 'Afrika', 4), ('ML', 'Bamako', '', 'Afrika', 4), ('GN', 'Conakry', '', 'Afrika', 5),
  ('NE', 'Niamey', '', 'Afrika', 5), ('TD', 'N’Djamena', '', 'Afrika', 5), ('DJ', 'Dschibuti', '', 'Afrika', 4), ('MU', 'Port Louis', '', 'Afrika', 5), ('SC', 'Victoria', '', 'Afrika', 5),
  ('KM', 'Moroni', '', 'Afrika', 5), ('MX', 'Mexiko-Stadt', '', 'Amerika', 1), ('AR', 'Buenos Aires', '', 'Amerika', 1), ('CL', 'Santiago de Chile', '', 'Amerika', 2), ('PE', 'Lima', '', 'Amerika', 2),
  ('CO', 'Bogotá', '', 'Amerika', 2), ('VE', 'Caracas', '', 'Amerika', 3), ('UY', 'Montevideo', '', 'Amerika', 3), ('PY', 'Asunción', '', 'Amerika', 4), ('CU', 'Havanna', '', 'Amerika', 2),
  ('JM', 'Kingston', '', 'Amerika', 3), ('BS', 'Nassau', '', 'Amerika', 4), ('HT', 'Port-au-Prince', '', 'Amerika', 4), ('SV', 'San Salvador', '', 'Amerika', 3),
  ('FJ', 'Suva', '', 'Ozeanien', 4), ('TV', 'Funafuti', '', 'Ozeanien', 5), ('MH', 'Majuro', '', 'Ozeanien', 5)]
# ---------- Währungen: (code, Währung, Hinweis oder '', Region, Schwierigkeit) ----------
CUR = [('GB', 'Pfund Sterling', '', 'Europa', 1), ('CH', 'Schweizer Franken', '', 'Europa', 1), ('LI', 'Schweizer Franken', 'Kein eigenes Geld!', 'Europa', 4), ('MC', 'Euro', 'Obwohl nicht in der EU!', 'Europa', 4),
  ('DK', 'Dänische Krone', '', 'Europa', 2), ('SE', 'Schwedische Krone', '', 'Europa', 2), ('NO', 'Norwegische Krone', '', 'Europa', 2), ('IS', 'Isländische Krone', '', 'Europa', 3),
  ('CZ', 'Tschechische Krone', 'Kein Euro!', 'Europa', 3), ('PL', 'Złoty', '', 'Europa', 2), ('HU', 'Forint', '', 'Europa', 3), ('RO', 'Leu', '', 'Europa', 3), ('BG', 'Euro', 'Seit 2026!', 'Europa', 4),
  ('UA', 'Hrywnja', '', 'Europa', 4), ('RU', 'Rubel', '', 'Europa', 1), ('TR', 'Türkische Lira', '', 'Europa', 2), ('EE', 'Euro', '', 'Europa', 3),
  ('JP', 'Yen', '', 'Asien', 1), ('CN', 'Renminbi (Yuan)', '', 'Asien', 2), ('IN', 'Indische Rupie', '', 'Asien', 2), ('TH', 'Baht', '', 'Asien', 3), ('VN', 'Đồng', '', 'Asien', 3),
  ('ID', 'Rupiah', '', 'Asien', 3), ('BD', 'Taka', '', 'Asien', 4), ('MM', 'Kyat', '', 'Asien', 5), ('LA', 'Kip', '', 'Asien', 5), ('UZ', 'Som', '', 'Asien', 5), ('AE', 'Dirham', '', 'Asien', 3),
  ('QA', 'Katar-Riyal', '', 'Asien', 3), ('KW', 'Kuwait-Dinar', 'Eine der wertvollsten Währungen!', 'Asien', 4), ('BH', 'Bahrain-Dinar', '', 'Asien', 4),
  ('MA', 'Dirham', '', 'Afrika', 3), ('EG', 'Ägyptisches Pfund', '', 'Afrika', 3), ('NG', 'Naira', '', 'Afrika', 4), ('GH', 'Cedi', '', 'Afrika', 4), ('SN', 'CFA-Franc', 'Teilen sich viele Länder!', 'Afrika', 4),
  ('CM', 'CFA-Franc', '', 'Afrika', 5), ('GN', 'Guinea-Franc', '', 'Afrika', 5), ('MU', 'Mauritius-Rupie', '', 'Afrika', 5), ('SC', 'Seychellen-Rupie', '', 'Afrika', 5), ('ST', 'Dobra', '', 'Afrika', 5),
  ('LR', 'Liberianischer Dollar', '', 'Afrika', 4), ('DJ', 'Dschibuti-Franc', '', 'Afrika', 5),
  ('US', 'US-Dollar', '', 'Amerika', 1), ('CA', 'Kanadischer Dollar', '', 'Amerika', 1), ('MX', 'Mexikanischer Peso', '', 'Amerika', 2), ('BR', 'Real', '', 'Amerika', 2), ('AR', 'Argentinischer Peso', '', 'Amerika', 3),
  ('CL', 'Chilenischer Peso', '', 'Amerika', 3), ('CO', 'Kolumbianischer Peso', '', 'Amerika', 3), ('PE', 'Sol', '', 'Amerika', 4), ('VE', 'Bolívar', '', 'Amerika', 4), ('PY', 'Guaraní', '', 'Amerika', 5),
  ('BO', 'Boliviano', '', 'Amerika', 4), ('EC', 'US-Dollar', 'Keine eigene Währung!', 'Amerika', 5), ('SV', 'US-Dollar', 'Keine eigene Währung!', 'Amerika', 5), ('HT', 'Gourde', '', 'Amerika', 5),
  ('JM', 'Jamaika-Dollar', '', 'Amerika', 3), ('CU', 'Kubanischer Peso', '', 'Amerika', 4),
  ('AU', 'Australischer Dollar', '', 'Ozeanien', 1), ('NZ', 'Neuseeland-Dollar', '', 'Ozeanien', 2), ('FJ', 'Fidschi-Dollar', '', 'Ozeanien', 4), ('TV', 'Australischer Dollar', 'Kein eigenes Papiergeld!', 'Ozeanien', 5),
  ('NR', 'Australischer Dollar', '', 'Ozeanien', 5), ('PW', 'US-Dollar', 'Keine eigene Währung!', 'Ozeanien', 5), ('MH', 'US-Dollar', 'Keine eigene Währung!', 'Ozeanien', 5)]
