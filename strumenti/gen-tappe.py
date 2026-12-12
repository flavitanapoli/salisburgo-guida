#!/usr/bin/env python3
"""Crea <tappa>/dati.js e <tappa>/index.html dal file dei testi approvati (testi-tappe-v2.md).
Uso: python3 -I strumenti/gen-tappe.py TESTI.md CARTELLA_SITO
Le parti che non stanno nel testo (cosa cercare, fonti, pianta, musica, foto) sono in EXTRA qui sotto."""
import json, re, sys, math
src, out = sys.argv[1], sys.argv[2]
SLUG = {1: 'mirabell', 2: 'makartplatz', 3: 'getreidegasse', 4: 'duomo', 5: 'stpeter'}
EXTRA = {
 1: dict(cerca=['La scala con gli angioletti di Donner', 'Il cavallo alato, Pegaso', 'Il Duomo e la Fortezza in fondo al giardino'],
         fonti=[['salzburg.info, Schloss Mirabell', 'https://salzburg.info/de/sehenswertes/top10/schloss-mirabell'], ['Wikipedia, Mirabell Palace', 'https://en.wikipedia.org/wiki/Mirabell_Palace']]),
 2: dict(cerca=['La casa dei Mozart nella Makartplatz', 'I lucchetti sul ponte', 'La città vecchia vista dal centro del ponte'],
         fonti=[['Marko-Feingold-Steg', 'https://worldcitytrail.com/2025/02/11/marko-feingold-steg-in-salzburg/'], ['salzburg.info, Mozarts Geburtshaus', 'https://salzburg.info/de/sehenswertes/top10/mozarts-geburtshaus']]),
 3: dict(cerca=['Le insegne di ferro battuto', 'La casa gialla al numero 9', 'Un passaggio coperto verso la piazza', 'L\'interno bianco della Kollegienkirche'],
         fonti=[['salzburg.info, Mozarts Geburtshaus', 'https://salzburg.info/de/sehenswertes/top10/mozarts-geburtshaus'], ['Wikipedia, Kollegienkirche', 'https://en.wikipedia.org/wiki/Kollegienkirche,_Salzburg'], ['salzburg.info, Kollegienkirche', 'https://salzburg.info/de/sehenswertes/kirchen-friedhoefe/kollegienkirche']]),
 4: dict(cerca=['Il tritone in cima alla fontana', 'La corona degli angeli sopra Maria', 'La porta di Manzù', 'Il fonte battesimale sui leoni'],
         fonti=[['Wikipedia, Salzburger Dom', 'https://de.wikipedia.org/wiki/Salzburger_Dom'], ['salzburg.info, Dom zu Salzburg', 'https://salzburg.info/de/sehenswertes/kirchen-friedhoefe/salzburger-dom'], ['salzburg.info, Domplatz e Mariensäule', 'https://salzburg.info/de/sehenswertes/plaetze-strassen/domplatz-marienstatue'], ['mediathek.at, Mozart a Salisburgo', 'https://www.mediathek.at/en/mozart/salzburg-und-auf-reisen-1773-1781']],
         pianta=dict(in_='c3', titolo='Pianta schematica del Duomo', nota='Disegno schematico, non in scala.',
                     punti=[dict(n=1, cap='c3', nome='L\'ingresso', x=100, y=262), dict(n=2, cap='c4', nome='Il fonte battesimale', x=61, y=257), dict(n=3, cap='c5', nome='La cupola', x=100, y=130), dict(n=4, cap='c6', nome='L\'altare maggiore', x=100, y=86)])),
 5: dict(cerca=['L\'antica tomba di san Ruperto vicino all\'altare', 'Le croci di ferro battuto nel cimitero', 'Le aperture delle catacombe nella roccia'],
         fonti=[['Wikipedia, St Peter\'s Abbey', 'https://en.wikipedia.org/wiki/Saint_Peter%27s_Abbey,_Salzburg'], ['salzburg.info, St. Peter, cimitero e catacombe', 'https://www.salzburg.info/de/sehenswertes/kirchen-friedhoefe/erzabtei-st-peter-friedhof-katakomben'], ['Wikipedia, Grande Messa in do minore', 'https://en.wikipedia.org/wiki/K._427']]),
}
MUSICA = {'Astro del ciel': dict(titolo='«Astro del ciel», la melodia a campane', testo='La melodia di Franz Xaver Gruber, del 1818, suonata come un carillon di campane.', src='audio/astro-del-ciel-campane.mp3', cred='Melodia di F. X. Gruber (1818), pubblico dominio. Versione a campane creata per questa guida.'), 'Grande Messa in do minore': dict(titolo='«Et incarnatus est», dalla Grande Messa in do minore (i primi 4 minuti)', testo='Le parti di soprano Mozart le scrisse per la voce di Constanze.', src='audio/mozart-et-incarnatus-breve.mp3', cred='Registrazione: St Matthew\'s Concert Choir e West London Sinfonia (2011), da IMSLP, pubblico dominio (CC0).'), 'Ave verum': dict(titolo='«Ave verum corpus»', testo='Mozart lo scrisse nel giugno 1791, meno di sei mesi prima di morire.', src='audio/mozart-ave-verum.mp3', cred='Registrazione: coro e orchestra di Senftenberg (2008), caricata da Ssolbergj su Wikimedia Commons, CC BY-SA 3.0.')}
# Versioni dei file: aumentale quando cambiano, così i telefoni scaricano quelli nuovi.
DATI_V, TAPPA_V = 26, 18
txt = open(src, encoding='utf-8').read()
parti = re.split(r'\n# Tappa ', txt)[1:]
tappe = []
for p in parti:
    righe = p.split('\n')
    m = re.match(r'(\d) · (.+?) — «(.+)»', righe[0]); n, tit, sub = int(m[1]), m[2], m[3]
    ritrovo = next(r for r in righe if r.startswith('Ritrovo:'))[8:].strip().rstrip('.')
    caps = []
    for blocco in re.split(r'\n## ', p)[1:]:
        r = blocco.strip().split('\n'); ct = re.sub(r'^\d+\.\s*', '', r[0])
        testo, mus, prima, apr = [], None, None, None
        for l in r[1:]:
            l = l.strip()
            if not l or l == '---': continue
            if l.startswith('[APPROFONDIMENTO:'):
                tt, nm = [x.strip() for x in l[17:].rstrip(']').split('|')]
                apr = dict(titolo=tt, nome=nm, testo=[]); continue
            if l == '[/APPROFONDIMENTO]':
                apr['chiuso'] = True; continue
            if apr and not apr.get('chiuso'):
                if l.startswith('[♪'):
                    apr['musica'] = next(v for k, v in MUSICA.items() if k in l); continue
                apr['testo'].append(l); continue
            if l.startswith('[♪'):
                mus = next((v for k, v in MUSICA.items() if k in l), dict(titolo=re.sub(r'^\[♪ MUSICA FACOLTATIVA:\s*|\]$', '', l), testo='', src='', cred=''))
                continue
            if l.startswith('[FOTO'):
                continue  # nessuna foto libera del 1944 trovata su Commons (8/12/2026)
            testo.append(l)
        parole = sum(len(x.split()) for x in testo)
        c = dict(id='c%d' % (len(caps) + 1), titolo=ct, min=max(1, round(parole / 130)), testo=testo, foto=None)
        if mus: c['musica'] = mus
        if apr: apr.pop('chiuso', None); c['apr'] = apr
        if prima: c['prima'] = prima
        caps.append(c)
    tot = sum(len(' '.join(c['testo']).split()) for c in caps)
    tappe.append(dict(n=n, slug=SLUG[n], titolo=tit, sottotitolo=sub, ritrovo=ritrovo, durata='circa %d minuti di racconto' % max(1, round(tot / 130)), capitoli=caps))
