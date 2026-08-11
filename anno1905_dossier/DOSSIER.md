# Dossier: anno1905.de — kompletter Website-Bestand

> **Restaurant Anno 1905** · Schank- und Speisewirtschaft · Holstenplatz 17, 22769 Hamburg
>
> Vollständige Sicherung aller Inhalte der bestehenden Website (deutsch + englisch) als Arbeitsgrundlage für den Relaunch.

**Quelle:** https://anno1905.de/ (Einstieg: https://anno1905.de/en/home-english/)  
**Stand des Abrufs:** 09.08.2026  
**Umfang:** 13 Seiten (5 EN, 7 DE, 1 Blogbeitrag) · 110 Bilddateien in Originalauflösung (41 MB) · Formulare, Modals, Navigation

**Ablage in diesem Ordner:**

| Pfad | Inhalt |
|---|---|
| `DOSSIER.md` | dieses Dokument — alle Texte, gesäubert und strukturiert |
| `bilder/` | alle 110 Bilder der Website in der höchsten verfügbaren Auflösung |
| `bilder_inventar.csv` | Bildinventar als Tabelle (Maße, Alt-Texte, Verwendung, Original-URL) |
| `rohdaten_html/` | die 13 Original-HTML-Seiten (unverändert, als Referenz) |
| `strukturdaten.json` | maschinenlesbarer Export aller Inhalte (für die Weiterverarbeitung) |

---

## 1 · Steckbrief (Kerndaten aus der Website)

| | |
|---|---|
| **Name** | Restaurant Anno 1905 — „Schank- und Speisewirtschaft“ |
| **Inhaber** | Bernd Munk (auch redaktionell verantwortlich) |
| **Adresse** | Holstenplatz 17, 22769 Hamburg |
| **Telefon** | 040 4392535 |
| **E-Mail** | info@anno1905.de |
| **Öffnungszeiten** | Montag + Dienstag geschlossen · Mittwoch–Sonntag ab 17:00 Uhr |
| **Betriebsferien** | 13.07.–28.07.2026 · zusätzlich Heiligabend, 1. Weihnachtstag, Silvester, Neujahr geschlossen |
| **Reservierung** | Online über resmio-Widget (`app.resmio.com/anno-1905`) + telefonisch |
| **Facebook** | https://www.facebook.com/anno1905hamburg |
| **Instagram** | https://www.instagram.com/anno1905_hamburg/ |
| **USt-Angabe** | Amtsgericht Hamburg · USt-IdNr. gem. § 27 a UStG: 02/177/20923 |
| **Sprachen** | Deutsch (Hauptdomain) + Englisch (unter `/en/`) |
| **Positionierung** | Über 100 Jahre alte Traditionsgaststätte, (nord-)deutsche Küche, Jugendstil-Ambiente, Nähe Musical/Holstenplatz |

**Technik der Bestandsseite:** WordPress · Avada-Theme (Fusion Builder 3.15.6) · Polylang (DE/EN) · Contact Form 7 · resmio-Reservierungswidget · betreut laut Footer von „kores-it-solutions“. Logo-Datei: `bilder/logo_200.png` (200×61 px). Footer-Copyright: „© Copyright 2021 · Impressum · Datenschutzerklärung · All Rights Reserved · Powered by kores-it-solutions“.

## 2 · Seitenstruktur & Navigation

```
anno1905.de
├── / ................................. Startseite (DE) — One-Pager mit Ankern
│   ├── #presse / #kontakt ............ Sprungziele der Navigation
├── /speisekarte/ ..................... Speise-, Saison- & Getränkekarte
├── /gutscheine/ ...................... Gutschein-Bestellung
├── /feierlichkeiten/ ................. Buffets, Weihnachtsfeiern
├── /impressionen/ .................... Bildergalerie (41 Fotos)
├── /impressum/
├── /datenschutzerklaerung/
├── /hallo-welt/ ...................... WordPress-Standardbeitrag (noch öffentlich)
└── /en/
    ├── /en/home-english/ ............. Home (EN)
    ├── /en/menu/ ..................... Menu (EN)
    ├── /en/vouchers/ ................. Vouchers (EN)
    ├── /en/celebrations/ ............. Celebrations (EN)
    └── /en/impressions/ .............. Impressions (EN)
```

**Hauptnavigation (DE):** Home · Speisekarte · Gutscheine · Feierlichkeiten · Reservierung (Modal) · Öffnungszeiten (Modal) · Presse (Anker) · Telefon (`tel:`) · Kontakt (Anker) · Sprachwahl DE/EN

**Hauptnavigation (EN):** Home · Menu · Vouchers · Celebrations · Reservation (Modal) · Opening hours (Modal) · Press (Anker) · phone · contact · Sprachwahl

---

# Teil A — Englische Seiten

## Home (Englisch) — Startseite

**URL:** https://anno1905.de/en/home-english/  
**Seitentitel (title):** Anno 1905 – Schank- und Speisewirtschaft  
**Meta-Description:** Welcome! Welcome to the website of the ANNO 1905. Let yourself be enchanted by the charm of our more than 100 year old restaurant. In a largely original ambience, our team will spoil you with interpretations of German cuisine and seasonal, local specialties. In addition you have the choice between excellent wines, different beers and selected digestives.  

### Welcome!

Welcome to the website of the ANNO 1905.

Let yourself be enchanted by the charm of our more than 100 year old restaurant.

In a largely original ambience, our team will spoil you with interpretations of German cuisine and seasonal, local specialties. In addition you have the choice between excellent wines, different beers and selected digestives. Whether alone, with your family or with friends, we look forward to being your hosts and making your evening as pleasant as possible.

We are looking forward to your visit!

Your ANNO Team

![home1.jpg](bilder/home1.jpg)

### Food

### Menu

![Speisekarte.jpg](bilder/Speisekarte.jpg)

### Season card

![Saisonkarte-1.jpg](bilder/Saisonkarte-1.jpg)

### Impressions

![Impressionen_1-scaled.jpg](bilder/Impressionen_1-scaled.jpg)

![Impressionen_7-scaled.jpg](bilder/Impressionen_7-scaled.jpg)

![Impressionen_11-scaled.jpg](bilder/Impressionen_11-scaled.jpg)

![Impressionen_13-scaled.jpg](bilder/Impressionen_13-scaled.jpg)

![Impressionen_15-scaled.jpg](bilder/Impressionen_15-scaled.jpg)

![Impressionen_40-scaled.jpg](bilder/Impressionen_40-scaled.jpg)

![Impressionen_41-scaled.jpg](bilder/Impressionen_41-scaled.jpg)

![Impressionen_31-scaled.jpg](bilder/Impressionen_31-scaled.jpg)

### MORE PICTURES

### Our history

The archetype of a nostalgic inn with over 100 years of tradition spoils its ever-growing following with the best (North) German cuisine. This, moreover, in an environment, which was furnished according to the spirit of the time, in the Art Nouveau style with late Wilhelminian taste as well as a lot of wood, precious carving and mirror work.

In 1885 it was still the “Holsten Hotel” with restaurant, opposite the Holsten brewery. On February 27, 1904, the first concession was granted to Fritz Klüver, who operated the tavern and restaurant there from 1905. For the granting the proud sum of 15 marks had to be paid to the city committee bureau of the city district Altona in Prussia.

The old splendor was probably considered out of date in the late fifties or sixties of the twentieth century and partially disguised.

At the beginning of the eighties, the old splendor was freed again and so still today essential parts of the furnishings, such as the counter with the counter shelf including clock and barometer or the large mirrors, have been preserved as originals. Also the cast-iron columns are by no means only ornaments, but carry a part of the house. The archetype of our nostalgic economy invites you even after a hundred years to leave the hustle and bustle of everyday life at the door.

We are the perfect place for a cozy chat with a freshly tapped beer or a good glass of wine.

Enjoy freshly prepared delicacies from the best German cuisine.

![geschichte1.png](bilder/geschichte1.png)

![geschichte2.png](bilder/geschichte2.png)

### Press comments

Mein Lokal Dein Lokal Spezial – Labskaus Source: http://www.kabeleins.de

Mein Lokal Dein Lokal Spezial – Unser Labskaus Rezept Source: http://www.kabeleins.de

Gemütlichkeit und Hausmannskost: So gut ist das „Anno 1905“ Source: http://www.mopo.de

Das Anno 1905: Speisen und Trinken in historischem Ambiente Source: http://hamburg.germanblogs.de

Hanseatisches Original – Anno 1905 Source: http://www.hamburg-tourism.de

Sommer 2012 – Ein wahrer Schatz Source: ESSEN + TRINKEN 2012/2013

18.05.2010 – Letztes Exemplar einer ausgestorbenen Spezies versetzt in Hochstimmung Source: ESSEN + TRINKEN 2010/2011

Herbst 2009 – Auf den Spuren der Hausmannskost Source: natuerlich HAMBURG / Ausgabe Herbst 2009

08.05.2009 – Testsieger Deutschland – Anno1905 Source: ESSEN + TRINKEN 2009/2010

02.03.2009 – Brutzelt Roland das »Super-Schnitzel? Source: Hamburger Morgenpost

In February 2009, the TV station Kabel 1 was our guest. As part of the series “Abenteuer Leben – täglich Wissen”, Germany’s “Superschnitzel” was sought. The Anno 1905 went to the start for the federal state of Hamburg.

### Feel free to contact us


---

## Menu (Englisch) — Speise-, Saison- & Getränkekarte

**URL:** https://anno1905.de/en/menu/  
**Seitentitel (title):** Menu – Anno 1905  
**Meta-Description:** Food Hearty beef broth small 7,90 € with meatballs, vegetables and egg  

### Food

#### SOUPS


| Hearty beef broth | small | 7,90 € |
|---|---|---|
| with meatballs, vegetables and egg bite | large | 10,10 € |

#### SALADS


| Large mixed salad | 15,80 € |
|---|---|
| To: |  |
| Italian Burrata | 5,50 € |
| Roastbeef | 7,10 € |
| Fishfillet | 5,40 € |
| Vegetables | 3,90 € |
| Side salad | 5,90 € |
| Dressings: mustard-honey dressing or balsamic house dressing |  |

#### PREPARE


| Greaves lard with fresh bread | 5,80 € |
|---|---|
| Burrata with salad bouquet | 12,40 € |
| Small portion of labskaus | 14,30 € |

#### OUR HAMBURGENSIA


| „Hamburger PANNFISCH“ | 22,70 € |
|---|---|
| Fried fish fillets on crispy fried potatoes with bacon and onions and creamy mustard sauce |  |
| Anno’s Fish & Chips | 18,10 € |
| crispy pollock fillets baked in beer batter, served with French fries, homemade tartar sauce, vinaigrette |  |
| Original Hamburger LABSKAUS | 21,20 € |
| with fried egg, beet and rollmops |  |
| EAT LIKE AT MOM’S | 26,10 € |
| Homemade beef roulade with red cabbage, fried potatoes with bacon and onions or buttered spaetzle |  |

#### SCHNITZEL


| Schnitzel Viennese style 200 g with lemon | 16,90 € |
|---|---|
| 1/2 Schnitzel Viennese style with lemon | 10,60 € |
| To your schnitzel or steak we serve you with optionally the following side dishes: |  |
| Fried potatoes |  |
| French fries |  |
| Vegetables | Each €3.50 |
| Baked potato with sour creame | 5,60 € |
| Sauce: |  |
| Champignon cream sauce |  |
| Hunter’s sauce | Each 3,10 € |
| Cranberries | 2,30 € |

#### FRIED POTATOES

Fresh from the iron skillet fried in bacon & onions.


| Farmer’s Breakfast | 17,30 € |
|---|---|
| With Katen ham & gherkin |  |
| Roast beef | 21,10 € |
| With fried potatoes, tartar sauce & pickles |  |
| Homemade sour meat | 19,90 € |
| With fried potatoes remoulade & gherkin |  |

#### VEGETARIAN


| Homemade Swabian Cheese Spaetzle | € 17,90 |
|---|---|
| Fish & Chips |  |
| vegan cod baked in a crispy batter coating with French fries and homemade vegan tartar sauce | € 17,90 |
| Vegan mushroom ragout with Schupfnudeln |  |
| with wild mushrooms, fresh cress and small salad | 17,90 |
| Farmer’s breakfast “vegetarian” | 14,90 € |
| with pan-fried vegetables |  |
| Portion french fries | 7,40 € |

Our soups are also vegetarian and a look at the seasonal menu is often worthwhile.

#### CHILDREN'S CARD


| Nemo | 8,70 € |
|---|---|
| 5 crispy golden brown fish sticks and fries |  |
| Peppa Wutz | 8,70 € |
| Vienna-style schnitzel and fries |  |

#### DESSERTS


| 1 scoop of ice cream | 2,40 € |
|---|---|
| Vanilla, chocolate, strawberry or walnut |  |
| “Grandma’s” apple strudel | 8,90 € |
| Served warm with vanilla ice cream |  |
| Chocolate souflé |  |
| with vanilla ice cream and cream | 7,50 € |
| A serving of cream | 1,10 € |
| Homemade “Red Groats” | 7,70 € |
| with cream |  |
| Iced coffee | 7,70 € |

### Season Card

#### SAISON FOOD


| Curly kale with fried potatoes | 18,90 € |
|---|---|
| with special sausages | + 4,80 € |
| with smoked salt pork | + 4,50 € |
| Pumpkin cream soup with croûtons smal | 7,90 € |
| large | 10,10 € |

### Drinks

#### COFFEE


| Cup of Schümli Coffee | 3,00 € |
|---|---|
| Cappuccino | €3.50 |
| Milk coffee | 4,50 € |
| Latte Macchiato in a glass | 4,50 € |
| 1/3 espresso with 2/3 milk |  |
| Latte | 5,20 € |
| with double espresso |  |
| Espresso | 2,50 € |
| Double espresso | 4,00 € |

#### HOT DRINKS


| Hot milk with honey | 4,10 € |
|---|---|
| Ginger or mint tea with fresh ingredients | 4,00 € |
| Filled up again with hot water | 1,50 € |
| Icebreaker | 4,50 € |
| Mulled wine with 2cl rum |  |
| Hot Whiskey | 5,40 € |
| glass bag tea | 3,00 € |
| Black, peppermint, chamomile, fruit blend, rooibos vanilla, green tea |  |
| Hot lemon or orange freshly squeezed | 4,00 € |
| Mulled wine | 3,50 € |
| Grog | 4,50 € |
| with 4cl rum |  |
| Hot chocolate prepared with milk | 4,50 € |
| with cream | 5,50 € |
| with 2 cl Baileys & cream | 6,50 € |
| with 2 cl Amaretto & cream | 6,50 € |
| with 2 cl rum & cream | 6,50 € |

