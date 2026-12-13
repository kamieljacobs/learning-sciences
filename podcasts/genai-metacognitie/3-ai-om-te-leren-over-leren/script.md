# Learning sciences · reeks Generatieve AI en metacognitie · aflevering 3: AI om te leren over leren · script v1 (13 dec 2026)

Thema: AI die zelfregulatie zichtbaar maakt en ondersteunt (FLoRA, Lighthouse, betrouwbare GenAI-scaffolds), en de taakverdeling tussen leraar en AI (automation-augmentation paradox, TAICo, review, ethiek). Lang en diep (± 18 min).

Stem: Remko (`vjeU1L5RIGPyrwuboFwz`), eleven_v4, één take per segment. Geen muziek.

Beweringen en bronnen:
- S2 van der Graaf, van der West, de Mooij & Molenaar 2026, Onderzoek van Onderwijs, doi 10.66802/yj6dpx47 — VOLLEDIGE TEKST via leestool (sectie 4 ontbrak), p. 36-40.
- S3 Li, Fan, …, Molenaar, Bannert & Gašević 2025, Journal of Learning Analytics, doi 10.18608/jla.2025.8349 — ABSTRACT.
- S4 Li, Li, Yan, …, Molenaar, Gašević & Fan 2025, Computers & Education, doi 10.1016/j.compedu.2025.105527 — ABSTRACT (via arXiv 2507.07362).
- S5 Qian, Liu, Li, Raković, …, Molenaar, …, Gašević 2025, Computers & Education, doi 10.1016/j.compedu.2025.105448 — ABSTRACT.
- S8 Horvers, Molenaar, Snoeijen, … & Sleegers 2026, Behaviour & Information Technology, doi 10.1080/0144929x.2026.2740744 — ABSTRACT.
- S9 Falhs, Rummel, Kramer, Molenaar, Topali & Ley 2026, TAICo D1.1, doi 10.5281/zenodo.18846361 — ABSTRACT.
- S10 Topali, Haelermans, Molenaar & Segers 2025, British Educational Research Journal, doi 10.1002/berj.4200 — ABSTRACT.
- S11 Dekker, Agarwal, Bredeweg, Molenaar & van de Poel 2026, AI and Ethics, doi 10.1007/s43681-026-01035-0 — ABSTRACT.
- Koppelingen met SYNC (S1), met reeks 1 en met Kamiels onderzoek: interpretatie van Claude, hardop zo benoemd.

---

## 0 · Opening (± 1 min)

Als we over AI in het onderwijs praten, gaat het meestal over twee dingen. Leren mét AI, AI als hulpmiddel. En leren óver AI, AI als onderwerp. Onderzoekers van de Radboud Universiteit en NOLAI, met Van der Graaf en Molenaar, wijzen in een Nederlands artikel op een derde invalshoek: AI om te leren over leren. Kan AI je leerproces zichtbaar maken, zodat je beter leert sturen?

In deze laatste aflevering van de reeks drie stappen. Eén: FLoRA en het Lighthouse-project, AI die zelfregulatie meet en terugkoppelt. Twee: hoe je voorkomt dat AI-ondersteuning zelf onzin verkoopt. Drie: hoe leraar en AI het werk verdelen, en wat dat betekent voor onderzoek in de klas. Eerlijk vooraf: het Lighthouse-artikel heb ik grotendeels gelezen, via een leestool waarbij één sectie ontbrak; van alle andere bronnen in deze aflevering alleen de samenvatting.

## 1 · Leerprocessen zichtbaar maken (± 6 min)

Deel één. Leerprocessen zichtbaar maken.

De theoretische basis is het model van zelfregulerend leren van Winne en Hadwin, uit het jaar 1998. Het kent vier fasen: de taak definiëren, doelen stellen en plannen, de taak uitvoeren terwijl je monitort, en evalueren en reflecteren. Lerenden schakelen daar flexibel tussen. Het probleem, schrijven Van der Graaf en collega's: vragenlijsten, zelfrapportage en observatie hebben beperkingen om dat proces te meten.

