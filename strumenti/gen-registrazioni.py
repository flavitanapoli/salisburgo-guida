#!/usr/bin/env python3
"""Crea il file con i testi da registrare da registrare, leggendo i dati.js delle tappe e la pagina iniziale.
Uso: python3 -I strumenti/gen-registrazioni.py CARTELLA_SITO FILE_USCITA"""
import json, re, sys, os, html
site, out = sys.argv[1], sys.argv[2]
SLUG = ['mirabell', 'makartplatz', 'getreidegasse', 'duomo', 'stpeter']
PAROLE_MIN = 130
def durata(t):
    s = round(len(t.split()) / PAROLE_MIN * 60); return '%d:%02d' % (s // 60, s % 60), s
idx = open(os.path.join(site, 'index.html'), encoding='utf-8').read()
m = re.search(r'<p id="camT"[^>]*>(.*?)</p>', idx, re.S)
intro = [html.unescape(re.sub(r'<[^>]+>', '', m[1])).strip()]
tracce = [dict(file='cammino-sonoro.mp3', dove='Pagina iniziale', titolo='Benvenuti a Salisburgo', testo=intro)]
for s in SLUG:
    t = open(os.path.join(site, s, 'dati.js'), encoding='utf-8').read()
    D = json.loads(t[t.index('{'):t.rindex('}') + 1])
    for k, c in enumerate(D['capitoli'], 1):
        tracce.append(dict(file='%s-%d.mp3' % (s, k), dove='Tappa %d · %s, capitolo %d di %d' % (D['n'], D['titolo'], k, len(D['capitoli'])), titolo=c['titolo'], testo=c['testo']))
        if c.get('apr'):
            tracce.append(dict(file='%s-%s.mp3' % (s, c['apr']['nome']), dove='Tappa %d · %s, capitolo %d, approfondimento facoltativo' % (D['n'], D['titolo'], k), titolo=c['apr']['titolo'], testo=c['apr']['testo']))
tot = 0
righe = ['CAMMINO SONORO DI SALISBURGO · TESTI DA REGISTRARE', '',
 'Qui ci sono tutti i testi della guida, %d tracce.' % len(tracce),
 'Ogni traccia diventa un file audio separato: salvalo con il nome scritto in «FILE».',
 'Le durate sono stimate a %d parole al minuto, come per Linz.' % PAROLE_MIN,
 'Lascia un secondo di silenzio all\'inizio e alla fine. Se sbagli una frase, ripetila intera: tagliamo noi.',
 '']
PRON = [('Mirabell', 'mi-ra-BÈL'), ('Makartplatz', 'MA-kart-plaz'), ('Makartsteg', 'MA-kart-shtèg'), ('Getreidegasse', 'ghe-TRAI-de-gas-se'),
 ('Universitätsplatz', 'u-ni-ver-si-TÈTS-plaz'), ('Kollegienkirche', 'ko-LÉ-ghien-kir-che'), ('Franziskanergasse', 'fran-zi-SKA-ner-gas-se'),
 ('Residenzplatz', 're-si-DÈNZ-plaz'), ('Kapitelplatz', 'ka-PI-tel-plaz'), ('Untersberg', 'UN-ters-berg'), ('Salzach', 'ZAL-zach (ch aspirata)'),
 ('Wolf Dietrich', 'volf DI-trich'), ('Feingold', 'FAIN-gold')]
tutto = ' '.join(' '.join(t['testo']) for t in tracce)
pr = ['  %s = %s' % (w, x) for w, x in PRON if w in tutto]
if pr: righe += ['NOMI TEDESCHI (pronuncia indicativa, la sillaba in maiuscolo è quella accentata)'] + pr + ['']
for i, tr in enumerate(tracce, 1):
    testo = '\n\n'.join(tr['testo']); d, sec = durata(testo); tot += sec
    righe += ['=' * 60, 'TRACCIA %d di %d · FILE: %s' % (i, len(tracce), tr['file']), tr['dove'], 'Titolo: %s · durata stimata %s' % (tr['titolo'], d), '-' * 60, testo, '']
righe.insert(3, 'Durata totale stimata: circa %d minuti.' % round(tot / 60))
open(out, 'w', encoding='utf-8').write('\n'.join(righe) + '\n')
print(len(tracce), 'tracce,', round(tot / 60), 'minuti')