#### SOFTDRINKS


| Viva con Agua water | 0.33 l | 3,30 € |
|---|---|---|
| Mineral water “loud” | 0.75 l | 7,50 € |
| Mineral water “quiet” | 0,75 l | 7,50 € |
| Schweppes | 0.2 l | 4,00 € |
| Sinalco Cola | 0.2 l | 3,00 € |
|  | 0.4 l | 4,80 € |
| Sinalco Cola light | 0.2 l | 3,00 € |
| Sinalco Orange | 0.2 l | 3,00 € |
| Sinalco Lemon | 0.2 l | 3,00 € |
| Spezi | 0.2 l | 3,00 € |
| Fritz-Kola | 0.33 l | 3,30 € |
| Fritz-Kola without sugar | 0.33 l | 3,30 € |

#### SPECIALS


| Vielanker Fassbrause | 0.5 l | 5,50 € |
|---|---|---|
| From the Mecklenburg Biosphere Reserve |  |  |
| “Magners” | 0.5 l | 7,50 € |
| Irish pear cider |  |  |

#### JUICES


| Klindworth Fruit Juices & Nectar | 0.2l | 4,00 € |
|---|---|---|
| Orange, currant, apple naturally cloudy, rhubarb, cherry, banana, Kiba, passion fruit | 0.4 l | 7,80 € |
| juice & nectar spritzers | 0.2 l | 3,30 € |
|  | 0.4 l | 5,20 € |

#### DRAFT BEERS


| Holsten Pilsener | 0.3 l | 3,90 € |
|---|---|---|
| 4.8%vol., golden yellow, spicy, slightly bitter | 0.5 l | 5,90 € |
| Radeberger Pilsener | 0.3 l | 3,90 € |
| 4.8%vol., golden yellow, very hoppy,spicy, dry | 0.5 l | 5,90 € |
| Jever Pilsener | 0.3 l | 3,90 € |
| 4.9%vol., golden yellow, spicy, bitter tangy | 0.5 l | 5,90 € |
| Krusovice Schwarzbier – The Czech Beer Specialty | 0.3 l | 4,20 € |
| Chocolatey, fresh, smoky, dry | 0.5 l | 6,30 € |
| Schöfferhofer wheat beer | 0.3 l | 4,00 € |
| 5.0%vol., cloudy orange, sparkling, mild, light, yeasty, | 0.5 l | 6,00 € |
| ACTION HAHN |  |  |
| Pale Ale, summer beers, Märzen etc. Please ask our service for the current offer! |  |  |
| Alsterwasser | 0.3 l | 3,90 € |
|  | 0.5 l | 5,90 € |
| Jever-Cola | 0.3 l | 3,90 € |
| with Sprite or banana nectar | 0.5 l | 6,00 € |

#### BOTTLE BEERS


| Astra | 0.33 l | 3,50 € |
|---|---|---|
| 4.9%vol., spicy, light, bitter sweet, long finish |  |  |
| Schöfferhofer Kristall | 0.5 l | 5,50 € |
| 5.0%vol., golden yellow, malty, after wheat malt, tangy, long finish | 0.5 l |  |
| Schöfferhofer Dunkel | 0.5 l | 5,50 € |
| 5.0%vol., cloudy dark red, malty sprouty, drinkable, long finish |  |  |
| Schöfferhofer Alkoholfrei | 0.5 l | 5,50 € |
| <0.5%vol., amber, fine tart sparkling, refreshing |  |  |
| Vitamalz | 0.33 l | 3,50 € |
| Jever Fun | 0.33 l | 3,50 € |
| <0,5%vol. |  |  |
| Councilman Red Beer | 0.33 l | 4,80 € |
| 5.2%vol., ruby red, floral, malty-sweet |  |  |
| Ratsherren Pale Ale | 0.33 l | 4,80 € |
| 5.6%vol., amber, citrus, orange, herbs with bitter background |  |  |

#### WHITE WINE


| Sauvignon Blanc & Verdejo “Mundo de Yuntero” Spain | 0.2 l | 6,50 € |
|---|---|---|
| dry, lemony fresh, floral with a hint of gooseberry, organic | 0,75 l | 21,10 € |
| Sauvignon Blanc & Verdejo Spritzer | 0.2 l | 5,60 € |
|  | 0.5 l | 11,50 € |
| Riesling, Rheinhessen | 0.2 l | 6,80 € |
| dry, powerful, directly from the winemaker | 1 l | 27,90 € |
| Riesling spritzer | 0.2 l | 5,60 € |
| Sauvignon Blanc “Tarani” France | 0.2 l | 7,50 € |
| Dry, invigoratingly fresh with gorgeous but soft fruit | 0,75 l | 22,50 € |
| Pinot Grigio “Collevento”, Italy | 0.2 l | 7,20 € |
| dry, spicy & fine, with crystal-clear fruit, of charming freshness | 0,75 l | 21,50 € |
| Pinot Grigio Spritzer | 0.2 l | 6,200 € |
|  | 0.5 l | 12,80 € |
| White Burgundy, Rheinhessen | 0.2 l | 7,20 € |
| fruity, dry, of the highest quality | 0,75 l | 21,50 € |
| Wissburgunder Schorle | 0.2 l | 6,20 € |
| Riesling, medium dry, Rheinhessen | 0.2 l | 7,90 € |
| Fine, fruity wine with aromas of exotic fruits | 1 l | 34,90 € |

#### ROSÉ WINE


| Portugieser Rosé “Neiss” | 0.2 l | 7,30 € |
|---|---|---|
| semi-dry, fruity, spicy, full of character, with fresh strawberry aroma | 1 l | 31,90 € |

#### RED WINE


| Merlot “Collevento” Italy | 0.2 l | 6,50 € |
|---|---|---|
| dry, ruby red, with aromas of plums, cloves and licorice | 1 l | 29,90 € |
| Dornfelder & Cabernet Sauvignon, Rheinhessen | 0.2 l | 7,00 € |
| fine, velvety note with cherry flavor | 0,75 l | 21,90 € |
| Primitivo “Primasole” Italy | 0.2 l | 7,10 € |
| dry, scent of wild herbs and plum, chocolate association | 0,75 l | 22,30 € |
| Tempranillo “Anoranza” Crianza, Spain | 0.2 l | 7,20 € |
| Fruity, full-bodied table wine | 0,75 l | 21,50 € |
| Malbec “Tarani” France | 0.2 l | 8,00 € |
| dry, scent of white pepper, with vanilla and sour cherry aromas | 0,75 l | 24,90 € |
| Shiraz “Growling Frog” Australia | 0.2 l | 8,80 € |
| dry, with aromas of bright red cherry, pepper and chocolate | 0.75 l | 26,90 € |

#### SPARKELING WINE


| Sparkeling Wine | 0.1 l | 3,90 € |
|---|---|---|
|  | 0.75 l | 27,90 € |
| Aperol Spritz | 0,2 l | 7,90 € |

#### COCKTAILS


| Caipirinha | 8,90 € |  |
|---|---|---|
| Cachaça, lime & cane sugar |  |  |
| Cuba Libre | 8,90 € |  |
| Havana Club 3 years, Lime & Cola |  |  |
| The Hanseatic League | 8,90 € |  |
| Vodka, Vana Tallin, coffee Sambucca, espresso & milk |  |  |
| Hamburg Mule | 8,90 € |  |
| Helbing, Lime Juice & Spicy Ginger |  |  |
| Raspberry Mojito | 8,90 € |  |
| Havana Club, Lime Mint & Raspberries |  |  |
| Blackberry Mojito | 8,90 € |  |
| Havana Club, Lime Mint & Blackberries |  |  |
| Ipanema | 8,90 € |  |
| Lime, passion fruit juice, brown sugar, ginger ale |  |  |

#### LONGDRINKS 4 cl


| Myers’s Rum Cola | 8,50 € |
|---|---|
| Bacardi Cola | 8,50 € |
| Pernod Cola | 8,50 € |
| Whisky Ballantine’s Cola | 8,50 € |
| Whisky Cola | 8,50 € |
| Johnny Walker / Jack Daniels or Jim Beam |  |
| Gordon’s Gin Tonic | 8,50 € |
| Gordon’s Gin Lemon | 8,50 € |
| Absolut Vodka | 8,50 € |
| with Ginger Ale |  |
| Campari Orange | 8,50 € |
| Campari Soda | 8,50 € |
| 43er | 8,50 € |
| with milk or passion fruit juice or cherry juice |  |

#### SCHNAPPS


| HELBING Hamburg’s fine caraway | 2 cl | 3,00 € |
|---|---|---|
|  | 4 cl | 5,50 € |
| Bismarck Korn | 2 cl | 3,00 € |
| Saurer Paul | 2 cl | 2,50 € |
|  | 4 cl | 4,50 € |
| Jubiläums Aquavit | 2 cl | 3,50 € |
|  | 4 cl | 6,50 € |
| Maltese Aquavit | 2 cl | 3,00 € |

#### BRANDIES / COGNAC


| Osborne Veterano | 2 cl | 4,00 € |
|---|---|---|
|  | 4 cl | 7,00 € |
| Bobadilla 103 | 2 cl | 4,50 € |
|  | 4 cl | 8,00 € |
| Williams pear Schladerer | 2 cl | 4,50 € |
| Hennessy Cognac VSOP | 2 cl | 5,30 € |
|  | 4 cl | 9,00 € |
| Grappa Bianca “Cellini” | 2 cl | 4,50 € |
| Grappa “Cellini oro” | 2 cl | 3,50 € |
|  | 4 cl | 6,30 € |
| Remy Martin VSOP | 2 cl | 5,30 € |

#### WHISKEY


| Ballantine’s | 4 cl | 5,50 € |
|---|---|---|
| Scotch whiskey |  |  |
| Johnny Walker | 4 cl | 5,50 € |
| Red Label Scotch |  |  |
| Glenfiddich 12 Years | 4 cl | 6,90 € |
| Single Malt |  |  |
| Jim Beam | 4 cl | 6,00 € |
| Bourbon Whiskey |  |  |
| Jack Daniels | 4 cl | 6,50 € |
| Tennessee Whiskey |  |  |
| Tullamore Dew | 4 cl | 6,10 € |
| Irish Whiskey |  |  |
| Ardberg 10 years | 4 cl | 11,80 € |
| Lagavulin 16 years | 4 cl | 11,80 € |
| Oban 14 Years | 4 cl | 11,80 € |
| Bushmills 10 Years | 4 cl | 6,80 € |

#### APERITIFS / DIGESTIFS / LIKÖRE


| Martini | 5 cl | 5,00 € |
|---|---|---|
| Bianco, Dry or D’Oro |  |  |
| Pernod | 2 cl | 2,20 € |
|  | 4 cl | 4,10 € |
| Delaforce Port | 5 cl | 5,00 € |
| Fernet Branca | 2 cl | 3,30 € |
| Bourbon Whiskey | 4 cl | 4,50 € |
| Averna Bitter | 2 cl | 4,30 € |
|  | 4 cl | 7,50 € |
| Ramazzotti | 2 cl | 4,30 € |
| Jägermeister | 2 cl | 3,30 € |
|  | 4 cl | 6,00 € |
| Sambuca | 2 cl | 3,80 € |
| “Molinari” light or “Casoni” dark | 4 cl | 6,90 € |
| Baileys | 4 cl | 6,50 € |
| Licor 43 | 2 cl | 3,50 € |
|  | 4 cl | 6,80 € |


---

## Vouchers (Englisch) — Gutscheine

**URL:** https://anno1905.de/en/vouchers/  
**Seitentitel (title):** Vouchers – Anno 1905  
**Meta-Description:** Good food and wine, life can be so beautiful. Notes on ordering vouchers: The voucher order is always done via prepayment. After completing the order, you will receive an email with the required information. After entering your data, you will be directed to a confirmation page, which does not yet represent your final order. If you discover  

Good food and wine, life can be so beautiful.

Notes on ordering vouchers:

The voucher order is always done via prepayment. After completing the order, you will receive an email with the required information.

After entering your data, you will be directed to a confirmation page, which does not yet represent your final order. If you discover any errors in your order, you can still correct them on this page.

If you have any questions, please feel free to call us: Tel: 040 / 4392535


---

## Celebrations (Englisch) — Feierlichkeiten

**URL:** https://anno1905.de/en/celebrations/  
**Seitentitel (title):** Celebrations – Anno 1905  
**Meta-Description:** ... for your private parties, corporate events and much more... Our buffet proposals from 30 people For arrangements and details Mr. Munk is at your disposal! Fresh tomato cream soup with fresh herbs and croutons Burgundy roast with pineapple sauerkraut or red cabbage and cream sauce Nuremberg grilled sausages with fried potatoes and spaetzle Matjesfilet with onion  

![group-celebrations.png](bilder/group-celebrations.png)

### … for your private parties, corporate events and much more…

Our buffet proposals from 30 people

For arrangements and details Mr. Munk is at your disposal!

> ⚠️ *Bild auf dem Server nicht mehr vorhanden (404):* `https://anno1905.de/wp-content/uploads/2021/05/buffet1.png`

Fresh tomato cream soup with fresh herbs and croutons

Burgundy roast with pineapple sauerkraut or red cabbage and cream sauce Nuremberg grilled sausages with fried potatoes and spaetzle

Matjesfilet with onion rings Homemade Graved Salmon Honey-Mustard Sauce/ Horseradish-Cranberry Cream

Fresh and crispy salads Tomato salad Green salad with mustard – honey dressing Fine cucumber salad

Red fruit jelly with liquid cream Vanilla cream mousse with fruit pulp

German cheese selection with grapes/nuts mix

Large selection of bread and butter

Price on request

> ⚠️ *Bild auf dem Server nicht mehr vorhanden (404):* `https://anno1905.de/wp-content/uploads/2021/05/buffet2.png`

Beef broth with vegetable strips and fine meatballs/egg sticks

Zürcher Art” with champigons and spaetzle

Homemade salmon, maties variations, herring salad

Roast beef with pickled vegetables and homemade remoulade sauce Waldorf salad, Serrano ham on melon Medallions of pork tenderloin, potato gratin, gorgonzola sauce

Fresh fruit salad with whipped cream and vanilla sauce

Franz. Cheese selection from the board with grapes and salt biscuits

Bread basket and butter

![christmas-party.png](bilder/christmas-party.png)

As it gradually approaches the golden autumn after sunny summer months, it’s time to start thinking about the Christmas party again.

Still sounds quite far away??