Hier komt FLoRA in beeld, een systeem van een groep met onder anderen Li, Fan, Bannert, Molenaar en Gašević. Volgens de samenvatting in het Journal of Learning Analytics bestaat het uit drie onderdelen. Eén: instrumenten die onopvallend fijnmazige, in de tijd geordende sporen verzamelen van wat een lerende doet. Zulke gegevens heten tracedata. Anders gezegd: een logboek van wat iemand doet, met tijdstempels. Twee: een zogenoemde trace parser, die met technieken uit learning analytics, waaronder process mining, die sporen vertaalt naar zelfregulerende processen. Drie: een module die op basis van die analyse adaptieve, gepersonaliseerde ondersteuning geeft.

Een nieuwere versie, beschreven in Computers and Education, voegt generatieve AI toe: samen schrijven met AI, chatbots met meerdere agents, en uitgebreide logging. De auteurs plaatsen het onder de noemer hybride mens-AI-gereguleerd leren: de AI geeft tijdige, gerichte steun, terwijl de lerende de regie over beslissingen en reflectie houdt. Volgens hun samenvatting ondersteunen verschillende studies de effectiviteit, maar details staan er niet in, dus daar kan ik niets over zeggen.

Het Lighthouse-project gaat een stap verder. FLoRA ondersteunt tijdens het schrijven. Lighthouse brengt het hele leerproces in beeld in een dashboard voor de student, om op terug te kijken en volgende opdrachten anders aan te pakken. De taak in het project: een essay schrijven over de rol van AI in het onderwijs, na het lezen van een aantal teksten. Het systeem labelt tijdens het schrijven muis- en toetsenbordgedrag als cognitieve of metacognitieve processen.

Hoe goed denk je dat zo'n algoritme de denkstappen herkent die studenten hardop beschrijven?

[STILTE 4]

Volgens het artikel ruim de helft. Mijn kanttekening: het betekent ook dat een flink deel van de denkstappen niet wordt herkend. Als je zo'n dashboard gebruikt, kijk je naar een schatting, niet naar het leerproces zelf.

Het project gebruikte ontwerpgericht onderzoek: ontwerpen, uitproberen en verbeteren. Er waren zeven pilots bij vijf hogescholen en universiteiten, met in totaal 433 studenten in 26 groepen, in bachelor- en masteropleidingen. Dus hoger onderwijs, geen voortgezet onderwijs.

De resultaten zijn kwalitatief. Studenten konden het dashboard gebruiken. Ze herkenden patronen, bijvoorbeeld veel tijd aan oriënteren en weinig aan evalueren, en maakten bewustere keuzes voor volgende opdrachten. Docenten gebruikten de gegevens om gesprekken met studenten te verdiepen. Effectmetingen of een controlegroep zijn er niet.

Interessant zijn de aandachtspunten. Privacy en dataveiligheid. Een niet-oordelende aanpak: het dashboard geeft inzicht, geen beoordeling, terwijl studenten juist vroegen of hun leerproces wel goed was. Het proces telt meer dan het eindproduct, ook als generatieve AI is gebruikt. En docenten hebben zowel technologische kennis als didactische integratie nodig. De auteurs noemen een vervolgproject in havo en vwo, over schrijfvaardigheid met een dashboard.

Nu een interpretatie van mij. In SYNC-termen is zo'n dashboard een vorm van terugleggen op macroniveau: het maakt metacognitie zichtbaar en bespreekbaar, in plaats van haar over te nemen. Maar het spanningsveld uit de vorige aflevering blijft: een dashboard dat zegt wat goed is, wordt zelf weer een autoriteit waaraan je je oordeel kunt uitbesteden.

Kort gezegd: AI kan zelfregulatie gedeeltelijk zichtbaar maken; het Lighthouse-project laat zien dat studenten en docenten daar iets mee kunnen, maar in dit artikel zijn geen effecten gemeten.

## 2 · Betrouwbare AI-steun (± 3 min)

