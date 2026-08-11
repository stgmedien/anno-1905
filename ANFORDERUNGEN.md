# Anforderungen: Neue Website „Anno 1905"

**Leitprinzip:** Ein Gast auf dem Handy findet in unter 10 Sekunden: Öffnungszeiten, Speisekarte, Reservierung, Anfahrt. Alles andere ist zweitrangig.

## 1 · Struktur — 4 Seiten, mehr nicht

- **Startseite (One-Pager)** mit Abschnitten:
  Willkommen → Reservieren → Öffnungszeiten & Anfahrt → Speisekarten-Teaser → Feiern & Gruppen → kurze Geschichte + 8–12 Fotos → Kontakt
- **Speisekarte** (eigene Seite, als HTML-Text — kein PDF, kein Foto)
- **Impressum**
- **Datenschutz**

## 2 · Muss-Funktionen

- Sticky-Leiste unten (mobil): **„Anrufen"** und **„Reservieren"** — immer sichtbar
- Reservierung: bestehendes resmio-Widget einbinden, Telefon als gleichwertige Alternative
- Telefonnummer und E-Mail überall klickbar (`tel:` / `mailto:`), **eine** einheitliche Schreibweise: 040 4392535
- Anfahrt als Google-Maps-**Link** (kein Embed → kein Cookie-Banner nötig)
- Öffnungszeiten als Text, an genau **einer** Stelle im Code/CMS gepflegt
- Hinweisbox für Betriebsferien + Musical-Hinweis: ohne Entwickler ein-/ausschaltbar und änderbar

## 3 · Mobil-first, konkret

- Entwurf zuerst für ~375 px Breite; Desktop ist die Ableitung, nicht umgekehrt
- Buttons mind. 44 px hoch, daumenfreundlich, keine Hover-Menüs
- Speisekarte ohne Zoomen lesbar: einfache Liste „Gericht — Beschreibung — Preis"
- Ladezeit unter 3 s im Mobilfunknetz: WebP, Bilder max. ~200 kB, insgesamt max. 10–12 Fotos
- Keine Slider, keine Animationen, keine Videos

## 4 · Inhalte (Quelle: `anno1905_dossier/`)

- Texte Willkommen, Geschichte (gekürzt), Feierlichkeiten → aus dem Dossier übernehmen
- Fotos: die besten 10–12 aus `bilder/` auswählen und neu komprimieren
- Speise- und Saisonkarte: Preise vom Wirt bestätigen lassen
- **Fehlt und muss neu beschafft werden:** Weihnachtsbuffet-Inhalte (auf der alten Seite tote Links)

## 5 · Technik & Pflege

- Schlanker Stack: statische Seite oder minimales CMS — kein Page-Builder
- Selbst pflegbar ohne Agentur: Öffnungszeiten, Saisonkarte, Hinweisbox
- Nur Deutsch in v1 (Englisch später als Option — Musical-Publikum)
- SEO-Basics: Title + Description je Seite, LocalBusiness-Schema (Adresse, Öffnungszeiten), Verknüpfung mit Google-Business-Profil
- Ziel: kein Cookie-Banner (keine Tracker, Karte nur als Link; resmio-Einbindung datenschutzseitig prüfen)

## 6 · Bewusst weggelassen

- Kontaktformular (Telefon + E-Mail reichen; spart Captcha- und DSGVO-Aufwand)
- Blog/News, Newsletter
- Gutschein-Shop (bleibt telefonisch; ein Satz im Kontakt-Abschnitt genügt)
- Galerie mit 41 Fotos (kuratierte Auswahl statt Masse)
- Mehrsprachigkeit in v1