All the better – use your foresight without time pressure. Plan your Christmas party with us at the “Anno 1905”. Enjoy the pre-Christmas period in our house with colleagues, friends or your family.

For your inquiries and wishes Mr. Munk is available to you with pleasure. We are looking forward to seeing you!

Your Anno 1905 Team

Whether a 3-4 course menu or a DELICIOUS Christmas buffet – here is a small selection.

Of course, you have the option to exchange or omit courses. We will be happy to calculate your individual price!

#### Christmas menu 1 ( from 20 persons) : Four courses

Baked goat cheese with beet field salad and apple vinaigrette ++++++++ Parsnip soup with parsley pesto and pumpernickel croutons ++++++++ Venison goulash with Brussels sprouts and pumpkin potato mash ++++++++ Baked apple with mulled wine ice cream

#### Christmas menu 2 (from 20 persons) : Four courses

Homemade salmon on a fine salad bouquet +++++++++ Pumpkin cream soup with Styrian pumpkin seed oil and pumpkin seeds +++++++++ Crispy goose leg with apple red cabbage and potato dumplings +++++++++ Warm apple strudel with vanilla ice cream and whipped cream

#### Christmas buffet 1: from 35 people

E.g. Mixed salad with different dressings +++++ Pumpkin cream soup with Styrian pumpkin seed oil and pumpkin seeds +++++ Two kinds of chopped salmon (orange gin and graved) with honey dill dip and cucumber relish +++++ Smoked duck breast on mixed lentil salad +++++ Venison goulash with red cabbage and buttered spaetzle +++++ Pike-perch fillet on tomato-leek vegetables with basmati-rice +++++ Chocolate trifle “Black Forest style

#### Christmas buffet 2: from 35 people

E.g. red cabbage salad with dates and feta cheese ++++++ Crispy goose leg with goose jus, apple red cabbage and napkin dumplings ++++++ Orange-carrot soup ++++++ Cold roast beef with apple remoulade and tartar sauce ++++++ Pumpkin- ricotta lasagne ++++++ International cheese platter with figs, grapes and mixed nuts ++++++ Nougat mousse with honey brittle


---

## Impressions (Englisch) — Bildergalerie

**URL:** https://anno1905.de/en/impressions/  
**Seitentitel (title):** Impressions – Anno 1905  
**Meta-Description:** Impressions  

### Impressions

![Impressionen_41-scaled.jpg](bilder/Impressionen_41-scaled.jpg)

![Impressionen_40-scaled.jpg](bilder/Impressionen_40-scaled.jpg)

![Impressionen_39-scaled.jpg](bilder/Impressionen_39-scaled.jpg)

![Impressionen_38-scaled.jpg](bilder/Impressionen_38-scaled.jpg)

![Impressionen_37-scaled.jpg](bilder/Impressionen_37-scaled.jpg)

![Impressionen_36-scaled.jpg](bilder/Impressionen_36-scaled.jpg)

![Impressionen_35-scaled.jpg](bilder/Impressionen_35-scaled.jpg)

![Impressionen_34-scaled.jpg](bilder/Impressionen_34-scaled.jpg)

![Impressionen_33-scaled.jpg](bilder/Impressionen_33-scaled.jpg)

![Impressionen_32-scaled.jpg](bilder/Impressionen_32-scaled.jpg)

![Impressionen_31-scaled.jpg](bilder/Impressionen_31-scaled.jpg)

![Impressionen_30-scaled.jpg](bilder/Impressionen_30-scaled.jpg)

![Impressionen_29-scaled.jpg](bilder/Impressionen_29-scaled.jpg)

![Impressionen_28-scaled.jpg](bilder/Impressionen_28-scaled.jpg)

![Impressionen_27-scaled.jpg](bilder/Impressionen_27-scaled.jpg)

![Impressionen_26-scaled.jpg](bilder/Impressionen_26-scaled.jpg)

![Impressionen_25-scaled.jpg](bilder/Impressionen_25-scaled.jpg)

![Impressionen_24-scaled.jpg](bilder/Impressionen_24-scaled.jpg)

![Impressionen_23-scaled.jpg](bilder/Impressionen_23-scaled.jpg)

![Impressionen_22-scaled.jpg](bilder/Impressionen_22-scaled.jpg)

![Impressionen_21-scaled.jpg](bilder/Impressionen_21-scaled.jpg)

![Impressionen_20-scaled.jpg](bilder/Impressionen_20-scaled.jpg)

![Impressionen_19-scaled.jpg](bilder/Impressionen_19-scaled.jpg)

![Impressionen_18-scaled.jpg](bilder/Impressionen_18-scaled.jpg)

![Impressionen_17-scaled.jpg](bilder/Impressionen_17-scaled.jpg)

![Impressionen_16-scaled.jpg](bilder/Impressionen_16-scaled.jpg)

![Impressionen_15-scaled.jpg](bilder/Impressionen_15-scaled.jpg)

![Impressionen_14-scaled.jpg](bilder/Impressionen_14-scaled.jpg)

![Impressionen_13-scaled.jpg](bilder/Impressionen_13-scaled.jpg)

![Impressionen_12-scaled.jpg](bilder/Impressionen_12-scaled.jpg)

![Impressionen_11-scaled.jpg](bilder/Impressionen_11-scaled.jpg)

![Impressionen_10-scaled.jpg](bilder/Impressionen_10-scaled.jpg)

![Impressionen_9-scaled.jpg](bilder/Impressionen_9-scaled.jpg)

![Impressionen_8-scaled.jpg](bilder/Impressionen_8-scaled.jpg)

![Impressionen_7-scaled.jpg](bilder/Impressionen_7-scaled.jpg)

![Impressionen_6-scaled.jpg](bilder/Impressionen_6-scaled.jpg)

![Impressionen_5-scaled.jpg](bilder/Impressionen_5-scaled.jpg)

![Impressionen_4-scaled.jpg](bilder/Impressionen_4-scaled.jpg)

![Impressionen_3-scaled.jpg](bilder/Impressionen_3-scaled.jpg)

![Impressionen_2-scaled.jpg](bilder/Impressionen_2-scaled.jpg)

![Impressionen_1-scaled.jpg](bilder/Impressionen_1-scaled.jpg)

![neu_4.jpg](bilder/neu_4.jpg)

![neu_3.jpg](bilder/neu_3.jpg)

![neu_2.jpg](bilder/neu_2.jpg)

![neu_1.jpg](bilder/neu_1.jpg)

![15.jpg](bilder/15.jpg)

![14.jpg](bilder/14.jpg)

![13.jpg](bilder/13.jpg)

![12.jpg](bilder/12.jpg)

![11.jpg](bilder/11.jpg)

![10.jpg](bilder/10.jpg)


---

# Teil B — Deutsche Seiten

## Startseite (Deutsch)

**URL:** https://anno1905.de/  
**Seitentitel (title):** Anno 1905 – Schank- und Speisewirtschaft  
**Meta-Description:** Willkommen! Herzlich willkommen auf der Website des ANNO 1905. Lassen Sie sich verzaubern vom Charme unserer mehr als 100 Jahre alten Restauration. Im weitestgehend original erhaltenen Ambiente verwöhnt Sie unser Team mit Interpretationen der deutschen Küche und saisonalen, lokalen Spezialitäten. Dazu haben Sie die Auswahl zwischen hervorragenden Weinen, verschiedenen Bieren und ausgesuchten Digestiven. Ob allein, mit Ihrer  

### Willkommen!

Herzlich willkommen auf der Website des ANNO 1905.

Lassen Sie sich verzaubern vom Charme unserer mehr als 100 Jahre alten Restauration.

Im weitestgehend original erhaltenen Ambiente verwöhnt Sie unser Team mit Interpretationen der deutschen Küche und saisonalen, lokalen Spezialitäten. Dazu haben Sie die Auswahl zwischen hervorragenden Weinen, verschiedenen Bieren und ausgesuchten Digestiven. Ob allein, mit Ihrer Familie oder mit Freunden, wir freuen uns, Ihre Gastgeber zu sein und Ihnen den Abend so angenehm wie möglich zu gestalten.

Wir freuen uns auf Ihren Besuch!

Ihr ANNO Team

![home1.jpg](bilder/home1.jpg)

### Die Speisen

### Speisekarte

![Speisekarte.jpg](bilder/Speisekarte.jpg)

### Saisonkarte

![Saisonkarte.jpg](bilder/Saisonkarte.jpg)

### Impressionen

![Impressionen_1-scaled.jpg](bilder/Impressionen_1-scaled.jpg)

![Impressionen_7-scaled.jpg](bilder/Impressionen_7-scaled.jpg)

![Impressionen_11-scaled.jpg](bilder/Impressionen_11-scaled.jpg)

![Impressionen_13-scaled.jpg](bilder/Impressionen_13-scaled.jpg)

![Impressionen_15-scaled.jpg](bilder/Impressionen_15-scaled.jpg)

![Impressionen_40-scaled.jpg](bilder/Impressionen_40-scaled.jpg)

![Impressionen_41-scaled.jpg](bilder/Impressionen_41-scaled.jpg)

![Impressionen_31-scaled.jpg](bilder/Impressionen_31-scaled.jpg)

### MEHR BILDER

### Unsere Geschichte

Das Urbild einer nostalgischen Wirtschaft mit über 100-jähriger Tradition verwöhnt seine ständig wachsende Anhängerschaft mit bester (nord-) deutscher Küche. Dies zudem in einer Umgebung, die dem damaligen Zeitgeist entsprechend, im Jugendstil mit spätem Gründerzeitgeschmack sowie viel Holz, kostbarem Schnitz- und Spiegelwerk eingerichtet wurde.

1885 war es noch das „Holsten-Hotel“ mit Restaurant, gegenüber der Holsten-Brauerei. Am 27. Februar 1904 wurde die erste Konzession an Fritz Klüver erteilt, der ab Anno 1905 dort die Schank- und Speisewirtschaft betrieb. Für die Erteilung war die stolze Summe von 15 Mark an das Stadtausschuss-Bureau des Stadtkreises Altona in Preußen zu zahlen.

Die alte Pracht wurde vermutlich in den späten Fünfzigern oder Sechzigern des 20. Jahrhunderts als unzeitgemäß erachtet und teilweise verkleidet.

Anfang der Achtziger Jahre wurde die alte Pracht wieder befreit und so sind noch heute wesentliche Teile der Einrichtung, wie der Tresen mit dem Thekenregal einschliesslich Uhr und Barometer oder die grossen Spiegel, als Originale erhalten geblieben. Auch die gußeisernen Säulen sind keinswegs nur Zierde, sondern tragen einen Teil des Hauses. Das Urbild unserer nostalgischen Wirtschaft lädt Sie auch nach hundert Jahren ein, die Hektik des Alltags vor der Tür zu lassen.

Bei uns lässt sich gut ein gemütlicher Klönschnack mit frisch gezapftem Bier oder einem guten Glas Wein abhalten.

Genießen Sie dazu frisch zubereitete Köstlichkeiten aus bester deutscher Küche.

![geschichte1.png](bilder/geschichte1.png)

![geschichte2.png](bilder/geschichte2.png)

### Pressestimmen

Mein Lokal Dein Lokal Spezial – Labskaus Quelle: http://www.kabeleins.de

Mein Lokal Dein Lokal Spezial – Unser Labskaus Rezept Quelle: http://www.kabeleins.de

Gemütlichkeit und Hausmannskost: So gut ist das „Anno 1905“ Quelle: http://www.mopo.de

Das Anno 1905: Speisen und Trinken in historischem Ambiente Quelle: http://hamburg.germanblogs.de

Hanseatisches Original – Anno 1905 Quelle: http://www.hamburg-tourism.de

Sommer 2012 – Ein wahrer Schatz Quelle: ESSEN + TRINKEN 2012/2013

18.05.2010 – Letztes Exemplar einer ausgestorbenen Spezies versetzt in Hochstimmung Quelle: ESSEN + TRINKEN 2010/2011

Herbst 2009 – Auf den Spuren der Hausmannskost Quelle: natuerlich HAMBURG / Ausgabe Herbst 2009

08.05.2009 – Testsieger Deutschland – Anno1905 Quelle: ESSEN + TRINKEN 2009/2010

02.03.2009 – Brutzelt Roland das »Super-Schnitzel? Quelle: Hamburger Morgenpost

Im Februar 2009 war der Fernsehsender Kabel 1 bei uns zu Gast. Im Rahmen der Reihe „Abenteuer Leben – täglich Wissen“ wurde Deutschlands „Superschnitzel“ gesucht. Das Anno 1905 ging dabei für das Bundesland Hamburg an den Start.

28.11.2009 – Deutschland von A bis Z mit Katrin Bauerfeind Quelle: 3Sat

### Kontaktieren Sie uns gerne

### Auszüge aus den Google Rezensionen

> Super Restaurant! Sehr frisches und leckeres Essen! Meiner Meinung nach die beste Deutsche Küche in Hamburg.

> Futtern, wie bei Muttern! Ein uriges Restaurant mit Geschichte und Charme. Ein sehr gutes Speisen Angebot, mit bezahlbaren Preisen!!!

> Tolle Location,freundliches Personal, echt gutes Essen, Preis- Leistung stimmt absolut. Immer wieder gern, wenn wir in HH sind.

Zu den Google Rezensionen


---

## Speisekarte (Deutsch) — Speise-, Saison- & Getränkekarte

**URL:** https://anno1905.de/speisekarte/  
**Seitentitel (title):** Speisekarte – Anno 1905  
**Meta-Description:** Die Speisen Deftige Rinderkraftbrühe klein 7,90 € mit Hackbällchen, Gemüse und Eierstich groß  

### Die Speisen

#### SUPPEN


| Deftige Rinderkraftbrühe | klein | 7,90 € |
|---|---|---|
| mit Hackbällchen, Gemüse und Eierstich | groß | 10,10 € |

#### SALATE


| Großer gemischter Salat | 15,80 € |
|---|---|
| Dazu: |  |
| Burrata | 5,50 € |
| Roastbeef | 7,10 € |
| Fischfilet | 5,40 € |
| Gemüse | 3,90 € |
| Beilagensalat | 5,90 € |
| Dressings: Senf-Honig Dressing oder Balsamico Hausdressing |  |

#### VORSPEISEN


| Griebenschmalz mit frischem Brot | 5,80 € |
|---|---|
| Burrata mit Salatbouquet | 12,40 € |
| Kleine Portion Labskaus | 14,30 € |

#### UNSERE HAMBURGENSIEN