Deel twee. Betrouwbare AI-steun.

Als generatieve AI gepersonaliseerde aanwijzingen voor zelfregulatie gaat schrijven, is er een voor de hand liggend risico: het model hallucineert. Qian en collega's, onder wie Molenaar en Gašević, onderzochten twee manieren om zulke aanwijzingen te controleren voordat een student ze ziet.

De eerste aanpak beoordeelt betrouwbaarheid: richt de aanwijzing zich echt op het juiste zelfregulerende proces? Daarvoor bouwden ze een systeem met meerdere AI-agents. De tweede beoordeelt kwaliteit: hoe behulpzaam is de aanwijzing? Daarvoor gebruikten ze een techniek die LLM-as-a-Judge heet. Anders gezegd: een taalmodel als beoordelaar van een ander taalmodel.

Volgens de samenvatting was de betrouwbaarheidsaanpak zeer effectief, beter dan systemen met één agent en dan klassieke machine-learningmethoden, met bijna perfecte overeenstemming met menselijke experts. Beide aanpakken kunnen worden ingezet om hallucinaties te verminderen. Maar de auteurs signaleren ook vertekeningen in het oordeel van het taalmodel als beoordelaar.

Wat is het risico als je een taalmodel laat beoordelen of een ander taalmodel goed werk levert?

[STILTE 3]

Nu een interpretatie van mij. Dan verplaats je het probleem van vertrouwen naar een volgende laag. Het is hetzelfde patroon als metacognitief uitbesteden, maar dan op systeemniveau: de evaluatie wordt aan een machine gegeven. De studie laat zien dat het technisch kan werken, en tegelijk dat je die beoordelaar zelf ook moet controleren.

Kort gezegd: AI-steun kan vooraf door andere AI worden gecontroleerd op hallucinaties, maar die controleur heeft zijn eigen vertekeningen.

## 3 · Leraar en AI: wie doet wat? (± 6 min)

Deel drie. Leraar en AI: wie doet wat?

In de eerste reeks hoorde je Molenaars indeling in vervanging, aanvulling en versterking. In een artikel uit het jaar 2026 werken Horvers, Molenaar en collega's met een verwante, maar andere indeling. Dat ik dit als aanscherping zie, is mijn interpretatie. Ze verzetten zich tegen het idee dat automatisering en augmentatie, versterking, twee gescheiden processen zijn. In plaats daarvan gebruiken ze de automation-augmentation paradox: automatisering en versterking gebeuren tegelijk en sturen samen hoe taken worden verdeeld. Anders gezegd: dezelfde AI kan een deeltaak overnemen en tegelijk een andere taak van de leraar versterken.

Ze bekeken vier praktijkcases en beschreven taakveranderingen als vervanging, aanvulling en transformatie. Vervanging zagen ze vooral bij afgebakende analytische deeltaken. Aanvulling ontstond als leraren de output van de AI interpreteerden, controleerden en in de klas omzetten. En transformatie zagen ze vooral in de fases van plannen en reflecteren.

In welke fase van het lesgeven verwacht je dat de rol van de leraar het sterkst verandert?

[STILTE 4]

Volgens hun samenvatting was transformatie in die vier cases het duidelijkst in plannen en reflecteren. En hun conclusie: AI kan taken herverdelen zonder het pedagogisch oordeel van leraren te verdringen.

Hoe maak je zo'n verdeling zichtbaar? Het project TAICo, waarin Molenaar samenwerkt met onder anderen Rummel en Ley, ontwikkelt een model van complementariteit tussen leraar en AI. De kernstelling uit hun eerste rapport: complementariteit wordt pas waarneembaar als je het werk van de leraar fijnmazig genoeg beschrijft. Welke acties zitten er in een pedagogische taak, wie voert ze uit, hoe stroomt informatie tussen leraar en AI, en welke vaardigheden en kennis zijn daarvoor nodig?

