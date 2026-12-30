---
title: Dokumentation til Graf- og talværksted
---

# Dokumentation til Graf- og talværksted

[Åbn Graf- og talværksted](index.html)

Hele appen er én fil, `index.html`, som åbnes i en browser og virker offline. Intet bliver sendt til en server.

## Sådan bruges den
1. Tryk på "Indsæt fra regneark", og sæt cellerne ind med overskrifter. Du kan også åbne en CSV-fil eller skrive tallene i arket under grafikken.
2. Skriv overskrift, hvad tallene viser, og kilde.
3. Vælg kurve, søjler eller tabel i hver fane.
4. Vælg "Kopiér embed-kode", eller gem som SVG, PNG, PDF eller HTML. "Gem projekt" gemmer en fil, der kan åbnes igen.

Det seneste arbejde bliver gemt i browseren på den computer, du bruger.

## Tallene
- Tidspunkterne kan stå i første kolonne eller i øverste række. Appen finder selv ud af det.
- Den kender år, kvartaler (`2024K1`, `1. kvartal 2024`), måneder (`2024M01`, `jan. 2024`) og datoer (`31-12-2024`). Afstanden på aksen passer med tiden.
- Kan ét tidspunkt ikke læses, bliver de alle behandlet som tekst med lige stor afstand.
- Skriv `1.204` og `12,5`. Tomme felter, `-` og `..` betyder, at tallet ikke er oplyst. Kurven får et hul og bliver ikke tegnet hen over det.
- Appen gætter ikke. Kan et tal ikke læses, får du besked. Ved indsættelse vises det også, om punktum er læst som tusindtal eller decimaltegn.
- Titler og noter fra Statistikbankens udtræk springes over.
- Enheder læses med, fx `16.144 kr.`, `+7,3 %` og `168 dage`. En kolonne kan kun have én enhed.
- Der er plads til 30 navne og 400 tidspunkter.

## Datasæt uden tid
Rækkerne kan også være fx byer, skoler eller partier, og kolonnerne kan have hver sin enhed:

| Postnummer & by | Gns. m²-pris | Ændring | Handler | Gns. liggetid |
|---|---|---|---|---|
| 4690 Haslev | 15.841 kr. | +11,4 % | 72 | 104 dage |

- **Tabellen** viser alle kolonner med enheder. På telefoner bliver hver række til en lille liste, hvis der ikke er plads.
- **Søjlerne** viser én kolonne ad gangen, når enhederne er forskellige. Vælg den under "Grafen viser". Kroner og procent kommer aldrig på samme akse.
- Vælg rækkefølge, vis kun de første 5, 10, 15 eller 20, og fremhæv rækker under "Fremhæv rækker".
- Vil du vise flere kolonner som grafer, så tilføj en fane til hver med "Søjler med de samme tal".
- Kolonner med tekst kan ikke læses endnu. Kun første kolonne må være tekst.

## Vis tallene som
| Valg | Betydning |
|---|---|
| Tallene, som de er | De rå tal |
| Indeks | Det valgte tidspunkt er 100. Godt til at sammenligne dyre og billige kommuner |
| Ændring i procent siden | Ændringen fra det valgte tidspunkt |
| Ændring i procent fra tidspunktet før | Fx fra år til år |

Omregningen fremgår altid af linjen over grafikken. Står der `%` eller `procent` i "Enhed efter tallet", bliver ændringer vist i procentpoint.

## Kurve
Aksen begynder ved 0, medmindre du vælger "Tilpasset tallene". Så skriver grafikken selv, at aksen ikke begynder ved 0. Under "Markeringer på kurven" kan du sætte en streg ved ét tidspunkt eller skravere en periode.

Tryk på ☆ for at fremhæve et navn. De andre bliver grå. Er der flere end seks navne, står de grå kun som "de øvrige".

## Søjler
| Valg | Betydning |
|---|---|
| Grupperet | Alle navne side om side ved hvert tidspunkt |
| Hver for sig | Hvert navn i sit eget felt med samme skala |
| Stablet | Hele søjlen er summen. Kun når tallene kan lægges sammen |
| Stablet til 100 procent | Hvert navns andel |
| Stablet i grupper | Flere stablede søjler ved hvert tidspunkt. Skriv ved navnene, hvilken søjle de ligger i |

Alle kan være stående eller liggende. Liggende er bedst til lange navne. Søjler begynder altid ved 0. Er der ikke plads til det valgte, viser appen den nærmeste løsning og skriver hvorfor over grafikken.

Mangler der et tal i en stabel, står der `?` i stedet for summen, og andelene bliver ikke regnet ud. Andelene er afrundet, så de kan give 99 eller 101 procent. Er et stykke for lille til sit tal, bliver tallet ikke skrevet, og det fremgår over grafikken.

## Tabel
Rækkerne kan være navnene eller tidspunkterne. Med navnene som rækker kan du vælge kolonner, rækkefølge, ændring og minikurver. Minikurverne har hver sin skala og viser kun formen. Er der ikke plads, forsvinder de midterste kolonner først. Første og sidste tidspunkt bliver altid. Med tidspunkterne som rækker vises de seneste 40.

## Faner
Faneblade over grafikken er dem, læseren kan skifte imellem. En ny grafik begynder med "Graf" og "Tabel".

- **De samme tal:** fanen bruger de samme tal, navne og farver. Retter du et tal, bliver det rettet i begge.
- **Egne tal** eller **uafhængig kopi:** fanen har sine egne tal.
- Dobbeltklik på navnet for at omdøbe. ⋯ kan flytte, skjule og slette fanen og vælge, hvilken læseren ser først.
- Overskriften kan være fælles, egen på hver fane eller begge dele.
- En fane uden tal kommer ikke med ud. Er der kun én fane, er fanelinjen væk.

Vil du kun have én grafik med tabellen nedenunder, så slet den anden fane, og sæt flueben ved "Vis også tabellen under grafen".

"Test embed-kode" viser nøjagtig den kode, læseren får. SVG og PNG er den aktuelle fane. PDF kan have alle faner som hver sin side, og HTML er den samlede grafik.

## Embed-koder
| Type | Brug |
|---|---|
| Iframe | Standard. Uden scripts. Under 600 pixel vises den smalle udgave |
| HTML og SVG uden iframe | CMS'et skal tillade SVG, `<style>` og radiofelter |
| Ren SVG | Kun den aktuelle fane, uden mobiludgave |

## Begrænsninger
- Uden scripts kan læseren ikke trykke tal frem på kurven på en telefon. Med mus vises tallet, når man holder den over et punkt. Skriv de vigtigste tal i overskriften, eller tag tabellen med.
- Tabellen er tegnet som SVG og kan ikke kopieres som en rigtig tabel til et regneark.
- Excel-filer kan ikke åbnes direkte. Kopiér cellerne, eller gem som CSV.
- PDF bruger standardskriften Helvetica uden at indlejre den.

## Ret i koden
`VERSION`, `KREDIT`, `FONT` og grænserne står øverst i scriptet, farverne i `FARVER` og målene i `FORM`.

## Test
`python3 tests/test.py` kræver Python-pakken `playwright` og Chrome.
