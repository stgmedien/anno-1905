#!/usr/bin/env python3
"""Generate speisekarte.html, impressum.html, datenschutz.html from strukturdaten.json."""
import json, re, html as H

DOSSIER = '/Users/jonathankreutzheide/Downloads/anno_1905_entwurf/anno1905_dossier/strukturdaten.json'
OUT = '/Users/jonathankreutzheide/Downloads/anno_1905_entwurf/prototyp'
d = json.load(open(DOSSIER))
pages = {p['key']: p for p in d['pages']}

def esc(s): return H.escape(s, quote=False)

def linkify(s):
    s = esc(s)
    return re.sub(r'(https?://[^\s<]+?)([.,)]?(?:\s|$))',
                  r'<a href="\1" target="_blank" rel="noopener">\1</a>\2', s)

SHELL = '''<!DOCTYPE html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} — Anno 1905</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#16211b">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' fill='%2316211b'/%3E%3Ctext x='32' y='44' font-family='Georgia,serif' font-size='34' fill='%23c9a765' text-anchor='middle'%3EA%3C/text%3E%3C/svg%3E">
<link rel="stylesheet" href="assets/style.css">
</head>
<body class="{bodyclass}">

<header class="kopf solide">
  <a class="wortmarke" href="index.html">Anno 1905</a>
  <nav aria-label="Hauptnavigation">
    <a href="speisekarte.html">Speisekarte</a>
    <a href="index.html#feiern">Feiern</a>
    <a href="index.html#geschichte">Geschichte</a>
    <a href="index.html#kontakt">Kontakt</a>
    <a class="btn btn-linie" href="index.html#reservieren">Reservieren</a>
  </nav>
  <a class="tel-mobil" href="tel:+49404392535">040 4392535</a>
</header>

<div class="seitenkopf">
  <div class="container">
    <p class="eyebrow">{eyebrow}</p>
    <h1>{h1}</h1>
    {unter}
  </div>
</div>

{body}

<footer class="mini-fuss">
  <div class="container">
    <span>Anno 1905 · Holstenplatz 17, 22769 Hamburg · <a href="tel:+49404392535">040 4392535</a></span>
    <span><a href="impressum.html">Impressum</a> · <a href="datenschutz.html">Datenschutz</a></span>
  </div>
</footer>

<nav class="aktionsleiste" aria-label="Schnellaktionen">
  <a href="tel:+49404392535">Anrufen</a>
  <a class="primaer" href="index.html#reservieren">Reservieren</a>
</nav>

</body>
</html>'''

# ================= SPEISEKARTE =================
SECTION_IDS = {'Die Speisen': ('speisen', 'Die Speisen'),
               'Die Saisonkarte': ('saisonkarte', 'Die Saisonkarte'),
               'Die Getränke': ('getraenke', 'Die Getränke')}

def parse_row(raw):
    cells = [c.strip() for c in raw.strip('|').split('|')]
    return cells

def build_menu(content):
    out = []
    cur_section = None
    open_item = False

    def close_item():
        nonlocal open_item
        if open_item:
            out.append('</div>')
            open_item = False

    for l in content:
        kind = l[0]
        if kind == 'h6':
            close_item()
            if cur_section: out.append('</div></section>')
            sid, label = SECTION_IDS.get(l[1], (re.sub(r'\W+','-',l[1].lower()), l[1]))
            cur_section = sid
            out.append(f'<section id="{sid}"><div class="container schmal">')
            out.append(f'<h2>{esc(label)}</h2>')
        elif kind == 'h4':
            if l[1].strip().lower() == 'your content goes here':  # Avada-Platzhalter der Altseite
                continue
            close_item()
            out.append(f'<h3>{esc(l[1])}</h3>')
        elif kind == 'p':
            close_item()
            out.append(f'<p class="karten-notiz">{esc(l[1])}</p>')
        elif kind == 'raw':
            if set(l[1]) <= set('|-'):
                continue
            cells = parse_row(l[1])
            if len(cells) == 3:
                name, size, price = cells
            elif len(cells) == 2:
                name, price = cells; size = ''
            else:
                name, size, price = cells[0], '', cells[-1]
            if price:
                if name:
                    close_item()
                    out.append('<div class="speise">')
                    open_item = True
                    size_html = f'<span class="speise-groesse">{esc(size)}</span>' if size else ''
                    out.append(f'<div class="speise-zeile"><span class="speise-name">{esc(name)}</span>{size_html}<span class="speise-punkte"></span><span class="speise-preis">{esc(price)}</span></div>')
                else:
                    # Preisvariante zum vorigen Gericht (z. B. 4 cl)
                    if not open_item:
                        out.append('<div class="speise">'); open_item = True
                    out.append(f'<div class="speise-variante"><span class="speise-groesse">{esc(size) if size else "&nbsp;"}</span><span class="speise-punkte"></span><span class="speise-preis">{esc(price)}</span></div>')
            else:
                # Beschreibung / Zwischenzeile ohne Preis
                if open_item and not name.endswith(':'):
                    out.append(f'<p class="speise-info">{esc(name)}</p>')
                else:
                    close_item()
                    txt = esc(name) if name else ''
                    if size: txt = f'{txt} <span class="speise-groesse">{esc(size)}</span>'
                    if txt:
                        out.append(f'<p class="speise-info" style="padding:.6rem 0 0">{txt}</p>')
    close_item()
    if cur_section: out.append('</div></section>')
    return '\n'.join(out)

