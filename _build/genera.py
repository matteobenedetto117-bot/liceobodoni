#!/usr/bin/env python3
"""Rigenera l'hub delle classi e l'indice degli argomenti a partire da _dati/*.json.
Va rilanciato dopo ogni unità pubblicata, così l'avanzamento resta aggiornato."""
import json, os, re, unicodedata, datetime, hashlib

RAD = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def slug(t):
    t = unicodedata.normalize('NFKD', t).encode('ascii', 'ignore').decode()
    t = re.sub(r'[^a-zA-Z0-9]+', '-', t).strip('-').lower()
    return re.sub(r'-+', '-', t)[:60]

def cartella_unita(u):
    # "cartella" permette di cambiare il titolo senza cambiare l'indirizzo della pagina
    return u.get('cartella') or "%02d-%s" % (u['n'], slug(u['titolo']))

def esiste(u, percorso):
    return os.path.isfile(os.path.join(RAD, percorso, 'argomenti', cartella_unita(u), 'index.html'))

def versione_css():
    # cambia quando cambia stile.css: il browser non usa la copia vecchia in cache
    return hashlib.md5(open(os.path.join(RAD, 'assets', 'stile.css'), 'rb').read()).hexdigest()[:8]

ANNI = ["Prima", "Seconda", "Terza", "Quarta", "Quinta"]
MATERIE = ["Matematica", "Fisica"]

def carica_tutti():
    """Ogni _dati/*.json descrive una classe: serve dei campi percorso, materia, anno."""
    out = {}
    cart = os.path.join(RAD, '_dati')
    for f in sorted(os.listdir(cart)) if os.path.isdir(cart) else []:
        if not f.endswith('.json'):
            continue
        d = json.load(open(os.path.join(cart, f), encoding='utf-8'))
        if 'percorso' in d and 'materia' in d and 'anno' in d:
            out[(d['materia'], d['anno'])] = d
    return out

def hub(classi):
    blocchi = []
    for materia in MATERIE:
        carte = []
        for anno in ANNI:
            d = classi.get((materia, anno))
            if d:
                tot = sum(len(a['unita']) for a in d['aree'])
                fatte = sum(1 for a in d['aree'] for u in a['unita'] if esiste(u, d['percorso']))
                carte.append(
                    '<a class="classe attiva" href="%s/index.html">'
                    '<div class="anno">%s classe</div>'
                    '<div class="nome">%s</div>'
                    '<span class="stato">%d unità</span></a>'
                    % (d['percorso'], anno.lower(), materia, tot))
            else:
                carte.append(
                    '<div class="classe attesa">'
                    '<div class="anno">%s classe</div>'
                    '<div class="nome">%s</div>'
                    '<span class="stato">in preparazione</span></div>'
                    % (anno.lower(), materia))
        blocchi.append(
            '<section class="materia"><h2>%s</h2>\n<div class="griglia">\n%s\n</div></section>'
            % (materia, "\n".join(carte)))
    # seminari: pagine a sé, elencate in _dati/seminari.json
    fs = os.path.join(RAD, '_dati', 'seminari.json')
    if os.path.isfile(fs):
        sem = json.load(open(fs, encoding='utf-8'))
        carte = ['<a class="classe attiva" href="%s/index.html"><div class="anno">%s</div>'
                 '<div class="nome">%s</div><span class="stato">slide animate</span></a>'
                 % (x['percorso'], x['pubblico'], x['titolo']) for x in sem]
        blocchi.append('<section class="materia"><h2>Seminari</h2>\n<div class="griglia">\n%s\n</div></section>'
                       % "\n".join(carte))
    # giochi: pagine a sé, elencate in _dati/giochi.json
    fg = os.path.join(RAD, '_dati', 'giochi.json')
    if os.path.isfile(fg):
        gio = json.load(open(fg, encoding='utf-8'))
        carte = ['<a class="classe attiva" href="%s/index.html"><div class="anno">%s</div>'
                 '<div class="nome">%s</div><span class="stato">gioco</span></a>'
                 % (x['percorso'], x['pubblico'], x['titolo']) for x in gio]
        blocchi.append('<section class="materia"><h2>Giochi per le ore buche</h2>\n<div class="griglia">\n%s\n</div></section>'
                       % "\n".join(carte))
    return """<!DOCTYPE html>
<html lang="it">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Materiali di matematica e fisica — Liceo Bodoni</title>
<link rel="stylesheet" href="assets/stile.css?v=%s">
</head>
<body>
<div class="foglio">
<header class="testata">
  <p class="occhiello">Liceo scientifico Bodoni</p>
  <h1>Materiali di matematica e fisica</h1>
</header>
%s
<footer>
  <p>Ultimo aggiornamento: %s. Le sezioni contrassegnate come in preparazione verranno pubblicate man mano.</p>
</footer>
</div>
</body>
</html>
""" % (versione_css(), "\n".join(blocchi), datetime.date.today().strftime("%d/%m/%Y"))

def indice(dati):
    perc = dati['percorso']
    tot = sum(len(a['unita']) for a in dati['aree'])
    fatte = sum(1 for a in dati['aree'] for u in a['unita'] if esiste(u, perc))
    pct = round(100 * fatte / tot) if tot else 0
    sez = []
    stato = {'parte': None}
    for a in dati['aree']:
        righe = []
        for u in a['unita']:
            c = cartella_unita(u)
            interno = '<span class="n">%02d</span><span class="t">%s</span>' % (u['n'], u['titolo'])
            if esiste(u, perc):
                righe.append('<a class="btn-unita" href="argomenti/%s/index.html">%s</a>' % (c, interno))
            else:
                righe.append('<span class="btn-unita attesa" aria-disabled="true">%s</span>' % interno)
        etichetta = ' <span class="badge-nuovo">nuovo</span>' if a.get('nuovo') else ''
        blocco = ''
        parte = a.get('parte')
        if parte and parte != stato['parte']:
            stato['parte'] = parte
            blocco += '<h2 class="parte">%s</h2>\n' % parte
        blocco += ('<h3>%s%s</h3>\n<div class="lista-unita">\n%s\n</div>'
                   % (a['nome'], etichetta, "\n".join(righe)))
        sez.append(blocco)
    return """<!DOCTYPE html>
<html lang="it">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%s — indice degli argomenti</title>
<link rel="stylesheet" href="../assets/stile.css?v=%s">
</head>
<body>
<div class="foglio">
<header class="testata">
  <nav class="briciole"><a href="../index.html">&larr; Tutte le classi</a></nav>
  <p class="occhiello">Indice degli argomenti</p>
  <h1>%s</h1>
</header>
%s
<footer>
  <p>Fonte: appunti manoscritti della classe, %s.
  Ultimo aggiornamento: %s.</p>
</footer>
</div>
</body>
</html>
""" % (dati['classe'], versione_css(), dati['classe'],
       "\n".join(sez), dati['fonte'], datetime.date.today().strftime("%d/%m/%Y"))

if __name__ == '__main__':
    classi = carica_tutti()
    open(os.path.join(RAD, 'index.html'), 'w', encoding='utf-8').write(hub(classi))
    for d in classi.values():
        os.makedirs(os.path.join(RAD, d['percorso']), exist_ok=True)
        open(os.path.join(RAD, d['percorso'], 'index.html'), 'w', encoding='utf-8').write(indice(d))
        print("Generato:", d['percorso'] + '/index.html')
    print("Generato: index.html")
