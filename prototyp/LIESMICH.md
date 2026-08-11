# Prototyp „Anno 1905" — neue Website

Statischer Entwurf, mobil-first, ohne Framework und ohne JavaScript (einzige Ausnahme: das eingebettete resmio-Reservierungswidget).

## Ansehen

Entweder `index.html` direkt im Browser öffnen — oder mit lokalem Server:

```bash
python3 serve.py
```

→ http://127.0.0.1:8905

## Struktur

| Datei | Inhalt |
|---|---|
| `index.html` | One-Pager: Hero, Hinweisbox, Willkommen, Öffnungszeiten & Anfahrt, Karten-Teaser, Galerie, Feiern & Gruppen, Geschichte, Reservierung (resmio), Kontakt/Footer |
| `speisekarte.html` | Komplette Speise-, Saison- und Getränkekarte — automatisch aus `../anno1905_dossier/strukturdaten.json` generiert |
| `impressum.html`, `datenschutz.html` | Rechtstexte aus dem Dossier übernommen |
| `assets/style.css` | Gesamtes Design (Token oben in der Datei: Farben, Schriften, Abstände) |
| `assets/img/` | 11 optimierte WebP-Bilder (gesamt ~715 kB), sprechend benannt: `hero`, `hero-mobil`, `salat`, `kueche`, `suppen`, `schnaps`, `bier`, `cocktail`, `fassade`, `historie1/2` |
| `assets/fonts/` | Cormorant Garamond + Inter, lokal eingebettet (kein Google-CDN → DSGVO-freundlich) |

## Pflegepunkte

- **Hinweisbox** (Betriebsferien, Musical-Hinweis): in `index.html` zwischen den Kommentaren `<!-- HINWEISBOX -->` — Text ändern oder Block löschen.
- **Öffnungszeiten:** stehen an zwei Stellen (Sektion „Öffnungszeiten" + Footer).
- **Speisekarte neu generieren:** `python3 build_pages.py` (liest `../anno1905_dossier/strukturdaten.json`, schreibt speisekarte/impressum/datenschutz neu) — oder direkt in `speisekarte.html` editieren.

## Offene Punkte für die finale Version

1. Preise & Karteninhalte vom Wirt bestätigen lassen (Stand: Website-Abruf 09.08.2026).
2. Weihnachtsbuffet-Inhalte fehlen (waren auf der alten Website tote Links) — neu beschaffen.
3. resmio-Einbindung datenschutzrechtlich prüfen (ggf. Zwei-Klick-Lösung), Datenschutzerklärung entsprechend aktualisieren.
4. Echte Betriebsferien-Daten pflegen (die übernommenen sind bereits abgelaufen).