| „Hamburger PANNFISCH“ | 22,70 € |
|---|---|
| Gebratene Fischfilets auf krossen Bratkartoffeln mit cremiger Senfsoße |  |
| Anno’s Fish & Chips | 18,10 € |
| knusprige Seelachsfiletstücke in Bierteig gebacken, dazu Pommes Frites, hausgemachte Remouladensoße, Vinaigrette |  |
| Original Hamburger LABSKAUS | 21,20 € |
| mit Spiegelei, Roter Bete und Rollmops |  |
| Hausgemachte Rinderroulade | 26,10 € |
| mit Rotkohl, Bratkartoffeln oder Butterspätzle |  |

#### SCHNITZEL


| Schnitzel Wiener Art 200 g mit Zitrone | 16,90 € |
|---|---|
| 1/2 Schnitzel Wiener Art mit Zitrone | 10,60 € |
| Zu Ihrem Schnitzel oder Steak servieren wir Ihnen wahlweise folgende Beilagen: |  |
| Bratkartoffeln |  |
| Pommes Frites |  |
| Gemüse | je 3,50 € |
| Ofenkartoffel mit Sourcream | 5,60 € |
| Soße: |  |
| Champignon-Rahm-Soße |  |
| Jägersoße | je 3,50 € |
| Preiselbeeren | 2,30 € |

#### BRATKARTOFFELN

Frisch aus der Eisenpfanne in Speck & Zwiebeln gebraten.


| Bauernfrühstück | 17,30 € |
|---|---|
| mit Katenschinken & Gewürzgurke |  |
| Roastbeef | 21,10 € |
| mit Bratkartoffeln, Remoulade & Gewürzgurke |  |
| Hausgemachtes Sauerfleisch | 19,90 € |
| mit Bratkartoffeln Remoulade & Gewürzgurke |  |

#### VEGETARISCHES


| Hausgemachte Schwäbische Käsespätzle | 17,90 € |
|---|---|
| mit Röstzwiebeln und Tomatensalat |  |
| Vish & Chips |  |
| veganer Kabeljau gebacken in knusprigem Teigmantel mit Pommes Frites und hausgemachte vegane Remoulade | 17,90 € |
| Veganes Pilzragout mit Schupfnudeln |  |
| mit Waldpilzen, frischer Kresse und kleinem Salat | 17,90 € |
| Bauernfrühstück „vegetarisch“ | 16,90 € |
| mit gebratenem Pfannengemüse |  |
| Portion Pommes | 7,40 € |

Unsere Suppen sind ebenfalls vegetarisch und auch ein Blick in die Saisonkarte lohnt sich oft.

#### KINDERKARTE


| Nemo | 8,70 € |
|---|---|
| 5 knusprige goldbraune Fischstäbchen und Pommes Frites |  |
| Peppa Wutz | 8,70 € |
| Schnitzel Wiener Art und Pommes Frites |  |

#### DESSERTS


| 1 Kugel Eis | 2,40 € |
|---|---|
| Vanille, Schokolade, Erdbeere oder Walnuss |  |
| „Omas“ Apfelstrudel | 8,90 € |
| warm serviert mit Vanilleeis |  |
| Schokoladensouflé | 7,50 € |
| mit Vanilleeis und Sahne |  |
| Eisschokolade | 7,70 € |
| Eine Portion Sahne | 1,10 € |
| Hausgemachte „Rote Grütze“ | 7,70 € |
| mit Sahne |  |
| Eiskaffee | 7,70 € |

### Die Saisonkarte

#### SAISONALE SPEISEN


| Kalte Joghurt- Gurkensuppe |  |
|---|---|
| mit selbst gebeiztem Lachs | 10,50 |
| Selbst süß- sauer eingelegte Bratheringsfilets mit Bratkartoffeln und roten Zwiebeln | 19,90 € |

#### Your Content Goes Here

### Die Getränke

#### KAFFEE


| Tasse Schümli Kaffee | 3,00 € |
|---|---|
| Cappuccino | 3,50 € |
| Milchkaffee | 4,50 € |
| Latte Macchiato im Glas | 4,50 € |
| 1/3 Espresso mit 2/3 Milch |  |
| Milchkaffee | 5,20 € |
| mit doppeltem Espresso |  |
| Espresso | 2,50 € |
| Doppelter Espresso | 4,00 € |

#### HEIßGETRÄNKE


| Heiße Milch mit Honig | 4,10 € |
|---|---|
| Ingwer- oder Minztee mit frischen Zutaten | 4,00 € |
| nochmal mit heißem Wasser aufgefüllt | 1,50 € |
| Eisbrecher | 4,50 € |
| Glühwein mit 2cl Rum |  |
| Hot Whiskey | 5,90 € |
| Glas Beutel-Tee | 3,00 € |
| Schwarz, Pfefferminze, Kamille, Früchtemischung, Rooibos Vanille, Grüner Tee |  |
| Heiße Zitrone oder Orange frisch gepresst | 4,00 € |
| Glühwein | 3,50 € |
| Grog | 4,50 € |
| mit 4cl Rum |  |
| Heiße Schokolade mit Milch zubereitet | 4,50 € |
| mit Sahne | 5,50 € |
| mit 2 cl Baileys & Sahne | 6,10 € |
| mit 2 cl Amaretto & Sahne | 6,10 € |
| mit 2 cl Rum & Sahne | 6,10 € |

#### SOFTDRINKS


| Viva con Agua Wasser | 0,33 l | 3,30 € |
|---|---|---|
| Mineralwasser „laut“ | 0,75 l | 7,50 € |
| Mineralwasser „leise“ | 0,75 l | 7,50 € |
| Schweppes | 0,2 l | 4,00 € |
| Sinalco Cola | 0,2 l | 3,00 € |
|  | 0,4 l | 4,80 € |
| Sinalco Cola light | 0,2 l | 3,00 € |
| Sinalco Orange | 0,2 l | 3,00 € |
| Sinalco Zitrone | 0,2 l | 3,00 € |
| Spezi | 0,2 l | 3,00 € |
| Fritz-Kola | 0,33 l | 3,30 € |
| Fritz-Kola ohne Zucker | 0,33 l | 3,30 € |

#### SPECIALS


| Vielanker Fassbrause | 0,5 l | 4,90 € |
|---|---|---|
| aus dem mecklenburgischen Biosphärenreservat |  |  |
| „Magners“ | 0,5 l | 6,50 € |
| Irischer Birnencider |  |  |
| Fresh infused Water | 0,4l | 4,50 |

#### SÄFTE


| Klindworth Fruchtsäfte & Nektar | 0,2l | 4,00 € |
|---|---|---|
| Orange, Johannisbeere, Apfel naturtrüb, Rhabarber, Kirsche, Banane, Kiba, Maracuja | 0,4 l | 7,80 € |
| Saft- & Nektar Schorlen | 0,2 l | 3,30 € |
|  | 0,4 l | 5,20 € |

#### BIERE VOM FASS


| Holsten Pilsener | 0,3 l | 3,90 € |
|---|---|---|
| 4,8%vol., goldgelb, würzig, leicht bitter | 0,5 l | 5,90 € |
| Radeberger Pilsener | 0,3 l | 3,90 € |
| 4,8%vol., goldgelb, sehr hopfig,würzig, trocken | 0,5 l | 5,90 € |
| Jever Pilsener | 0,3 l | 3,90 € |
| 4,9%vol., goldgelb, würzig, bitter spritzig | 0,5 l | 5,90 € |
| Krusovice Schwarzbier – Die böhmische Bierspezialität | 0,3 l | 4,20 € |
| Schokoladig, frisch, rauchig, trocken | 0,5 l | 6,30 € |
| Schöfferhofer Weißbier | 0,3 l | 4,00 € |
| 5,0%vol., trübes Orange, spritzig, mild, leicht, hefig, | 0,5 l | 6,00 € |
| AKTIONSHAHN |  |  |
| Pale Ale, Sommerbiere, Märzen etc. Fragen Sie bitte unseren Service nach dem aktuellen Angebot! |  |  |
| Alsterwasser | 0,3 l | 3,90 € |
|  | 0,5 l | 5,90 € |
| Jever-Cola | 0,3 l | 3,90 € |
| mit Sprite oder Bananennektar | 0,5 l | 6,00 € |

#### FLASCHENBIERE


| Astra | 0,33 l | 3,50 € |
|---|---|---|
| 4,9%vol., würzig, leicht, bitter süßlich, langer Abgang |  |  |
| Schöfferhofer Kristall | 0,5 l | 5,50 € |
| 5,0%vol., goldgelb, malzig, nach Weizenmalz, spritzig, langer Abgang | 0,5 l |  |
| Schöfferhofer Dunkel | 0,5 l | 5,50 € |
| 5,0%vol., trübes Dunkelrot, malzig sprotzig, süffig, langer Abgang |  |  |
| Schöfferhofer Alkoholfrei | 0,5 l | 5,50 € |
| <0,5%vol., bernsteinfarben, feinherb spritzig, erfrischend |  |  |
| Vitamalz | 0,33 l | 3,50 € |
| Jever Fun | 0,33 l | 3,50 € |
| <0,5%vol. |  |  |
| Ratsherren Rotbier | 0,33 l | 4,80 € |
| 5,2%vol., rubinrot, blumig, malzig-süß |  |  |
| Ratsherren Pale Ale | 0,33 l | 4,80 € |
| 5,6%vol., bernsteinfarben, Zitrus, Orange, Kräuter mit bitterem Hintergrund |  |  |

#### WEIßWEIN


| Sauvignon Blanc & Verdejo „Mundo de Yuntero“ Spanien | 0,2 l | 6,30 € |
|---|---|---|
| trocken, zitronig frisch, blumig mit einer Spur Stachelbeere, biologischer Anbau | 0,75 l | 21,10 € |
| Sauvignon Blanc & Verdejo Schorle | 0,2 l | 5,10 € |
|  | 0,5 l | 11,50 € |
| Riesling, Rheinhessen | 0,2 l | 6,30 € |
| trocken, kräftig, direkt vom Winzer | 1 l | 27,90 € |
| Riesling Schorle | 0,2 l | 5,10 € |
| Sauvignon Blanc „Tarani“ Frankreich | 0,2 l | 7,00 € |
| Trocken, belebend frisch mit prachtvoller aber weicher frucht | 0,75 l | 22,50 € |
| Pinot Grigio „Collevento“, Italien | 0,2 l | 6,70 € |
| trocken, pikant & fein, mit glasklarer Frucht, von charmanter Frische | 0,75 l | 21,50 € |
| Pinot Grigio Schorle | 0,2 l | 5,70 € |
|  | 0,5 l | 12,80 € |
| Weißburgunder, Rheinhessen | 0,2 l | 6,70 € |
| fruchtig, trocken, von höchster Qualität | 0,75 l | 21,50 € |
| Weißburgunder Schorle | 0,2 l | 5,70 € |
| Riesling, halbtrocken, Rheinhessen | 0,2 l | 7,40 € |
| Filigraner, fruchtiger Wein mit Aromen von exotischen Früchten | 0,75 l | 34,90 € |

#### ROSÉWEIN


| Portugieser Rosé „Neiss“ | 0,2 l | 6,80 € |
|---|---|---|
| halbtrocken, fruchtig, würzig, charaktervoll, mit frischem Erdbeeraroma | 1 l | 31,90 € |

#### ROTWEIN


| Merlot „Collevento“ Italien | 0,2 l | 6,40 € |
|---|---|---|
| trocken, rubinrot, mit Aromen von Pflaumen, Nelken und Lakritz | 1 l | 29,90 € |
| Dornfelder & Cabernet Sauvignon, Rheinhessen | 0,2 l | 6,50 € |
| feine, samtige Note mit Kirschgeschmack | 0,75 l | 21,90 € |
| Primitivo „Primasole“ Italien | 0,2 l | 6,60 € |
| trocken, Duft nach Wildkräutern und Pflaume, Schokoladenassoziation | 0,75 l | 22,30 € |
| Tempranillo „Anoranza“ Crianza, Spanien | 0,2 l | 6,70 € |
| fruchtiger, vollmundiger Tafelwein | 0,75 l | 21,50 € |
| Malbec „Tarani“ Frankreich | 0,2 l | 7,50 € |
| trocken, Duft von weißem Pfeffer, mit Vanille und Sauerkirscharomen | 0,75 l | 24,90 € |
| Shiraz „Growling Frog“ Australien | 0,2 l | 8,30 € |
| trocken, mit Aromen von hellroter Kirsche, Pfeffer und Schokolade | 0,75 l | 26,90 € |

#### SEKT


| Sekt | 0,1 l | 3,90 € |
|---|---|---|
|  | 0,75 l | 27,90 € |
| Aperol Spritz | 0,2 l | 7,90 € |

#### COCKTAILS


| Caipirinha8 | 8,90 € |  |
|---|---|---|
| Cachaça, Limone & Rohrzucker |  |  |
| Cuba Libre | 8,90 € |  |
| Havana Club 3 Jahre, Limone & Cola |  |  |
| Hamburg Mule | 8,90 € |  |
| Helbing Kümmel und Spicy Ginger |  |  |
| Himbeere Mojito | 8,90 € |  |
| Havana Club 3 Jahre, Limone, Minze und Himbeere |  |  |
| Brombeer Mojito | 8,90 € |  |
| Havana Club 3 Jahre, Limone, Minze und Brombeere |  |  |
| Ipanema | 8,90 € |  |
| Limette, Maracujasaft, Brauner Zucker und Ginger Ale |  |  |

#### LONGDRINKS 4 cl


| Myers’s Rum Cola | 8,50 € |
|---|---|
| Bacardi Cola | 8,50 € |
| Pernod Cola | 8,50 € |
| Whisky Ballantine’s Cola | 8,50 € |
| Whisky Cola | 8,50 € |
| Johnny Walker / Jack Daniels oder Jim Beam |  |
| Gordon’s Gin Tonic | 8,50 € |
| Gordon’s Gin Lemon | 8,50 € |
| Absolut Vodka | 8,50 € |
| mit Ginger Ale |  |
| Campari Orange | 8,50 € |
| Campari Soda | 8,50 € |
| 43er | 8,50 € |
| mit Milch oder Maracujasaft oder Kirschsaft |  |

#### SCHNÄPSE


| HELBING Hamburgs feiner Kümmel | 2 cl | 3,00 € |
|---|---|---|
|  | 4 cl | 5,50 € |
| Bismarck Korn | 2 cl | 3,00 € |
| Saurer Paul | 2 cl | 2,50 € |
|  | 4 cl | 4,50 € |
| Jubiläums Aquavit | 2 cl | 3,50 € |
|  | 4 cl | 6,50 € |
| Malteser Aquavit | 2 cl | 3,00 € |

