# Anno 1905 — Website-Relaunch

Entwurf für den Relaunch der Website des Restaurants **Anno 1905**, Schank- und
Speisewirtschaft am Holstenplatz in Hamburg-Altona.

| | |
|---|---|
| **Live-Entwurf** | https://anno-1905.vercel.app |
| **Präsentation** | https://anno-1905-praesentation.vercel.app |
| **Bestandsseite** | https://anno1905.de |

---

## Inhalt

| Ordner / Datei | Inhalt |
|---|---|
| [`prototyp/`](prototyp/) | Der lauffähige Entwurf: vier statische Seiten, mobil-first, ohne Framework |
| [`praesentation/`](praesentation/) | Pitch-Deck (HyperFrames-Slideshow): 12 Folien + ein Abzweig, mit Sprechernotizen |
| [`EMAIL-AN-HERRN-MUNK.md`](EMAIL-AN-HERRN-MUNK.md) | Anschreiben-Entwurf — **nicht versendet** |
| [`ANFORDERUNGEN.md`](ANFORDERUNGEN.md) | Anforderungsliste, auf der der Entwurf beruht |
| [`anno1905_dossier/`](anno1905_dossier/) | Vollständige Bestandsaufnahme der alten Website (Texte, Struktur, Befunde) |

## Der Prototyp

Vier Seiten, kein Framework, kein JavaScript außer dem eingebetteten
Reservierungs-Widget:

- `index.html` — One-Pager: Hero, Hinweise, Öffnungszeiten, Karten-Teaser,
  Galerie, Feiern, Geschichte, Reservierung, Kontakt
- `speisekarte.html` — komplette Speise-, Saison- und Getränkekarte
- `impressum.html`, `datenschutz.html`

**Technisch:** ~1 MB gesamt, Schriften lokal eingebunden (kein Google-CDN),
Bilder als WebP, Google Maps nur als Link statt Embed — dadurch ist die Seite
ohne Cookie-Banner betreibbar.

### Lokal starten

```bash
python3 prototyp/serve.py
```

Der Server bindet auf `0.0.0.0:8905` und gibt beim Start auch die LAN-Adresse
aus, damit die Seite auf dem Handy im selben WLAN getestet werden kann.

### Speisekarte neu erzeugen

```bash
python3 prototyp/build_pages.py
```

Liest `anno1905_dossier/strukturdaten.json` und schreibt Speisekarte,
Impressum und Datenschutz neu.

## Hinweise

- **Preise und Kartentexte** stammen aus der Bestandsaufnahme vom 09.08.2026 und
  sind vor Veröffentlichung mit dem Haus abzugleichen.
- **Bildmaterial** stammt von der bestehenden Website und liegt beim Restaurant.
  Der vollständige Rohbestand (110 Originalfotos, 41 MB) ist bewusst **nicht**
  in diesem öffentlichen Repository abgelegt — siehe `.gitignore`.
- **Offene Inhalte:** Auf der Bestandsseite steht „Weihnachts Menü 1“ zweimal
  identisch, ein zweites Menü fehlt auf Deutsch (die englische Fassung führt es),
  und die Mindestpersonenzahlen widersprechen sich zwischen den Sprachfassungen.
  Vor der Übernahme mit dem Haus klären. Details in
  [`anno1905_dossier/DOSSIER.md`](anno1905_dossier/DOSSIER.md), Teil E.