menu_body = build_menu(pages['de_speisekarte']['content'])
menu_html = SHELL.format(
    title='Speisekarte', bodyclass='karte',
    desc='Die Karte des Anno 1905: Hamburgensien, Schnitzel, Vegetarisches, Desserts, Saisonkarte und Getränke. Mittwoch bis Sonntag ab 17 Uhr.',
    eyebrow='Die Karte', h1='Speise- &amp; Getränkekarte',
    unter='<p class="unter">Frisch zubereitete Köstlichkeiten aus bester deutscher Küche — dazu wechselnde saisonale Gerichte. Unsere Suppen sind vegetarisch.</p>',
    body=f'''<nav class="kapitel-nav" aria-label="Kartenkapitel"><div>
<a href="#speisen">Speisen</a>
<a href="#saisonkarte">Saisonkarte</a>
<a href="#getraenke">Getränke</a>
</div></nav>
{menu_body}''')
open(f'{OUT}/speisekarte.html','w').write(menu_html)

# ================= TEXTSEITEN =================
def build_text(content, skip_first_h2=None):
    out, list_open = [], False
    for l in content:
        kind = l[0]
        if kind == 'li':
            if not list_open: out.append('<ul>'); list_open = True
            out.append(f'<li>{linkify(l[1])}</li>')
            continue
        if list_open: out.append('</ul>'); list_open = False
        if kind == 'h2':
            if skip_first_h2 and l[1].strip() == skip_first_h2:
                skip_first_h2 = None
                continue
            out.append(f'<h2>{esc(l[1])}</h2>')
        elif kind == 'h3': out.append(f'<h2>{esc(l[1])}</h2>')
        elif kind == 'h4': out.append(f'<h3>{esc(l[1])}</h3>')
        elif kind in ('p','quote'): out.append(f'<p>{linkify(l[1])}</p>')
        elif kind == 'link': out.append(f'<p><a href="{H.escape(l[2])}" target="_blank" rel="noopener">{esc(l[1])}</a></p>')
    if list_open: out.append('</ul>')
    return '\n'.join(out)

imp_body = build_text(pages['de_impressum']['content'], skip_first_h2='Impressum')
imp_html = SHELL.format(
    title='Impressum', bodyclass='',
    desc='Impressum des Restaurants Anno 1905, Holstenplatz 17, 22769 Hamburg.',
    eyebrow='Rechtliches', h1='Impressum', unter='',
    body=f'<div class="textseite"><div class="container schmal">{imp_body}</div></div>')
open(f'{OUT}/impressum.html','w').write(imp_html)

ds_body = build_text(pages['de_datenschutz']['content'])
ds_html = SHELL.format(
    title='Datenschutzerklärung', bodyclass='',
    desc='Datenschutzerklärung des Restaurants Anno 1905, Hamburg.',
    eyebrow='Rechtliches', h1='Datenschutz&shy;erklärung', unter='',
    body=f'<div class="textseite"><div class="container schmal">{ds_body}</div></div>')
open(f'{OUT}/datenschutz.html','w').write(ds_html)

print('speisekarte.html:', len(menu_html), 'bytes')
print('impressum.html:', len(imp_html), 'bytes')
print('datenschutz.html:', len(ds_html), 'bytes')