#### BRÄNDE / COGNAC


| Osborne Veterano | 2 cl | 4,00 € |
|---|---|---|
|  | 4 cl | 7,00 € |
| Bobadilla 103 | 2 cl | 4,50 € |
|  | 4 cl | 8,00 € |
| Williams Birne Schladerer | 2 cl | 4,50 € |
| Hennessy Cognac VSOP | 2 cl | 5,30 € |
|  | 4 cl | 9,00 € |
| Grappa Bianca „Cellini“ | 2 cl | 4,50 € |
| Grappa „Cellini oro“ | 2 cl | 4,50 € |
| Remy Martin VSOP | 2 cl | 5,30 € |

#### WHISKEY


| Ballantine’s | 4 cl | 5,50 € |
|---|---|---|
| Scotch Whiskey |  |  |
| Johnny Walker | 4 cl | 5,50 € |
| Red Label Scotch |  |  |
| Glenfiddich 12 Jahre | 4 cl | 6,90 € |
| Single Malt |  |  |
| Jim Beam | 4 cl | 6,00 € |
| Bourbon Whiskey |  |  |
| Jack Daniels | 4 cl | 6,50 € |
| Tenessee Whiskey |  |  |
| Tullamore Dew | 4 cl | 6,10 € |
| Irish Whiskey |  |  |
| Jameson | 4 cl | 5,60 € |
| Ardbeg 10 Jahre | 4 cl | 11,80 € |
| Lagavulin 16 Jahr | 4 cl | 11,80 € |
| Oban 14 Jahre | 4 cl | 11,80 € |
| Bushmills 10 Jahre | 4 cl | 11,80 € |

#### APERITIFS / DIGESTIFS / LIKÖRE


| Martini | 5 cl | 5,00 € |
|---|---|---|
| Bianco, Dry oder D’Oro |  |  |
| Pernod | 2 cl | 2,50 € |
| Delaforce Portwein | 5 cl | 5,00 € |
| Fernet Branca | 2 cl | 3,30 € |
| Bourbon Whiskey | 4 cl | 4,50 € |
| Averna Bitter | 2 cl | 4,30 € |
|  | 4 cl | 7,50 € |
| Ramazzotti | 2 cl | 4,30 € |
| Jägermeister | 2 cl | 3,30 € |
|  | 4 cl | 6,00 € |
| Sambuca | 2 cl | 3,80 € |
| „Molinari“ hell oder „Casoni“ dunkel | 4 cl | 6,90 € |
| Baileys | 4 cl | 6,50 € |
| Licor 43 | 2 cl | 3,50 € |
|  | 4 cl | 6,80 € |


---

## Gutscheine (Deutsch)

**URL:** https://anno1905.de/gutscheine/  
**Seitentitel (title):** Gutscheine – Anno 1905  
**Meta-Description:** Gutes Essen und ein Wein, so schön kann das Leben sein. Hinweise zur Gutscheinbestellung: Die Gutscheinbestellung erfolgt grundsätzlich über Vorkasse. Nach Abschluss der Bestellung erhalten Sie eine eMail mit den erforderlichen Angaben. Nach Eingabe Ihrer Daten werden Sie auf eine Bestätigungsseite geleitet, welche noch nicht Ihre endgültige Bestellung darstellt. Sollten Sie noch Fehler in Ihrer Bestellung entdecken,  

Gutes Essen und ein Wein, so schön kann das Leben sein.

Hinweise zur Gutscheinbestellung:

Die Gutscheinbestellung erfolgt grundsätzlich über Vorkasse. Nach Abschluss der Bestellung erhalten Sie eine eMail mit den erforderlichen Angaben.

Nach Eingabe Ihrer Daten werden Sie auf eine Bestätigungsseite geleitet, welche noch nicht Ihre endgültige Bestellung darstellt. Sollten Sie noch Fehler in Ihrer Bestellung entdecken, können Sie diese auf dieser Seite noch korrigieren.

Falls Sie noch Fragen haben, rufen Sie uns gerne an: Tel: 040 / 4392535


---

## Feierlichkeiten (Deutsch)

**URL:** https://anno1905.de/feierlichkeiten/  
**Seitentitel (title):** Feierlichkeiten – Anno 1905  
**Meta-Description:** Gruppenfeiern ... für Ihre Privatfeiern, Firmenevents und vieles mehr... Unsere Büffetvorschläge ab 35 Personen Für Absprachen und Einzelheiten steht Ihnen Herr Munk gern zur Verfügung! Buffet 1 Frische Tomatencremesuppe mit frischen Kräutern und Croûtons Burgunderbraten mit Ananaskraut oder Rotkohl und Rahmsoße Nürnberger Rostbratwürstchen mit Bratkartoffeln und Spätzle Matjesfilet mit Zwiebelringen Hausgebeitzter Graved Lachs Honig-Senfsauce/ Meerrettich-Preiselbeer-Sahne Salate "Frisch und knackig" Tomatensalat Grüner  

### Gruppenfeiern

### … für Ihre Privatfeiern, Firmenevents und vieles mehr…

Unsere Büffetvorschläge ab 35 Personen

Für Absprachen und Einzelheiten steht Ihnen Herr Munk gern zur Verfügung!

### Buffet 1

Frische Tomatencremesuppe mit frischen Kräutern und Croûtons

Burgunderbraten mit Ananaskraut oder Rotkohl und Rahmsoße Nürnberger Rostbratwürstchen mit Bratkartoffeln und Spätzle

Matjesfilet mit Zwiebelringen Hausgebeitzter Graved Lachs Honig-Senfsauce/ Meerrettich-Preiselbeer-Sahne

Salate „Frisch und knackig“ Tomatensalat Grüner Salat mit Senf – Honigdressing Feiner Gurkensalat

Rote Grütze mit flüssiger Sahne Vanillesahnemousse mit Fruchtmark

Deutsche Käseauswahl mit Trauben/Nussmix

Große Brotauswahl und Butter

Preis auf Anfrage

### Buffet 2

Rinderkraftbrühe mit Gemüsestreifen und feinen Hackbällchen/Eierstich

Geschnetzeltes Zürcher Art“ mit Champigons und Spätzle

Hausgebeitzter Graved-Lachs, Matjesvariationen, Heringssalat

Roastbeef mit Essiggemüse und hausgemachter Remouladensauce Waldorfsalat, Serranoschinken auf Melone Medallions vom Schweinefilet, Kartoffelgratin, Gorgonzolasoße

Frischer Obstsalat mit Schlagsahne und Vanillesauce

Franz. Käseauswahl vom Brett mit Trauben und Salzgebäck

Brotkorb und Butter

Preis auf Anfrage

### Weihnachtsfeier

Wenn es nach sonnigen Sommermonaten allmählich auf den goldenen Herbst zugeht, wird es wieder Zeit, an die Weihnachtsfeier zu denken.

Klingt noch ganz weit weg??

Umso besser – Nutzen Sie Ihre Voraussicht ohne Zeitdruck. Planen Sie Ihre Weihnachtsfeier bei uns im „Anno 1905“. Genießen Sie die Vorweihnachtszeit in unserem Hause mit Kollegen, Freunden oder Ihrer Familie.

Für Ihre Anfragen und Wünsche steht Ihnen Herr Munk gerne zur Verfügung. Wir freuen uns auf Sie!

Ihr Anno 1905 Team

Ob ein 3-4 Gänge Menü oder ein LECKERES Weihnachtsbuffet – hier eine kleine Auswahl.

Sie haben selbstverständlich die Möglichkeit, Gänge zu tauschen oder wegzulassen. Gerne errechnen wir Ihren individuellen Preis!

#### Weihnachts Menü 1(ab 35 Personen): Vier Gänge

#### Weihnachtsbuffet 1: ab 35 Personen

#### Weihnachtsbuffet 2: ab 35 Personen


---

## Impressionen (Deutsch) — Bildergalerie

**URL:** https://anno1905.de/impressionen/  
**Seitentitel (title):** Impressionen – Anno 1905  
**Meta-Description:** Impressionen  

### Impressionen

![Impressionen_41-scaled.jpg](bilder/Impressionen_41-scaled.jpg)

![Impressionen_40-scaled.jpg](bilder/Impressionen_40-scaled.jpg)

![Impressionen_39-scaled.jpg](bilder/Impressionen_39-scaled.jpg)

![Impressionen_38-scaled.jpg](bilder/Impressionen_38-scaled.jpg)

![Impressionen_37-scaled.jpg](bilder/Impressionen_37-scaled.jpg)

![Impressionen_36-scaled.jpg](bilder/Impressionen_36-scaled.jpg)

![Impressionen_35-scaled.jpg](bilder/Impressionen_35-scaled.jpg)

![Impressionen_34-scaled.jpg](bilder/Impressionen_34-scaled.jpg)

![Impressionen_33-scaled.jpg](bilder/Impressionen_33-scaled.jpg)

![Impressionen_32-scaled.jpg](bilder/Impressionen_32-scaled.jpg)

![Impressionen_31-scaled.jpg](bilder/Impressionen_31-scaled.jpg)

![Impressionen_30-scaled.jpg](bilder/Impressionen_30-scaled.jpg)

![Impressionen_29-scaled.jpg](bilder/Impressionen_29-scaled.jpg)

![Impressionen_28-scaled.jpg](bilder/Impressionen_28-scaled.jpg)

![Impressionen_27-scaled.jpg](bilder/Impressionen_27-scaled.jpg)

![Impressionen_26-scaled.jpg](bilder/Impressionen_26-scaled.jpg)

![Impressionen_25-scaled.jpg](bilder/Impressionen_25-scaled.jpg)

![Impressionen_24-scaled.jpg](bilder/Impressionen_24-scaled.jpg)

![Impressionen_23-scaled.jpg](bilder/Impressionen_23-scaled.jpg)

![Impressionen_22-scaled.jpg](bilder/Impressionen_22-scaled.jpg)

![Impressionen_21-scaled.jpg](bilder/Impressionen_21-scaled.jpg)

![Impressionen_20-scaled.jpg](bilder/Impressionen_20-scaled.jpg)

![Impressionen_19-scaled.jpg](bilder/Impressionen_19-scaled.jpg)

![Impressionen_18-scaled.jpg](bilder/Impressionen_18-scaled.jpg)

![Impressionen_17-scaled.jpg](bilder/Impressionen_17-scaled.jpg)

![Impressionen_16-scaled.jpg](bilder/Impressionen_16-scaled.jpg)

![Impressionen_15-scaled.jpg](bilder/Impressionen_15-scaled.jpg)

![Impressionen_14-scaled.jpg](bilder/Impressionen_14-scaled.jpg)

![Impressionen_13-scaled.jpg](bilder/Impressionen_13-scaled.jpg)

![Impressionen_12-scaled.jpg](bilder/Impressionen_12-scaled.jpg)

![Impressionen_11-scaled.jpg](bilder/Impressionen_11-scaled.jpg)

![Impressionen_10-scaled.jpg](bilder/Impressionen_10-scaled.jpg)

![Impressionen_9-scaled.jpg](bilder/Impressionen_9-scaled.jpg)

![Impressionen_8-scaled.jpg](bilder/Impressionen_8-scaled.jpg)

![Impressionen_7-scaled.jpg](bilder/Impressionen_7-scaled.jpg)

![Impressionen_6-scaled.jpg](bilder/Impressionen_6-scaled.jpg)

![Impressionen_5-scaled.jpg](bilder/Impressionen_5-scaled.jpg)

![Impressionen_4-scaled.jpg](bilder/Impressionen_4-scaled.jpg)

![Impressionen_3-scaled.jpg](bilder/Impressionen_3-scaled.jpg)

![Impressionen_2-scaled.jpg](bilder/Impressionen_2-scaled.jpg)

![Impressionen_1-scaled.jpg](bilder/Impressionen_1-scaled.jpg)

![neu_4.jpg](bilder/neu_4.jpg)

![neu_3.jpg](bilder/neu_3.jpg)

![neu_2.jpg](bilder/neu_2.jpg)

![neu_1.jpg](bilder/neu_1.jpg)

![15.jpg](bilder/15.jpg)

![14.jpg](bilder/14.jpg)

![13.jpg](bilder/13.jpg)

![12.jpg](bilder/12.jpg)

![11.jpg](bilder/11.jpg)

![10.jpg](bilder/10.jpg)


---

## Impressum

**URL:** https://anno1905.de/impressum/  
**Seitentitel (title):** Impressum – Anno 1905  
**Meta-Description:** Impressum Angaben gemäß § 5 TMG Restaurant Anno 1905 Inhaber Bernd Munk Holstenplatz 17 22769 Hamburg Kontakt Telefon: 040-4392535 E-Mail: info@anno1905.de Umsatzsteuer-ID Amtsgericht Hamburg Umsatzsteuer-Identifikationsnummer gemäß § 27 a Umsatzsteuergesetz: 02/177/20923 Redaktionell Verantwortlicher Bernd Munk EU-Streitschlichtung Die Europäische Kommission stellt eine Plattform zur Online-Streitbeilegung (OS) bereit: https://ec.europa.eu/consumers/odr/. Unsere E-Mail-Adresse finden Sie oben im Impressum. Verbraucher­streit­beilegung/Universal­schlichtungs­stelle Wir sind nicht bereit oder verpflichtet, an Streitbeilegungsverfahren vor einer Verbraucherschlichtungsstelle teilzunehmen. Haftung für Inhalte Als Diensteanbieter  

### Impressum

### Angaben gemäß § 5 TMG

Restaurant Anno 1905 Inhaber Bernd Munk Holstenplatz 17 22769 Hamburg

### Kontakt

Telefon: 040-4392535 E-Mail: info@anno1905.de

### Umsatzsteuer-ID

Amtsgericht Hamburg Umsatzsteuer-Identifikationsnummer gemäß § 27 a Umsatzsteuergesetz: 02/177/20923

### Redaktionell Verantwortlicher

Bernd Munk

### EU-Streitschlichtung

Die Europäische Kommission stellt eine Plattform zur Online-Streitbeilegung (OS) bereit: https://ec.europa.eu/consumers/odr/ . Unsere E-Mail-Adresse finden Sie oben im Impressum.

### Verbraucher­streit­beilegung/Universal­schlichtungs­stelle

Wir sind nicht bereit oder verpflichtet, an Streitbeilegungsverfahren vor einer Verbraucherschlichtungsstelle teilzunehmen.

#### Haftung für Inhalte

