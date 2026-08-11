# Anschreiben an Bernd Munk (Anno 1905)

> **Status: Entwurf — nicht versendet.** Bitte prüfen, Terminvorschläge anpassen,
> dann selbst senden.
>
> ⚠️ **Diese Fassung ist eine Korrektur.** Eine frühere Fassung behauptete, die
> Weihnachtsmenüs seien auf der Seite nicht lesbar. Das war falsch — siehe
> „Was geprüft ist" am Ende. Jede Aussage unten ist gegen den Quelltext und die
> Live-Seite geprüft.

**An:** info@anno1905.de
**Von:** stgmedien@gmail.com

**Betreff:** Ihre Weihnachtsseite zeigt Menü 1 zweimal

---

Sehr geehrter Herr Munk,

ich schreibe Ihnen unaufgefordert, deshalb gleich der Grund. Auf Ihrer Seite „Feierlichkeiten" steht „Weihnachts Menü 1" zweimal untereinander, mit identischem Inhalt. Ein zweites Menü gibt es dort nicht — auf der englischen Fassung Ihrer Seite dagegen schon.

Und die Personenzahlen widersprechen sich: Auf Deutsch heißt es beim Weihnachtsmenü „ab 35 Personen", auf Englisch „from 20 persons". Eine deutsche Anfrage für 25 Kollegen liest also, dass es nicht geht. Dieselbe Anfrage auf Englisch liest, dass es geht.

Dazu eine zweite Sache: Im Downloadbereich sind fünf Presseartikel verlinkt, darunter der Testsieger-Beitrag aus ESSEN+TRINKEN und das Labskaus-Rezept aus „Mein Lokal, Dein Lokal". Alle fünf Dateien liegen nicht mehr auf dem Server; die Links laufen ins Leere.

Beides lässt sich beheben, auch ohne mich. Ich sage es Ihnen, weil so etwas von außen niemand meldet.

Ich baue Websites für inhabergeführte Häuser. Statt Ihnen aufzuschreiben, was man alles machen könnte, habe ich einen Entwurf gebaut. Ungefragt, das ist mir bewusst. Sie können ihn ansehen, ohne mit mir zu sprechen; es gibt nichts einzugeben und nichts anzumelden. Am besten auf dem Telefon:

https://anno-1905.vercel.app

Vier Seiten, Ihre Texte, Ihre Preise, dazu die vollständige Speise- und Getränkekarte. Anrufen und Reservieren bleiben unten immer erreichbar. Ihre resmio-Reservierung ist unverändert eingebunden. Öffnungszeiten und Betriebsferien ändern Sie selbst.

Das ist kein Urteil über Ihr Haus. Es geht um die zwei Minuten davor, auf dem Handy.

Passt Ihnen Mittwoch, der 19., oder Donnerstag, der 20. August? Zwanzig Minuten genügen. Eine Zeile zurück reicht.

Mit freundlichen Grüßen
Jonathan Kreutzheide
stgmedien
stgmedien@gmail.com

PS: Noch eine Kleinigkeit fürs Impressum — die Kopfzeile Ihrer Seite nennt „22765 Hamburg", das Impressum „22769". Eine der beiden Angaben stimmt nicht.

---

## Vor dem Senden prüfen

- [ ] **Termine:** Mi 19.08. und Do 20.08.2026 sind Öffnungstage (Mi–So) — passt das?
- [ ] **Telefonnummer** ergänzen, falls du einen Rückruf ermöglichen willst.
- [ ] **Welche PLZ stimmt?** Vor dem Senden kurz nachsehen (Google Maps führt 22769) — die Frage im PS sollte nicht selbst falsch sein.
- [ ] Präsentation erst beim Termin zeigen, nicht mitschicken (Empfehlung).

## Was geprüft ist — und was ich zurückziehen musste

Jede Tatsachenbehauptung im Text ist am 11.08.2026 gegen Quelltext und
Live-Seite geprüft:

| Behauptung | Nachweis |
|---|---|
| „Weihnachts Menü 1" steht zweimal, identisch | Zwei `fusion-toggle`-Felder mit gleicher Überschrift **und** gleichem Inhalt; live im Seitenquelltext nachweisbar |
| Kein Menü 2 auf Deutsch, aber auf Englisch | DE: Menü 1, Menü 1, Buffet 1, Buffet 2 · EN: menu 1, menu 2, buffet 1, buffet 2 |
| Personenzahlen widersprüchlich | DE „ab 35 Personen" · EN „from 20 persons" (Menü) bzw. „from 35 people" (Buffet) |
| Fünf Presse-PDFs nicht erreichbar | Alle fünf `/downloads/*.pdf` liefern HTTP 404 (zweimal geprüft) |
| PLZ-Widerspruch | Kopfzeile jeder Seite „22765 Hamburg", Impressumstext „22769 Hamburg" |

**Zurückgezogen:** Die Aussage, die Weihnachtsmenüs seien nicht lesbar, war
falsch. Die Menütexte stehen vollständig auf der Seite und klappen auf Klick
auf. Die fehlenden Dateien `buffet1.png` und `buffet2.png` sind lediglich zwei
schmückende Bilder auf der **englischen** Seite — der Text darunter steht.

**Ebenfalls nicht verwendet:** Der Kurzlink `goo.gl/N3wBxb` zum Mopo-Artikel
funktioniert entgegen einer ersten Vermutung noch (Weiterleitung auf mopo.de).

## Weitere belegte Befunde (nicht im Anschreiben, für das Gespräch)

- Navigation schreibt durchgängig „Öff**u**ngszeiten" statt „Öffnungszeiten".
- Betriebsferien 13.07.–28.07.2026 stehen fest im Quelltext und sind abgelaufen.
- WordPress-Standardbeitrag „Hallo Welt!" von 2021 ist öffentlich abrufbar.
- Geschichte und Pressestimmen stehen doppelt auf der Startseite, in zwei
  nicht deckungsgleichen Fassungen.