Hoe staat het onderzoek in echte klassen ervoor? Topali, Haelermans, Molenaar en Segers deden een systematische literatuurstudie naar AI in het primair en voortgezet onderwijs in authentieke settings. Ze vonden 28 artikelen. Het meeste onderzoek kwam uit China en de Verenigde Staten en ging vooral over het primair onderwijs. De helft van de artikelen miste een stevige pedagogische basis en een beschrijving van de concrete lescontext. En de meeste studies keken naar leeruitkomsten, zonder te onderzoeken wat leraren nodig hebben en ervaren. Hun aanbevelingen: AI afstemmen op de lokale context, ontwerpen vanuit leertheorieën, evenveel aandacht voor de autonomie van de leraar, en systematisch meten van blijvende effecten, cognitief, relationeel en affectief, niet alleen leerresultaten.

Tot slot de ethiek. Dekker, Molenaar en collega's legden procedures voor verantwoorde experimenten met AI in het onderwijs voor aan 21 leden van Nederlandse ethische commissies, in twee rondes. Vier elementen: geleidelijk opschalen, bijwerkingen monitoren, proportionele stopregels, en belanghebbenden raadplegen, met eisen die afhangen van de mate van automatisering en menselijk toezicht. Er was sterke overeenstemming dat AI-experimenten eigen procedures nodig hebben. Na de tweede ronde was iedereen het eens over de duidelijkheid en bruikbaarheid. En de commissieleden vonden dat gewone ethische commissies de meeste gevallen zelf aankunnen.

Nu een interpretatie van mij. Voor een promotieonderzoek in de klas zijn deze twee laatste studies praktisch goud. De review laat zien welk gat er ligt: weinig onderzoek met een stevige pedagogische basis en met aandacht voor de leraar. En de procedures van Dekker geven een kader voor je ethiekaanvraag, waarin de mate van menselijk toezicht meeweegt; een leraar die AI voordoet, houdt veel toezicht.

Kort gezegd: automatisering en versterking gebeuren tegelijk; complementariteit wordt zichtbaar op het niveau van acties binnen taken; en onderzoek in echte klassen mist nog vaak een pedagogische basis en aandacht voor de leraar.

## 4 · Synthese van de reeks (± 2 min)

Deel vier. Een synthese van de reeks. Alles in dit deel is mijn interpretatie.

Drie lijnen komen samen. Uit het SYNC-model: het gevaar is niet dat leerlingen werk uitbesteden, maar dat ze de regie over hun denken uitbesteden; het tegengif is terugleggen, op micro-, meso- en macroniveau. Uit FLoRA en Lighthouse: AI kan het leerproces zichtbaar maken, maar alleen gedeeltelijk, en elke weergave kan zelf een autoriteit worden. Uit het werk over taakverdeling: de interessante veranderingen zitten in hoe leraren AI-output interpreteren, controleren en omzetten.

Jouw onderzoeksidee zit op het snijpunt. Een leraar die hardop laat zien hoe hij beslist wat hij uitbesteedt, hoe hij een AI-antwoord controleert, en waar hij tegenspraak zoekt, doet in feite onloading voor, met de vier tegenstrategieën uit het SYNC-model als inhoud. De vraag is of leerlingen dat overnemen, en of het ze uit de automatische piloot houdt. Het SYNC-artikel zegt zelf dat het weinig aandacht besteedt aan gebruik via de leraar; zo'n studie zou precies daarop aansluiten.

## 5 · Afsluiting (± 1 min)

Drie dingen om te onthouden. Eén: AI om te leren over leren is een derde invalshoek naast leren mét en óver AI; in het Lighthouse-project met 433 studenten konden studenten en docenten ermee werken, maar dit artikel mat geen effecten. Twee: generatieve AI-steun kan door andere AI worden gecontroleerd, maar ook die controleur heeft vertekeningen. Drie: automatisering en versterking gebeuren tegelijk; transformatie was in vier cases het duidelijkst in plannen en reflecteren.

Leg nu in één zin hardop uit waarom een dashboard dat zelfregulatie zichtbaar maakt toch kan leiden tot metacognitief uitbesteden.
