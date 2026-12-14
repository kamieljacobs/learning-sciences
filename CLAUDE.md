# Learning sciences · werkafspraken voor Claude

Persoonlijke studiesite van Kamiel Jacobs: een theoretisch kader op promotieniveau, in podcasts, over onderzoek uit de learning sciences (eerst: Inge Molenaar, Martine Baars, Carolien Knoop-van Campen, Tamara van Woezik, Radboud Universiteit). Live via GitHub Pages: https://kamieljacobs.github.io/learning-sciences/

## Wetenschappelijke werkwijze (afgesproken tegen verzinnen; niet onderhandelbaar)
1. **Alleen bronnen die in de sessie zelf in een database gevonden zijn** (OpenAlex `api.openalex.org`, Europe PMC `www.ebi.ac.uk`), met DOI of link. Nooit uit het hoofd citeren, nooit een referentie aanvullen uit geheugen.
2. **Leesniveau per bron vastleggen** in `bronnen/handmatig.json`: `volledige tekst`, `abstract` of `alleen titel`. Een bewering mag nooit meer zeggen dan het leesniveau toelaat (geen methodedetails uit een abstract verzinnen).
3. **Abstracts exact ophalen met code** (`scripts/haal_openalex.py`, abstract reconstrueren uit `abstract_inverted_index`). Parafrases van een leestool (WebFetch) zijn tweedehands: gebruik ze alleen voor volledige teksten die niet anders te krijgen zijn, en controleer cijfers en auteurs tegen OpenAlex. Auteurslijsten en jaartallen altijd uit de data.
4. **Elke inhoudelijke bewering in een script koppelen aan een concrete studie** in de kop van `script.md`, met vindplaats (pagina/sectie/tabel) waar bekend.
5. **Bron en eigen interpretatie gescheiden.** Koppelingen met andere theorieën (bijv. zelfdeterminatietheorie, Bandura) of met Kamiels onderzoeksidee worden in de gesproken tekst hardop als interpretatie benoemd.
6. **Correlatie is geen oorzaak**; geen generalisatie buiten de steekproef (basisschool ≠ voortgezet onderwijs, medische opleiding ≠ vo).
7. **"Weet ik niet" / "ontbreekt"** in plaats van gaten vullen. Niets schatten; omrekeningen expliciet markeren; rekenen met code.
8. **Controle vóór de audio:** een aparte agent (die de scripts niet schreef) legt elke bewering naast de exacte abstracts en bronnotities. Pas na verwerking van die controle inspreken. Draai ook `python3 scripts/controle.py`.
9. **Steekproeven met Kamiel:** resultaten in de kolom `steekproef` van het register (datum, uitkomst). Kamiel wil de werkwijze periodiek samen evalueren op negatieve bijwerkingen.
10. **Auteursrecht:** de repo is openbaar. Geen letterlijke abstracts, artikelteksten of pdf's in de repo; alleen metadata, links en eigen samenvattingen. Ruwe OpenAlex-JSON en pdf's buiten de repo bewaren.
11. **Updates aan Kamiel:** meld tussendoor als een bron alleen als abstract beschikbaar is terwijl de inhoud meer detail vraagt, zodat hij kan kiezen voor een andere route (pdf uploaden, auteur mailen).

## Bronnenregister
- `python3 scripts/haal_openalex.py <map buiten repo>` haalt alle werken van de onderzoekers op.
- `python3 scripts/maak_register.py <die map>` bouwt `bronnen/register.csv` en `.json` (getoond op `bronnen.html`).
- Tags: `impact` (objectief: citaties per jaar sinds verschijnen; ≥40 zeer-hoog, ≥15 hoog, ≥5 middel, anders laag), `relevantie` (kern/nuttig/rand; status `voorstel Claude`, `voorstel (automatisch, ongelezen)` of `vastgesteld` door Kamiel), `thema`, `leesniveau`, `gebruikt_in`, `steekproef`.

## Podcasts
Zelfde aanpak als de biologiesite en studie-kamiel: stem Remko (`vjeU1L5RIGPyrwuboFwz`), eleven_v4, één take per segment, **geen intro- of overgangsmuziek** (Kamiel, 9 dec 2026). Huberman-achtig niveau voor een volwassen, academische luisteraar; elk nieuw begrip direct anders herhaald, dan een denkvraag met `[STILTE 3]`/`[STILTE 4]`.
1. `podcasts/<reeks>/<aflevering>/script.md` → `python3 scripts/maak_segmenten.py <map>`
2. Inspreken (ruwe takes buiten de repo als `<segment-id>.mp3`) → `python3 scripts/bouw.py <map> <takes>`
3. Aflevering in `podcasts/afleveringen.json` via `python3 scripts/voeg_toe.py …`; nieuwe reeks ook in `podcasts/reeksen.json`. Daarna `python3 scripts/maak_index.py` (bouwt de startpagina per reeks; nooit `index.html` met de hand bewerken). Onderwerpen en volgorde: `podcasts/onderwerpen.md`.
Uitspraak: nieuwe risicowoorden op `podcasts/<reeks>/uitspraak.md` (batch-test later); vaste regels in `scripts/uitspraak.json` + EXTRA in `maak_segmenten.py`. Zoek IPA op voordat je stem-invoer schrijft.

## Infographics = studiekaarten (Kamiel, 14 dec 2026)
Per aflevering een **studiekaart van 2 A4-pagina's** (`infographics/<id>.html`, stijl `stijl.css` + `studiekaart.css`, lettertypen lokaal in `infographics/fonts/`, OFL) plus pdf in `infographics/pdf/`. Model: `nieuws2.html`.
- Pagina 1, het mechanisme: kernzin; oorzaak-gevolgschema met genummerde pijlen en legenda (doorgetrokken = gevonden, meestal samenhang; gestreept = voorgesteld mechanisme; rode streep = remt; "schematisch"); per pijl uitleg met tag `gevonden`/`mechanisme` en vindplaats.
- Pagina 2, plaats in het kader: kernbegrippen; wortels (tijdlijn uit de referentielijst van het hoofdartikel, alleen zoals het hoofdartikel ze beschrijft, "niet zelf gelezen"); bewijstabel per schakel (soort bewijs, bij wie, let op; "ontbreekt" waar onbekend); verbanden met andere afleveringen/theorieën in het oranje interpretatiekader; toets jezelf met korte antwoorden; bronnenvoet met DOI en leesniveau.
- Alleen beweringen uit het gecontroleerde script of uit bronnen op het vermelde leesniveau. Pdf: `python3 scripts/render_infographic.py <abs pad html> <png> <pdf>` (elke `.pagina` mag niet overlopen). Altijd een aparte controle-agent vóór publicatie. Link in `podcasts/afleveringen.json` (veld `infographic`).