Als Diensteanbieter sind wir gemäß § 7 Abs.1 TMG für eigene Inhalte auf diesen Seiten nach den allgemeinen Gesetzen verantwortlich. Nach §§ 8 bis 10 TMG sind wir als Diensteanbieter jedoch nicht verpflichtet, übermittelte oder gespeicherte fremde Informationen zu überwachen oder nach Umständen zu forschen, die auf eine rechtswidrige Tätigkeit hinweisen.

Verpflichtungen zur Entfernung oder Sperrung der Nutzung von Informationen nach den allgemeinen Gesetzen bleiben hiervon unberührt. Eine diesbezügliche Haftung ist jedoch erst ab dem Zeitpunkt der Kenntnis einer konkreten Rechtsverletzung möglich. Bei Bekanntwerden von entsprechenden Rechtsverletzungen werden wir diese Inhalte umgehend entfernen.

#### Haftung für Links

Unser Angebot enthält Links zu externen Websites Dritter, auf deren Inhalte wir keinen Einfluss haben. Deshalb können wir für diese fremden Inhalte auch keine Gewähr übernehmen. Für die Inhalte der verlinkten Seiten ist stets der jeweilige Anbieter oder Betreiber der Seiten verantwortlich. Die verlinkten Seiten wurden zum Zeitpunkt der Verlinkung auf mögliche Rechtsverstöße überprüft. Rechtswidrige Inhalte waren zum Zeitpunkt der Verlinkung nicht erkennbar.

Eine permanente inhaltliche Kontrolle der verlinkten Seiten ist jedoch ohne konkrete Anhaltspunkte einer Rechtsverletzung nicht zumutbar. Bei Bekanntwerden von Rechtsverletzungen werden wir derartige Links umgehend entfernen.

#### Urheberrecht

Die durch die Seitenbetreiber erstellten Inhalte und Werke auf diesen Seiten unterliegen dem deutschen Urheberrecht. Die Vervielfältigung, Bearbeitung, Verbreitung und jede Art der Verwertung außerhalb der Grenzen des Urheberrechtes bedürfen der schriftlichen Zustimmung des jeweiligen Autors bzw. Erstellers. Downloads und Kopien dieser Seite sind nur für den privaten, nicht kommerziellen Gebrauch gestattet.

Soweit die Inhalte auf dieser Seite nicht vom Betreiber erstellt wurden, werden die Urheberrechte Dritter beachtet. Insbesondere werden Inhalte Dritter als solche gekennzeichnet. Sollten Sie trotzdem auf eine Urheberrechtsverletzung aufmerksam werden, bitten wir um einen entsprechenden Hinweis. Bei Bekanntwerden von Rechtsverletzungen werden wir derartige Inhalte umgehend entfernen.

Quelle: https://www.e-recht24.de/impressum-generator.html


---

## Datenschutzerklärung

**URL:** https://anno1905.de/datenschutzerklaerung/  
**Seitentitel (title):** Datenschutzerklärung – Anno 1905  
**Meta-Description:** Datenschutz­erklärung 1. Datenschutz auf einen Blick Allgemeine Hinweise Die folgenden Hinweise geben einen einfachen Überblick darüber, was mit Ihren personenbezogenen Daten passiert, wenn Sie diese Website besuchen. Personenbezogene Daten sind alle Daten, mit denen Sie persönlich identifiziert werden können. Ausführliche Informationen zum Thema Datenschutz entnehmen Sie unserer unter diesem Text aufgeführten Datenschutzerklärung. Datenerfassung auf dieser Website Wer ist verantwortlich für  

### Datenschutz­erklärung

### 1. Datenschutz auf einen Blick

#### Allgemeine Hinweise

Die folgenden Hinweise geben einen einfachen Überblick darüber, was mit Ihren personenbezogenen Daten passiert, wenn Sie diese Website besuchen. Personenbezogene Daten sind alle Daten, mit denen Sie persönlich identifiziert werden können. Ausführliche Informationen zum Thema Datenschutz entnehmen Sie unserer unter diesem Text aufgeführten Datenschutzerklärung.

#### Datenerfassung auf dieser Website

#### Wer ist verantwortlich für die Datenerfassung auf dieser Website?

Die Datenverarbeitung auf dieser Website erfolgt durch den Websitebetreiber. Dessen Kontaktdaten können Sie dem Abschnitt „Hinweis zur Verantwortlichen Stelle“ in dieser Datenschutzerklärung entnehmen.

#### Wie erfassen wir Ihre Daten?

Ihre Daten werden zum einen dadurch erhoben, dass Sie uns diese mitteilen. Hierbei kann es sich z. B. um Daten handeln, die Sie in ein Kontaktformular eingeben.

Andere Daten werden automatisch oder nach Ihrer Einwilligung beim Besuch der Website durch unsere IT-Systeme erfasst. Das sind vor allem technische Daten (z. B. Internetbrowser, Betriebssystem oder Uhrzeit des Seitenaufrufs). Die Erfassung dieser Daten erfolgt automatisch, sobald Sie diese Website betreten.

#### Wofür nutzen wir Ihre Daten?

Ein Teil der Daten wird erhoben, um eine fehlerfreie Bereitstellung der Website zu gewährleisten. Andere Daten können zur Analyse Ihres Nutzerverhaltens verwendet werden.

#### Welche Rechte haben Sie bezüglich Ihrer Daten?

Sie haben jederzeit das Recht, unentgeltlich Auskunft über Herkunft, Empfänger und Zweck Ihrer gespeicherten personenbezogenen Daten zu erhalten. Sie haben außerdem ein Recht, die Berichtigung oder Löschung dieser Daten zu verlangen. Wenn Sie eine Einwilligung zur Datenverarbeitung erteilt haben, können Sie diese Einwilligung jederzeit für die Zukunft widerrufen. Außerdem haben Sie das Recht, unter bestimmten Umständen die Einschränkung der Verarbeitung Ihrer personenbezogenen Daten zu verlangen. Des Weiteren steht Ihnen ein Beschwerderecht bei der zuständigen Aufsichtsbehörde zu.

Hierzu sowie zu weiteren Fragen zum Thema Datenschutz können Sie sich jederzeit an uns wenden.

### 2. Hosting und Content Delivery Networks (CDN)

#### Strato

Wir hosten unsere Website bei Strato. Anbieter ist die Strato AG, Pascalstraße 10, 10587 Berlin (nachfolgend: „Strato“). Wenn Sie unsere Website besuchen, erfasst Strato verschiedene Logfiles inklusive Ihrer IP-Adressen.

Weitere Informationen entnehmen Sie der Datenschutzerklärung von Strato: https://www.strato.de/datenschutz/ .

Die Verwendung von Strato erfolgt auf Grundlage von Art. 6 Abs. 1 lit. f DSGVO. Wir haben ein berechtigtes Interesse an einer möglichst zuverlässigen Darstellung unserer Website. Sofern eine entsprechende Einwilligung abgefragt wurde, erfolgt die Verarbeitung ausschließlich auf Grundlage von Art. 6 Abs. 1 lit. a DSGVO; die Einwilligung ist jederzeit widerrufbar.

#### Abschluss eines Vertrages über Auftragsverarbeitung

Wir haben einen Vertrag über Auftragsverarbeitung mit Strato geschlossen. Hierbei handelt es sich um einen datenschutzrechtlich vorgeschriebenen Vertrag, der gewährleistet, dass Strato die personenbezogenen Daten unserer Websitebesucher nur nach unseren Weisungen und unter Einhaltung der DSGVO verarbeitet.

### 3. Allgemeine Hinweise und Pflicht­informationen

#### Datenschutz

Die Betreiber dieser Seiten nehmen den Schutz Ihrer persönlichen Daten sehr ernst. Wir behandeln Ihre personenbezogenen Daten vertraulich und entsprechend den gesetzlichen Datenschutzvorschriften sowie dieser Datenschutzerklärung.

Wenn Sie diese Website benutzen, werden verschiedene personenbezogene Daten erhoben. Personenbezogene Daten sind Daten, mit denen Sie persönlich identifiziert werden können. Die vorliegende Datenschutzerklärung erläutert, welche Daten wir erheben und wofür wir sie nutzen. Sie erläutert auch, wie und zu welchem Zweck das geschieht.

Wir weisen darauf hin, dass die Datenübertragung im Internet (z. B. bei der Kommunikation per E-Mail) Sicherheitslücken aufweisen kann. Ein lückenloser Schutz der Daten vor dem Zugriff durch Dritte ist nicht möglich.

#### Hinweis zur verantwortlichen Stelle

Die verantwortliche Stelle für die Datenverarbeitung auf dieser Website ist:

Bernd Munk Inhaber Restaurant Anno 1905 Holstenplatz 17 22769 Hamburg

Telefon: 040-4392535 E-Mail: info@anno1905.de

Verantwortliche Stelle ist die natürliche oder juristische Person, die allein oder gemeinsam mit anderen über die Zwecke und Mittel der Verarbeitung von personenbezogenen Daten (z. B. Namen, E-Mail-Adressen o. Ä.) entscheidet.

#### Speicherdauer

Soweit innerhalb dieser Datenschutzerklärung keine speziellere Speicherdauer genannt wurde, verbleiben Ihre personenbezogenen Daten bei uns, bis der Zweck für die Datenverarbeitung entfällt. Wenn Sie ein berechtigtes Löschersuchen geltend machen oder eine Einwilligung zur Datenverarbeitung widerrufen, werden Ihre Daten gelöscht, sofern wir keine anderen rechtlich zulässigen Gründe für die Speicherung Ihrer personenbezogenen Daten haben (z. B. steuer- oder handelsrechtliche Aufbewahrungsfristen); im letztgenannten Fall erfolgt die Löschung nach Fortfall dieser Gründe.

#### Widerruf Ihrer Einwilligung zur Datenverarbeitung

Viele Datenverarbeitungsvorgänge sind nur mit Ihrer ausdrücklichen Einwilligung möglich. Sie können eine bereits erteilte Einwilligung jederzeit widerrufen. Die Rechtmäßigkeit der bis zum Widerruf erfolgten Datenverarbeitung bleibt vom Widerruf unberührt.

#### Widerspruchsrecht gegen die Datenerhebung in besonderen Fällen sowie gegen Direktwerbung (Art. 21 DSGVO)

WENN DIE DATENVERARBEITUNG AUF GRUNDLAGE VON ART. 6 ABS. 1 LIT. E ODER F DSGVO ERFOLGT, HABEN SIE JEDERZEIT DAS RECHT, AUS GRÜNDEN, DIE SICH AUS IHRER BESONDEREN SITUATION ERGEBEN, GEGEN DIE VERARBEITUNG IHRER PERSONENBEZOGENEN DATEN WIDERSPRUCH EINZULEGEN; DIES GILT AUCH FÜR EIN AUF DIESE BESTIMMUNGEN GESTÜTZTES PROFILING. DIE JEWEILIGE RECHTSGRUNDLAGE, AUF DENEN EINE VERARBEITUNG BERUHT, ENTNEHMEN SIE DIESER DATENSCHUTZERKLÄRUNG. WENN SIE WIDERSPRUCH EINLEGEN, WERDEN WIR IHRE BETROFFENEN PERSONENBEZOGENEN DATEN NICHT MEHR VERARBEITEN, ES SEI DENN, WIR KÖNNEN ZWINGENDE SCHUTZWÜRDIGE GRÜNDE FÜR DIE VERARBEITUNG NACHWEISEN, DIE IHRE INTERESSEN, RECHTE UND FREIHEITEN ÜBERWIEGEN ODER DIE VERARBEITUNG DIENT DER GELTENDMACHUNG, AUSÜBUNG ODER VERTEIDIGUNG VON RECHTSANSPRÜCHEN (WIDERSPRUCH NACH ART. 21 ABS. 1 DSGVO).

WERDEN IHRE PERSONENBEZOGENEN DATEN VERARBEITET, UM DIREKTWERBUNG ZU BETREIBEN, SO HABEN SIE DAS RECHT, JEDERZEIT WIDERSPRUCH GEGEN DIE VERARBEITUNG SIE BETREFFENDER PERSONENBEZOGENER DATEN ZUM ZWECKE DERARTIGER WERBUNG EINZULEGEN; DIES GILT AUCH FÜR DAS PROFILING, SOWEIT ES MIT SOLCHER DIREKTWERBUNG IN VERBINDUNG STEHT. WENN SIE WIDERSPRECHEN, WERDEN IHRE PERSONENBEZOGENEN DATEN ANSCHLIESSEND NICHT MEHR ZUM ZWECKE DER DIREKTWERBUNG VERWENDET (WIDERSPRUCH NACH ART. 21 ABS. 2 DSGVO).

#### Beschwerde­recht bei der zuständigen Aufsichts­behörde

Im Falle von Verstößen gegen die DSGVO steht den Betroffenen ein Beschwerderecht bei einer Aufsichtsbehörde, insbesondere in dem Mitgliedstaat ihres gewöhnlichen Aufenthalts, ihres Arbeitsplatzes oder des Orts des mutmaßlichen Verstoßes zu. Das Beschwerderecht besteht unbeschadet anderweitiger verwaltungsrechtlicher oder gerichtlicher Rechtsbehelfe.

#### Recht auf Daten­übertrag­barkeit

Sie haben das Recht, Daten, die wir auf Grundlage Ihrer Einwilligung oder in Erfüllung eines Vertrags automatisiert verarbeiten, an sich oder an einen Dritten in einem gängigen, maschinenlesbaren Format aushändigen zu lassen. Sofern Sie die direkte Übertragung der Daten an einen anderen Verantwortlichen verlangen, erfolgt dies nur, soweit es technisch machbar ist.

#### SSL- bzw. TLS-Verschlüsselung

Diese Seite nutzt aus Sicherheitsgründen und zum Schutz der Übertragung vertraulicher Inhalte, wie zum Beispiel Bestellungen oder Anfragen, die Sie an uns als Seitenbetreiber senden, eine SSL- bzw. TLS-Verschlüsselung. Eine verschlüsselte Verbindung erkennen Sie daran, dass die Adresszeile des Browsers von „http://“ auf „https://“ wechselt und an dem Schloss-Symbol in Ihrer Browserzeile.

Wenn die SSL- bzw. TLS-Verschlüsselung aktiviert ist, können die Daten, die Sie an uns übermitteln, nicht von Dritten mitgelesen werden.

#### Auskunft, Löschung und Berichtigung

Sie haben im Rahmen der geltenden gesetzlichen Bestimmungen jederzeit das Recht auf unentgeltliche Auskunft über Ihre gespeicherten personenbezogenen Daten, deren Herkunft und Empfänger und den Zweck der Datenverarbeitung und ggf. ein Recht auf Berichtigung oder Löschung dieser Daten. Hierzu sowie zu weiteren Fragen zum Thema personenbezogene Daten können Sie sich jederzeit an uns wenden.

