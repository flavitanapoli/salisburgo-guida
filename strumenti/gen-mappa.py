#!/usr/bin/env python3
"""Crea mappa-dati.js e il disegno di riserva (senza internet) mappa/mappa-v1.svg.
Percorso a piedi: routing.openstreetmap.de (profilo pedonale, dati OSM), salvato in strumenti/percorso.json (8/12/2026).
Punti: Nominatim/OpenStreetMap. Bagno del Vogelhaus: posizione stimata. Uso: python3 -I strumenti/gen-mappa.py CARTELLA_SITO"""
import json, os, sys, math
out = sys.argv[1]
PINS = [(1, 'Mirabell', 'mirabell/', 47.80536, 13.04138), (2, 'Makartplatz e ponte Marko Feingold', 'makartplatz/', 47.80270, 13.04420),
        (3, 'Getreidegasse e Universitätsplatz', 'getreidegasse/', 47.79994, 13.04355), (4, 'Residenzplatz e Duomo', 'duomo/', 47.79848, 13.04665),
        (5, 'St. Peter', 'stpeter/', 47.79699, 13.04481)]
VIA = [tuple(p) for p in json.load(open(os.path.join(os.path.dirname(__file__), 'percorso.json')))]
BAGNI = [dict(nome='Mirabellgarten, Vogelhaus (posizione indicativa)', lat=47.8062, lon=13.0420, acc=True, pag=True),
         dict(nome='Mirabellplatz 3, presso il museo', lat=47.80453, lon=13.04322, acc=False, pag=False),
         dict(nome='Hanuschplatz 4', lat=47.80100, lon=13.04246, acc=True, pag=True),
         dict(nome='Wiener-Philharmoniker-Gasse 2B', lat=47.79875, lon=13.04293, acc=True, pag=True),
         dict(nome='Dombögen, Kapitelplatz 9', lat=47.79739, lon=13.04574, acc=False, pag=True)]
FIUME = [(47.7955, 13.0560), (47.7980, 13.0520), (47.7998, 13.0490), (47.8010, 13.0460), (47.8015, 13.0440), (47.80176, 13.04218), (47.8025, 13.0405), (47.8045, 13.0380), (47.8075, 13.0352)]  # indicativo
# Provvisorio (12/12/2026): le due mense in valutazione e la Fortezza, per confrontare le distanze.
EXTRA = [dict(t='🍴 Mensa 1', nome='Mensa 1 · Mensa Uni Mozarteum', via='Mirabellplatz 1 (posizione indicativa)', lat=47.80500, lon=13.04320),
         dict(t='🍴 Mensa 2', nome='Mensa 2 · Mensa NAWI', via='Hellbrunner Straße 34', lat=47.78846, lon=13.06045),
         dict(t='🏰 Fortezza', nome='Fortezza di Hohensalzburg', via='Sul colle sopra St. Peter', lat=47.79500, lon=13.04750)]
lat0, lat1, lon0, lon1 = 47.7958, 47.8065, 13.0395, 13.0480
W = 600; ratio = ((lon1 - lon0) * math.cos(math.radians(47.8))) / (lat1 - lat0); H = round(W / ratio)
xy = lambda la, lo: ((lo - lon0) / (lon1 - lon0) * W, (lat1 - la) / (lat1 - lat0) * H)
pt = lambda L: ' '.join('%.1f,%.1f' % xy(a, b) for a, b in L)
svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="Georgia,serif">
<rect width="{W}" height="{H}" fill="#f6f2ea"/>
<polyline points="{pt(FIUME)}" fill="none" stroke="#a9c7dc" stroke-width="34" stroke-linecap="round" stroke-linejoin="round"/>
<text x="{xy(47.8040,13.0395)[0]:.0f}" y="{xy(47.8040,13.0395)[1]:.0f}" font-size="18" fill="#5d86a3" font-style="italic" transform="rotate(-40 {xy(47.8040,13.0395)[0]:.0f} {xy(47.8040,13.0395)[1]:.0f})">Salzach</text>
<polyline points="{pt(VIA)}" fill="none" stroke="#9e1b32" stroke-width="5" stroke-dasharray="2 10" stroke-linecap="round"/>
<text x="10" y="{H-12}" font-size="14" fill="#5e554d">Percorso: © OpenStreetMap. Fiume indicativo.</text>
</svg>'''
os.makedirs(os.path.join(out, 'mappa'), exist_ok=True)
open(os.path.join(out, 'mappa', 'mappa-v1.svg'), 'w').write(svg)
pc = lambda la, lo: [round(v, 2) for v in ((lo - lon0) / (lon1 - lon0) * 100, (lat1 - la) / (lat1 - lat0) * 100)]
M = dict(img='mappa/mappa-v1.svg', ratio=round(ratio, 4), proj=dict(lon0=lon0, lon1=lon1, lat0=lat0, lat1=lat1),
         pins=[dict(n=n, nome=nm, url=u, x=pc(a, b)[0], y=pc(a, b)[1], lat=a, lon=b) for n, nm, u, a, b in PINS],
         via=[[a, b] for a, b in VIA], extra=EXTRA,
         bagni=[dict(w, x=pc(w['lat'], w['lon'])[0], y=pc(w['lat'], w['lon'])[1]) for w in BAGNI])
open(os.path.join(out, 'mappa-dati.js'), 'w').write('/* creato da strumenti/gen-mappa.py: non modificare a mano */\nwindow.MAPPA=%s;\n' % json.dumps(M, ensure_ascii=False))
print('ok', W, H)