import os
FOTO = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'foto.json'), encoding='utf-8'))
for i, D in enumerate(tappe):
    e = EXTRA[D['n']]; D['cerca'] = e['cerca']; D['fonti'] = e['fonti']
    if 'pianta' in e:
        pp = dict(e['pianta']); pp['in'] = pp.pop('in_'); D['pianta'] = pp
    D['foto'] = {}
    # Audio dei racconti: <tappa>/audio/<tappa>-<n>.mp3, oppure <tappa>-<n>-v2.mp3 ecc. quando un audio viene rifatto
    # (nome nuovo, così i telefoni non tengono la versione vecchia in cache). Si usa la versione più alta.
    import glob
    def audio_di(k):
        base = os.path.join(out, D['slug'], 'audio', '%s-%s' % (D['slug'], k))
        v = sorted(glob.glob(base + '-v*.mp3'), key=lambda f: int(re.search(r'-v(\d+)\.mp3$', f)[1]))
        f = v[-1] if v else (base + '.mp3' if os.path.exists(base + '.mp3') else None)
        return f and 'audio/' + os.path.basename(f)
    D['audio'] = {c['id']: audio_di(k) for k, c in enumerate(D['capitoli'], 1) if audio_di(k)}
    for c in D['capitoli']:
        if 'apr' in c:
            c['apr']['src'] = audio_di(c['apr']['nome']) or ''
            if c['apr']['src']: D['audio'][c['id'] + '-' + c['apr']['nome']] = c['apr']['src']
    D['musica'] = {c['id']: c['musica'] for c in D['capitoli'] if c.get('musica', {}).get('src')}
    D['musica'].update({c['id'] + '-apr': c['apr']['musica'] for c in D['capitoli'] if c.get('apr', {}).get('musica')})
    for f in FOTO:
        if f['tappa'] != D['slug']: continue
        D['foto'][f['nome']] = dict(src='foto/' + f['file'], cap=f['cap'], autore=f['autore'], licenza=f['licenza'], licUrl=f['licUrl'], link=f['link'])
        for c in D['capitoli']:
            if c['id'] == f['nome']: c['foto'] = f['nome']
    if 'ieri' in D['foto'] and 'oggi' in D['foto']:
        for c in D['capitoli']:
            if c['id'] == 'c5': c['prima'] = dict(pair=True, old=D['foto']['ieri'], new=D['foto']['oggi'], tagL='1944-45', tagR='Oggi',
                nota='Due foto da punti di vista simili, non identici: in alto il Duomo dopo il bombardamento, sotto com\'è oggi.')
    if i + 1 < len(tappe):
        nx = tappe[i + 1]; D['dopo'] = dict(n=nx['n'], nome=nx['titolo'], url='../%s/' % nx['slug'])
    else:
        D['dopo'] = dict(n=0, nome='Tutte le tappe', url='../')
    d = os.path.join(out, D['slug']); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'dati.js'), 'w', encoding='utf-8').write(
        '/* Tappa %d, %s: creato da strumenti/gen-tappe.py a partire dai testi approvati.\n   Non modificare a mano: cambia il testo e rigenera. */\nwindow.DOM=%s;\n' % (D['n'], D['titolo'], json.dumps(D, ensure_ascii=False, indent=1)))
    open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write('''<!doctype html>
<html lang="it"><head>
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta charset="utf-8"><meta name="robots" content="noindex">
<title>Salisburgo · La città di Mozart</title>
<link rel="manifest" href="../manifest.webmanifest"><meta name="theme-color" content="#1d1b19"><link rel="apple-touch-icon" href="../icone/icona-180.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Atkinson+Hyperlegible:wght@400;700&family=Cormorant+Garamond:wght@600;700&display=swap" rel="stylesheet">
</head><body>
<script src="dati.js?v=%d"></script>
<script src="../tappa.js?v=%d"></script>
<script>document.title=DOM.titolo+' · Salisburgo';if('serviceWorker' in navigator&&window.isSecureContext)navigator.serviceWorker.register('../sw.js',{scope:'../'}).catch(()=>{});</script>
</body></html>
''' % (DATI_V, TAPPA_V))
    print(D['n'], D['slug'], len(D['capitoli']), 'capitoli', D['durata'])