#### Recht auf Einschränkung der Verarbeitung

Sie haben das Recht, die Einschränkung der Verarbeitung Ihrer personenbezogenen Daten zu verlangen. Hierzu können Sie sich jederzeit an uns wenden. Das Recht auf Einschränkung der Verarbeitung besteht in folgenden Fällen:

- Wenn Sie die Richtigkeit Ihrer bei uns gespeicherten personenbezogenen Daten bestreiten, benötigen wir in der Regel Zeit, um dies zu überprüfen. Für die Dauer der Prüfung haben Sie das Recht, die Einschränkung der Verarbeitung Ihrer personenbezogenen Daten zu verlangen.
- Wenn die Verarbeitung Ihrer personenbezogenen Daten unrechtmäßig geschah/geschieht, können Sie statt der Löschung die Einschränkung der Datenverarbeitung verlangen.
- Wenn wir Ihre personenbezogenen Daten nicht mehr benötigen, Sie sie jedoch zur Ausübung, Verteidigung oder Geltendmachung von Rechtsansprüchen benötigen, haben Sie das Recht, statt der Löschung die Einschränkung der Verarbeitung Ihrer personenbezogenen Daten zu verlangen.
- Wenn Sie einen Widerspruch nach Art. 21 Abs. 1 DSGVO eingelegt haben, muss eine Abwägung zwischen Ihren und unseren Interessen vorgenommen werden. Solange noch nicht feststeht, wessen Interessen überwiegen, haben Sie das Recht, die Einschränkung der Verarbeitung Ihrer personenbezogenen Daten zu verlangen.
Wenn Sie die Verarbeitung Ihrer personenbezogenen Daten eingeschränkt haben, dürfen diese Daten – von ihrer Speicherung abgesehen – nur mit Ihrer Einwilligung oder zur Geltendmachung, Ausübung oder Verteidigung von Rechtsansprüchen oder zum Schutz der Rechte einer anderen natürlichen oder juristischen Person oder aus Gründen eines wichtigen öffentlichen Interesses der Europäischen Union oder eines Mitgliedstaats verarbeitet werden.

#### Widerspruch gegen Werbe-E-Mails

Der Nutzung von im Rahmen der Impressumspflicht veröffentlichten Kontaktdaten zur Übersendung von nicht ausdrücklich angeforderter Werbung und Informationsmaterialien wird hiermit widersprochen. Die Betreiber der Seiten behalten sich ausdrücklich rechtliche Schritte im Falle der unverlangten Zusendung von Werbeinformationen, etwa durch Spam-E-Mails, vor.

### 4. Datenerfassung auf dieser Website

#### Server-Log-Dateien

Der Provider der Seiten erhebt und speichert automatisch Informationen in so genannten Server-Log-Dateien, die Ihr Browser automatisch an uns übermittelt. Dies sind:

- Browsertyp und Browserversion
- verwendetes Betriebssystem
- Referrer URL
- Hostname des zugreifenden Rechners
- Uhrzeit der Serveranfrage
- IP-Adresse
Eine Zusammenführung dieser Daten mit anderen Datenquellen wird nicht vorgenommen.

Die Erfassung dieser Daten erfolgt auf Grundlage von Art. 6 Abs. 1 lit. f DSGVO. Der Websitebetreiber hat ein berechtigtes Interesse an der technisch fehlerfreien Darstellung und der Optimierung seiner Website – hierzu müssen die Server-Log-Files erfasst werden.

#### Kontaktformular

Wenn Sie uns per Kontaktformular Anfragen zukommen lassen, werden Ihre Angaben aus dem Anfrageformular inklusive der von Ihnen dort angegebenen Kontaktdaten zwecks Bearbeitung der Anfrage und für den Fall von Anschlussfragen bei uns gespeichert. Diese Daten geben wir nicht ohne Ihre Einwilligung weiter.

Die Verarbeitung dieser Daten erfolgt auf Grundlage von Art. 6 Abs. 1 lit. b DSGVO, sofern Ihre Anfrage mit der Erfüllung eines Vertrags zusammenhängt oder zur Durchführung vorvertraglicher Maßnahmen erforderlich ist. In allen übrigen Fällen beruht die Verarbeitung auf unserem berechtigten Interesse an der effektiven Bearbeitung der an uns gerichteten Anfragen (Art. 6 Abs. 1 lit. f DSGVO) oder auf Ihrer Einwilligung (Art. 6 Abs. 1 lit. a DSGVO) sofern diese abgefragt wurde.

Die von Ihnen im Kontaktformular eingegebenen Daten verbleiben bei uns, bis Sie uns zur Löschung auffordern, Ihre Einwilligung zur Speicherung widerrufen oder der Zweck für die Datenspeicherung entfällt (z. B. nach abgeschlossener Bearbeitung Ihrer Anfrage). Zwingende gesetzliche Bestimmungen – insbesondere Aufbewahrungsfristen – bleiben unberührt.

#### Anfrage per E-Mail, Telefon oder Telefax

Wenn Sie uns per E-Mail, Telefon oder Telefax kontaktieren, wird Ihre Anfrage inklusive aller daraus hervorgehenden personenbezogenen Daten (Name, Anfrage) zum Zwecke der Bearbeitung Ihres Anliegens bei uns gespeichert und verarbeitet. Diese Daten geben wir nicht ohne Ihre Einwilligung weiter.

Die von Ihnen an uns per Kontaktanfragen übersandten Daten verbleiben bei uns, bis Sie uns zur Löschung auffordern, Ihre Einwilligung zur Speicherung widerrufen oder der Zweck für die Datenspeicherung entfällt (z. B. nach abgeschlossener Bearbeitung Ihres Anliegens). Zwingende gesetzliche Bestimmungen – insbesondere gesetzliche Aufbewahrungsfristen – bleiben unberührt.

Quelle: https://www.datenschutzerklaerung.de


---

## Blogbeitrag „Hallo Welt!“ (WordPress-Standardbeitrag)

**URL:** https://anno1905.de/hallo-welt/  
**Seitentitel (title):** Hallo Welt! – Anno 1905  
**Meta-Description:** Willkommen bei WordPress. Dies ist dein erster Beitrag. Bearbeite oder lösche ihn und beginne mit dem Schreiben!  

### Hallo Welt!

Willkommen bei WordPress. Dies ist dein erster Beitrag. Bearbeite oder lösche ihn und beginne mit dem Schreiben!

#### Teilen Sie diesen Artikel!

### Über den Autor: robert.kores

### Ein Kommentar

- Ein WordPress-Kommentator 2. Mai 2021 um 18:37 Uhr - Antworten Hallo, dies ist ein Kommentar. Um mit dem Freischalten, Bearbeiten und Löschen von Kommentaren zu beginnen, besuche bitte die Kommentare-Ansicht im Dashboard. Die Avatare der Kommentatoren kommen von Gravatar .
### Hinterlasse einen Kommentar Antwort abbrechen


---

# Teil C — Wiederkehrende Elemente (auf allen Seiten)

## Modals / Overlays

### Modal: Online Reservierung

> ℹ️ *Eingebettetes iframe:* `//app.resmio.com/anno-1905/widget?source=anno1905.de&resourceGroup=&resourceGroupName=&backgroundColor=%23fff&color=&linkBackgroundColor=&commentsDisabled=&newsletterSubscribe=&facebookLogin=&newsletterSignup=&name=&email=&phone=&comment=&nextAvailability=&fontSize=`

!!! Wichtig für unsere Musicalgäste !!!

Aufgrund des großen Andrangs vor dem Musical bitten wir Sie, bis spätestens 2 Stunden vor Veranstalltungsbeginn zu reservieren. Vielen Dank!

Betriebsferien

An Heiligabend, 1. Weihnachtstag, Silvester und Neujahr haben wir leider geschlossen. Für diese Zeit können wir daher keine Reservierungen entgegennehmen.

Betriebsferien vom 13.07. bis zum 28.07.2026

Vielen Dank für Ihr Verständnis!

Öffnungszeiten:


| Montag und Dienstag | geschlossen |
|---|---|
| Mittwoch bis Sonntag | ab 17:00 Uhr |

### Modal: Unsere Öffnungszeiten


| Montag und Dienstag | geschlossen |
|---|---|
| Mittwoch bis Sonntag | ab 17:00 Uhr |

### Modal: Our opening hours


| Monday and Tuesday | closed |
|---|---|
| Wednesday to Sunday | from 17:00 |

### Modal: Online reservation

> ℹ️ *Eingebettetes iframe:* `//app.resmio.com/anno-1905/widget?source=anno1905.de&resourceGroup=&resourceGroupName=&backgroundColor=%23fff&color=&linkBackgroundColor=&commentsDisabled=&newsletterSubscribe=&facebookLogin=&newsletterSignup=&name=&email=&phone=&comment=&nextAvailability=&fontSize=`

Note to our dear theater guests

Due to the heavy rush before the musical, we ask that you make reservations not later than 2 hours before the start of the event. Thank you!

Business holidays

Unfortunately closed on Christmas Eve, Christmas Day, New Year’s Eve and New Year’s Day. For this time, we can therefore not take reservations. Thank you for your understanding!

Opening hours:


| Monday and Tuesday | closed |
|---|---|
| Wednesday to Sunday | from 17:00 |

## Kontaktformular (Contact Form 7, Startseite DE + EN)

Felder: Nachname (`nachname`) · Vorname (`vorname`) · E-Mail (`your-email`) · Betreff (`your-subject`) · Nachricht (`your-message`) · Datenschutz-Checkbox (`accept-this`) · Captcha-Feld (`captcha-118`) · Absenden-Button „Senden“ / „Send“.

## Footer

- Copyright-Zeile: „© Copyright 2021 · Impressum · Datenschutzerklärung · All Rights Reserved · Powered by kores-it-solutions“
- Social-Icons: Facebook (`facebook.com/anno1905hamburg`), Instagram (`instagram.com/anno1905_hamburg`)
- Die Reservierungs- und Öffnungszeiten-Modals liegen technisch im Footer-Bereich jeder Seite.

---

# Teil D — Bildinventar (110 Dateien, Originalauflösung)

| Kategorie | Anzahl |
|---|---|
| Sonstige | 18 |
| Impressionen-Galerie | 82 |
| Karten-Titelbilder | 3 |
| Logo/Branding | 3 |
| Geschichte | 2 |
| Startseite/Header | 2 |

Vollständige Liste (auch als `bilder_inventar.csv`):

| Datei | Maße (px) | Größe | Alt-Text | Verwendet auf |
|---|---|---|---|---|
| `10.jpg` | 439×439 | 279 kB | — | Impressionen, Impressions (EN) |
| `11.jpg` | 439×439 | 309 kB | — | Impressionen, Impressions (EN) |
| `12.jpg` | 480×315 | 143 kB | — | Impressionen, Impressions (EN) |
| `13.jpg` | 480×308 | 135 kB | — | Impressionen, Impressions (EN) |
| `14.jpg` | 360×261 | 77 kB | — | Impressionen, Impressions (EN) |
| `15.jpg` | 480×313 | 159 kB | — | Impressionen, Impressions (EN) |
| `1814748127.png` | 84×28 | 1 kB | — | Gutscheine |
| `1926893323.png` | 84×28 | 1 kB | — | Vouchers (EN) |
| `2134963421.png` | 84×28 | 1 kB | — | Startseite |
| `4218508784.png` | 84×28 | 1 kB | — | Home (EN) |
| `christmas-party.png` | 320×99 | 9 kB | — | Celebrations (EN) |
| `feierlichkeiten.jpg` | 1249×677 | 665 kB | — | Feierlichkeiten, Impressionen, Impressum, Speisekarte, Celebrations (EN), Impressions (EN), Menu (EN) |
| `group-celebrations.png` | 381×100 | 10 kB | — | Celebrations (EN) |
| `gutscheine-scaled.jpg` | 2560×1557 | 555 kB | — | Datenschutz, Gutscheine, Vouchers (EN) |
| `neu_1.jpg` | 480×320 | 72 kB | — | Impressionen, Impressions (EN) |
| `neu_2.jpg` | 480×320 | 63 kB | — | Impressionen, Impressions (EN) |
| `neu_3.jpg` | 480×717 | 106 kB | — | Impressionen, Impressions (EN) |
| `neu_4.jpg` | 480×321 | 56 kB | — | Impressionen, Impressions (EN) |
| `Impressionen_1-scaled.jpg` | 2560×1707 | 336 kB | — | Startseite, Impressionen, Home (EN), Impressions (EN) |
| `Impressionen_1.jpg` | 5760×3840 | 425 kB | — | Startseite, Impressionen, Home (EN), Impressions (EN) |
| `Impressionen_10-scaled.jpg` | 2560×1707 | 306 kB | — | Impressionen, Impressions (EN) |
| `Impressionen_10.jpg` | 5760×3840 | 360 kB | — | Impressionen, Impressions (EN) |
| `Impressionen_11-scaled.jpg` | 2560×1707 | 322 kB | — | Startseite, Impressionen, Home (EN), Impressions (EN) |
| `Impressionen_11.jpg` | 5760×3840 | 384 kB | — | Startseite, Impressionen, Home (EN), Impressions (EN) |
| `Impressionen_12-scaled.jpg` | 2560×1707 | 312 kB | — | Impressionen, Impressions (EN) |
| `Impressionen_12.jpg` | 5760×3840 | 376 kB | — | Impressionen, Impressions (EN) |
| `Impressionen_13-scaled.jpg` | 2560×1707 | 250 kB | — | Startseite, Impressionen, Home (EN), Impressions (EN) |
| `Impressionen_13.jpg` | 5760×3840 | 304 kB | — | Startseite, Impressionen, Home (EN), Impressions (EN) |
| `Impressionen_14-scaled.jpg` | 1707×2560 | 297 kB | — | Impressionen, Impressions (EN) |
| `Impressionen_14.jpg` | 3840×5760 | 353 kB | — | Impressionen, Impressions (EN) |
| `Impressionen_15-scaled.jpg` | 1707×2560 | 268 kB | — | Startseite, Impressionen, Home (EN), Impressions (EN) |
| `Impressionen_15.jpg` | 3840×5760 | 304 kB | — | Startseite, Impressionen, Home (EN), Impressions (EN) |
| `Impressionen_16-scaled.jpg` | 2560×1707 | 345 kB | — | Impressionen, Impressions (EN) |
| `Impressionen_16.jpg` | 5760×3840 | 406 kB | — | Impressionen, Impressions (EN) |
| `Impressionen_17-scaled.jpg` | 2560×1707 | 331 kB | — | Impressionen, Impressions (EN) |
| `Impressionen_17.jpg` | 5760×3840 | 386 kB | — | Impressionen, Impressions (EN) |
| `Impressionen_18-scaled.jpg` | 2560×1707 | 301 kB | — | Impressionen, Impressions (EN) |
| `Impressionen_18.jpg` | 5760×3840 | 364 kB | — | Impressionen, Impressions (EN) |
| `Impressionen_19-scaled.jpg` | 2560×1707 | 440 kB | — | Impressionen, Impressions (EN) |
| `Impressionen_19.jpg` | 5202×3468 | 492 kB | — | Impressionen, Impressions (EN) |
| `Impressionen_2-scaled.jpg` | 2560×1707 | 359 kB | — | Impressionen, Impressions (EN) |
| `Impressionen_2.jpg` | 5760×3840 | 429 kB | — | Impressionen, Impressions (EN) |
| `Impressionen_20-scaled.jpg` | 2560×1707 | 395 kB | — | Impressionen, Impressions (EN) |
| `Impressionen_20.jpg` | 5760×3840 | 515 kB | — | Impressionen, Impressions (EN) |
| `Impressionen_21-scaled.jpg` | 1707×2560 | 384 kB | — | Impressionen, Impressions (EN) |
| `Impressionen_21.jpg` | 3840×5760 | 587 kB | — | Impressionen, Impressions (EN) |
| `Impressionen_22-scaled.jpg` | 2560×1707 | 386 kB | — | Impressionen, Impressions (EN) |
| `Impressionen_22.jpg` | 5760×3840 | 543 kB | — | Impressionen, Impressions (EN) |
| `Impressionen_23-scaled.jpg` | 2560×1567 | 781 kB | — | Impressionen, Impressions (EN) |
| `Impressionen_23.jpg` | 4314×2640 | 775 kB | — | Impressionen, Impressions (EN) |
| `Impressionen_24-scaled.jpg` | 2560×1629 | 664 kB | — | Impressionen, Impressions (EN) |
| `Impressionen_24.jpg` | 4150×2640 | 587 kB | — | Impressionen, Impressions (EN) |
| `Impressionen_25-scaled.jpg` | 2560×1557 | 598 kB | — | Impressionen, Impressions (EN) |
| `Impressionen_25.jpg` | 4342×2640 | 574 kB | — | Impressionen, Impressions (EN) |
| `Impressionen_26-scaled.jpg` | 2560×1707 | 308 kB | — | Impressionen, Impressions (EN) |
| `Impressionen_26.jpg` | 3960×2640 | 234 kB | — | Impressionen, Impressions (EN) |
| `Impressionen_27-scaled.jpg` | 2560×1707 | 683 kB | — | Impressionen, Impressions (EN) |
| `Impressionen_27.jpg` | 3960×2640 | 548 kB | — | Impressionen, Impressions (EN) |
| `Impressionen_28-scaled.jpg` | 2560×1707 | 545 kB | — | Impressionen, Impressions (EN) |
| `Impressionen_28.jpg` | 3960×2640 | 417 kB | — | Impressionen, Impressions (EN) |
| `Impressionen_29-scaled.jpg` | 2560×1707 | 556 kB | — | Impressionen, Impressions (EN) |
| `Impressionen_29.jpg` | 3960×2640 | 440 kB | — | Impressionen, Impressions (EN) |
| `Impressionen_3-scaled.jpg` | 2560×1707 | 362 kB | — | Impressionen, Impressions (EN) |
| `Impressionen_3.jpg` | 5760×3840 | 430 kB | — | Impressionen, Impressions (EN) |
| `Impressionen_30-scaled.jpg` | 2560×1707 | 354 kB | — | Impressionen, Impressions (EN) |
| `Impressionen_30.jpg` | 3960×2640 | 270 kB | — | Impressionen, Impressions (EN) |
| `Impressionen_31-scaled.jpg` | 1707×2560 | 292 kB | — | Startseite, Impressionen, Home (EN), Impressions (EN) |
| `Impressionen_31.jpg` | 2640×3960 | 218 kB | — | Startseite, Impressionen, Home (EN), Impressions (EN) |
| `Impressionen_32-scaled.jpg` | 2560×1707 | 537 kB | — | Impressionen, Impressions (EN) |
| `Impressionen_32.jpg` | 3960×2640 | 405 kB | — | Impressionen, Impressions (EN) |
| `Impressionen_33-scaled.jpg` | 2560×1707 | 689 kB | — | Impressionen, Impressions (EN) |
| `Impressionen_33.jpg` | 3960×2640 | 566 kB | — | Impressionen, Impressions (EN) |
| `Impressionen_34-scaled.jpg` | 2560×1707 | 593 kB | — | Impressionen, Impressions (EN) |
| `Impressionen_34.jpg` | 3960×2640 | 452 kB | — | Impressionen, Impressions (EN) |
| `Impressionen_35-scaled.jpg` | 2560×1707 | 996 kB | — | Impressionen, Impressions (EN) |
| `Impressionen_35.jpg` | 3960×2640 | 904 kB | — | Impressionen, Impressions (EN) |
| `Impressionen_36-scaled.jpg` | 2560×1707 | 504 kB | — | Impressionen, Impressions (EN) |
| `Impressionen_36.jpg` | 3960×2640 | 386 kB | — | Impressionen, Impressions (EN) |
| `Impressionen_37-scaled.jpg` | 2560×1707 | 757 kB | — | Impressionen, Impressions (EN) |
| `Impressionen_37.jpg` | 3960×2640 | 624 kB | — | Impressionen, Impressions (EN) |
| `Impressionen_38-scaled.jpg` | 2560×1707 | 389 kB | — | Impressionen, Impressions (EN) |
| `Impressionen_38.jpg` | 3960×2640 | 281 kB | — | Impressionen, Impressions (EN) |
| `Impressionen_39-scaled.jpg` | 2560×1538 | 691 kB | — | Impressionen, Impressions (EN) |
| `Impressionen_39.jpg` | 4393×2640 | 680 kB | — | Impressionen, Impressions (EN) |
| `Impressionen_4-scaled.jpg` | 2560×1707 | 314 kB | — | Impressionen, Impressions (EN) |
| `Impressionen_4.jpg` | 5760×3840 | 373 kB | — | Impressionen, Impressions (EN) |
| `Impressionen_40-scaled.jpg` | 1707×2560 | 515 kB | — | Startseite, Impressionen, Home (EN), Impressions (EN) |
| `Impressionen_40.jpg` | 2640×3960 | 403 kB | — | Startseite, Impressionen, Home (EN), Impressions (EN) |
| `Impressionen_41-scaled.jpg` | 1707×2560 | 518 kB | — | Startseite, Impressionen, Home (EN), Impressions (EN) |
| `Impressionen_41.jpg` | 2640×3960 | 382 kB | — | Startseite, Impressionen, Home (EN), Impressions (EN) |
| `Impressionen_5-scaled.jpg` | 2560×1707 | 315 kB | — | Impressionen, Impressions (EN) |
| `Impressionen_5.jpg` | 5760×3840 | 417 kB | — | Impressionen, Impressions (EN) |
| `Impressionen_6-scaled.jpg` | 2560×1707 | 425 kB | — | Impressionen, Impressions (EN) |
| `Impressionen_6.jpg` | 5760×3840 | 558 kB | — | Impressionen, Impressions (EN) |
| `Impressionen_7-scaled.jpg` | 2560×1707 | 431 kB | — | Startseite, Impressionen, Home (EN), Impressions (EN) |
| `Impressionen_7.jpg` | 5760×3840 | 543 kB | — | Startseite, Impressionen, Home (EN), Impressions (EN) |
| `Impressionen_8-scaled.jpg` | 2560×1707 | 343 kB | — | Impressionen, Impressions (EN) |
| `Impressionen_8.jpg` | 5760×3840 | 420 kB | — | Impressionen, Impressions (EN) |
| `Impressionen_9-scaled.jpg` | 2560×1707 | 376 kB | — | Impressionen, Impressions (EN) |
| `Impressionen_9.jpg` | 5760×3840 | 462 kB | — | Impressionen, Impressions (EN) |
| `Saisonkarte-1.jpg` | 1280×1811 | 254 kB | — | Home (EN) |
| `Saisonkarte.jpg` | 1280×1811 | 254 kB | — | Startseite |
| `Speisekarte.jpg` | 1280×1811 | 234 kB | — | Startseite, Home (EN) |
| `cropped-logo_favicon.jpg` | 512×512 | 18 kB | — | Datenschutz, Feierlichkeiten, Gutscheine, Startseite, Impressionen, Impressum, Speisekarte, Celebrations (EN), Home (EN), Impressions (EN), Menu (EN), Vouchers (EN), Blogpost |
| `logo_200.png` | 200×61 | 17 kB | og:image | Datenschutz, Feierlichkeiten, Gutscheine, Startseite, Impressionen, Impressum, Speisekarte, Celebrations (EN), Home (EN), Impressions (EN), Menu (EN), Vouchers (EN), Blogpost |
| `logo_200_weiss.png` | 200×61 | 13 kB | — | Datenschutz, Feierlichkeiten, Gutscheine, Startseite, Impressionen, Impressum, Speisekarte, Celebrations (EN), Home (EN), Impressions (EN), Menu (EN), Vouchers (EN), Blogpost |
| `geschichte1.png` | 235×260 | 115 kB | — | Startseite, Home (EN) |
| `geschichte2.png` | 235×250 | 113 kB | — | Startseite, Home (EN) |
| `header-scaled.jpg` | 2560×1539 | 569 kB | — | Startseite, Home (EN) |
| `home1.jpg` | 2000×1224 | 282 kB | — | Startseite, Home (EN) |

> Hinweis: `Saisonkarte.jpg` und `Saisonkarte-1.jpg` sind byte-identisch (DE- und EN-Seite referenzieren zwei Kopien derselben Datei).

---

# Teil E — Befunde & Auffälligkeiten (relevant für den Relaunch)

> **Korrekturhinweis (11.08.2026):** Eine frühere Fassung dieses Abschnitts
> behauptete, die Weihnachtsmenüs seien auf der Live-Seite nicht lesbar. **Das war
> falsch.** Die Menütexte stehen vollständig in aufklappbaren Feldern
> (`fusion-toggle`) und öffnen auf Klick. `buffet1.png`/`buffet2.png` sind lediglich
> zwei schmückende Bilder auf der **englischen** Seite. Die Punkte unten sind
> gegen Quelltext und Live-Seite nachgeprüft.

1. **Weihnachtsangebote — inhaltlich fehlerhaft (nachgeprüft):**
   - Auf `/feierlichkeiten/` steht **„Weihnachts Menü 1(ab 35 Personen): Vier Gänge“ zweimal** untereinander, mit identischem Inhalt (Ziegenkäse / Pastinakensuppe / Hirschgulasch / Bratapfel).
   - Ein **zweites Menü fehlt auf der deutschen Seite komplett** — die englische Fassung führt es (`Christmas menu 2`).
   - **Widersprüchliche Mindestpersonenzahlen** zwischen den Sprachfassungen: DE durchgängig „ab 35 Personen“; EN „from 20 persons“ (Menü) bzw. „from 30 people“ / „from 35 people“ (Buffets). Eine Anfrage für 25 Personen wird also je nach Sprachfassung abgelehnt oder angenommen.
   - `buffet1.png` und `buffet2.png` liefern 404 — betrifft nur zwei dekorative Bilder auf `/en/celebrations/`; der Text darunter steht.
   - Alle 5 Presse-PDFs unter `/downloads/` (Hamburger_Labskaus.pdf, Essen_und_Trinken_2009/2010/2012.pdf, natuerlich_hamburg_herbst_2009.pdf) — die Pressestimmen-Links auf der Startseite laufen ins Leere.
2. **Doppelte Inhaltsblöcke:** Start-/Home-Seite enthalten „Unsere Geschichte“ und „Pressestimmen“ doppelt (getrennte Desktop-/Mobil-Blöcke im Avada-Builder) — mit Abweichung: der 3Sat-Eintrag („Deutschland von A bis Z mit Katrin Bauerfeind“, 28.11.2009) steht nur in einer der beiden Varianten. Im Dossier sind die Blöcke zusammengeführt.
3. **WordPress-Restbestand:** Der Standardbeitrag „Hallo Welt!“ (inkl. Beispielkommentar, Autor `robert.kores`) ist öffentlich erreichbar und in der Sitemap gelistet.
4. **Uneinheitliche Telefonnummer-Schreibweisen:** `tel:0404392535` (Navigation), „040-4392535“ (Impressum), „040 / 4392535“ (Gutscheine).
5. **Navigation EN:** „Press“ und „contact“ verlinken auf `anno1905.de/home-english/…` (ohne `/en/`) — funktioniert nur dank 301-Redirect.
6. **Inhalte mit Verfallsdatum:** Betriebsferien „13.07.–28.07.2026“ und der Musical-Hinweis stehen fest im Reservierungs-Modal; beim Relaunch als pflegbare Elemente vorsehen.
7. **Gutschein-Bestellung:** Der Text beschreibt einen Bestellprozess per Vorkasse, auf der Seite selbst ist aber kein Formular/Shop eingebunden — nur der Telefonhinweis.
8. **Speisekarte nur als HTML-Tabellen** (keine PDF-Karte verlinkt); Saisonkarte auf Start als Foto (`Speisekarte.jpg`, `Saisonkarte.jpg`) eingebunden.
9. **Datenschutzerklärung** stammt aus dem e-recht24-Generator (Quellvermerk am Ende des Impressums); Kontaktformular mit Captcha und Datenschutz-Checkbox vorhanden.
10. **Widersprüchliche Postleitzahl:** Die Kopfzeile jeder Seite nennt „Holstenplatz 17 in **22765** Hamburg“, der Impressumstext „**22769** Hamburg“. Eine der beiden Angaben ist falsch — im Impressum ist das ein rechtlicher Mangel, und uneinheitliche Adressdaten schaden der Auffindbarkeit bei Google. (Google Maps führt das Haus unter 22769.)
11. **Tippfehler in der Navigation:** Der Menüpunkt heißt auf allen deutschen Seiten „Öff**u**ngszeiten“ statt „Öffnungszeiten“ (3 Vorkommen je Seite).

**Geprüft und *nicht* zu beanstanden:** Der Kurzlink `goo.gl/N3wBxb` zum
Morgenpost-Artikel funktioniert weiterhin (302 auf mopo.de) — anders als bei
den fünf PDF-Dateien liegt hier kein Fehler vor.
