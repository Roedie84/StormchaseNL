# Changelog

Alle noemenswaardige wijzigingen aan dit project staan hier.

Het formaat volgt [Keep a Changelog](https://keepachangelog.com/nl/1.1.0/),
en het project gebruikt [semantische versienummers](https://semver.org/lang/nl/).

## [0.66.0] — 2026-12-10

### Gewijzigd

- **Geen waarschuwingen meer voor hoog water en overstroming.** Ruud 10-12: "Hoogwater meldingen uit, slaat nergens op". Rijkswaterstaat geeft via MeteoAlarm waarschuwingen voor hoog water in de rivieren en overstroming van uiterwaarden (typecodes 7 en 12, of de termen "coastal event" en "flooding"). Die zeggen niets over het weer op je plek en tellen niet meer mee voor het waarschuwingsniveau, de lijst of de meldingen. Regen met wateroverlast (type 13) blijft wel meetellen.

## [0.65.0] — 2026-12-10

### Opgelost

- **Soort waarschuwing bij een kale MeteoAlarm-code.** Ruud 10-12: "Code geel maar voor wat?" De tablet toonde "Code geel voor awareness_type=07,awareness_level=2.0". Waarschuwingen van Rijkswaterstaat komen via MeteoAlarm zonder tekst, alleen met de typecode. Die codes worden nu vertaald: 1 wind, 2 sneeuw en ijzel, 3 onweer, 4 mist, 5 hoge temperaturen, 6 lage temperaturen, 7 hoog water, 8 bosbrand, 9 lawines, 10 regen, 12 overstroming, 13 regen en wateroverlast. Een onbekende code blijft staan zoals hij binnenkomt.

## [0.64.0] — 2026-11-23

### Opgelost

- **Mistmelding alleen als een meting het bevestigt.** Ruud 23-11 17:24: "Mist melding terwijl er geen mist is?" De melding "Dichte mist op je locatie" kwam uit de weercode van het rekenmodel (45/48), terwijl het station 87 % luchtvochtigheid, een dauwpunt van −1,4 °C bij 0,4 °C en ruim 80 km zicht gaf. Nu vraagt de melding de stationsmeting (hooguit 90 minuten oud) om bevestiging: zicht onder 1 km, of een luchtvochtigheid van 95 % of meer met het dauwpunt binnen 1 graad van de temperatuur. Zonder (verse) meting of zonder bevestiging komt er geen mistmelding. Zeer plaatselijke mist die het station niet ziet, wordt dus niet meer gemeld.

### Ongewijzigd

- Sneeuw, ijzel, hitte en vorst, en de officiële waarschuwingen (code geel en hoger, ook voor mist).

## [0.63.0] — 2026-11-16

### Toegevoegd

- **Regenbeeld thuis.** Ruud 16-11: "Kunnen we het opsplitsen? Tablet geeft voor thuis locatie? Meldingen op iPhone voor actuele locatie?" Met de locatie op de telefoon (op het werk, 12,9 km van huis) toonde het tablet thuis de regen van het werk. Nieuwe sensor *Regenbeeld thuis* (`rain_summary_home`): hetzelfde regenbeeld in één zin, maar altijd voor de thuislocatie. Attributen: `locatie` (thuis of actieve locatie), bron, regent nu, begint/stopt over, intensiteit en piek.
- Staat de actieve locatie binnen 1 km van thuis, dan neemt *Regenbeeld thuis* de hoofdverwachting over en wordt er niets extra opgehaald. Anders haalt hij elke vijf minuten zelf de verwachting voor thuis op (KNMI, anders Buienradar, anders Open-Meteo).

### Ongewijzigd

- Alle andere regensensoren, *Regen verwacht* en de meldingen volgen de actieve locatie. De verwachting voor thuis stuurt geen meldingen, telt niet mee in de bronstatistiek en legt geen voorspellingen vast; de geleerde bijstelling van de start neemt hij over.

## [0.62.0] — 2026-11-10

### Opgelost

- **Landelijke waarschuwingen komen nu door.** Ruud 10-11 06:53: "Het KNMI geeft momenteel code geel, ik zie dat niet terug op dashboard tablet". Code geel (dichte mist, 09-11 23:30 tot 10-11 12:00) gold voor "Nederland met uitzondering van Zeeland, Waddeneilanden, IJsselmeergebied en Waddenzeegebied en delen van: Limburg". De KNMI-app gaf voor de regio Gelderland niets en het niveau per uur "geen"; het gebiedsfilter zocht een provincienaam die er niet in staat. Een waarschuwing voor "Nederland" of "Nederland met uitzondering van …" (ook in het Engels: "The Netherlands except …") geldt nu voor jouw gebied, tenzij dat bij de uitzonderingen staat; "delen van" een gebied telt niet als uitzondering.
- **MeteoAlarm vult het KNMI aan.** Meldt het KNMI voor je regio niets, dan kijkt Stormchase ook bij MeteoAlarm; landelijke of op jouw gebied gerichte waarschuwingen tellen dan mee, en het niveau per uur wordt aangevuld (attribuut `aanvulling: meteoalarm`).
- **MeteoAlarm via de JSON-API.** De oude Atom-feed (meteoalarm-legacy-atom) is sinds 09-11 19:35 leeg; Stormchase leest nu eerst `api/v1/warnings/feeds-<land>` en valt alleen terug op de Atom-feed als dat niet lukt. Het niveau komt uit het awareness_level van MeteoAlarm zelf; groen, verlopen, ingetrokken en "all clear" tellen niet.
- **Kleur van MeteoAlarm-waarschuwingen.** De CAP-ernst stond een kleur te hoog: Minor (groen) telde als geel, Moderate (geel) als oranje. Nu Moderate = geel, Severe = oranje, Extreme = rood; Minor is geen waarschuwing.

## [0.61.3] — 2026-11-04

### Opgelost

- **Inslagringen tonen geen 0 meer als Blitzortung eruit ligt (L-SC-031).** Op 03-11 was de bliksemteller 251 van de 271 min sinds 19:15 onbeschikbaar en stonden de ringen op 0/0/0: "geen inslagen" was niet te onderscheiden van "geen meting". De ringsensoren staan nu op onbekend zolang de teller onbeschikbaar is en er geen inslagmarkers zijn. De waarschuwingslogica leest de ringen als voorheen; niveau, chase-potentie en meldingen veranderen niet.

## [0.61.2] — 2026-11-03

### Opgelost

- **Bronstatus ziet Blitzortung.** De bronstatus zei "alles in orde" en de ringen 0/0/0 terwijl de bliksemteller onbeschikbaar was; "geen inslagen" was niet te onderscheiden van "geen meting". Blitzortung staat nu als bron in de bronstatus, gemeten aan de bliksemteller (of anders de afstandssensor). Onbeschikbaar of niet gevonden telt als fout; na ongeveer een minuut staat er "blitzortung hapert". "unknown" (na een herstart tot de eerste inslag) telt niet als fout. Een gelijke uitkomst telt hooguit eens per minuut mee in de dagtellers.

## [0.61.1] — 2026-11-03

### Opgelost

- **Regenuitkomst telt niet meer op een andere plek (L-SC-030).** Een regenvoorspelling onthoudt nu de plek waarvoor hij gemaakt is. Ligt de locatie bij afronding meer dan 5 km verder, dan vervalt de voorspelling zonder uitkomst. Op 02-11 werd "over 57 min" uit Eibergen afgerekend op een bui 13 km westwaarts (−31,7 min); zo'n uitkomst stuurde via de regencorrectie ongemerkt de getoonde start bij. De plek staat niet in de diagnostiek. Voorspellingen van vóór deze versie lopen gewoon af.

## [0.61.0] — 2026-11-02

### Gewijzigd

- **Windstoten: geen bijsturing meer na een modelsprong (L-SC-028).** De uurbijsturing (0.59.0) telt de helft van de laatste fout (gemeten min verwachting op het meetmoment) absoluut bij de verwachting. Na een locatiewissel of een sprong in het model klopt die fout niet meer: op 01-11 11:45 ging het model bij de wissel 17,6 → 4,7 km/u en gaf de fout van de oude plek (−6,4) een verwachting van **0,3 km/u** (gemeten daarna 7,8). Wijkt de modelwaarde van nu meer dan 40 % (en minstens 3 km/u) af van die van het meetmoment, dan vervalt de bijsturing tot de volgende stationsmeting; dan geldt model × factor (hier 3,4 km/u). Ook voor de komende uren. Nieuw attribuut `bijsturing_vervallen` ("modelsprong") op de windstoten. Relatief toepassen (fout/verwacht × nieuwe verwachting) gaf in dit geval 2,5 km/u en is daarom niet gekozen. Factor, leren en de windmelding (hoogste van verwachting en stationsmeting) zijn ongewijzigd.
- **Motregen van het nabije station telt als "regent nu" (L-SC-029).** Op 01-11 mat Hupsel (3,4 km) ~130 min motregen (0,01-0,51 mm/u, weercode 51/57) terwijl de nowcast 0,0 gaf en het regenbeeld "Droog, komende 2 uur geen regen" zei: lage motregen valt onder de radarbundel. Meet een station binnen 10 km (meting hooguit 30 min oud) neerslag vanaf de regendrempel of een motregen-/regencode (50-67) terwijl de radar droog zegt, dan: `regent` aan (dus *Regen verwacht* aan), regenbeeld "Lichte motregen (station Hupsel), radar droog", en in de regenvalidatie geboekt als regen (`regen_bron: station`). De bui die de radar ziet aankomen blijft staan (`begint_over` en de melding "regen komt eraan" ongewijzigd) en verschijnt als volgende bui. Nieuwe attributen `regen_bron` (radar/station) en `station_regen` op *Regen verwacht*; de KNMI-meting geeft nu ook `neerslag_station` en `neerslag_station_afstand_km`. Radarregen, drempels en meldgedrag daarvan zijn ongewijzigd.

## [0.60.3] — 2026-10-31

### Opgelost

- **KNMI-waarschuwing: eindtijd niet meer een uur te laat (L-SC-027).** `tot` kreeg een uur extra bovenop het laatste uur met het waarschuwingsniveau. In de KNMI-uurverwachting is dat laatste uur zelf het eindtijdstip uit de tekst: op 30-10 "mist 06:00 tot 10:00" stond `tot` op 11:00 (laatste geel-uur 10:00); zo ook op 23-10 en 29-10 (n=4). Nu is `tot` het laatste uur op of boven het niveau. Alleen de getoonde eindtijd (attribuut, meldtekst en weerbericht): het niveau per uur, de drempels en de meldmomenten zijn ongewijzigd.

## [0.60.2] — 2026-10-29

### Opgelost

- **Bronstatus: MeteoAlarm "hapert" niet meer zolang het KNMI werkt (L-SC-026).** In Nederland wordt MeteoAlarm alleen gevraagd als de KNMI-waarschuwingen falen. Op 29-10 faalde het KNMI om 11:32 één keer (DNS-storing), MeteoAlarm kreeg een time-out, en daarna werkte het KNMI weer: de bronstatus bleef op "meteoalarm hapert" staan tot de volgende KNMI-storing. MeteoAlarm telt nu, net als Buienradar en Bright Sky (0.58.4), als reservebron: "reserve (niet nodig)" zolang de hoofdbron na zijn laatste poging slaagt; faalt hij als hij wél gevraagd wordt, dan weer "hapert". Buiten Nederland is MeteoAlarm de gewone bron en blijft de beoordeling zoals voorheen.
- **Lege foutmelding bij een time-out.** Een time-out heeft geen tekst; `laatste_fout` toonde dan "". Nu de soort fout (`TimeoutError`).
- Alleen rapportage: ophalen, terugval, waarschuwingen en meldingen zijn ongewijzigd.

## [0.60.1] — 2026-10-28

### Opgelost

- **Regencorrectie zichtbaar op *Regen begint over* (L-SC-025).** De attributen uit 0.56.0 (`zonder_correctie`, `gecorrigeerd`, `correctie_vorm`, `verschuiving_min`/`verhouding`, `uitkomsten`, `afwijking_min`, `uitleg`) hingen aan het verkeerde sensortype en verschenen nooit; of de bijstelling van de regenstart actief is en waarom niet, was alleen in de diagnostiek te zien. Ze staan nu op *Regen begint over*, naast de verwachting. Alleen weergave: de bijstelling zelf, de verwachting, drempels en meldingen zijn ongewijzigd.

## [0.60.0] — 2026-10-26

### Gewijzigd

- **Waarschuwingsniveau geel alleen nog bij echte nabijheid (L-SC-024).** "Nadert" tilde het niveau naar geel, ook bij een bui ver weg: op 25-10 stond het 11 minuten op geel bij een bui op 91 km met een aankomst over 6,6 uur. Nadert telt nu alleen nog als de bui binnen de meldafstand zit of de verwachte aankomst binnen 120 minuten ligt. Inslagen binnen 25 km geven zoals voorheen geel; hogere niveaus uit officiele waarschuwingen zijn ongewijzigd. Dezelfde regel geldt voor *Waarschuwing actief*, de verwachting ("Onweer in de buurt (gemeten)") en de briefing. `binary_sensor.stormchase_onweer_nadert` zelf is ongewijzigd.
- **Windstoten tijdens een front: de verhouding van dat front (L-SC-022).** Tijdens een front bleef de algemene geleerde factor gelden en liep de verwachting 4 dagen op rij achter bij op- en aflopende wind (tot ±6 km/u). Nu telt tijdens een front (laatste stationspaar in front of naloop) de mediane verhouding gemeten/model sinds het begin van dat front, zodra er minstens 4 frontparen zijn (~40 min); grenzen 0,5-1,3. De uurbijsturing (0.59.0) en de komende uren rekenen met die factor. Te weinig frontparen, of nog geen geleerde factor: het gedrag van 0.59.x. De geleerde factor zelf (`correctiefactor`, `factor_bron`) en het leren zijn ongewijzigd; nieuwe attributen `factor_front`, `paren_lopend_front` en `factor_toegepast`.

## [0.59.4] — 2026-10-26

### Opgelost

- **Geen vals "nadert" of "trekt snel weg" meer door GPS-ruis van de eigen locatie (L-SC-023).** Kwam er een nieuwe inslag verder weg bij, dan kreeg het naderingspunt de licht verschoven afstand van de dichtstbijzijnde inslag (de tracker verschuift 0,2-0,4 km). Die ruis gaf een helling: op 25-10 bij een inslag op 29 km die al een uur stillag "trekt snel weg" (−6,2 km/u, 14:36) en "nadert" met waarschuwingsniveau geel (15:04-15:14, aankomst 762-1593 min). Een verschil onder de verplaatsingsgrens (0,5 km) telt nu met de vorige afstand; echte nadering telt mee zodra ze samen die grens haalt. Replay 25-10: snelheid |v| ≤ 1 km/u (was +2,3/−6,2). Drempels en meldregels zijn ongewijzigd.

## [0.59.3] — 2026-10-25

### Opgelost

- **Windstoten: de correctie valt ook NA een lang front niet meer weg (L-SC-021).** 0.59.2 hield de factor alleen vast zolang het laatste stationspaar in een front lag. Na het front van 24-10 (einde ~12:53) bevatte het 24-uursvenster nog 126 front- en naloopparen en maar 2,7 uur rustig; de factor verviel en het kale model stond er tot 18:43 naast: per stationsmeting +6,6 km/u (12:53-15:34, n=16) en +17,3 km/u (15:44-18:34, n=18). Nu telt de factor uit de rustige paren van 72 uur zolang het 24-uursvenster front- of naloopparen bevat, tot er weer zes uur rustig in ligt (`factor_bron` "72 uur (front)"). Replay met de tijdvakfactor: −3,4 km/u, MAE 3,6. Een meetgat zonder front blijft het kale model geven; drempels, meldregels en de bijsturing van 0.59.0 zijn ongewijzigd.
- **Radar-vooruitblik na een herstart zonder kijker (L-SC-020).** Na een herstart bouwt de vooruitblik bewust niets zolang niemand kijkt, maar de status bleef "wacht op radarbeeld" terwijl er wel een radarronde was. Nu "nog niet gebouwd (geen kijker)", of "wordt gebouwd" als er net een kijker is. Zonder radarronde blijft "wacht op radarbeeld". Bouwen en de kijkerregel zijn ongewijzigd.

## [0.59.2] — 2026-10-24

### Opgelost

- **Windstoten: de correctie valt tijdens een lang front niet meer weg.** Na een front van ~18 uur (23/24-10) had het 24-uursvenster om 03:24 geen zes uur rustige stationsparen meer; de factor (0,70) verviel en *Windstoten* sprong van 43 naar het kale model 64 km/u, bij 35 km/u gemeten. Een front leert de factor niet (0.52.0) en mag hem dus ook niet laten verdwijnen: is er nu een front (laatste paar in front of naloop) en heeft het 24-uursvenster te weinig, dan telt de factor uit de rustige paren van de laatste 72 uur, met dezelfde eisen (minstens zes paren over zes uur, grenzen 0,5-1,3). `factor_bron` is dan "72 uur (front)". Bij een nieuwe installatie (geen 72 uur) en buiten een front blijft het zoals het was. Drempels, de windmelding zelf en de windvooruitblik zijn ongewijzigd; de windmelding krijgt alleen weer de bijgestelde waarde.
- **Radar-vooruitblik: status en referentietijd horen bij het getoonde beeld (L-SC-018).** Zonder kijker wordt er bewust geen nieuwe GIF gebouwd, maar `referentietijd` kwam van de nieuwste radarronde en de status bleef "actueel" (23-10: beeld van 15:50, chip "Referentie 19:35"). Nu is `referentietijd` die van het gebouwde beeld, `referentie_beschikbaar` de nieuwste ronde, en de status "verouderd (geen kijker)" of "wordt bijgewerkt" zolang die twee verschillen. Bouwen, ophalen en de kijkerregel zijn ongewijzigd.

## [0.59.1] — 2026-10-23

### Opgelost

- **Geen "Timeout waiting for strategy element ll-strategy-dashboard-stormchase" meer bij een trage verbinding.** De frontend wacht maar een paar seconden tot de strategie geregistreerd is; het grote script (~112 KB, kaarten plus strategie) haalde dat via Nabu Casa, mobiel of vlak na een herstart niet altijd. De strategieklassen staan nu ook in een klein, los bestand `www/stormchase-dashboard.js` (~7 KB) dat alleen config-objecten teruggeeft (kaarttypes als tekst, geen afhankelijkheid van de kaarten) en de strategie direct registreert. `stormchase-strategy.js` houdt de kaarten; het strategieblok daarin blijft als identieke terugval voor wie alleen dat bestand als bron heeft. De registreer-guard zorgt dat elk element maar een keer gedefinieerd wordt. De strategie blijft dynamisch (kaarten op de actieve locatie, Alle waarden volgt de entiteiten); de gegenereerde config is identiek aan 0.59.0.
- Beide bestanden worden geserveerd (static path met cache-headers) en als Lovelace-bron vastgelegd (`?v=<versie>&t=<starttijd>`), het kleine eerst, plus via `add_extra_js_url`. Per bestand blijft precies een bron over: dubbele worden verwijderd, en verweesde bronnen onder `/stormchase/` die bij geen bestand meer horen ook. Bij een herlaad zonder herstart worden oude `add_extra_js_url`-adressen eerst weggehaald, en het nieuwe pad wordt alsnog geregistreerd als het oude er al stond.

## [0.59.0] — 2026-10-23

### Toegevoegd

- **Windstootverwachting bijgestuurd met de fout van het laatste uur (L-SC-017).** De leerronde liet zien dat de bijgestelde verwachting ~een half uur achterloopt op de meting: te hoog als de wind afneemt, te laag als hij toeneemt. Nu: fout = laatste stationsmeting min de bijgestelde verwachting van dat moment (modelwaarde x factor); de helft daarvan gaat bij de komende stoten, begrensd op +-15 km/u en lineair aflopend naar 0 over drie uur. Geen verse meting (ouder dan een uur): geen bijsturing. Zolang er nog geen factor is blijft het kale model staan. Replay 10 dagen (238 uur): uurfout 2,52 -> 2,24 km/u (-11 %), in beide helften beter.
- Nieuwe attributen op *Windstoten*: `bijsturing` (km/u nu), `bijsturing_fout` en `komende_uren` (de komende 3 uur bijgesteld en bijgestuurd). Het leren van de factor (kale modelwaarde) en de windvooruitblik (KNMI/Open-Meteo per uur) zijn ongewijzigd. De windmelding gebruikt de bijgestuurde waarde, en de stationsmeting blijft als ondergrens tellen.

## [0.58.4] — 2026-10-23

### Opgelost

- **Bronstatus: een reservebron hapert niet zolang hij niet nodig is (L-SC-016).** 22-10 stond `sensor.stormchase_bronstatus` van 10:24 tot na middernacht op "buienradar hapert". Buienradar faalde tijdens een DNS-storing samen met de KNMI-nowcast, en werd daarna niet meer gevraagd omdat de nowcast weer werkte (`rain.py`); `op_rij_mislukt` bleef zo staan tot de volgende storing, terwijl de regen gewoon via het KNMI binnenkwam. Nu: slaagt de hoofdbron na de laatste poging van de reservebron, dan hapert de reserve niet en heet hij "reserve (niet nodig)". Wordt hij opnieuw gevraagd en faalt hij, dan hapert hij weer. Hetzelfde voor Bright Sky ("meting") als reserve voor de KNMI-waarnemingen (EDR), die "in gebruik" toonde terwijl hij sinds de ochtend niet gevraagd was. Ophalen, terugval en tellers zijn ongewijzigd; alleen de classificatie.

## [0.58.3] — 2026-10-22

### Opgelost

- **Naderingsreeks opnieuw na een afstandsprong (L-SC-015).** Valt de dichtstbijzijnde inslag uit het venster, dan springt de afstand: 22-10 van ~20 naar 90 km, en de regressie gaf 7 minuten lang -124..-219 km/u. Omgekeerd gaf een nieuwe, dichtere inslag van een andere bui 45 -> 38 km in 20 s, +108 km/u en een vals nadert-alarm (17:41-18:00). Nu begint de reeks opnieuw bij meer dan 15 km verschil met de vorige afstand, of meer dan 120 km/u tussen twee opeenvolgende afstanden. Die stapsnelheid telt vanaf het eerste punt waarop de vorige afstand gemeten werd: een afstand die minuten gelijk blijft en dan een stap zakt, is een gewone nadering. Na een sprong is de naderingssnelheid (en dus het nadert-alarm en de aankomsttijd) onbekend tot er weer 3 nieuwe afstanden zijn.

## [0.58.2] — 2026-10-22

### Opgelost

- **Minder windmeldingen.** 22-10 kwamen er binnen een paar uur drie vooruitblikmeldingen: "vandaag" bij precies 60 km/u (de drempel, in het lopende uur), "morgen" 63 km/u (Open-Meteo) en om 18:51 nog eens "morgen" 77 km/u (KNMI). Nu:
  - per dag in principe een melding; opnieuw alleen bij een echte opschaling: naar klasse 3 (100 km/u of meer) of minstens 15 km/u hoger dan gemeld;
  - pas melden vanaf drempel + 5 km/u (niet bij 60-64 km/u bij drempel 60);
  - "vandaag" alleen als het tijdvak boven de drempel minstens een uur in de toekomst begint en de dag nog niet als "morgen" gemeld was; het lopende uur telt niet;
  - morgen blijft vanaf 18:00 met de hoogste van beide bronnen.
- De opslag bewaart per dag klasse en km/u (`{"klasse", "kmh"}`); de oude vorm `{datum: klasse}` blijft leesbaar (km/u dan de ondergrens van de klasse). Over een herstart wordt niets opnieuw gemeld.
- **Live windmelding knippert niet meer rond de drempel.** Hysterese: eenmaal winderig pas weer "niet winderig" onder drempel min 10 km/u. En hoogstens een windmelding per 2 uur, ook als de algemene wachttijd korter staat.
- Nieuw veld per dag in de windvooruitblik: `eerste_boven` (eerste uur boven de drempel).

## [0.58.1] — 2026-10-22

### Opgelost

- **Windtijdvak leesbaar.** Live za 24-10 stond er "boven 60 km/u van 00:00 tot 00:00" bij 4 losse uren. Een tot-tijd van middernacht heet nu `24:00` ("tot middernacht" in de tekst), een dag die helemaal boven de drempel zit "de hele dag", en bij niet-aaneengesloten uren is er geen van-tot meer maar het aantal: "tot 72 km/u rond 23:00, 4 uur boven 60 km/u". Nieuwe velden per dag: `tijdvak`, `aaneengesloten`, `hele_dag`. Geldt voor de melding, het dagelijkse weerbericht en het dashboard.

### Gewijzigd

- **Weerbericht en Weerwaarschuwing volgen gemeten onweer**, zoals *Waarschuwingsniveau* en *Onweersverwachting* in 0.58.0.
- `binary_sensor.stormchase_weerwaarschuwing` staat ook aan zolang onweer nadert of er inslagen binnen 25 km zijn. Nieuwe attributen `officieel` en `gemeten_onweer`.
- Het dagelijkse weerbericht meldt zonder officiele code maar met gemeten onweer "Waarschuwingsniveau geel: onweer gemeten ...", en zet bij een model dat geen onweer zag "Onweer in de buurt (gemeten)" voor de onweersregel, met het modeloordeel erachter.
- Dashboard: een niveau dat alleen door metingen geel is, staat als "Gemeten onweer" in de tegels in plaats van als KNMI-waarschuwing.

## [0.58.0] — 2026-10-22

### Opgelost

- **Naderingssnelheid niet meer over een celwissel heen (L-SC-013).** De regressie combineerde afstanden van twee cellen zodra een andere cel de dichtstbijzijnde werd: vandaag max 138 km/u, eerder 222 km/u tegen werkelijk ~35 km/u. De naderingsreeks hoort nu bij de gevolgde cel (kenmerk). Wisselt die, of begint het spoor van dezelfde cel opnieuw na een zwaartepuntsprong (L-SC-014), dan begint de reeks opnieuw; de snelheid is onbekend tot er weer 3 nieuwe afstanden van die cel zijn. Zonder verse cel blijft de reeks staan. De gevolgde cel blijft over een herstart bewaard.

### Gewijzigd

- **Gemeten onweer gaat voor op het model.** 22-10 14:22-15:56 stond *Waarschuwingsniveau* de hele middag op groen en *Onweersverwachting* op "Geen onweer verwacht" (ensemble 0 %, bliksempotentie 0), terwijl *Onweer nadert* drie keer aan stond, de dichtstbijzijnde inslag op 23,0 km lag en er 372 inslagen binnen 50 km vielen.
- *Waarschuwingsniveau* staat minstens op geel zolang onweer nadert of er inslagen binnen 25 km zijn. Nieuwe attributen `niveau_waarschuwingen` (het niveau van de officiele waarschuwingen zelf) en `gemeten_onweer`.
- *Onweersverwachting* toont dan "Onweer in de buurt (gemeten)" in plaats van "Geen onweer verwacht" of "Kleine kans op onweer"; een modeloordeel van "Kans op onweer" of zwaarder blijft staan. Nieuwe attributen `model_oordeel` en `overstemd_door_metingen`. Het dashboard kleurt die tegel geel en toont het modeloordeel eronder.

## [0.57.2] — 2026-10-22

### Gewijzigd

- **Kleinere bliksemstippen op de radar.** Gemeld 22-10 16:22 met een screenshot: "kleinere bliksem stippen, deze zijn veel te groot". Een actieve cel werd een gele vlek die de radar eronder afdekte. Straal van 6 (vers) en 5 (ouder) naar 3 en 2 px (`INSLAG_STRAAL_VERS` / `INSLAG_STRAAL_OUD` in `radar.py`), donkere rand van 2 naar 1 px, witte kern alleen nog een punt bij verse inslagen.

## [0.57.1] — 2026-10-22

### Opgelost

- **Onmogelijke celsnelheden niet meer gebruikt (L-SC-014).** Bij een snel groeiende cel versprong het zwaartepunt en rekende de cel 150-400 km/u: op 22-10 lag de celsnelheid 37 % van de tijd boven 120 km/u (max 407), terwijl de bui werkelijk ~67 km/u ging. Die snelheid kwam in de meldtekst ("Cel trekt naar het ... met ... km/u") en in de passage.
- Een celsnelheid boven 120 km/u of een spoor korter dan 5 minuten (was 2) telt nu als onbekend: geen richting, geen passage, niet in de meldtekst of op de kaart.
- Verspringt het zwaartepunt tussen twee rondes meer dan 10 km (of meer dan 120 km/u over de verstreken tijd), dan begint de snelheidsmeting opnieuw. De cel houdt zijn kenmerk, zodat de nameting van de passage blijft werken.
- Meten: attributen `snelheid_ruw` en `spoorduur_s` op *Celsnelheid*, en `snelheid_ruw` per cel bij *Celrichting*.

## [0.57.0] — 2026-10-22

### Toegevoegd

- **Windvooruitblik: harde wind van tevoren melden.** Gevraagd 21-10 met storm Austen op komst: "hoe gaat de storm chase app daarmee om". De windmelding keek alleen naar nu, de vooruitblik alleen naar onweer; een stormdag kwam pas binnen via een KNMI-code of op het moment zelf.
- Nieuw `windvooruitblik.py`: per uur de hoogste verwachte windstoot van Open-Meteo en de KNMI-uurverwachting (zolang die actueel is), per dag (vandaag, morgen, overmorgen) de hoogste stoot, het piekuur, de bron en het tijdvak boven de winddrempel. Zwaarteklassen: drempel, 75 en 100 km/u.
- Melding (event `stormchase_wind_outlook`): morgen vanaf 18:00 de avond ervoor, vandaag direct; per dag een keer per klasse, opnieuw bij opschalen. Titel "Harde wind op komst" of vanaf 75 km/u "Storm op komst". Volgt *Ook bij wind* en het stiltevenster; geen stilstandcontrole of wachttijd. Wat al gemeld is, blijft over een herstart bewaard.
- Sensor *Windvooruitblik* (km/u, hoogste van vandaag en morgen) met per dag de details; regel "Harde wind: ..." in het dagelijkse weerbericht. Teller `wind_vooruit` in de diagnostiek.

## [0.56.1] — 2026-10-22

### Opgelost

- **Passage ook na een kenmerkwissel nagemeten (L-SC-012).** Kreeg de cel waarover een passage voorspeld was een nieuw kenmerk (buienlijn opgeknipt, cellen samengegaan), dan werd de passage zonder gemeten afstand afgesloten. Op 17-10 gebeurde dat drie keer (voorspeld 42,4 en 39,2 km) terwijl de inslagen op 36-42 km lagen; in totaal had 19 van de 26 bewaarde passages een afstand. Nu geldt een cel die binnen 15 km van de laatst bekende plek van de gevolgde cel opduikt als opvolger (ook een opvolger van een opvolger), en telt de kleinste afstand van de opvolger als de eigen cel er niet meer is. De uitkomst krijgt `gemeten_via` ("zelfde cel" of "opvolger").
- **Afrekenen ook in een ronde zonder cel.** Was de bui op het verwachte moment al uit beeld, dan verliep de passage na 30 minuten als "niet uitgekomen" zonder naar de gemeten afstand te kijken. Nu wordt hij op het verwachte moment afgerekend met wat er gemeten is.
- Alleen de nameting verandert: voorspellingen, waarschuwingsdrempels en meldingen zijn ongewijzigd.

## [0.56.0] — 2026-10-19

### Gewijzigd

- **Regenmelding op tijd (L-SC-011).** De KNMI-nowcast voorspelde de start van de regen structureel te laat: van 43 uitgekomen voorspellingen begon het 31 keer eerder dan voorspeld (mediaan 7 min), en verder vooruit meer (15-45 min gemiddeld 10, verder 15 min). Met een vooraankondiging van 10 minuten kwam de melding zo vaak pas als het al regende.
- Nieuw `regencorrectie.py`: Stormchase leert uit de eigen afgeronde voorspellingen van dezelfde bron een bijstelling, net als de windstootcorrectie. Twee vormen worden met leave-one-out getoetst - een verschuiving per horizon (tot 15 / 15-45 / verder) en een verhouding werkelijk/voorspeld - en alleen een vorm die de gemiddelde afwijking minstens 10% kleiner maakt wordt gebruikt (vanaf 15 uitkomsten; verschuiving hooguit 30 min, verhouding 0,4-1,3). Na elke nieuwe uitkomst opnieuw geleerd.
- De bijgestelde start voedt de sensor *Regen begint over*, de binaire regensensor, het event `stormchase_rain_incoming` (en dus de melding), het regenbeeld en de briefing. De validatie legt bewust de kale nowcast vast, zodat de correctie niet van zichzelf leert.
- Attributen op *Regen begint over*: `zonder_correctie`, `gecorrigeerd`, `correctie_vorm`, `verschuiving_min` of `verhouding`, `uitkomsten`, `afwijking_min` (geen / verschuiving / verhouding) en `uitleg`. In de diagnostiek `begint_over_kaal` en `regencorrectie`.

## [0.55.0] — 2026-10-15

### Opgelost

- **Ringen tellen een inslag niet meer dubbel.** Met twee Blitzortung-instanties (bijv. *Onweer detectie* en *iPhone 16 Pro Max*) bestaat elke inslag als twee geo_location-entiteiten. 10-10 17:31 telde de 50 km-ring daardoor 16 in plaats van 8 (gevonden op het analysedashboard). Nu één keer per inslag (tijd + positie, `puntsleutel`), ook voor de celtracking en de frequentie.
- **Ringen alleen binnen het tijdvenster.** Na een herstart bleef de 50 km-ring op 4 staan zonder bijbehorende inslagen. De ringen tellen nu alleen inslagen van de laatste `ring_window` minuten (standaard 120), net als de terugval via de afstandssensor.
- **Bronstatus: reservebron in rust.** Meteoalarm stond op 100 % terwijl hij al dagen niet gevraagd werd (KNMI neemt het over). Per bron nu `toestand`: in gebruik, hapert of "rust (niet nodig)" (24 uur niet aangesproken); in rust geen slaagpercentage.

## [0.54.2] — 2026-10-12

### Opgelost

- **Ensemble: meerdere modellen proberen.** Na 0.54.1 bleek live dat icon_d2_eps geen bruikbare CAPE-leden meer geeft en dat `gefs025` geen geldige modelnaam is bij Open-Meteo; de bron stond terecht op fout en de kans bleef unknown. Nu worden op volgorde icon_d2_eps, icon_eu_eps, icon_seamless_eps, ecmwf_ifs025, gfs025 en ncep_gefs025 geprobeerd tot er een model met minstens 5 leden met CAPE is. Een kandidaat die faalt is geen bronfout meer; alleen als geen enkel model lukt, met de fout per model erbij. Het gebruikte model staat in het attribuut `model`.

## [0.54.1] — 2026-10-12

### Opgelost

- **Onweerskans ensemble bleef op unknown** (sinds 11-10, 0 leden). De bron `ensemble_leden` gaf "geslaagd" zodra het antwoord een tijdreeks had, ook als er voor de komende twaalf uur geen bruikbare CAPE-waarden in stonden. Een model telt nu pas als minstens 5 leden waarden hebben; anders wordt het volgende model geprobeerd (gefs025), en lukt geen enkel model dan staat de bron op fout in plaats van geslaagd. Het venster van twaalf uur wordt in de eigen tijdreeks van het ensemble gezocht. Bij stabiel weer staat er weer 0%.

## [0.54.0] — 2026-10-12

### Gewijzigd

- **Windstootfactor per tijd van de dag (L-SC-010).** De bijstelling van de modelwindstoot gebruikte één verhouding gemeten/model over 24 uur. Die zat 's nachts te hoog (drie nachten op rij ~+5 km/u) en overdag te laag (~−3 km/u). Nu telt de mediaan van de rustige metingen uit hetzelfde tijdvak van de dag (uur ±2 uur) over de laatste 72 uur; zijn dat er minder dan vier, dan blijft de 24-uursfactor gelden. Naspelen op 10-12 oktober (274 metingen): gemiddelde afwijking 4,30 → 3,77 km/u. Grenzen (0,5-1,3) en frontregels blijven gelijk; de metingen worden nu 80 uur bewaard.
- Nieuwe attributen op `sensor.stormchase_windstoten`: `factor_bron` (tijdvak of 24 uur), `correctiefactor_24u` en `paren_tijdvak`.

## [0.53.0] — 2026-10-12

### Gewijzigd

- **Windmelding kijkt ook naar de stationsmeting (L-SC-008, optie c).** De
  windstootcorrectie haalt de modelwaarde bij rustig weer terecht omlaag
  (factor ~0,55-0,7), maar bij harde buienstoten zat de bijgestelde waarde
  juist te laag: 10 oktober bij gemeten stoten van 33 km/u of meer gemiddeld
  6,5 km/u te laag (11:40: model 37, bijgesteld 23, gemeten 39). Een echte
  stoot boven de drempel mocht zo niet weggepoetst worden. Nu telt voor de
  windmelding de hoogste van de bijgestelde verwachting en de laatste
  stationsmeting (Hupsel), zolang die niet ouder is dan 40 minuten. Een
  nieuwe stationsmeting wordt meteen getoetst, niet pas bij de volgende
  Open-Meteo-ronde. Komt de drempel uit de meting, dan zegt het bericht
  "gemeten bij het weerstation in de buurt".
  - `sensor.stormchase_windstoten` zelf blijft de bijgestelde verwachting;
    nieuwe attributen `windstoten_melding` en `melding_bron`
    (`verwachting` / `station`).
  - Het windevent krijgt het veld `bron`.
  - Offline getoetst (9-12 oktober, 274 meetparen): een verhouding per
    windklasse, per vergelijkbare windsterkte of als rechte lijn nam de
    nachtelijke overschatting niet weg (nacht +2,4..+3,0 km/u tegen +2,5 nu,
    dag niet beter). Dat deel van L-SC-008 is daarom niet gebouwd.

## [0.52.2] — 2026-10-11

### Opgelost

- **Geen draadfout meer van de KNMI-push bij het afsluiten.** Bij een herstart
  van HA gaf paho soms nog een verbreek- of berichtcallback nadat de event
  loop al dicht was; `call_soon_threadsafe` gooide dan "Event loop is closed"
  als *Uncaught thread exception* in de log (09-10 en 10-10). Callbacks naar
  een gesloten loop worden nu stil overgeslagen. Geen invloed op meldingen.
  3 tests (test_release_0522).

## [0.52.1] — 2026-10-11

### Opgelost

- **Afstandsreeks in de diagnostiek is weer bruikbaar.** De reeks waarmee de
  nadering achteraf na te rekenen is, kreeg elke ronde van tien seconden een
  punt, ook als de afstand gelijk bleef. De 180 plaatsen besloegen zo een
  half uur: na de cel van 10 oktober 20:34-20:59 stond er alleen nog
  180 keer 73,6 km in, zonder snelheid. Nu komt er alleen een punt bij als
  de afstand of de naderingssnelheid verandert; bij een herhaling schuift
  `tot` op. De reeks overleeft ook een herstart (opgeslagen naast de
  bronstatistiek). Geen invloed op waarschuwingen of meldingen.

## [0.52.0] — 2026-10-10

### Gewijzigd

- **Windstootcorrectie pas na zes uur en zonder fronten (L-SC-007).** In de
  nacht van 9 op 10 oktober leerde de correctie factor 0,50 van één koufront
  en zat daarna 01:00-04:00 te laag; bij rustig weer klopt 0,55. Nu:
  - de bijstelling telt pas als de bruikbare meetparen samen zes uur beslaan
    (was een uur); tot dan het kale model;
  - paren tijdens een front leren de factor niet: onweer bij het station,
    luchtdruk 1 hPa of meer veranderd over een uur, of een gemeten stoot
    15 km/u of meer naast de mediaan van het uur ervoor; plus een uur
    naloop. De drempels staan in `const.py`;
  - nieuwe attributen `paren_front`, `front` en `uren_metingen` op
    `sensor.stormchase_windstoten`.
  Bewaarde paren uit 0.51.x worden gewoon overgenomen; zonder frontvlag
  krijgen ze alsnog de stootsprongtoets.

## [0.51.1] — 2026-10-10

### Opgelost

- **Dashboard verspringt niet meer tijdens scrollen op mobiel.** Een paneel
  werd bij elke update opnieuw opgebouwd, ook als er niets veranderde (de
  vergelijking liep via `innerHTML`, dat de browser anders terugschrijft).
  Op een telefoon, vooral iOS, schoof de pagina dan tijdens het scrollen.
  Panelen worden nu alleen nog vervangen als de inhoud echt anders is, en
  tijdens aanraken of scrollen wacht het dashboard met bijwerken tot kort na
  het loslaten.

## [0.51.0] — 2026-10-09

### Nieuw

- **Windstoten bijgesteld met de stationsmeting.** Open-Meteo zat op 9
  oktober uren achter elkaar 15-20 km/u boven wat het KNMI-station Hupsel
  (3,4 km) mat: 44-55 km/u verwacht tegen 28-40 km/u gemeten.
  `sensor.stormchase_windstoten` toont nu de modelwaarde maal de mediane
  verhouding gemeten/model van de laatste 24 uur. Elke stationsmeting wordt
  gekoppeld aan de modelwaarde van dat moment (hooguit 45 minuten verschil);
  paren bij minder dan 10 km/u model tellen niet mee. De factor telt pas
  vanaf 6 paren over minstens een uur en blijft tussen 0,5 en 1,3. Met de
  gegevens van 9 oktober wordt 55 km/u zo 38 km/u (factor 0,70).
  Attributen: `model` (kale modelwaarde), `correctiefactor`, `gecorrigeerd`,
  `paren_24u`, `uitleg`. De paren overleven een herstart.
- **`sensor.stormchase_regenbeeld`**: het regenbeeld in één zin, bijvoorbeeld
  "Regent nu, zwaar (13,7 mm/u), droog over 47 min; volgende bui over 82 min
  (licht, tot 1,6 mm/u)." Licht onder 2,5 mm/u, matig tot 10, daarboven zwaar.
- **`sensor.stormchase_regen_stopt_over`**: minuten tot de bui van nu
  ophoudt (onbekend als het droog is).
- Het dashboard noemt bij regen nu ook de volgende bui
  ("Het regent, nog ~47 min · volgende bui over 82 min").

### Gewijzigd

- **De windmelding** (drempel standaard 60 km/u) gaat nu op de bijgestelde
  windstoot. Zolang er nog geen factor is, blijft het de modelwaarde.

Niet gewijzigd: `sensor.stormchase_regen_begint_over` werkt als voorheen,
de uurverwachting van `weather.stormchase`, het dagelijkse weerbericht en
de drempels.

## [0.50.2] — 2026-10-09

### Hersteld

- **Validatie: bewaarvenster per soort** (leerronde L-SC-006). Tot nu toe
  bewaarde de validatie 60 afgeronde voorspellingen voor alle soorten samen.
  Regen rondt op een regendag 8-10 voorspellingen af en duwde zo de zeldzame
  onweersuitkomsten (passage, aankomst) uit de lijst: op 9 oktober gingen er
  drie verloren (passage 21 → 20, aankomst 5 → 3). Nu heeft elke soort een
  eigen venster van 60; regen verdringt geen onweer meer. Wat al weg was,
  komt niet terug.

### Nieuw

- **Bron per regenvoorspelling**: sinds 0.49.0 is de KNMI-nowcast de eerste
  regenbron (Buienradar en Open-Meteo zijn terugval). Elke regenvoorspelling
  legt nu vast van welke bron hij kwam, zodat uitkomsten niet door elkaar
  lopen. De diagnostiek toont `regen_per_bron` (aantal, uitgekomen, gemiddelde
  en mediane afwijking, te vroeg/te laat; uitkomsten van vóór 0.50.2 staan
  onder "onbekend"), `aantal_per_soort` en `max_per_soort`.

Geen wijzigingen aan drempels, meldingen of entiteiten.

## [0.50.1] — 2026-10-09

### Gewijzigd

- KNMI-radar in kleur: de stijl "donker" gebruikt nu de KNMI-kleurschaal
  blauw → geel → paars (`rainrate-blue-to-purple`) op de donkere kaart, in
  plaats van de grijs-rode stijl. Geldt voor `image.stormchase_radar` en de
  vooruitblik. De stijl "licht" blijft gelijk (zelfde kleuren, lichte kaart).

## [0.50.0] — 2026-10-08

Het dashboard is een storm-chase-commandocentrum: één scherm over de volle
breedte met alle relevante gegevens, in plaats van een lange lijst tegels.
Geen wijzigingen aan entiteiten of attributen.

### Wat je moet doen

- **Ververs je browser na de update** (Ctrl+Shift+R; in de companion-app de
  frontendcache wissen via de instellingen van de app).
  De script-URL bevat het versienummer en de starttijd
  (`/stormchase/stormchase-strategy.js?v=0.50.0&t=…`), dus na de herstart
  haalt een browser normaal vanzelf het nieuwe script op. Onderaan het
  dashboard staat welke versie je browser draait.
- Verder niets: een dashboard met `strategy: type: custom:stormchase` krijgt
  de nieuwe indeling vanzelf.

### Nieuw

- **Eigen kaart `custom:stormchase-hud-card`** in hetzelfde script: Shadow
  DOM, eigen opmaak, geen HACS-kaarten (card-mod, mushroom, apexcharts,
  compass-card zijn niet meer nodig) en geen externe bestanden. Tekent live
  bij, maar alleen het paneel waarvan een relevante waarde veranderde.
- **Achtergrond**: donkere stormnacht in CSS/SVG met wolkenstructuur,
  radarraster en een zwakke bliksemgloed bij naderend of nabij onweer (uit
  bij *verminder beweging*). Glazen panelen, cijfers met vaste breedte en
  overal dezelfde kleuren groen/geel/oranje/rood.
- **Indeling**: statusbalk (locatie, onderweg, meldingen, bronbolletjes,
  KNMI push, klok), situatie, waarschuwingscode, onweersverwachting en
  chase-potentie; daaronder bliksem (kompas met ringen, inslag en
  trekrichting, nadering, aankomst, ringen, cel), radar groot met knop
  *Vooruitblik* als `image.stormchase_radar_vooruitblik` bestaat, convectie
  (CAPE, piek, LI, schering, ensemble, modelovereenstemming met bandbreedte),
  KNMI-waarschuwingen met tijdlijn van `niveau_per_uur`, waarnemingen
  (windstoten met Beaufort, luchtdruk met drukval per uur en per 3 uur,
  temperatuur/dauwpunt, zicht, wolkenbasis, onweer/hagel gemeten),
  neerslag per vijf minuten voor twee uur, uurverwachting via
  `weather/subscribe_forecast` en de bronstatus per bron.
- Responsive: één kolom op een telefoon, twee op een tablet, drie op een
  breed scherm, zonder horizontaal scrollen.
- Entiteiten worden gezocht via het entiteitenregister (translation_key),
  met de nette entity-id's als terugval: werkt ook met Engelse id's of een
  ruimtenaam ervoor. Ontbrekende entiteiten verdwijnen, onbekende waarden
  worden een streepje, onbeschikbare worden gedimd.

### Gewijzigd

- De dashboardstrategie levert drie tabbladen: *Stormchase* (het
  commandocentrum), *Kaarten* (iRadar, Buienradar, Windy als ingebouwde
  iframe-kaarten) en *Alle waarden*. De oude tegelindeling is vervangen;
  `dashboards/stormchase.yaml` bevat die nog als statische YAML.
- De optie `radar_boven` doet niets meer; `maps: false` laat de tab Kaarten
  weg en `alle_waarden: false` de tab Alle waarden.

## [0.49.0] — 2026-10-08

Officiële KNMI-bronnen, aanvullend in Nederland: waarschuwingen,
neerslagverwachting, waarnemingen, pushmeldingen, radar en weersverwachting.
Buiten Nederland (Duitsland, België), zonder sleutel of bij een storing valt
alles automatisch terug op de bestaande bronnen. Drempels, meldgedrag en het
regen-"nu"-venster zijn ongewijzigd; alleen de bron van de waarschuwingen
verandert in Nederland.

### Wat je moet doen

- **Niets, voor het deel zonder sleutel.** Waarschuwingen, de neerslag per
  vijf minuten en de weersverwachting van het KNMI werken meteen na de update.
- **Optioneel: drie gratis sleutels** van het KNMI Data Platform
  (dataplatform.knmi.nl → Developer Portal → API Catalog: EDR API, Web Map
  Service, Notification Service). Invullen via Instellingen → Apparaten &
  diensten → StormchaseNL → Configureren; de laatste stap heet
  **KNMI (optioneel)** met de velden *KNMI WMS-sleutel (radarkaart)*,
  *KNMI Notification Service-sleutel*, *KNMI EDR-sleutel (waarnemingen)* en
  *Radarstijl KNMI*. Een leeg veld zet die functie uit.

### Nieuw

- **Waarschuwingen van het KNMI** (KNMI-app, geen sleutel). Code
  geel/oranje/rood met tekst, per waarschuwingsregio (1-15). De regio volgt de
  actieve locatie via de bestaande omgekeerde geocodering: provincie,
  Waddeneilanden als eigen regio, IJsselmeer/Waddenzee op het water, anders
  de dichtstbijzijnde regio; een regiofilter dat een KNMI-regio noemt gaat
  voor. In Nederland nu de eerste bron voor `sensor.stormchase_waarschuwingsniveau`
  en `binary_sensor.stormchase_weerwaarschuwing`; MeteoAlarm blijft terugval
  en buiten Nederland. Nieuwe attributen `bron`, `regio` en `niveau_per_uur`
  (komende 24 uur). Begin en einde van een waarschuwing komen uit het niveau
  per uur. In en rond Nederland wordt per ~10 km opnieuw gegeocodeerd (was
  ~50 km), zodat de regio meeloopt.
- **Neerslagverwachting van het KNMI** als eerste regenbron in Nederland
  (per radarcel van 1 km², exacte UTC-tijdstempels), Buienradar als terugval
  en Open-Meteo als laatste. Zelfde reeksvorm, dus `regen_begint_over`,
  `regen_verwacht`, meldingen en de weerentiteit werken ongewijzigd. Het
  attribuut `bron` is dan `knmi`.
- **Waarnemingen van de KNMI-stations** (EDR-sleutel): alle automatische
  stations in een keer, per grootheid het dichtstbijzijnde station met een
  waarde (bij Eibergen Hupsel). Vervangt in Nederland Bright Sky voor
  `sensor.stormchase_meting`, met o.a. dauwpunt, windrichting, zicht,
  bewolking, wolkenbasis, weercode en `stations` (welk station wat leverde).
  Elke tien minuten in plaats van elk kwartier.
- Nieuwe sensoren: `sensor.stormchase_windstoten_gemeten` (km/u, met m/s en
  Beaufort), `sensor.stormchase_luchtdruk_gemeten`,
  `sensor.stormchase_luchtdrukverandering_per_uur` en `..._per_3_uur` (zelf
  bijgehouden per station, herstartbestendig, ook met Bright Sky).
- Nieuwe binary sensors: `binary_sensor.stormchase_onweer_gemeten_bij_station`
  en `binary_sensor.stormchase_hagel_gemeten_bij_station`, uit de weercode
  (WMO 4680) van het dichtstbijzijnde station met weersensor.
- **Pushmeldingen** van de KNMI Notification Service (Notification
  Service-sleutel): MQTT over websockets naar mqtt.dataplatform.knmi.nl.
  Na een melding worden waarnemingen, radar en (als die van het KNMI komt) de
  neerslag na 15-25 seconden opgehaald. Herverbinden met oplopende wachttijd
  (5 s tot 10 min); een geweigerde sleutel geeft één waarschuwing en daarna
  gewoon pollen.
- **KNMI-radar** (WMS-sleutel) op `image.stormchase_radar` in Nederland, met
  RainViewer of DWD als terugval; attribuut `radarbron`. Nieuw:
  `image.stormchase_radar_vooruitblik`, een geanimeerde reeks van een uur
  terug tot twee uur vooruit per tien minuten (actueel composiet +
  radarverwachting). Alleen bijgewerkt als er de afgelopen kwartier iemand
  keek; frames worden bewaard, hooguit vijf verzoeken per seconde. Optie
  radarstijl donker of licht.
- **Weersverwachting van het KNMI** voor `weather.stormchase` in Nederland:
  conditie (KNMI-weercodes naar HA-condities), temperatuur, wind,
  windstoten, uur- en dagverwachting met neerslagkans. Luchtvochtigheid,
  luchtdruk en bewolking, en buiten Nederland alles, blijven van Open-Meteo;
  "regen op de radar wint" (0.48.0) blijft. Attribuut `verwachting_bron`.
- `sensor.stormchase_bronstatus`: de bronnen `knmi_waarschuwingen`,
  `knmi_verwachting`, `knmi_nowcast`, `knmi_edr` en `knmi_wms` (zelfde
  statistiek en dagtellers als de rest, herstartbestendig), en onder `knmi`
  de sleutels (ja/nee), de pushverbinding en tijdelijke afremming.

### Betrouwbaarheid en privacy

- Timeouts op elk verzoek; na een storing wacht een KNMI-bron 2 tot 30
  minuten, na 429 minstens 10 minuten of de Retry-After, na 401/403 een uur.
  Intussen werkt de terugvalbron, zonder herhaalde foutmeldingen in het log.
- De sleutels gaan alleen in de Authorization-header mee: nooit in een
  logregel, foutmelding of attribuut, en ze worden weggelaten uit het
  diagnosebestand.
- Geen zware nieuwe afhankelijkheden: de radarcel (polaire stereografische
  projectie, raster 351×263) wordt in gewoon Python berekend. Nieuwe
  requirement alleen `paho-mqtt` (zit al in Home Assistant).

## [0.48.1] — 2026-10-08

Alleen het app-icoon. Sensoren, drempels en meldingen zijn ongewijzigd.

### Opgelost

- **Integratie toonde geen icoon in Home Assistant.** De icoonbestanden
  stonden alleen in de root-map `brands/`, die HA niet leest. Sinds HA 2026.3
  levert een custom integratie het icoon zelf via een `brand/`-map; daarom
  staan `icon.png`, `icon@2x.png`, `logo.png` en `logo@2x.png` nu ook in
  `custom_components/stormchase/brand/`. Het icoon verschijnt in
  Instellingen → Apparaten & diensten na een herstart van Home Assistant.
  Het HACS-updatescherm toont het mogelijk nog niet; dat is een HACS-bug
  (hacs/integration#5171).

## [0.48.0] — 2026-10-08

Alleen de huidige conditie van `weather.stormchase`. Drempels,
standaardinstellingen en meldingen zijn ongewijzigd.

### Opgelost

- **Weerentiteit bleef "sunny" tijdens een bui.** Op 8 oktober regende het
  van 11:50 tot 12:21 (Buienradar tot 1,0 mm/u, `regen_verwacht` aan), maar
  de conditie kwam alleen uit de weercode van Open-Meteo en bleef op zon
  staan; pas om 12:46, toen het droog was, werd het "cloudy". Nu wint de
  actuele radarintensiteit van de regencoordinator (Buienradar, anders de
  kwartierwaarden van Open-Meteo): vanaf 0,1 mm/u `rainy`, vanaf 4 mm/u
  `pouring`, met onweer binnen de waarschuwingsafstand of een onweerscode
  `lightning-rainy`. Droog volgens de radar: de conditie van Open-Meteo,
  inclusief `clear-night`. Sneeuw of hagel van het model blijft staan.
- Een radarwaarde ouder dan een kwartier (terugval bij een storing) stuurt
  de conditie niet. De weerentiteit werkt nu ook bij nieuwe regen- en
  onweersgegevens bij, niet alleen bij een nieuwe Open-Meteo-ronde.
- De logica staat in `conditie.py`, zonder Home Assistant-imports.

## [0.47.0] — 2026-10-08

Alleen herstartbestendigheid: een herstart of herlaadbeurt van Home Assistant
verandert niets meer aan geleerde gegevens, scores, tellers of gedrag, en
verstuurt geen meldingen opnieuw. Drempels, standaardinstellingen en
meldingsteksten zijn ongewijzigd. Bestaande opslag blijft leesbaar.

### Opgelost

- **Validatie werd na 60 uitkomsten niet meer bewaard.** Opslaan gebeurde
  alleen als de lengte van de lijst veranderde, en die blijft na
  `MAX_UITKOMSTEN` gelijk. Nu op een teller die bij elke afgeronde of
  vastgelegde voorspelling oploopt (`afgerond` komt mee in de opslag).
- **Herladen verloor tot een minuut.** Bij ontladen worden de validatie, de
  trackerposities, de bronstatistiek en de nieuwe toestandsopslag meteen
  weggeschreven, en daarna kan de oude instantie niets meer over de nieuwe
  heen schrijven. Bij het afsluiten van Home Assistant ook meteen.
- **Officiële waarschuwingen werden na elke herstart opnieuw gemeld.** De
  al gemelde waarschuwingen staan nu met hun einddatum in de opslag en worden
  voor de eerste ophaalronde geladen; verlopen exemplaren vallen weg.
- **Meldingen terwijl de schakelaar uit stond.** De schakelaar herstelde
  zijn stand pas na de eerste ophaalrondes. De bewaarde stand wordt nu
  gelezen voordat de notifier gaat luisteren.
- **Open voorspellingen gingen verloren.** Ze worden nu bewaard en na de
  herstart gewoon afgerekend.
- **De 30/30-schuilregel begon opnieuw.** De tijd van de laatste inslag
  binnen 10 km blijft bewaard; geen tweede "ga naar binnen" na een herstart,
  en "veilig" komt nog.
- **Oude inslagen telden na herladen als nieuw.** Een inslag krijgt de tijd
  uit zijn eigen attribuut (`publication_date`), anders `last_changed`, in
  plaats van het moment van eerste zien; teruggezette inslagen worden niet
  dubbel geteld.
- **Celsporen, celkenmerken en de naderingsreeks** overleven een herstart;
  wat ouder is dan een half uur valt bij het laden weg.
- **Tellers en wachttijden.** Gelukt/mislukt per bron, events, meldingen en
  de wachttijden tussen meldingen (als wandkloktijd) staan in de opslag.
- **Sensoren onbeschikbaar na een herstart.** Mislukte de eerste ophaalronde
  van Open-Meteo, regen, waarschuwingen of metingen, dan bleven de sensoren
  leeg. Nu dient de bewaarde laatste waarde als terugval, met dezelfde
  maximale ouderdom van drie uur.

## [0.46.0] — 2026-10-08

### Opgelost

- **Passagevalidatie telt raak op afstand (L-SC-003).** `passage_afgerond`
  rekende elke gemeten afstand als uitgekomen, waardoor passage 21/21 haalde.
  Van de 12 bewaarde uitkomsten lagen er maar 5 binnen 10 km en 7 binnen
  20 km (uitschieters tot 56 km). Elke passage-uitkomst krijgt nu `raak`
  (≤10 km), `binnen_10_km` en `binnen_20_km` naast `afwijking_km`; de
  samenvatting in de diagnostiek toont per horizon `binnen_10_km`,
  `binnen_20_km`, `trefkans_10_km_pct`, `trefkans_20_km_pct`, de mediane en
  grootste afwijking. Ook bewaarde uitkomsten van vóór 0.46.0 tellen mee.
  `uitgekomen` blijft bestaan met de betekenis "afstand gemeten". De
  aankomstvalidatie was al afstandsbewust (raak bij onweer binnen de
  waarschuwingsafstand) en is ongewijzigd.
- **`regen_begint_over` toont de volgende bui terwijl het regent.** Op 8
  oktober 08:10 stopte de regen over 16 minuten en kwam er vanaf +91 minuten
  een nieuwe bui, maar de sensor bleef onbekend. Regent het nu en zit er na
  `stopt_over` een volgende bui in de reeks, dan toont de sensor het begin
  daarvan, met attribuut `volgende_bui: true` en `volgende_bui_over`.
  Meldingen, `regen_verwacht`, de briefing en de regenvalidatie kijken nog
  steeds alleen naar `begint_over` en gedragen zich ongewijzigd.

## [0.45.0] — 2026-10-08

### Opgelost

- **Naderingssnelheid, `onweer_nadert` en aankomsttijd alleen uit nieuwe
  inslagen (L-SC-001).** De regressie kreeg elke ronde van tien seconden een
  punt, ook zonder nieuwe inslag. Eén nieuwe afstand tussen herhalingen gaf
  een zaagtand: op 7 oktober sprong de aankomsttijd van 45 naar 1214 minuten
  zonder nieuwe inslag, en 3 van de 4 nadert-perioden duurden precies het
  trendvenster van 15 minuten. Nu telt een punt alleen bij een nieuwe inslag
  (of een afstandsverschil van minstens 0,5 km, bijvoorbeeld onderweg). De
  snelheid wordt alleen bij een nieuw punt berekend, blijft daarna staan en
  vervalt zodra er minder dan 3 metingen in het venster liggen; een oud punt
  dat uit het venster valt verandert de waarde niet meer. Replay van 7
  oktober: nadert 4× / 49 min → 2× / 12 min, 0 aankomstsprongen zonder
  nieuwe inslag (was 244), geen periode meer van precies 15 minuten.

## [0.44.0] — 2026-10-08

### Opgelost

- **Het radarbeeld ververste niet bij een nieuw frame.** Home Assistant haalt
  het plaatje pas opnieuw op als de tijdstempel van de afbeelding wijzigt.
  Het kenmerk daarvoor las het pad op het verkeerde niveau (`data["path"]`
  in plaats van `data["radar"]`), dus het bleef `None` en het beeld
  ververste alleen bij een andere inslagtelling of positie. Live op
  8 oktober: 4,7 uur dezelfde tijdstempel, terwijl er elke 10 minuten een
  nieuw frame was. Nu tellen het radarframe en het wolkenbeeld mee.

### Toegevoegd

- **Bronstatistiek per dag, bewaard over herstarts.** Gelukt en mislukt per
  bron per dag (rollend 30 dagen) in een eigen opslag
  (`stormchase_bronstatistiek`), zichtbaar in de diagnostics onder
  `statistieken.bronnen_per_dag`. Tot nu toe begonnen de tellers bij elke
  herstart opnieuw (op 7 oktober 16 keer), dus was de betrouwbaarheid van
  een bron over dagen niet uit de integratie te halen. Wegschrijven hooguit
  eens per 5 minuten en bij het ontladen. Meldgedrag en drempels zijn
  ongewijzigd.

## [0.43.1] — 2026-10-07

### Opgelost

- **Locatietegel in het dashboard gaf bij het opstarten een fout.** Zolang de
  actieve locatie nog geen coördinaten had, rondde het sjabloon `None` af en
  logde HA een TypeError. Nu toont de tegel dan "Locatie wordt bepaald".

## [0.43.0] — 2026-10-07

### Verbeterd

- **Herkansing na een mislukte bron.** Na een storing wachtte een bron het
  hele interval af; bij Open-Meteo een half uur. Tijdens de DNS-storing van
  7 oktober om 16:45 bleven CAPE, Lifted Index en windschering daardoor een
  uur oud. Nu volgt na een mislukte ronde een nieuwe poging na 2 minuten,
  dan na 5 minuten, en daarna weer het gewone interval tot de bron slaagt.
  Geldt voor Open-Meteo (met ICON-D2, Lifted Index en ensemble), Meteoalarm,
  de meting (Bright Sky) en Buienradar. De laatst bekende waarden blijven
  intussen staan.
- **Geen extra verzoeken bij afremming.** Meldt een bron "te veel
  verzoeken" (HTTP 429), dan komt er geen vervroegde poging: het gewone
  interval, of langer als de bron dat via Retry-After vraagt (hooguit 2 uur).
- De bronstatus toont per bron `volgende_poging`, `herkansing` (vervroegde
  poging gepland) en `afgeremd` (laatste fout was een 429).

## [0.42.2] — 2026-10-07

### Opgelost

- **Geen sjabloonfouten meer na een herstart.** De dashboardstrategie toonde
  bliksempotentie, opwaartse stroming, wolkentop, windschering, vriesniveau en
  stabiliteit met `default('onbekend')`. Direct na het opstarten bestaan die
  attributen al maar zijn ze None, en dan viel het sjabloon om ("NoneType
  object is not iterable", acht keer bij de herstart van 7 oktober 18:26).
  Nu `default('onbekend', true)`, dat ook None en lege tekst opvangt.

## [0.42.1] — 2026-10-07

### Verbeterd

- **Zichtbaar vanaf waar de inslagringen tellen.** De uuranalyse kon niet zien
  of de tellingen 10/25/50 km vanaf de tracker of vanaf het vaste punt van
  Blitzortung kwamen. De actieve locatie heeft nu `ringen_tellen_vanaf`
  (actieve locatie / Blitzortung-punt), en `telling_via` zegt
  "afstandssensor (herberekend)" of "geo_location (vanaf Blitzortung)".
  Het tellen zelf rekende al sinds 0.41.0 vanaf de actieve locatie.

## [0.42.0] — 2026-10-07

### Gerepareerd

- **Locatie sprong bij een herstart even naar thuis.** De tracker bestaat de
  eerste seconden na een herstart nog niet; dan viel Stormchase ~10 s terug op
  de thuislocatie (op 7 oktober 7×). De laatst bekende trackerpositie wordt nu
  bewaard, ook over een herstart, en gebruikt tot de tracker er weer is
  (bron "tracker: … (laatst bekend)").
- **Bronstatus "hapert" bij één gemiste ronde.** De radar slaat af en toe één
  minuut over. Een bron hapert nu pas na 2 mislukte rondes op rij, of als het
  laatste succes langer dan 15 minuten geleden is. Het attribuut
  `op_rij_mislukt` per bron laat de teller zien.

## [0.41.0] — 2026-10-07

### Gerepareerd

- **Onweer nabij en onweer nadert stonden op unknown.** Zolang er geen inslag
  of snelheid bekend was, gaven beide binaire sensoren geen waarde. Een
  automatisering of kaart die op `off` (veilig) let, zag dat dan nooit. Geen
  inslag betekent nu `off`.
- **Inslagen vanaf het verkeerde punt gemeten.** Zonder
  geo_location-entiteiten nam Stormchase de afstand van de
  Blitzortung-sensor over, en die meet vanaf het vaste punt van Blitzortung.
  Met een tracker als actieve locatie zat dat er 13,6 km naast. De inslag
  wordt nu uit afstand en richting teruggerekend en vanaf de actieve locatie
  opnieuw gemeten, ook voor de ringen (10/25/50 km). `afstand_via` zegt dan
  `herberekend (sensor)`, en zonder inslagen `geen inslagen`.
- De melding "Blitzortung meet ... km verderop" verschijnt alleen nog als er
  echt niet omgerekend kon worden.

## [0.40.0] — 2026-09-16

### Gerepareerd

- **De passage werd afgerekend tegen de verkeerde cel.** Sinds buienlijnen
  worden opgeknipt kan de dichtstbijzijnde cel een andere zijn dan die
  waarover de voorspelling ging. Een voorspelling over cel A werd zo
  vergeleken met de latere positie van cel B, en dan meet je niets.
- Elke cel krijgt nu een kenmerk dat hij door de tijd vasthoudt, gekoppeld
  aan zijn spoor. De voorspelling legt dat kenmerk vast en wordt afgerekend
  tegen de kleinste afstand van diezelfde cel.
- Cellen die verdwijnen worden opgeruimd, zodat de bijgehouden lijst niet
  eindeloos groeit.

### Wat de vorige meting leerde

Met de correctie uit 0.39.0 kwamen er negentien metingen binnen op 18,1
kilometer afwijking. Dat is te veel om aan ruis toe te schrijven, maar zolang
er niet vaststond dat het over dezelfde cel ging, viel er geen conclusie aan
te verbinden. Die vaststelling is er nu.

## [0.39.1] — 2026-09-16

### Gerepareerd

- **Er stond een aankomsttijd terwijl het onweer er al was.** Bij inslagen op
  7,5 kilometer en negenentwintig per minuut meldde de banner "hier over 45
  minuten". Dat komt doordat de naderingssnelheid uit een regressie over de
  afstand tot de dichtstbijzijnde inslag komt: hangt de bui boven je, dan
  springt die afstand heen en weer tussen zeven en negen kilometer en rolt er
  een snelheid van tien kilometer per uur uit.
- Een aankomsttijd bestaat nu alleen zolang het onweer buiten de
  waarschuwingsafstand zit. Daarbinnen is het er, en dan zegt de frequentie
  of het aantrekt of uitdooft.
- De banner meldt in dat geval "nu boven je" met het aantal inslagen per
  minuut erbij.
- Dit verklaart ook waarom de aankomstvoorspelling tot een kwartier nul van
  de drie keer uitkwam: die werd vastgelegd op momenten dat er niets meer te
  voorspellen was.

## [0.39.0] — 2026-09-16

De validatie meette niet wat ze beloofde.

### Gerepareerd

- **De passage werd tegen de verkeerde grootheid afgerekend.** De
  voorspelling gaat over de baan van het zwaartepunt van een cel, maar werd
  vergeleken met de kleinste afstand van de dichtstbijzijnde inslag. Een cel
  is tientallen kilometers breed, dus een losse inslag komt altijd
  dichterbij dan het midden. Daardoor kwam er een afwijking van twintig
  kilometer of meer uit, ongeacht welke berekening eronder zat: eerst 18,5
  met de voorrand, daarna 24,3 met het zwaartepunt.
- Er wordt nu vergeleken met de kleinste afstand van datzelfde zwaartepunt.
- **Voor de aankomst stond het geduld op een uur**, ongeacht hoe kort
  vooruit de voorspelling ging. Een voorspelling van "binnen tien minuten"
  telde daardoor als uitgekomen toen het onweer zevenenveertig minuten later
  arriveerde, met die zevenenveertig minuten als afwijking. Dat geduld staat
  nu op twintig minuten.

### Wat dit betekent voor de cijfers

De bestaande passage- en aankomstcijfers zijn onbruikbaar en verdwijnen
langzaam uit de lijst, die de laatste zestig uitkomsten bewaart. De
regencijfers zijn niet geraakt; die vergeleken altijd al twee keer hetzelfde:
een voorspeld tijdstip tegen een waargenomen tijdstip.

### Leerpunt

In 0.36.1 en 0.38.0 heb ik twee keer de voorspelling bijgesteld op cijfers uit
deze meting. Dat was beide keren op de verkeerde plek gesleuteld: het
probleem zat in de meetlat, niet in wat er gemeten werd. Een validatielaag
die de verkeerde dingen vergelijkt is erger dan geen validatielaag, want de
uitkomsten zien eruit als feiten.

## [0.38.2] — 2026-09-13

### Toegevoegd

- **De diagnostiek noemt nu de versie van de integratie.** Die stond er niet
  in, waardoor niet na te gaan was welke versie een diagnosebestand had
  geschreven. Dat maakt de cijfers eronder onbruikbaar: een gemiddelde kan
  uit een berekening komen die inmiddels gerepareerd is.
- Het veld heette eerder `versie` maar bevatte het schemanummer van de
  configuratie, dat alleen bij een migratie wijzigt. Die twee staan nu apart
  als `integratieversie` en `configuratieversie`.

## [0.38.1] — 2026-09-08

### Gewijzigd

- **De melding over het meetpunt van Blitzortung was te gevoelig.** Die
  verscheen vanaf vijf kilometer verschil, wat betekende dat hij thuis
  permanent aanstond zodra dat punt in een buurdorp lag. Bij een bui op
  zestig kilometer verandert dertien kilometer verschuiving weinig aan de
  vraag of je moet uitkijken.
- De grens ligt nu op vijfentwintig kilometer, zowel in de sensor als op het
  dashboard. Daaronder valt het binnen de onnauwkeurigheid van de
  bliksemlokalisatie zelf.
- De tekst is korter, zodat hij niet meer wordt afgekapt op de tegel.

### Waarom hij juist bij rustig weer verscheen

Zodra er inslagen binnen bereik zijn, worden de afstanden zelf herberekend
vanaf je eigen positie en is het meetpunt van Blitzortung niet meer van
belang. De melding kon dus alleen opduiken op momenten dat er niets aan de
hand was.

## [0.38.0] — 2026-08-31

### Gerepareerd

- **De passageafstand had een systematische afwijking, door mijn eigen
  wijziging van twee versies terug.** Sinds 0.37.0 werd die berekend vanaf de
  voorrand van een cel, en de voorrand is per definitie de inslag die het
  dichtst bij je ligt. Die projecteren levert bijna altijd "gaat recht over je
  heen" op: dertien voorspellingen op rij gaven nul komma iets kilometer,
  terwijl de bui in werkelijkheid op ongeveer negentien kilometer bleef.
- Tijd en afstand komen nu van verschillende punten, want het zijn
  verschillende vragen. Wanneer begint het: bij de voorrand, het eerste stuk
  dat je bereikt. Hoe dichtbij komt het: bij het zwaartepunt, want daar zit
  de bui.
- Een nagebouwde bui die op twintig kilometer langs trekt meldt nu 22,7
  kilometer in plaats van bijna nul.

### Over de eerdere conclusie

In 0.36.1 stelde ik de grenzen bij op een gemeten afwijking van 0,2 kilometer
voor voorspellingen tot een kwartier vooruit. Dat was een enkele meting.
Inmiddels zijn het er dertien en komt hetzelfde getal op 18,5 kilometer uit,
ook bij de kortste horizon. Die conclusie was dus te vroeg getrokken.

## [0.37.3] — 2026-08-31

### Gerepareerd

- **Sporen met onmogelijke sprongen werden getekend.** Het spoor is de reeks
  zwaartepunten waar een cel geweest is. Toen een hele buienlijn nog als een
  cel gold, wandelde dat zwaartepunt over honderd kilometer heen en weer, en
  die geschiedenis bleef als lijn op de kaart staan, van Arnhem tot voorbij
  Venlo.
- Verspringt een zwaartepunt meer dan vijfentwintig kilometer tussen twee
  metingen, dan is dat geen verplaatsing maar een cel die van vorm
  veranderde. Zulke stukken worden niet meer getekend; de rest van het spoor
  blijft staan.
- Bij tien seconden per meting legt zelfs een bui van 120 km/u maar een paar
  honderd meter af, dus die grens ligt ruim boven wat normaal is.

## [0.37.2] — 2026-08-31

### Gerepareerd

- **Het tijdstempel beschreef de verkeerde bron.** Met de Duitse radar
  ingesteld bleef het label het opnametijdstip van RainViewer tonen, want dat
  overzicht loopt op de achtergrond gewoon door. Je las dan "8 minuten oud"
  bij een beeld dat net was opgehaald.
- Bij de Duitse dienst staat er nu "DWD-radar 14:40 · zojuist opgehaald".
  Die dienst levert alleen een plaatje zonder opnametijd, dus het
  ophaalmoment is het enige dat eerlijk te tonen valt.
- Bij RainViewer blijft het opnametijdstip met de ouderdom staan, want dat
  weten we daar wel.

## [0.37.1] — 2026-08-31

### Gerepareerd

- **Een buienlijn werd als een enkele cel behandeld, met een koers de
  verkeerde kant op.** Buurvakjes werden aan elkaar geplakt, waardoor
  inslagen van Arnhem tot Duisburg tot een cel van honderdvijftig kilometer
  samensmolten. Het zwaartepunt daarvan schuift heen en weer naarmate er
  inslagen bijkomen en afvallen, en die verschuiving werd als beweging
  gelezen: de koerslijn wees pal naar het zuiden terwijl de buien naar het
  oosten trokken.
- Groepen groter dan zestig kilometer worden nu opgeknipt in losse stukken,
  zodat elk stuk met zijn eigen bui meebeweegt. Een compacte bui blijft een
  cel.
- In een nagebouwde lijn die naar het oosten trekt wijzen alle stukken nu
  naar oost of noordoost, waar het eerder zuid werd.

### Beperking

De snelheden van opgeknipte stukken variëren nog: in dezelfde proef 48 tot 84
km/u bij een werkelijke 60. Dat komt doordat deelcellen inslagen winnen en
verliezen op de rastergrenzen. De richting klopt, de snelheid is een schatting.

## [0.37.0] — 2026-08-28

### Gerepareerd

- **De passagetijd rekende vanaf het zwaartepunt van een cel.** Bij een
  compacte bui werkt dat prima, maar bij een buienlijn ligt het zwaartepunt
  tientallen kilometers achter de voorrand. In een echte meting stond de
  dichtstbijzijnde inslag op 4,3 kilometer terwijl dezelfde cel meldde dat de
  passage over 34 minuten zou zijn.
- De passage rekent nu vanaf de voorrand: de dichtstbijzijnde inslag die bij
  die cel hoort. In een nagebouwde buienlijn scheelt dat 26 minuten tegen 1.
- De beweging blijft van het zwaartepunt komen, want die is stabiel over de
  tijd; alleen het startpunt van de berekening is verschoven.
- Cellen worden nu op hun voorrand gesorteerd. Een lange bui waarvan de rand
  vlakbij ligt is dringender dan een compacte bui waarvan het midden even ver
  weg is.

### Toegevoegd

- `sensor.stormchase_celrichting` krijgt het attribuut
  `afstand_tot_voorrand`, naast de bestaande afstand tot het zwaartepunt.

## [0.36.4] — 2026-08-28

### Gewijzigd

- **Blikseminslagen vielen weg tegen de radarkleuren.** Een oranje stip van
  drie pixels verdwijnt volledig in het geel en rood van een zware bui
  eronder. De stippen zijn nu groter, krijgen een donkere rand en een witte
  kern, waardoor ze op elke ondergrond opvallen.
- Ook oudere inslagen blijven beter zichtbaar; die doofden eerder te ver uit.

### Opmerking

Inslagen verschijnen alleen binnen de radius die je Blitzortung-integratie
hanteert. Buien verder weg staan wel als neerslag op het beeld, maar zonder
inslagen erbij.

## [0.36.3] — 2026-08-28

### Gerepareerd

- **Het radarbeeld bleef leeg na een herstart.** Het kreeg pas een tijdstempel
  bij de eerste verversingsronde, en zonder die stempel weet Home Assistant
  niet dat er een beeld is. Tot een minuut na het opstarten bleef het vak
  daardoor grijs. De stempel wordt nu meteen gezet.
- **Het beeld werd als JPEG aangekondigd terwijl het PNG is.** Dat was de
  standaardwaarde die ik nooit had overschreven. Browsers weigeren zo'n
  mismatch en tonen een gebroken afbeelding.
- Drie tests bewaken beide punten.

## [0.36.2] — 2026-08-28

### Gerepareerd

- **De eerste melding na een herstart kon alsnog mislukken.** Sinds 0.35.4
  staan de luisteraars aan voordat er iets wordt opgehaald, zodat er geen
  gebeurtenissen meer verloren gaan. Maar daardoor vuren ze nu zo vroeg dat
  de meldingsdiensten van de companion-app nog niet bestaan: die worden pas
  aangemaakt als die integratie geladen is, en dat kan later zijn dan wij.
  Twee meldingen liepen daarop stuk, allebei op dezelfde seconde vlak na het
  opstarten.
- Er wordt nu tot een minuut gewacht tot de dienst verschijnt, en dan alsnog
  verstuurd. Blijft hij weg, dan komt er een duidelijke regel in het logboek
  met de naam van de dienst erbij.

### Opmerking

Dit was het spiegelbeeld van de vorige reparatie: eerst gingen de
gebeurtenissen verloren omdat de luisteraars te laat aanstonden, daarna
mislukten de meldingen omdat ze te vroeg vertrokken. Wachten lost beide op.

## [0.36.1] — 2026-08-28

Eerste versie die op metingen van een echt onweer is bijgesteld.

### Gewijzigd

- **Passagevoorspellingen stoppen bij drie kwartier vooruit.** De validatie
  na het onweer van gisteren gaf: tot een kwartier vooruit 0,2 kilometer
  ernaast, tot drie kwartier 3,8 kilometer, en daarboven 16,9 kilometer met
  een trefkans van een op drie. Verder dan dat is het geen voorspelling meer.
- **Aankomstvoorspellingen idem.** Boven de drie kwartier kwam er een van de
  drie uit, met een afwijking van 47 minuten, ongeveer even groot als de
  voorspelling zelf. De grens ging van een uur naar drie kwartier.

### Wat er tijdens dat onweer goed ging

De hele meldingsketen draaide voor het eerst volledig: naderend, nabij,
schuilen, veilig, en weggetrokken, plus drie officiele waarschuwingen en een
windmelding. Dat de luisteraars sinds 0.35.4 aanstaan voordat er iets wordt
opgehaald, was daarbij het verschil.

## [0.36.0] — 2026-08-26

### Gerepareerd

- **Een enkele waarde kon het hele oordeel omverwerpen.** Een Lifted Index
  van precies nul gold als stabiele lucht, en daarmee werd alles daarna
  genegeerd. In een echte meting leverde dat "Geen onweer verwacht" op
  terwijl het ensemble op negentig procent stond, de CAPE-piek op 1300 en de
  schering op 88 km/u.
- De stabiliteit geldt voor dit uur, de piek voor de hele dag. Die twee door
  elkaar halen was de fout. Stabiele lucht houdt het oordeel nu alleen tegen
  als er ook weinig energie is.
- **Het ensemble weegt nu mee.** Twintig doorrekeningen van hetzelfde model
  zeggen meer over de dag dan een enkele waarde van dit uur. Bij zestig
  procent of meer, mits er energie is, komt het oordeel op zijn minst op kans
  op onweer uit; met zware schering erbij op zwaar onweer.
- Een hoge kans zonder energie levert nog steeds niets op, en zonder
  ensemble geldt het oude pad.

## [0.35.4] — 2026-08-26

### Gerepareerd

- **De eerste melding van elke soort ging verloren bij het opstarten.** De
  luisteraars werden pas aangezet nadat alle bronnen hun eerste ronde hadden
  gedraaid, waardoor de gebeurtenissen uit die ronde in het niets vuurden. In
  een echte meting werden zo twee officiele waarschuwingen afgevuurd en nul
  verstuurd, terwijl er code oranje voor onweer gold.
- Herstart je Home Assistant midden in een onweer, dan miste je daardoor de
  eerste melding. De luisteraars staan nu aan voordat er iets wordt
  opgehaald.
- Een test bewaakt die volgorde.

## [0.35.3] — 2026-08-26

### Gerepareerd

- **'s Nachts verdween vrijwel alle bewolking uit beeld.** De drempel werkte
  op de ruwe waarden, en het bereik daarvan verschilt per moment: overdag
  lopen de gemeten temperaturen ver uiteen, 's nachts liggen ze dicht bij
  elkaar. Een vaste drempel sneed daardoor 's avonds alles weg wat geen hoge
  bewolking was.
- Het beeld wordt nu eerst uitgerekt over het volledige bereik. In een
  nachtbeeld gaven heldere lucht en bewolking eerst nog doorzicht 39 tegen
  64, wat neerkomt op grijs op grijs; na uitrekken is dat 0 tegen 140.
- Dag en nacht komen daardoor op hetzelfde uit, ongeacht hoe het bronbeeld
  eruitzag.
- De uiterste twee procent blijft bij het uitrekken buiten beschouwing, zodat
  een enkele uitschieter niet de hele schaal bepaalt.

## [0.35.2] — 2026-08-26

### Gewijzigd

- **Bewolking wordt nu zelf omgezet naar grijstinten.** De afgeleide
  producten van EUMETSAT komen met hun eigen palet: het wolkenmasker kleurt
  heldere gebieden groen en blauw, de wolktophoogte gebruikt een
  regenboogschaal met harde blokken. Beide zijn gemaakt om los bekeken te
  worden, niet om over een kaart te leggen.
- Er wordt nu het onbewerkte infraroodkanaal opgehaald en zelf verwerkt:
  donker is heldere lucht en volledig doorzichtig, licht is bewolkt, met een
  geleidelijke overgang ertussen. Zoals elke weerkaart bewolking toont.
- **Vloeiende overgangen.** Het bronbeeld is grof, ongeveer drie kilometer
  per beeldpunt, wat blokken oplevert. Een lichte vervaging maakt daar een
  geleidelijk verloop van: een sprong van 180 wordt 28, uitgesmeerd over acht
  beeldpunten.
- Boven onbewolkte gebieden blijft de laag volledig doorzichtig, zodat de
  kaart daar onaangetast blijft.

### Leerpunt

Drie versies achter elkaar heb ik geprobeerd de juiste laag te kiezen bij de
aanbieder, terwijl het antwoord was om de ruwe meting te nemen en de
weergave zelf te doen. Een kant-en-klaar product is gemaakt voor een ander
doel dan het onze.

## [0.35.1] — 2026-08-26

### Gerepareerd

- **De wolkenlaag kleurde precies andersom.** Het wolkenmasker deelt elk
  beeldpunt in als helder boven land, helder boven zee, of bewolkt, en
  kleurt die eerste twee groen en blauw. Over een kaart heen leverde dat een
  beeld op waarin juist de onbewolkte gebieden het meest opvielen: grote
  groene vlakken boven Duitsland die eruitzagen als neerslag maar
  onbewolkte lucht waren.
- Er wordt nu de wolktophoogte gebruikt. Die is doorzichtig waar geen wolk
  staat, en de hoogte zegt meteen iets over de bui: hoge toppen betekenen
  krachtige opwaartse stroming.
- Een masker is bedoeld om te classificeren, niet om overheen te leggen. Dat
  had ik moeten zien voordat ik het als standaard koos.

## [0.35.0] — 2026-08-26

### Toegevoegd

- **Radar van de Duitse weerdienst als alternatieve bron.** Die publiceert
  zijn radarcompositie als open kaartdienst zonder sleutel, en actueler dan
  de wereldwijde verzameling van RainViewer. Te kiezen met de instelling
  Radarbron.
- Gebruikt dezelfde machinerie als de wolkenlaag: een gebiedsverzoek en
  dezelfde herprojectie van plat naar webmercator. Dat scheelde bouwwerk en
  betekent dat beide lagen op dezelfde manier getest zijn.
- De laag is aan te passen, bijvoorbeeld naar de bliksemdichtheid die
  diezelfde dienst publiceert.
- Komt er niets terug van die dienst, dan valt hij terug op RainViewer in
  plaats van een leeg beeld te tonen.

### Afweging

RainViewer blijft de standaard. De Duitse dienst is actueler maar de dekking
houdt op bij de landsgrens en de directe omgeving; RainViewer werkt overal.
Voor jouw omgeving in de Achterhoek en de Eifel zou de Duitse bron beter
moeten uitpakken, verder weg niet.

### Nog ongetest

Zowel deze laag als de wolkenlaag uit 0.34.0 zijn gebouwd op de catalogus van
de aanbieder, niet op een geslaagd verzoek. Komt er niets, kijk dan bij
`sensor.stormchase_bronstatus`.

## [0.34.0] — 2026-08-26

### Gewijzigd

- **De bewolking komt nu van EUMETSAT in plaats van infrarood.** Infrarood
  meet wolktoptemperatuur: hoge bewolking is ijskoud en steekt scherp af,
  maar lage en middelhoge bewolking heeft een top die nauwelijks kouder is
  dan de grond eronder en verdween daardoor vrijwel volledig uit beeld.
  Precies de bewolking die op een chase-dag telt.
- Er wordt nu het wolkenmasker van Meteosat gebruikt, dat elk beeldpunt
  indeelt als helder of bewolkt, ongeacht de hoogte van de wolk.
- **Met herprojectie.** De kaartdienst levert een plat beeld op
  breedtegraad, terwijl het radarbeeld in webmercator staat. Zonder
  omrekening zou de bewolking er tientallen kilometers naast liggen: in het
  midden van het beeld scheelt dat elf pixels, ongeveer acht kilometer. Het
  beeld wordt daarom rij voor rij opnieuw opgebouwd.
- De laag is met een instelling te wisselen, bijvoorbeeld naar
  `msg_fes:cth` voor wolktophoogte.

### Toegevoegd

- Zestien tests op de grenzen, het verzoek en de herprojectie. Een daarvan
  bewaakt de volgorde van de hoeken: bij EPSG:4326 komt de breedtegraad
  eerst, en met de verkeerde volgorde komt er een leeg beeld terug zonder
  foutmelding.

### Nog open

Een actuelere radar voor Nederland en Duitsland. De Duitse weerdienst
publiceert die met vijf minuten resolutie, maar of dat als kaartdienst
bereikbaar is heb ik nog niet nagegaan.

## [0.33.1] — 2026-08-26

### Gewijzigd

- **De wolkenlaag was te dicht.** Infrarood toont alle bewolking, ook hoge
  sluierbewolking, en dat legde op volle sterkte een grijze waas over de hele
  kaart waardoor plaatsnamen niet meer te lezen waren. De laag wordt nu op
  vijfenveertig procent getekend, genoeg om te zien waar bewolking zit zonder
  de kaart eronder dicht te smeren.

## [0.33.0] — 2026-08-26

Celtracking zoals op professionele stormkaarten.

### Toegevoegd

- **Alle cellen worden nu gevolgd**, niet alleen de dichtstbijzijnde. Elke
  cel houdt een eigen spoor bij; een nieuw zwaartepunt wordt gekoppeld aan
  het spoor waarvan het laatste punt het dichtst ligt.
- **Kleur naar activiteit**: geel voor een gewone bui, oranje vanaf acht
  inslagen, rood vanaf vijfentwintig. De ring wordt bovendien groter naarmate
  er meer inslagen in de cel zitten.
- **Koerslijn met streepjes per kwartier**, een uur vooruit. Elk streepje is
  waar de cel dan ligt als hij zijn koers houdt, dus je leest er direct de
  aankomsttijd uit af.
- Alle gevolgde cellen staan als attribuut op `sensor.stormchase_celrichting`,
  met per cel de afstand, richting, snelheid, activiteit en passage.

### Opmerking

De sensoren blijven de dichtstbijzijnde cel volgen; de kaart toont ze
allemaal. Dat onderscheid is bewust: een melding over de bui op honderd
kilometer helpt niet, maar op de kaart wil je hem wel zien liggen.

## [0.32.1] — 2026-08-26

### Toegevoegd

- **Tijdstip linksonder op het radarbeeld**, met hoe oud het is: "Radar 15:11
  · 2 minuten oud". Zonder dat weet je niet of je naar iets van net kijkt
  of naar een beeld dat al een kwartier stilstaat omdat de bron hapert.
- Bewust het tijdstip van de opname en niet van het ophalen. Die twee lopen
  uiteen: het overzicht kan vers zijn terwijl het beeld zelf ouder is.
- De ouderdom staat ook als attribuut op de entiteit, zodat je er een
  automatisering op kunt bouwen.

## [0.32.0] — 2026-08-26

### Toegevoegd

- **Wolken op het radarbeeld.** De infraroodlaag van RainViewer ligt nu
  tussen de kaart en de neerslag. Daarmee zie je bewolking waar nog geen
  neerslag valt, en dus opbouwende cumulus voordat de radar iets oppikt. Uit
  te zetten met een schakelaar in de instellingen.
- **De onweerscel wordt getekend.** Het spoor van zwaartepunten laat zien
  waar de bui vandaan komt, de ring waar hij nu zit, en de pijl waar hij over
  een half uur ligt als hij zijn koers houdt.
- De pijl staat op schaal: vijftig kilometer per uur levert een pijl op die
  precies de vijfentwintig kilometer beslaat die de cel in dat half uur
  aflegt. Bij een hoger zoomniveau wordt hij evenredig langer.

### Gerepareerd

- Bij het toevoegen van de wolkenschakelaar belandde er opnieuw een
  constantnaam in het formulier. De structuurcontrole meldde het meteen.

## [0.31.1] — 2026-08-26

### Gerepareerd

- **Een mislukte registratie herstelde zichzelf nooit.** Zodra de
  dashboardstrategie een keer geregistreerd leek, werd het bij elke volgende
  start overgeslagen. Ging het de eerste keer mis, dan bleef het dashboard
  leeg met "Timeout waiting for strategy element", ook na herstarten. Beide
  routes worden nu bij elke start opnieuw geprobeerd.
- Het registreren van het bestandspad kan bij een herlaad van de integratie
  melden dat het pad al bestaat. Dat is geen fout meer en houdt de rest niet
  langer tegen.

### Gewijzigd

- Lukt het vastleggen als bron niet, dan staat dat nu als waarschuwing in het
  logboek met de URL erbij, in plaats van als debugregel die je alleen ziet
  als je ernaar zoekt. Lukt het wel, dan staat de URL er ook, zodat te
  controleren valt of het versienummer klopt.
- `lovelace` is als voorafgaande afhankelijkheid opgegeven, zodat de
  integratie niet eerder laadt dan het onderdeel waar de bron in moet.

### Als het dashboard leeg blijft

Voeg `/stormchase/stormchase-strategy.js` handmatig toe onder Instellingen,
Dashboards, driepuntsmenu, Bronnen, als type JavaScript-module. Dat is
dezelfde route die de kaarten uit HACS gebruiken.

## [0.31.0] — 2026-08-26

### Toegevoegd

- **Blikseminslagen op het radarbeeld.** De inslagen van het laatste kwartier
  worden op hun eigen positie getekend, waarbij verse inslagen fel wit zijn
  en oudere naar oranje uitdoven. Daarmee zie je in een oogopslag welke kant
  de activiteit op schuift, iets wat de radar alleen niet laat zien.
- **Je eigen positie** staat als witte ring in het midden, anders zegt de
  rest van het beeld weinig.
- Het beeld ververst nu ook wanneer er inslagen bijkomen, niet alleen bij een
  nieuw radarbeeld.

### Gewijzigd

- **Het radaroverzicht wordt elke minuut opgehaald** in plaats van elke vijf.
  RainViewer publiceert ongeveer elke vijf minuten een nieuw beeld, maar niet
  op vaste tijden; vaker kijken betekent dat je het eerder ziet. Het
  overzicht is klein, dus dat kost weinig. Instelbaar van dertig seconden tot
  tien minuten.

### Gerepareerd

- Bij het toevoegen van die instelling belandde er opnieuw een constantnaam
  in het formulier. De structuurcontrole meldde het binnen tien seconden, met
  regelnummer.

## [0.30.1] — 2026-08-26

### Gerepareerd

- **"API KEY REQUIRED" dwars over het radarbeeld.** CARTO heeft zijn donkere
  kaart achter een sleutel gezet. De ondergrond komt nu van OpenStreetMap,
  dat geen sleutel vereist.
- De donkere varianten van andere aanbieders zijn de laatste jaren allemaal
  achter een sleutel verdwenen, dus de gewone kaart wordt nu zelf gedempt:
  donker genoeg om de neerslag te laten opvallen, licht genoeg om
  plaatsnamen te kunnen lezen.
- Het dempen gebeurt voordat de radar erover gaat, anders zou die mee
  verduisteren en onzichtbaar worden.
- Bij het ophalen wordt een herkenbare naam meegestuurd, zoals hun
  gebruiksvoorwaarden vragen.

### Toegevoegd

- Vier tests op de ondergrond, waaronder een die controleert dat er geen
  sleutel in de URL staat.

## [0.30.0] — 2026-08-26

Vier reparaties uit een diagnostiek en drie screenshots.

### Gerepareerd

- **Het radarbeeld had geen ondergrond.** RainViewer levert alleen de
  neerslaglaag, als doorzichtige overlay. Zonder kaart eronder zweefden er
  vlekken in het niets. De radar wordt nu over een donkere kaart gelegd en
  rond je positie uitgesneden.
- **Het ensemble gaf zeshonderd keer een 404.** Die API draait op een eigen
  subdomein; het gedeelde eindpunt kent hem niet. Daarom stond de
  onweerskans acht rondes lang op onbekend.
- **De Lifted Index kwam wel binnen maar bereikte de sensor niet.** In de
  teruggegeven gegevens werd het hoofdmodel opnieuw bevraagd in plaats van de
  opgeloste waarde door te geven. De verwachting rekende dus met de juiste
  waarde terwijl de sensor leeg bleef. In het antwoord zaten achtenveertig
  waarden; dat het diagnosebestand dat telt maakte het verschil zichtbaar.
- **Blitzortung en Meteox weigeren insluiten** en toonden een blokkade-icoon.
  Beide staan nu standaard uit. Aanzetten kan met `maps: {blitzortung: true}`
  of `{satelliet: true}`.

### Toegevoegd

- Zestien tests op de tegelberekening, waaronder de datumgrens en de polen.

### Opmerking

De integratie heeft nu Pillow nodig voor het samenstellen van het
radarbeeld. Dat pakket zit al in Home Assistant, dus er wordt niets extra
geinstalleerd.

## [0.29.1] — 2026-08-22

Drie verdwaalde importregels, met uiteenlopende gevolgen.

### Gerepareerd

- **De weerparameters haalden niets meer op.** Vier constantnamen waren in
  het verzoek om de Lifted Index beland, waardoor dat verzoek zes argumenten
  meekreeg in plaats van een. De hele ophaalronde liep daarop stuk, en
  daarmee viel de integratie om. Dat het dashboard vervolgens meldde dat de
  strategie niet geregistreerd was, was een gevolg en niet de oorzaak.
- **Weersituaties vuurden onder een verkeerde naam af.** De eventnaam was
  verschoven, waardoor sneeuw, ijzel, mist, hitte en vorst afgingen als
  `outlook_level` in plaats van `stormchase_weather`. De notifier luisterde
  op de juiste naam en hoorde dus nooit iets. Dit was de werkelijke reden dat
  er geen weermeldingen kwamen; de reparatie in 0.24.1 loste een tweede
  probleem op maar niet dit.
- **De windmelding zou bij de eerste harde windstoot zijn gecrasht**, om
  dezelfde reden.

### Toegevoegd

- Drie structuurcontroles die precies dit patroon vangen: geen constantnamen
  op importniveau binnen een functie, `async_fire` met hoogstens twee
  argumenten, en verzoeken met precies een URL. Op de fouten van vanavond
  losgelaten melden ze meteen het regelnummer.

### Waarom dit drie keer kon gebeuren

Bewerkingen aan importlijsten grepen ook verderop in het bestand. Dat
compileert prima en valt statisch niet op: een aanroep krijgt gewoon meer
argumenten dan bedoeld, of de eerste parameter wordt vervangen door iets
anders. De bestaande controle keek alleen naar formuliervelden en zag deze
gevallen niet.

## [0.29.0] — 2026-08-22

### Toegevoegd

- **Radarbeeld dat je locatie volgt**, als entiteit `image.stormchase_radar`.
  RainViewer heeft een eindpunt dat op coordinaten centreert in plaats van op
  kaarttegels, waardoor het beeld meeschuift met de locatie die de integratie
  gebruikt.
- Geen ingesloten webpagina meer nodig: geen cookiemelding, geen
  advertenties, en het laadt sneller dan de kaarten eronder. Wereldwijde
  dekking uit meer dan duizend radars, elke vijf minuten ververst, zonder
  sleutel.
- Het zoomniveau is instelbaar van 1 tot 7; hoger bestaat er niet.
- Het beeld wordt pas opgehaald wanneer iemand ernaar kijkt. Alleen het
  overzicht met beschikbare beelden wordt elke vijf minuten bijgewerkt.

### Gerepareerd

- Bij het toevoegen van de zoominstelling belandde een constantnaam opnieuw
  in het meldingsformulier in plaats van in de importlijst, precies de fout
  uit 0.23.0. Deze keer ving de structuurtest hem meteen af.

## [0.28.0] — 2026-08-22

### Toegevoegd

- **Onweerskans uit ensembleleden.** Een ensemble draait hetzelfde model
  twintig tot eenendertig keer met licht verschillende beginwaarden. Dat
  levert geen enkele uitkomst maar een kans: veertien van de twintig leden
  boven de drempel is zeventig procent.
- Gebruikt ICON-D2-EPS, het ensemble van twee kilometer dat Midden-Europa
  dekt, met GEFS als wereldwijde terugval.
- Per lid wordt de hoogste waarde over de komende twaalf uur genomen. Een
  momentopname zegt weinig over een dag, want convectie piekt vaak maar een
  paar uur.
- Twee drempels: vijfhonderd voor onweer, vijftienhonderd voor zwaar weer.
- De kans staat op het dashboard en in het dagelijkse weerbericht.

### Waarom dit meer zegt dan de mediaan

Een mediaan van 1200 J/kg ziet eruit als een prima onweersdag. Zitten er
leden bij van 150 en van 2400, dan zegt dat getal vooral dat het alle kanten
op kan. De kans maakt dat zichtbaar; een enkele uitkomst verbergt het.

### Over I'm Weather

Dat is een modellenviewer zonder API, dus als databron niet te gebruiken. De
ensembleleden waar die site op wijst zijn wel gratis op te halen, en dat is
nu gebeurd.

## [0.27.0] — 2026-08-22

Bestand tegen storingen, en voor het eerst echte metingen.

### Toegevoegd

- **Metingen van het dichtstbijzijnde weerstation** via Bright Sky, de open
  API op de data van de Duitse weerdienst. Gratis, zonder sleutel. Alles wat
  de integratie verder toont is voorspeld; dit is wat er daadwerkelijk
  gemeten is, met de stationsnaam en de afstand erbij.
- **`sensor.stormchase_bronstatus`** laat zien welke bronnen het doen en
  welke haperen, met per bron het slaagpercentage en de laatste foutmelding.
- Op het dashboard verschijnt een tegel zodra een bron hapert, met de
  waarschuwing dat getoonde waarden verouderd kunnen zijn.

### Gewijzigd

- **Een bron die eruit ligt maakt het dashboard niet meer leeg.** Standaard
  maakt Home Assistant alle entiteiten van een coordinator onbeschikbaar
  zodra een ophaalronde faalt. Voor weergegevens is dat de verkeerde keuze:
  midden in een onweer wil je geen blanco scherm omdat een server hikt. De
  laatst bekende waarden blijven nu staan, met het aantal minuten ouderdom
  erbij, tot drie uur. Daarboven wordt de sensor alsnog onbeschikbaar, want
  dan is leeg eerlijker dan verkeerd.
- Dit geldt voor de weerparameters, de neerslag, de waarschuwingen en de
  metingen. Elke bron staat los: valt er een weg, dan werken de andere door.
- **De satellietkaart wijst nu naar Meteox**, de opvolger van SAT24.

### Over Kachelmann

Hun API is betaald en vereist minstens een Plus-abonnement. Wat je ervoor
krijgt is serieus: multimodel-verwachtingen, een eigen model van 1x1
kilometer en tienduizenden stationsmetingen. Heb je dat abonnement, dan is
ondersteuning inbouwen zinvol; zonder abonnement niet.

## [0.26.1] — 2026-08-22

### Toegevoegd

- **Satellietkaart van SAT24** met bliksemlaag, in de kaartenkolom. Satelliet
  laat opbouwende convectie zien voordat de radar neerslag oppikt: torenende
  cumulus en overshooting tops. Dat is het moment waarop je besluit of je
  gaat rijden.
- Uit te zetten met `maps: {satelliet: false}`, of te vervangen met
  `satelliet_url`.

### Opmerking

SAT24 is van eigenaar gewisseld en de widgets zijn verhuisd. Blijft het vlak
leeg, dan blokkeert de site het insluiten en is `satelliet_url` de weg naar
een andere bron.

### Over Breezy Weather

Dat is een Android-app, geen Home Assistant-integratie, dus er valt niets te
koppelen. De makers zetten radar zelfs expliciet op hun lijst van dingen die
ze niet gaan bouwen. Hun bronnenlijst is wel interessant voor later: naast
modellen gebruiken ze Bright Sky en KNMI, en dat zijn metingen van
weerstations in plaats van modelwaarden.

## [0.26.0] — 2026-08-22

### Toegevoegd

- **Modelovereenstemming.** Dezelfde grootheid wordt nu bij acht modellen
  opgevraagd: ECMWF, ICON-EU, ICON-D2, GFS, UKMO, GEM, MET Norway en
  Meteo-France. `sensor.stormchase_modelovereenstemming` zegt of ze het eens
  zijn, wat afwijken of verdeeld zijn, met de mediaan en het bereik erbij.
- Een enkel getal uit een enkel model leest als zekerheid, en dat is het
  niet. Zes modellen die allemaal rond 2000 J/kg zitten is een dag om vrij te
  houden; een schatting die uiteenloopt van 200 tot 2600 zegt vooral dat je
  op de volgende modelrun moet wachten.
- De mediaan in plaats van het gemiddelde, want bij convectie zit er
  regelmatig een model ver naast en dat trekt een gemiddelde scheef.
- De spreiding wordt afgezet tegen een ondergrens van 200 J/kg. Zonder dat
  zou elke rustige dag als verdeeld gelden: van 0 naar 60 J/kg is
  verhoudingsgewijs enorm maar praktisch betekenisloos.
- Zijn de modellen het oneens, dan staat dat in het dagelijkse weerbericht.
- Modellen die de locatie niet dekken of het veld niet leveren komen leeg
  terug en tellen niet mee. Onder de drie bruikbare modellen komt er geen
  oordeel.

### Waarom niet BeerWeer

Die dienst bouwt op hetzelfde idee, maar levert alleen algemene velden:
temperatuur, wind, neerslag, druk en UV. Geen CAPE, geen bliksempotentie,
geen windschering, dus voor onweersanalyse voegt het niets toe. Bovendien
komt het uit dezelfde bron die deze integratie al rechtstreeks bevraagt. Het
idee erachter was wel de moeite waard, en dat is nu toegepast waar het
verschil maakt.

## [0.25.3] — 2026-08-22

### Gerepareerd

- **Waarden werden alleen op een exact uur opgezocht.** Niet elk model levert
  per uur: GRAPES geeft stappen van drie uur. Het verzoek slaagde
  drieentwintig van de drieentwintig keer, maar er werd nooit een tijdstip
  gevonden dat precies aansloot, dus bleef de Lifted Index leeg. Er wordt nu
  gezocht naar het dichtstbijzijnde tijdstip binnen anderhalf uur.
- Lege waarden worden overgeslagen bij dat zoeken, zodat een bruikbare waarde
  iets verderop niet verdrongen wordt door een lege ernaast.

### Toegevoegd

- De opzoeklogica staat in een eigen module zonder Home Assistant-imports en
  is daardoor getest: uurstappen, stappen van drie uur, lege waarden, reeksen
  zonder tijdzone en tijdstippen buiten de marge. Vijftien tests.
- De diagnostiek telt hoeveel waarden het model daadwerkelijk teruggaf voor de
  Lifted Index. Daarmee is te onderscheiden of een model het veld niet levert
  of dat het opzoeken ernaast greep. Dat verschil kostte twee reparatierondes.

### Opmerking

De schering over 0-1 en 0-3 km waren in de vorige meting toevallig gelijk;
inmiddels staan ze op 20,4 en 3,7 km/u. Daar was dus niets mis mee.

## [0.25.2] — 2026-08-22

### Gerepareerd

- **De Lifted Index komt nu van het juiste model.** Open-Meteo levert dat
  veld niet bij GFS: het verzoek slaagde zestig van de zestig keer en gaf
  toch lege waarden terug. Het staat wel als eigen veld in het GRAPES-model,
  wereldwijd op vijftien kilometer. Dat de bron nu als aparte teller in de
  statistieken staat maakte dit verschil zichtbaar; anders was het opnieuw
  gissen geweest tussen een fout verzoek en een ontbrekend veld.

## [0.25.1] — 2026-08-22

### Gerepareerd

- **Windschering over 0-3 km bleef leeg.** De wind op 700 hPa werd wel in de
  berekening gebruikt maar nergens opgevraagd. Dat niveau is nu toegevoegd,
  waarmee ook de draaiing met hoogte op vier niveaus rekent in plaats van
  drie.
- **De Lifted Index werd bij het gedeelde eindpunt opgevraagd met een
  modelkeuze erbij.** Dat leverde niets op. Het verzoek gaat nu naar het
  eigen GFS-eindpunt.

### Toegevoegd

- ICON-D2 en GFS tellen nu mee als aparte bronnen in de statistieken, met
  slaagpercentage en foutmelding. Die verzoeken faalden stil, waardoor niet
  te zien was of een lege waarde aan het model lag of aan een fout verzoek.
- De diagnostiek toont de nieuwe velden: bliksempotentie, opwaartse stroming,
  wolkentop, alle drie de scheringen, de draaiing en of er kwartierdata is.

## [0.25.0] — 2026-08-22

Modelvelden die er wel waren maar niet werden opgehaald.

### Toegevoegd

- **Bliksempotentie (LPI)** uit ICON-D2, een verticale integraal van de
  gekwadrateerde opwaartse snelheid gewogen met de graupelconcentratie. Dat
  is een bliksemverwachting uit het model zelf, in plaats van iets wat ik uit
  losse velden afleid.
- **Opwaartse stroming**, de maximale verticale snelheid tussen grond en tien
  kilometer. Vanaf ongeveer twintig meter per seconde kan een bui hagelstenen
  lang genoeg omhoog houden om ze fors te laten worden.
- **Wolkentop en wolkenbasis** van de convectie, zodat je ziet hoe hoog een
  bui reikt.
- **Windschering over 0-3 km** naast 0-1 en 0-6.
- **Draaiing met hoogte**: rechtsdraaiend, linksdraaiend of nauwelijks. Dat is
  de kern van wat een hodograaf laat zien, zonder dat je hem hoeft te kunnen
  lezen. Rechtsdraaiend hoort bij een omgeving waarin supercellen zich kunnen
  organiseren.

### Gewijzigd

- **CAPE en vriesniveau komen nu van kwartierwaarden** waar die beschikbaar
  zijn, in plaats van uurwaarden. Bij opbouwende convectie scheelt dat
  merkbaar in actualiteit.
- **De onweersverwachting weegt de modelvelden zwaarder** dan mijn afgeleide
  drempels. Meldt het model zeer actief onweer, dan is dat noodweer, ongeacht
  wat CAPE en schering zeggen. Komen die velden niet binnen, dan gelden de
  oude drempels gewoon.
- **De Lifted Index wordt nu bij GFS opgehaald.** Het is een GFS-veld dat
  ICON niet publiceert, en in Midden-Europa kiest Open-Meteo standaard ICON.
  Daarom bleef die waarde vijf diagnostieken lang leeg.

### Opmerking

Deze velden komen alleen van ICON-D2, dat Midden-Europa dekt met een
resolutie van twee kilometer. Daarbuiten blijven ze leeg en werkt de rest
gewoon door. De extra verzoeken staan los van het hoofdverzoek, zodat een
storing daarin de rest niet meesleept.

## [0.24.3] — 2026-08-22

### Gerepareerd

- **Validatiegegevens overleven nu een herstart.** De uitkomsten stonden
  alleen in het geheugen, waardoor twaalf uur aan metingen verdween zodra
  Home Assistant opnieuw opstartte. Ze worden nu bewaard en bij het opstarten
  teruggehaald, zodat de zelfcontrole daadwerkelijk kan opbouwen.
- Bewaren gebeurt met vertraging, zodat een reeks afrondingen kort na elkaar
  tot een schrijfactie leidt in plaats van tot tien.

## [0.24.2] — 2026-08-22

### Gerepareerd

- **Het dashboardscript bevat geen niet-ASCII tekens meer.** Het middelpunt
  dat als scheidingsteken werd gebruikt kwam er bij een gebruiker als `Â·`
  uit, doordat het bestand ergens door een editor met de verkeerde codering
  was gehaald. Alles staat nu als escape in de broncode, wat visueel niets
  verandert maar het bestand bestand maakt tegen zo'n bewerking.

### Toegevoegd

- Vier tests op het strategiebestand zelf: alleen ASCII, niet afgekapt,
  haakjes in balans, en beide strategieen worden geregistreerd. Een
  syntaxfout in dat bestand levert namelijk alleen "Timeout waiting for
  strategy element" op, wat lastig te herleiden is naar de oorzaak.

### Bij problemen met het dashboard

Krijg je die timeout, open dan `/stormchase/stormchase-strategy.js` in je
browser en controleer of het bestand eindigt op `);` en of er `Â·` of `â€"`
in staat. Zo ja, dan is het bestand onderweg beschadigd en moet het opnieuw
uit de release worden geplaatst.

## [0.24.1] — 2026-08-22

Eerste versie die op echte validatiegegevens is bijgesteld.

### Gerepareerd

- **Weersituaties werden gedetecteerd maar nooit gemeld.** De coordinator
  viel terug op de standaardlijst met situaties, de notifier op een lege
  lijst. Zolang je die instelling niet handmatig had opgeslagen werd elke
  sneeuw-, ijzel-, mist-, hitte- of vorstsituatie herkend en daarna
  weggegooid. In twaalf uur draaien werden er twee gedetecteerd en nul
  gemeld.

### Gewijzigd

- **Validatie splitst nu op horizon**: tot 15 minuten, 15 tot 45, en verder.
  De eerste metingen lieten zien waarom dat nodig is: twaalf minuten vooruit
  zat de regenvoorspelling er 7 minuten naast, 57 minuten vooruit 33 minuten.
  Dat samen middelen tot 20 minuten verbergt precies wat je wil weten.
- **Aankomstvoorspellingen worden alleen nog vastgelegd tot een uur vooruit.**
  De eerste meting gaf een aankomst van 86 minuten die er nooit kwam. Boven
  het uur is het geen voorspelling maar extrapolatie van een afstandstrend
  over een kwartier.

## [0.24.0] — 2026-08-21

Testsuite en zelfcontrole.

### Toegevoegd

- **Testsuite met 115 tests**, te draaien met `python -m pytest tests -q` en
  automatisch bij elke push. Dekt de vertaling, de onweersindices, de
  celtracking en de validatie.
- **Structuurtests** die de fouten vangen die eerder pas bij een gebruiker
  opdoken: formuliervelden met te veel argumenten, kale constantnamen als
  dictsleutel, losse namen als statement, en stappen zonder vertaling. Op de
  fout uit 0.23.0 losgelaten meldt de test meteen
  `config_flow.py:312 heeft 3 argumenten`.
- **Validatie van voorspellingen.** De integratie legt vast wat ze voorspelt
  en kijkt het later na:
  - Regen: begon het regenen wanneer we dachten?
  - Aankomst: kwam het onweer binnen de waarschuwingsafstand op het verwachte
    moment?
  - Passage: klopte de voorspelde afstand waarop een cel zou langskomen?
- Per soort komt er een samenvatting in de diagnostiek met het aantal
  voorspellingen, hoeveel er uitkwamen, en de gemiddelde en grootste
  afwijking. Daarmee zijn de drempels bij te stellen op echte metingen in
  plaats van op aannames.
- Voorspellingen die ruim over tijd zijn tellen als niet uitgekomen, zodat
  een misser niet stilzwijgend verdwijnt.

### Gewijzigd

- De modules `cel.py`, `indices.py`, `taal.py` en `validatie.py` bevatten
  bewust geen Home Assistant-imports, zodat ze los te testen zijn. Een test
  bewaakt die scheiding.

## [0.23.2] — 2026-08-21

### Gewijzigd

- **Hoofdletters kloppen nu overal.** Waarschuwingsmeldingen begonnen met een
  kleine letter, omdat het soort waarschuwing rechtstreeks uit de feed komt.
  Ook de toelichting onder de onweersverwachting en de trend achter de
  nadering begonnen klein.
- Er wordt niet langer `capitalize` gebruikt, want dat verlaagt de rest van de
  tekst: "CAPE loopt op" werd daarmee "Cape loopt op". Alleen de eerste letter
  gaat omhoog.
- De ij wordt als een letter behandeld, zoals het in het Nederlands hoort:
  "IJzel" en niet "Ijzel". Dat geldt zowel in de meldingen als op het
  dashboard.
- Midden in een zin blijft alles gewoon klein: "waarschuwing code oranje voor
  zwaar onweer met zware regen".

## [0.23.1] — 2026-08-21

### Gerepareerd

- **"Unknown error occurred" bij het instellen van de locatie.** In het
  configuratiescherm waren op drie plekken constantnamen op de verkeerde
  regel terechtgekomen, waardoor velden meerdere argumenten meekregen waar er
  een verwacht werd. Het ergste geval zat in de trackerkeuze zelf, wat precies
  de stap is waar de fout opdook.
- Twee instellingen ontbraken daardoor in het formulier: het tijdvenster voor
  de ringen en de keuze welke weersituaties gemeld worden. Ze werkten wel via
  hun standaardwaarden, maar waren niet aan te passen.
- Het verversingsinterval werd gewist zodra je terugschakelde naar de
  thuislocatie.

### Gewijzigd

- Het meldingsformulier is opnieuw opgezet en gegroepeerd: waarheen, onweer,
  regen, wind, weersituaties, vooruitzicht, wanneer, en de vorm van de
  melding.

## [0.23.0] — 2026-08-21

Vier toevoegingen voor het chasen zelf.

### Celtracking

- De inslagen worden geclusterd tot cellen en het zwaartepunt van de
  dichtstbijzijnde wordt over tijd gevolgd. Daaruit volgt de richting waarheen
  de bui trekt, de snelheid, en waar en wanneer hij je passeert.
- Nieuwe sensoren: `celrichting`, `celsnelheid`, `passageafstand` en
  `passage_over`.
- Dit lost op dat de afstand tot de dichtstbijzijnde inslag van bui naar bui
  springt. Een cel die 15 km ten zuiden langsschampt levert nu die 15 km op,
  in plaats van een afstand die heen en weer stuitert.
- Clusteren gebeurt op een raster van een kwart graad met samenvoeging van
  buurvakjes, zodat een cel die net over een rasterlijn valt niet in tweeen
  wordt geknipt. Dat scheelt een berekening van elke inslag tegen elke
  andere, wat bij honderden inslagen per minuut telt.
- Verspringt het zwaartepunt meer dan veertig kilometer, dan is er een andere
  cel dichterbij gekomen en begint het spoor opnieuw.

### Inslagfrequentie

- `sensor.stormchase_inslagfrequentie` telt de inslagen per minuut, met in
  het attribuut `trend` of het toeneemt of afneemt. Een cel die aantrekt
  verraadt zich in de flitsfrequentie voordat de afstand iets doet.

### 30/30-regel

- `binary_sensor.stormchase_schuilen` gaat aan zodra er onweer binnen tien
  kilometer is, wat overeenkomt met dertig seconden tussen flits en donder,
  en blijft aan tot dertig minuten na de laatste inslag binnen die afstand.
  Juist de eerste en laatste inslagen van een bui slaan het verst van de kern
  in.
- `sensor.stormchase_veilig_over` telt af. Er komt een melding bij het ingaan
  en bij het aflopen, en op het dashboard een rode banner bovenaan.

### Meldingen

- Elke melding krijgt een knop naar het dashboard.
- Optioneel gaan meldingen over gevaar door de stille modus heen, als critical
  alert. Dat werkt alleen als je de companion-app daar toestemming voor hebt
  gegeven. Staat standaard uit.
- Onweersmeldingen noemen nu wat de cel doet: "Cel trekt naar het NO met 47
  km/u en passeert over 18 minuten op 6 km. 8 inslagen per minuut."

## [0.22.1] — 2026-08-21

### Gerepareerd

- **Samengestelde waarschuwingen werden half vertaald.** Een waarschuwing
  noemt vaak meer dan een verschijnsel tegelijk, zoals "heavy thunderstorms
  with heavy rain". De vertaler pakte een enkel trefwoord en liet de rest
  weg; dat wordt nu "zwaar onweer met zware regen". Bij drie onderdelen:
  "zwaar onweer met hagel en harde wind".
- Overlappende treffers tellen niet dubbel, dus "heavy rain" wordt niet
  daarna nog eens als "rain" meegenomen.
- Extra termen toegevoegd voor zwaar en lokaal onweer.

## [0.22.0] — 2026-08-21

### Toegevoegd

- **Melding zodra het vooruitzicht opschaalt.** Gaat de verwachting van kans
  op onweer naar kans op zwaar onweer, of naar noodweer, dan krijg je
  bericht met de toelichting erbij: "Kans op zwaar onweer in de komende uren.
  Veel energie, onstabiel, schering sterk."
- Alleen omhoog en alleen over de ingestelde drempel heen. Zakt het weer, dan
  kan een volgende opschaling opnieuw gemeld worden. Instelbaar vanaf kans op
  onweer, zwaar onweer of noodweer; standaard vanaf zwaar onweer.
- Deze melding komt ook door tijdens het rijden. Hij gaat over de komende
  uren en over de hele omgeving, en juist onderweg wil je weten dat de dag
  omslaat.

### Gewijzigd

- **Het dagelijkse weerbericht toont het oordeel** in plaats van de ruwe
  CAPE-waarde. Bij rustig weer een korte regel, anders met toelichting en de
  kansen op rotatie en hagel als die noemenswaardig zijn.
- `sensor.stormchase_onweersverwachting` draagt de ernst als attribuut
  `verwachting_rang`, van 0 voor geen onweer tot 4 voor noodweer.

## [0.21.0] — 2026-08-21

Getallen kregen betekenis.

### Toegevoegd

- **`sensor.stormchase_onweersverwachting`** vat de hele situatie samen in
  een oordeel: geen onweer verwacht, kleine kans op onweer, kans op onweer,
  kans op zwaar onweer, of kans op noodweer. Met een toelichting erbij die
  zegt waarom.
- Het oordeel kijkt naar de combinatie, niet naar een enkel getal. Energie
  zonder onstabiliteit levert niets op, en energie zonder windschering
  hooguit een losse bui die zichzelf binnen een uur opruimt.
- De losse waarden op het dashboard tonen nu hun betekenis groot en het getal
  klein: "Sterk" met daaronder "Schering 0-6 km · 61 km/u", en "Stabiel" met
  "Stabiliteit · Total Totals 41,3".
- In de attributen staat per onderdeel de duiding: energie, stabiliteit,
  windschering en vriesniveau.

### Gebruikte drempels

- Energie: nauwelijks tot 150, weinig tot 500, matig tot 1500, veel tot 2500,
  daarboven zeer veel.
- Stabiliteit op de Lifted Index, of op Total Totals als die ontbreekt:
  stabiel onder 44, licht onstabiel tot 50, onstabiel tot 56, daarboven
  sterk onstabiel.
- Schering: zwak tot 25, matig tot 50, sterk tot 72, daarboven
  supercelwaardig.

## [0.20.3] — 2026-08-21

### Gerepareerd

- **Chase-potentie kwam structureel te laag uit.** Open-Meteo levert de
  Lifted Index niet voor elke locatie of elk model; bij een lege waarde viel
  dat onderdeel weg en misten er dertig punten. Ontbreekt hij, dan wordt nu
  de Total Totals index gebruikt, die ongeveer hetzelfde zegt over de
  stabiliteit. Het attribuut `stabiliteit_via` laat zien welke van de twee
  gebruikt is.
- Een vlakke afstandsreeks leverde `-0,0 km/u` op. Dat is nu gewoon nul.

### Toegevoegd

- De diagnostiek bevat een steekproef van de gebiedsnamen zoals MeteoAlarm ze
  schrijft, in het veld `gebieden_in_land`. Daarmee valt na te gaan of het
  regiofilter niets vindt omdat er niets is, of omdat de namen niet op elkaar
  aansluiten.

## [0.20.2] — 2026-08-21

### Toegevoegd

- **Zichtbaar wanneer het regiofilter waarschuwingen weglaat.** Zijn er wel
  waarschuwingen in het land maar geen voor jouw omgeving, dan verschijnt er
  een grijze tegel met het aantal en de namen waarop is gefilterd. Zonder dat
  lijkt een leeg waarschuwingsblok alsof er niets speelt, terwijl er net tien
  kunnen zijn weggelaten.
- `sensor.stormchase_waarschuwingsniveau` draagt nu ook de attributen
  `aantal_in_land` en `gefilterd_op`.

## [0.20.1] — 2026-08-21

### Gewijzigd

- **Het soort waarschuwing wordt vertaald.** MeteoAlarm levert dat als vrije
  Engelse tekst, waardoor er in een verder Nederlands bericht ineens
  "heavy rain" stond. Dat is nu "zware regen".
- De vertaling gebeurt bij de bron, dus zowel het weerbericht, de melding als
  het dashboard tonen Nederlands. De oorspronkelijke term blijft bewaard in
  het attribuut `soort_origineel`.
- Herkenning gaat op trefwoord en van specifiek naar algemeen, want de
  formulering verschilt per land: het ene instituut schrijft "heavy rain",
  het andere "rain-flood" of "severe thunderstorms". Zo wordt
  "freezing rain" ijzel en niet regen.
- Wordt een term niet herkend, dan blijft de oorspronkelijke tekst staan.
  Liever een Engelse term die klopt dan een Nederlandse die de lading niet
  dekt.

## [0.20.0] — 2026-08-21

### Toegevoegd

- **Dagelijks weerbericht**, standaard om 07:00 en 13:00. Beide tijden zijn
  instelbaar en het geheel is uit te zetten. Zet je ze gelijk, dan hou je er
  een over.
- Het bericht bundelt wat de integratie al weet: officiele waarschuwingen,
  het weer nu, de verwachting voor vandaag, de neerslag voor de komende twee
  uur en onweer of de kans daarop. Ben je niet thuis, dan staat je adres
  eronder.
- Regels die niets toevoegen worden weggelaten. Bij rustig weer hou je drie
  regels over; bij onweer wordt het vanzelf uitgebreider.
- Nieuwe service `stormchase.send_briefing` om het bericht nu te sturen, los
  van het schema.

### Opmerking

Het weerbericht gaat langs de wachttijd en de stilstandcontrole heen: je hebt
er zelf om gevraagd op een vast tijdstip, dus dan hoort het te komen. Het
stiltevenster geldt er ook niet voor, dus zet de ochtendtijd niet vroeger dan
je wakker wil worden.

## [0.19.0] — 2026-08-21

Meldingen voor vijf extra weersituaties.

### Toegevoegd

- **Sneeuw**, met temperatuur, hoeveelheid per uur en windstoten erbij als er
  sprake is van sneeuwjacht.
- **IJzel en onderkoelde regen**, met de waarschuwing dat wegen glad kunnen
  worden.
- **Dichte mist**, met de luchtvochtigheid.
- **Hitte**, standaard vanaf 30 graden, met de gevoelstemperatuur als die
  noemenswaardig afwijkt.
- **Vorst**, standaard vanaf 0 graden, idem.
- Alle vijf zijn per stuk aan en uit te zetten, en de drempels voor hitte en
  vorst zijn instelbaar.

### Hoe ze zich gedragen

- Elke situatie meldt bij het **intreden**, niet zolang hij duurt. Bij vorst
  zou je anders elk half uur bericht krijgen tot de dooi invalt.
- Elke situatie houdt een **eigen wachttijd** bij, zodat sneeuw geen
  vorstmelding kan tegenhouden.
- IJzel, sneeuw en mist komen ook door **tijdens het rijden**, want die gaan
  over gevaar onderweg. Hitte en vorst wachten tot je ergens bent, net als
  regen.
- Bij een herstart wordt de eerste ronde alleen vastgelegd, zodat je geen
  bericht krijgt over iets dat al liep.

### Gewijzigd

- Alleen onweersmeldingen delen nog de hoofdwachttijd. Regen, wind en de
  weersituaties hebben elk hun eigen teller, zodat ze elkaar niet blokkeren.

## [0.18.1] — 2026-08-21

### Gerepareerd

- **"Regen over X min" terwijl het regende.** De huidige intensiteit werd
  bepaald uit een enkel tijdvak van vijf minuten. Viel dat net in een dipje
  tussen twee buien, dan gold het als droog terwijl je nat werd. Er wordt nu
  gekeken naar het zwaarste tijdvak in de tien minuten rond dit moment.

### Toegevoegd

- Het dashboardscript logt zijn eigen versie in de browserconsole:
  `STORMCHASE strategie geladen · v0.18.1`. Zo is meteen te zien of je het
  nieuwe script hebt of nog een oude uit de cache, in plaats van dat je dat
  moet afleiden uit gewijzigde labels op het dashboard.

## [0.18.0] — 2026-08-21

### Gewijzigd

- **De radar staat nu bovenaan over de volle breedte.** In een kolom van
  halve breedte werd de kaart laag, terwijl het bij celdetectie juist om
  oppervlak gaat: je wil de bui zien liggen ten opzichte van waar je bent.
  Op een breed scherm wordt hij daardoor ongeveer anderhalf keer zo hoog.
- De overige kaarten, Blitzortung, Buienradar en Windy, blijven in de
  rechterkolom.
- Nieuwe strategie-opties: `radar_boven: false` zet de radar terug in de
  kolom, en `radar_ratio` legt de verhouding vast.

## [0.17.1] — 2026-08-21

### Gerepareerd

- **Browser bleef het oude dashboardscript gebruiken.** De URL van het script
  droeg alleen het versienummer, en bij een update via HACS bleef de oude URL
  soms in de bronnenlijst staan. De browser haalde dan netjes het bestand uit
  zijn cache, met als gevolg dat reparaties aan het dashboard onzichtbaar
  bleven tot je handmatig hard ververste.
- De URL bevat nu ook de starttijd van Home Assistant, dus na elke herstart
  is hij anders en moet de browser het script opnieuw ophalen. De
  bronnenlijst wordt daarbij bijgewerkt in plaats van dat er een tweede regel
  bij komt.

### Wat dit niet oplost

Tussen twee herstarts door blijft de URL gelijk, want die staat vast in de
bronnenlijst. Wijzig je het dashboard zonder te herstarten, dan is een harde
ververs nog steeds nodig.

## [0.17.0] — 2026-08-21

### Gewijzigd

- **De ronde loopt nu elke tien seconden in plaats van elke dertig.** Afstand,
  richting, ringen, trend en de stilstandbepaling volgen daardoor sneller.
  Die ronde leest alleen lokale toestanden en rekent wat door, dus er gaan
  geen extra verzoeken naar buiten.
- Nieuwe instelling **Verversingsinterval**, van vijf tot honderdtwintig
  seconden.
- De bewaarde reeksen zijn meegegroeid, zodat ze bij tien seconden nog steeds
  ruim een uur aan locatiepunten en een halfuur aan afstandsmetingen dekken.

### Ongewijzigd

De externe bronnen houden hun eigen ritme: weerparameters elk half uur,
neerslag elke vijf minuten, waarschuwingen elk kwartier. Die vaker bevragen
levert niets op, want ze verversen zelf niet sneller.

## [0.16.0] — 2026-08-21

Eerste versie die tijdens een echt onweer is nagelopen.

### Gerepareerd

- **Het dashboard mengde twee maatstaven.** De afstandstegel toonde de waarde
  van de Blitzortung-sensor, gemeten vanaf het vaste punt daar, terwijl de
  aankomsttijd rekende met de herberekende afstand vanaf jouw positie. Bij
  een verschil van 274 kilometer tussen die twee punten leverde dat een
  onweer op 44 km met een aankomsttijd van drie uur op.
- Nieuwe sensoren `sensor.stormchase_afstand` en `sensor.stormchase_azimut`
  met de herberekende waarden. Het dashboard gebruikt die nu, en valt alleen
  terug op de bronsensor als ze er niet zijn. Het attribuut `gemeten_via`
  laat zien welke van de twee je ziet.
- De tegel met het aantal inslagen toont nu onze eigen telling in plaats van
  de teller van de bron, zodat hij bij de afstanden ernaast hoort.
- **De neerslaggrafiek toonde 24 uur terug in plaats van 2 uur vooruit.**
  Apexcharts kijkt standaard achteruit, terwijl deze reeks in de toekomst
  ligt. Venster en startpunt staan nu goed.
- De aankomsttijd is een heel getal in plaats van 184.0, en boven de
  anderhalf uur wordt hij in uren getoond.

### Wat er tijdens het onweer goed ging

De herberekening werkte: 110 geo_location entiteiten, afstand en richting
bepaald vanaf de tracker in plaats van vanaf het vaste punt van Blitzortung.
De stilstanddetectie klopte, de regenmelding is verstuurd en alle bronnen
bleven foutloos.

## [0.15.0] — 2026-08-21

### Toegevoegd

- **Adres op het dashboard.** Een optionele adressensor, zoals de
  `geocoded_location` van de companion-app, wordt overgenomen als attribuut
  `adres` op `sensor.stormchase_actieve_locatie` en getoond op het dashboard.
  Coordinaten zeggen weinig; een plaatsnaam maakt in een oogopslag duidelijk
  waar de integratie naar kijkt.
- De config flow raadt de sensor op het achtervoegsel `_geocoded_location`,
  dus meestal hoef je niets in te vullen.
- De locatietegel verschijnt nu ook als je thuis bent, mits er een adres
  bekend is. Zonder adres blijft hij weg zolang je thuis bent, want dan voegt
  hij niets toe.

## [0.14.1] — 2026-08-21

### Gerepareerd

- **Onzinnige reissnelheid na het opstarten.** Zolang een device_tracker nog
  niet geladen is valt de locatie terug op je thuisadres. Zodra de tracker
  daarna verschijnt springt de positie, en die sprong werd als beweging
  gelezen: in de praktijk waarden van tienduizenden kilometers per uur, met
  als gevolg dat je onterecht als onderweg gold en geen meldingen kreeg.
  - Bij een wisseling van locatiebron wordt de reeks nu gewist.
  - Snelheden boven 400 km/u worden genegeerd, want die komen van een
    verspringende positie en niet van beweging. Vangt ook een foutieve
    GPS-fix midden in een sessie af.
- **Stilstaan vanaf het opstarten gold tien minuten als onderweg.** De
  nalooptijd is bedoeld om het stoplicht af te vangen na echt rijden. Ben je
  sinds de start nooit boven de drempel geweest, dan sta je gewoon stil.
- **Waarschuwingen bleven een kwartier op het verkeerde land staan.** De
  landbepaling werd bij het opstarten met de thuislocatie gedaan en pas bij
  de volgende ronde gecorrigeerd. Zodra de locatie bruikbaar wordt of meer
  dan een halve graad verschuift, wordt nu meteen opnieuw bepaald.

## [0.14.0] — 2026-08-21

### Gewijzigd

- **Onderweg wordt nu op snelheid bepaald, niet op afstand.** De vorige
  aanpak keek of je binnen een kilometer van je vorige positie bleef. Dat
  ging twee kanten op mis: stilstaan in de file telde als ter plaatse,
  terwijl een wandelaar die een blokje van iets meer dan een kilometer om
  ging als onderweg gold. Boven de ingestelde snelheid, standaard 30 km/u,
  ben je onderweg.
- Je telt pas weer als ter plaatse zodra je die drempel een tijd lang niet
  meer gehaald hebt, standaard tien minuten. Zo krijg je niet bij elk
  stoplicht een reeks meldingen.
- Levert je tracker zelf een snelheid, zoals de companion-app doet, dan
  wordt die gebruikt. Anders wordt de snelheid afgeleid uit de
  locatiepunten van de laatste drie minuten.
- Nieuwe instelling **Onderweg vanaf snelheid**.
- `binary_sensor.stormchase_onderweg` krijgt het attribuut `snelheid_kmh`,
  en de dashboardtegel toont die snelheid.

### Getest gedrag

Wandelen op 5 km/u en fietsen op 22 km/u tellen als ter plaatse. Rijden op
100 km/u niet, en na het parkeren duurt het precies tien minuten voordat de
meldingen weer doorkomen. Stilstaan in de file blijft onderweg.

## [0.13.0] — 2026-08-21

### Toegevoegd

- **Bliksemafstanden worden herberekend vanaf je eigen positie.** De
  Blitzortung-integratie rekent vanaf een vast punt dat je daar instelt; ben
  je ergens anders, dan klopt die afstand niet voor jou. De coordinaten in de
  attributen van de `geo_location` entiteiten zijn wel absoluut, dus daaruit
  wordt de juiste afstand en richting afgeleid.
  - Afstand, azimut, de drie ringen en het aantal markers komen dan allemaal
    uit die herberekening.
  - De naderingssnelheid rekent mee met dezelfde maatstaf, zodat de trend
    niet verspringt bij het omschakelen.
- Het attribuut `afstand_via` op `sensor.stormchase_actieve_locatie` laat
  zien welke bron actief is: `herberekend` of `sensor`.
- De waarschuwing over een afwijkend meetpunt verdwijnt zodra de
  herberekening actief is, want dan is het probleem opgelost.

### Waarom dit uitmaakt

Meet Blitzortung vanaf Lochem terwijl jij bij Trier staat, dan meldt de bron
onweer op 207 kilometer terwijl er een inslag op 6 kilometer ligt, en blijven
alle drie de ringen op nul staan.

### Voorwaarde

Dit werkt alleen als je Blitzortung-integratie `geo_location` entiteiten
aanmaakt met coordinaten in de attributen. Doet hij dat niet, dan blijft de
oude werkwijze gelden en blijven de afstanden gebonden aan het vaste punt.

## [0.12.1] — 2026-08-21

### Toegevoegd

- **Controle of beide integraties vanaf hetzelfde punt meten.** De
  Blitzortung-integratie heeft geen entiteit die haar positie toont, waardoor
  niet te zien was of de bliksemafstanden bij het getoonde weer horen. De
  instellingen van die integratie worden nu uitgelezen en de posities
  vergeleken.
- `sensor.stormchase_actieve_locatie` krijgt de attributen
  `blitzortung_meet_vanaf` en `afwijking_km`. Bij meer dan vijf kilometer
  verschil komt er een `let_op` bij en verschijnt er een tegel op het
  dashboard.
- Ook zichtbaar in de diagnostiek.

### Waarom dit ertoe doet

Volgt Stormchase je telefoon en Blitzortung nog je thuisadres, dan zie je
onweer op zeven kilometer terwijl dat zeven kilometer van huis is en niet van
waar je staat. Beide integraties moeten dezelfde locatiebron gebruiken.

## [0.12.0] — 2026-08-21

### Toegevoegd

- **Afstandsringen werken nu ook zonder geo_location.** Niet elke
  Blitzortung-installatie maakt per inslag een `geo_location` entiteit aan,
  en zonder die entiteiten bleven de drie ringen permanent op nul staan. De
  integratie houdt de inslagen nu zelf bij: elke keer dat de afstandssensor
  verspringt is dat een nieuwe inslag, en die worden geteld binnen een
  instelbaar tijdvenster.
- De telling gebeurt via een luisteraar op de afstandssensor in plaats van
  via de ophaalronde van dertig seconden, want bij een actieve bui komen er
  meerdere inslagen per minuut binnen.
- Nieuwe instelling **Tijdvenster voor de ringen**, standaard 120 minuten,
  zodat het aansluit op het venster van je Blitzortung-integratie.
- Elke ringsensor draagt het attribuut `telling_via`: `geo_location` als die
  entiteiten er zijn, `afstandssensor` bij de terugval, `geen` als er niets
  te tellen valt.

### Opmerking

`geo_location` blijft nauwkeuriger, want dat kent alle inslagen binnen de
radius. De terugval ziet alleen wat de afstandssensor toont, en die springt
naar de dichtstbijzijnde inslag; twee inslagen op vrijwel dezelfde afstand
tellen dan als een. Het geeft een goed beeld van de activiteit, maar geen
exact aantal.

## [0.11.0] — 2026-08-21

Meldingen over het weer op je eigen plek.

### Toegevoegd

- **Windmelding.** Bericht zodra de windstoten op je locatie boven de
  ingestelde drempel komen, standaard 60 km/u. De tekst schaalt mee: harde,
  krachtige of zware windstoten. Alleen bij de overgang, dus niet elk half
  uur opnieuw zolang het waait.
- `sensor.stormchase_windstoten` met de actuele windstoten.
- **Stilstanddetectie.** `binary_sensor.stormchase_onderweg` staat aan zolang
  je in beweging bent, en uit zodra je langer dan de ingestelde tijd binnen
  een kilometer van dezelfde plek blijft. Het attribuut
  `stil_sinds_minuten` laat zien hoe lang dat al zo is.
- **Meldingen over regen en wind wachten tot je ergens bent.** Standaard aan,
  met een venster van tien minuten. Tijdens het rijden is een bericht over
  regen hier alweer achterhaald voor je het leest.
- Op het dashboard een tegel met de windstoten en een die laat zien of je
  onderweg bent of ter plaatse, met de tijd erbij.

### Bewust niet gefilterd

Onweer binnen de waarschuwingsafstand en officiele weerwaarschuwingen komen
altijd door, ook onderweg. Die gaan over gevaar, en juist in de auto wil je
weten dat er onweer voor je ligt.

## [0.10.1] — 2026-08-21

### Gerepareerd

- **Dashboard vond de helft van de entiteiten niet.** Entiteiten die in
  verschillende versies zijn aangemaakt kunnen door elkaar lopen: de oudere
  zonder ruimtenaam in de entity-id, de nieuwere met. De strategie leidde een
  enkel voorvoegsel af en paste dat op alles toe, waardoor precies die ene
  groep wegviel. De vertaling gaat nu per entiteit, zonder gedeelde aanname.
  Langere namen worden eerst vervangen, zodat `stormchase_cape` niet het
  begin van `stormchase_cape_piek_12_uur` opeet.
- **Waarschuwingen bleven op het thuisland staan.** Bij het opstarten is een
  device_tracker soms nog niet geladen; de landbepaling viel dan terug op de
  thuislocatie en onthield dat. Zo'n voorlopige uitkomst wordt nu niet meer
  bewaard.

## [0.10.0] — 2026-08-21

### Gewijzigd

- **Kaarten passen zich aan de schermbreedte aan.** De strategie draait in de
  browser en leest de breedte uit. Onder de 700 pixels krijgen de kaarten een
  staande verhouding, waarbij de iRadar-kaart anderhalf keer zo hoog wordt als
  breed in plaats van een strookje. De kaartenkolom pakt op een telefoon
  bovendien de volle breedte.
- **Het zwaarweerblok staat er nu altijd**, ook bij nul. Juist het oplopen
  van rotatie- en hagelkans is wat je wil zien aankomen. Grijze iconen maken
  duidelijk dat er niets speelt.
- Windschering over 0-1 km en de Total Totals index staan er nu ook bij; het
  vriesniveau kleurt groen binnen het gunstige venster voor hagel.

### Toegevoegd

- **Blok "Alle waarden"** onderaan met elke entiteit die de integratie
  levert. Vangnet voor alles zonder eigen tegel, en nieuwe sensoren in een
  volgende versie verschijnen er vanzelf in. Uit te zetten met
  `alle_waarden: false` in de strategie-opties.
- Strategie-optie `map_ratio` om de verhouding van de kaarten zelf vast te
  zetten, ongeacht schermbreedte.

## [0.9.0] — 2026-08-21

Rotatie- en hagelkans.

### Wat dit wel en niet is

Rotatie en hagel worden **niet gedetecteerd**. Rotatie vaststellen vraagt
dopplerradar en hagel vraagt dual-polarisatie; die ruwe data publiceert geen
enkele vrij beschikbare bron. Wat hier is toegevoegd berekent of de
*omgeving* rotatie en hagel toelaat, zoals een stormjager dat 's ochtends uit
een sondering afleidt. Een hoge score betekent dat buien die zich vormen zich
zo kunnen gedragen, niet dat er nu iets draait.

### Toegevoegd

- `sensor.stormchase_rotatiekans`, het product van CAPE en de windschering
  over 0-6 km. Beide zijn nodig: zonder energie gebeurt er niets, zonder
  schering roteert een bui niet.
- `sensor.stormchase_hagelkans`, het product van CAPE, windschering en de
  hoogte van het vriesniveau. Ligt dat te hoog, dan smelt hagel voor hij de
  grond haalt; ligt het te laag, dan is de bui meestal te zwak.
- `sensor.stormchase_windschering_0_6_km` en `_0_1_km`, berekend als
  vectorverschil tussen de wind aan de grond en op 500 respectievelijk 850
  hPa. Draaiende wind levert schering op, ook bij gelijke snelheid, en dat
  draaien is wat een bui aan het roteren brengt.
- `sensor.stormchase_vriesniveau` en `sensor.stormchase_total_totals_index`.
- Beide kansen dragen hun opbouw als attribuut, zodat je kunt zien waar een
  getal vandaan komt.
- Op het dashboard verschijnt een blok met rotatie, hagel, schering en
  vriesniveau, maar alleen als er iets te melden valt.

### Gebruikte drempels

- Windschering 72 km/u over 0-6 km: klassieke grens waarboven supercellen
  mogelijk worden.
- CAPE 2000 J/kg voor rotatie, 2500 voor hagel.
- Vriesniveau tussen 2000 en 3500 meter is het gunstige venster voor hagel.
- Meldt het model zelf onweer met hagel, WMO-code 96 of 99, dan komt de
  hagelkans op minimaal 60 procent.

## [0.8.0] — 2026-08-21

### Toegevoegd

- **Diagnostiek.** Bij de integratie staat nu een knop *Diagnostische
  gegevens downloaden*. Het bestand bevat de instellingen, de actuele
  waarden van alle onderdelen en statistieken over hoe de externe bronnen
  zich hebben gedragen. Bedoeld om te delen bij een probleem.
- **Statistieken** die vanaf het opstarten worden bijgehouden:
  - Per bron het aantal geslaagde en mislukte ophaalrondes, het
    slaagpercentage, en de laatste foutmelding met tijdstip.
  - Welke neerslagbron er is gebruikt, Buienradar of Open-Meteo, en hoe
    vaak. Zo zie je of de terugval vaker aanslaat dan bedoeld.
  - Hoeveel events er zijn afgevuurd en hoeveel meldingen er zijn verstuurd
    of mislukt.
  - Bij de waarschuwingen: hoeveel er landelijk actief waren, hoeveel er na
    filtering overbleven en op welke namen is gefilterd.
  - De laatste zestig afstandsmetingen met de berekende naderingssnelheid,
    om achteraf te kunnen beoordelen of de trend klopte.
- Het diagnosebestand telt hoeveel `geo_location` markers er zijn en hoeveel
  daarvan bij het ingestelde patroon passen. Draaien er twee
  Blitzortung-integraties naast elkaar, dan is dat hier meteen zichtbaar.

### Privacy

Coordinaten worden afgerond tot twee decimalen, ongeveer een kilometer.
De gevolgde device_tracker, handmatige coordinaten en de namen van je
meldingsdiensten worden weggelaten.

## [0.7.1] — 2026-08-21

### Gerepareerd

- **Dashboard bleef leeg bij een apparaat in een ruimte.** Home Assistant zet
  de ruimtenaam voor de entity-id zodra je het apparaat aan een ruimte
  toewijst: `sensor.woonkamer_stormchase_cape` in plaats van
  `sensor.stormchase_cape`. De strategie ging uit van het tweede en vond
  daardoor niets. Het voorvoegsel wordt nu herkend en overal toegepast.
- **Waarschuwingen waren landelijk in plaats van lokaal.** Zonder regiofilter
  kwamen alle waarschuwingen van een heel land binnen, veertig stuks in het
  geval van Duitsland, en die konden over een gebied duizend kilometer
  verderop gaan. De landbepaling haalt nu ook de namen van je stad, streek en
  provincie op, en filtert de feed daarop terug naar je eigen omgeving. Een
  handmatig ingevuld regiofilter gaat nog steeds voor.
- Twee nieuwe attributen op `sensor.stormchase_waarschuwingsniveau`:
  `gefilterd_op` laat zien welke namen zijn gebruikt en `aantal_in_land`
  hoeveel er in het hele land actief zijn.

## [0.7.0] — 2026-08-21

### Toegevoegd

- **Waarschuwingen volgen nu ook je locatie.** Het land staat standaard op
  automatisch: de integratie zoekt op in welk land je bent en haalt de
  MeteoAlarm-feed van dat land op. Rijd je Duitsland binnen, dan krijg je
  Duitse waarschuwingen. Handmatig een land kiezen kan nog steeds.
- Het gevonden land staat in het attribuut `land` van
  `sensor.stormchase_waarschuwingsniveau`.

### Gewijzigd

- Het land wordt alleen opnieuw opgezocht als je meer dan ongeveer vijftig
  kilometer verplaatst bent, zodat er niet elk kwartier een verzoek uitgaat.
- Voor landen zonder MeteoAlarm-feed blijft de sensor leeg in plaats van een
  fout te geven.

## [0.6.0] — 2026-08-21

Weerbericht en officiele waarschuwingen.

### Toegevoegd

- **Weerentiteit `weather.stormchase`** met de actuele omstandigheden en een
  verwachting per uur en per dag, op de locatie die de integratie gebruikt.
  Volgt de integratie een device_tracker, dan reist het weerbericht mee.
  Bron is Open-Meteo; er is geen API-sleutel nodig.
- **Officiele weerwaarschuwingen via MeteoAlarm**, de Europese koepel waar
  onder meer het KNMI aan levert. Werkt daardoor in heel Europa in plaats van
  alleen in Nederland.
  - `sensor.stormchase_waarschuwingsniveau` toont groen, geel, oranje of
    rood, met alle actieve waarschuwingen als attribuut.
  - `binary_sensor.stormchase_weerwaarschuwing` is aan zolang er een geldt.
  - Instelbaar: het land, een optioneel filter op regionaam, vanaf welk
    niveau je bericht wil en of er gemeld moet worden.
  - Event `stormchase_alert` per nieuwe waarschuwing, elk hoogstens een keer.
- Op het dashboard: een gekleurde banner bovenaan bij een actieve
  waarschuwing, en een weerkaart met uurverwachting.

### Opmerking

Waarschuwingsmeldingen negeren de wachttijd en het stiltevenster. Ze komen
van een nationale weerdienst en gaan over gevaar; elke waarschuwing wordt
bovendien maar een keer gemeld, dus herhaling is geen risico.

## [0.5.0] — 2026-08-21

Neerslagverwachting erbij.

### Toegevoegd

- **Regenmelding.** Je krijgt bericht wanneer er binnen de ingestelde tijd
  regen aankomt, standaard tien minuten vooruit. De melding noemt de zwaarte
  en de piekintensiteit: "Over ongeveer 10 minuten flinke bui, tot 6,2 mm/u."
- **Bron: Buienradar.** De neerslagtekst geeft per vijf minuten een
  verwachting voor de komende twee uur, op exacte coordinaten. Buiten het
  radarbereik valt de integratie automatisch terug op de kwartierwaarden van
  Open-Meteo; welke bron actief is staat in de attributen.
- Nieuwe sensoren: `regen_begint_over`, `neerslagintensiteit` en
  `neerslagpiek_2_uur`. De eerste draagt de volledige verwachting als
  attribuut, zodat je er zelf op kunt bouwen.
- Nieuwe binary sensor `regen_verwacht`, aan bij regen nu of binnenkort.
- Event `stormchase_rain_incoming`, dat alleen bij de overgang van droog naar
  "komt eraan" afgaat.
- Op het dashboard: een neerslagblok met de stand van zaken en een grafiek
  van de komende twee uur, plus een badge met de tijd tot de eerste druppel.
- Instelbaar bij de meldingen: aan of uit, hoeveel minuten vooruit, en vanaf
  welke intensiteit het meetelt zodat motregen geen bericht oplevert.

### Gewijzigd

- Regen en onweer hebben elk hun eigen wachttijd, zodat een regenmelding geen
  onweerswaarschuwing kan tegenhouden.

## [0.4.0] — 2026-08-21

Meldingen zitten nu in de integratie zelf.

### Toegevoegd

- **Ingebouwde meldingen.** Geen losse automatisering of blueprint meer
  nodig: kies bij het instellen een of meer notify-diensten en de integratie
  stuurt zelf berichten bij onweer. Instelbaar zijn de maximale afstand, of
  je ook bij nadering wil melden, of je bericht krijgt als het weer over is,
  de titel, een wachttijd tegen herhaling en een stiltevenster.
- **Schakelaar `switch.stormchase_meldingen`** om de meldingen tijdelijk uit
  te zetten zonder de instellingen aan te raken. De stand blijft bewaard na
  een herstart en staat als kaart op het dashboard.
- **Service `stormchase.test_notification`** die een proefmelding stuurt,
  langs alle drempels en wachttijden heen, om te controleren of de berichten
  aankomen.
- De meldingstekst noemt de windrichting voluit, plus de trend en de
  geschatte aankomsttijd als die bekend zijn.

### Opmerking

De blueprint blijft in de repo staan voor wie meer wil dan de ingebouwde
meldingen bieden, bijvoorbeeld eigen voorwaarden of een ander berichtformaat.
Gebruik ze niet allebei tegelijk, anders krijg je dubbele berichten.

## [0.3.0] — 2026-08-21

Herontwerp van het dashboard.

### Toegevoegd

- **Statusregel bovenaan** die de situatie samenvat: RUSTIG, ACTIEF, NADERT
  of ONWEER NABIJ. Kleur, icoon en toelichting volgen de ernst, zodat een
  rustige avond er anders uitziet dan een naderende cel.
- **Badges** bovenaan de view met afstand, aankomsttijd en chase-potentie.
  Die verschijnen alleen als er waarde in zit.
- Chase-potentie krijgt een tekstuele duiding naast het percentage.

### Gewijzigd

- Sensoren zonder waarde tonen een streepje in plaats van `unknown km`.
- Iconen worden grijs zolang een waarde nul of onbekend is; kleur betekent nu
  dat er daadwerkelijk iets aan de hand is.
- Het kompas verschijnt alleen als er een richting bekend is.
- De azimut-tegel toont de windrichting groot en de graden klein, in plaats
  van andersom.
- Naderingssnelheid staat nu tussen de kerncijfers in plaats van in een
  aparte rij.
- Cijfers gebruiken vaste breedte, zodat de layout niet meer verspringt bij
  elke update.
- Kleiner lettertype en strakkere afstanden in de labels.
- De kaarten in de rechterkolom zijn lager, zodat de kolom beter in beeld
  past.

## [0.2.3] — 2026-08-20

### Gerepareerd

- **CAPE-grafiek gaf een configuratiefout.** De grafiek definieerde twee
  y-assen, maar de CAPE-serie kreeg er geen toegewezen. Apexcharts-card eist
  dat elke serie aan een as hangt zodra er meer dan een as bestaat. Beide
  series krijgen nu expliciet een as.
- Is de chase-potentie niet beschikbaar, dan blijft er een enkele serie over
  en wordt de assen-definitie helemaal weggelaten in plaats van een
  ongebruikte tweede as te laten staan.

## [0.2.2] — 2026-08-20

### Gerepareerd

- **Dashboard gaf 'Timeout waiting for strategy element'.** Het script werd
  wel geserveerd, maar `add_extra_js_url` alleen bleek niet te garanderen
  dat de frontend het op tijd laadt. De integratie registreert het script nu
  ook als Lovelace-bron; die worden geladen op het moment dat een dashboard
  opstart, precies wanneer de strategie nodig is.
- Het script registreert zijn custom elements alleen nog als ze nog niet
  bestaan, zodat dubbel laden via beide routes geen fout meer geeft.

### Gewijzigd

- Bij een versie-update wordt de bestaande Lovelace-bron bijgewerkt met het
  nieuwe versienummer in plaats van dat er een tweede bij komt.
- `lovelace` toegevoegd als afhankelijkheid in het manifest.

### Opmerking

Draait Lovelace in YAML-modus, dan kan de integratie de bron niet zelf
aanmaken. Er verschijnt dan een regel in het logboek met de URL die je
handmatig moet toevoegen.

## [0.2.1] — 2026-08-20

### Gerepareerd

- `hacs.json` teruggebracht tot de velden die actuele HACS-versies kennen.
  `content_in_root` was al de standaardwaarde en `render_readme` is uit
  recente versies verdwenen; onbekende sleutels lieten de validatie
  struikelen met een onleesbare `[object Object]` melding.

### Toegevoegd

- Workflow die releases automatisch aanmaakt. Hoog het versienummer in
  `manifest.json` op, werk de changelog bij en push naar `main` — de tag,
  de release en de notities volgen vanzelf. De releasenotities worden uit
  de bijbehorende changelog-sectie gehaald.

## [0.2.0] — 2026-08-20

### Toegevoegd

- **Dashboardstrategie.** Een nieuw dashboard met `strategy: {type: custom:stormchase}`
  bouwt zichzelf op uit de entiteiten die op dat moment bestaan. Nieuwe
  sensoren in een volgende versie verschijnen vanzelf op het dashboard; je
  hoeft geen YAML meer over te typen.
  - Ringtegels worden gegenereerd voor elke ingestelde ring, ongeacht het
    aantal.
  - Secties waarvan de sensoren ontbreken of niet beschikbaar zijn worden
    weggelaten in plaats van als lege tegel getoond.
  - De locatietegel verschijnt alleen als je niet thuis bent.
  - De kaarten centreren op de actieve locatie in plaats van op de
    thuislocatie, dus op vakantie kijken ze naar de juiste plek.
  - Instelbaar via de strategie-opties: titel, bronsensoren, coördinaten,
    eigen iRadar-embed en welke kaarten je wil zien.

### Gewijzigd

- Het JavaScript-bestand wordt geserveerd met het versienummer in de URL,
  zodat browsers na een update de nieuwe versie ophalen in plaats van een
  oude uit de cache.
- `http` en `frontend` toegevoegd als afhankelijkheden in het manifest.

### Opmerking

De statische `dashboards/stormchase.yaml` blijft bestaan voor wie liever
zelf aan de kaarten sleutelt, maar die moet je bij elke update handmatig
bijwerken. De strategie niet.

## [0.1.0] — 2026-08-20

Eerste release.

### Toegevoegd

**Afgeleide bliksemgegevens**

- Naderingssnelheid in km/u, berekend via lineaire regressie over een venster
  van 15 minuten. Positief betekent dat het onweer dichterbij komt. Regressie
  in plaats van eerste-tegen-laatste, omdat losse inslagen tientallen
  kilometers kunnen springen.
- Geschatte aankomsttijd in minuten, alleen beschikbaar bij daadwerkelijke
  nadering.
- Trendsensor met leesbare tekst: nadert snel, nadert, stabiel, trekt weg,
  trekt snel weg.
- Drie instelbare afstandsringen, standaard 10 / 25 / 50 km, die de
  `geo_location` markers tellen.
- Teller voor het totaal aantal actieve markers.

**Onweersparameters via Open-Meteo**

- CAPE, CAPE-piek over de komende 12 uur, Lifted Index en convectieve
  remming. Geen API-sleutel nodig.
- Samengestelde chase-potentie van 0 tot 100, met in de attributen de
  opbouw per onderdeel zodat de score navolgbaar blijft.

**Locatie**

- Vier bronnen: de thuislocatie van Home Assistant, een zone, een gevolgd
  apparaat of persoon, of handmatige coördinaten.
- Diagnostische sensor die laat zien welke bron actief is, met de
  coördinaten als attribuut.
- Bij een verplaatsing van meer dan 15 km worden de weerparameters direct
  opnieuw opgehaald in plaats van te wachten op het volgende halfuur.
- Valt terug op de thuislocatie zodra een zone of tracker geen GPS-positie
  heeft.

**Binary sensors**

- Onweer nabij, op basis van de instelbare waarschuwingsafstand.
- Onweer nadert, op basis van een structureel afnemende afstand.
- Beide dragen afstand, azimut, snelheid en aankomsttijd als attributen,
  zodat automatiseringen niet meerdere entiteiten hoeven uit te lezen.

**Meldingen**

- Drie events: `stormchase_nearby`, `stormchase_approaching` en
  `stormchase_cleared`. Deze vuren bij een overgang, niet bij elke update,
  dus je krijgt één melding per onweersgebied.
- Blueprint met instelbare notify-service, maximale afstand, wachttijd tegen
  herhaling, optioneel stiltevenster en extra voorwaarden.

**Overig**

- Config flow en options flow, beide volledig achteraf aanpasbaar.
- Nederlandse en Engelse vertalingen.
- Entity-iconen via `icons.json`, inclusief statusafhankelijke iconen voor
  de binary sensors.
- Dashboard-YAML met twee secties: sensoren links, kaarten rechts.
- Logo en icoon in `brands/`, klaar voor een pull request naar
  home-assistant/brands.

### Bekende beperkingen

- De naderingssnelheid volgt de laatste inslag, niet een specifieke cel. Bij
  twee onweersgebieden tegelijk springt de afstand tussen beide en wordt de
  trend onbetrouwbaar.
- De aankomsttijd gaat uit van een rechte lijn en constante snelheid.
- De locatie-instelling geldt alleen voor de weerparameters. De afstand tot
  de inslagen komt van de Blitzortung-integratie, die zijn eigen locatie
  heeft.
- De blueprint wordt niet meegeïnstalleerd door HACS.
- Bij een herstart van Home Assistant vuurt de eerste meting bewust geen
  event af, zodat je niet bij elke herstart tijdens onweer opnieuw een
  melding krijgt.

[0.40.0]: https://github.com/Roedie84/StormchaseNL/releases/tag/v0.40.0
[0.39.1]: https://github.com/Roedie84/StormchaseNL/releases/tag/v0.39.1
[0.39.0]: https://github.com/Roedie84/StormchaseNL/releases/tag/v0.39.0
[0.38.2]: https://github.com/Roedie84/StormchaseNL/releases/tag/v0.38.2
[0.38.1]: https://github.com/Roedie84/StormchaseNL/releases/tag/v0.38.1
[0.38.0]: https://github.com/Roedie84/StormchaseNL/releases/tag/v0.38.0
[0.37.3]: https://github.com/Roedie84/StormchaseNL/releases/tag/v0.37.3
[0.37.2]: https://github.com/Roedie84/StormchaseNL/releases/tag/v0.37.2
[0.37.1]: https://github.com/Roedie84/StormchaseNL/releases/tag/v0.37.1
[0.37.0]: https://github.com/Roedie84/StormchaseNL/releases/tag/v0.37.0
[0.36.4]: https://github.com/Roedie84/StormchaseNL/releases/tag/v0.36.4
[0.36.3]: https://github.com/Roedie84/StormchaseNL/releases/tag/v0.36.3
[0.36.2]: https://github.com/Roedie84/StormchaseNL/releases/tag/v0.36.2
[0.36.1]: https://github.com/Roedie84/StormchaseNL/releases/tag/v0.36.1
[0.36.0]: https://github.com/Roedie84/StormchaseNL/releases/tag/v0.36.0
[0.35.4]: https://github.com/Roedie84/StormchaseNL/releases/tag/v0.35.4
[0.35.3]: https://github.com/Roedie84/StormchaseNL/releases/tag/v0.35.3
[0.35.2]: https://github.com/Roedie84/StormchaseNL/releases/tag/v0.35.2
[0.35.1]: https://github.com/Roedie84/StormchaseNL/releases/tag/v0.35.1
[0.35.0]: https://github.com/Roedie84/StormchaseNL/releases/tag/v0.35.0
[0.34.0]: https://github.com/Roedie84/StormchaseNL/releases/tag/v0.34.0
[0.33.1]: https://github.com/Roedie84/StormchaseNL/releases/tag/v0.33.1
[0.33.0]: https://github.com/Roedie84/StormchaseNL/releases/tag/v0.33.0
[0.32.1]: https://github.com/Roedie84/StormchaseNL/releases/tag/v0.32.1
[0.32.0]: https://github.com/Roedie84/StormchaseNL/releases/tag/v0.32.0
[0.31.1]: https://github.com/Roedie84/StormchaseNL/releases/tag/v0.31.1
[0.31.0]: https://github.com/Roedie84/StormchaseNL/releases/tag/v0.31.0
[0.30.1]: https://github.com/Roedie84/StormchaseNL/releases/tag/v0.30.1
[0.30.0]: https://github.com/Roedie84/StormchaseNL/releases/tag/v0.30.0
[0.29.1]: https://github.com/Roedie84/StormchaseNL/releases/tag/v0.29.1
[0.29.0]: https://github.com/Roedie84/StormchaseNL/releases/tag/v0.29.0
[0.28.0]: https://github.com/Roedie84/StormchaseNL/releases/tag/v0.28.0
[0.27.0]: https://github.com/Roedie84/StormchaseNL/releases/tag/v0.27.0
[0.26.1]: https://github.com/Roedie84/StormchaseNL/releases/tag/v0.26.1
[0.26.0]: https://github.com/Roedie84/StormchaseNL/releases/tag/v0.26.0
[0.25.3]: https://github.com/Roedie84/StormchaseNL/releases/tag/v0.25.3
[0.25.2]: https://github.com/Roedie84/StormchaseNL/releases/tag/v0.25.2
[0.25.1]: https://github.com/Roedie84/StormchaseNL/releases/tag/v0.25.1
[0.25.0]: https://github.com/Roedie84/StormchaseNL/releases/tag/v0.25.0
[0.24.3]: https://github.com/Roedie84/StormchaseNL/releases/tag/v0.24.3
[0.24.2]: https://github.com/Roedie84/StormchaseNL/releases/tag/v0.24.2
[0.24.1]: https://github.com/Roedie84/StormchaseNL/releases/tag/v0.24.1
[0.24.0]: https://github.com/Roedie84/StormchaseNL/releases/tag/v0.24.0
[0.23.2]: https://github.com/Roedie84/StormchaseNL/releases/tag/v0.23.2
[0.23.1]: https://github.com/Roedie84/StormchaseNL/releases/tag/v0.23.1
[0.23.0]: https://github.com/Roedie84/StormchaseNL/releases/tag/v0.23.0
[0.22.1]: https://github.com/Roedie84/StormchaseNL/releases/tag/v0.22.1
[0.22.0]: https://github.com/Roedie84/StormchaseNL/releases/tag/v0.22.0
[0.21.0]: https://github.com/Roedie84/StormchaseNL/releases/tag/v0.21.0
[0.20.3]: https://github.com/Roedie84/StormchaseNL/releases/tag/v0.20.3
[0.20.2]: https://github.com/Roedie84/StormchaseNL/releases/tag/v0.20.2
[0.20.1]: https://github.com/Roedie84/StormchaseNL/releases/tag/v0.20.1
[0.20.0]: https://github.com/Roedie84/StormchaseNL/releases/tag/v0.20.0
[0.19.0]: https://github.com/Roedie84/StormchaseNL/releases/tag/v0.19.0
[0.18.1]: https://github.com/Roedie84/StormchaseNL/releases/tag/v0.18.1
[0.18.0]: https://github.com/Roedie84/StormchaseNL/releases/tag/v0.18.0
[0.17.1]: https://github.com/Roedie84/StormchaseNL/releases/tag/v0.17.1
[0.17.0]: https://github.com/Roedie84/StormchaseNL/releases/tag/v0.17.0
[0.16.0]: https://github.com/Roedie84/StormchaseNL/releases/tag/v0.16.0
[0.15.0]: https://github.com/Roedie84/StormchaseNL/releases/tag/v0.15.0
[0.14.1]: https://github.com/Roedie84/StormchaseNL/releases/tag/v0.14.1
[0.14.0]: https://github.com/Roedie84/StormchaseNL/releases/tag/v0.14.0
[0.13.0]: https://github.com/Roedie84/StormchaseNL/releases/tag/v0.13.0
[0.12.1]: https://github.com/Roedie84/StormchaseNL/releases/tag/v0.12.1
[0.12.0]: https://github.com/Roedie84/StormchaseNL/releases/tag/v0.12.0
[0.11.0]: https://github.com/Roedie84/StormchaseNL/releases/tag/v0.11.0
[0.10.1]: https://github.com/Roedie84/StormchaseNL/releases/tag/v0.10.1
[0.10.0]: https://github.com/Roedie84/StormchaseNL/releases/tag/v0.10.0
[0.9.0]: https://github.com/Roedie84/StormchaseNL/releases/tag/v0.9.0
[0.8.0]: https://github.com/Roedie84/StormchaseNL/releases/tag/v0.8.0
[0.7.1]: https://github.com/Roedie84/StormchaseNL/releases/tag/v0.7.1
[0.7.0]: https://github.com/Roedie84/StormchaseNL/releases/tag/v0.7.0
[0.6.0]: https://github.com/Roedie84/StormchaseNL/releases/tag/v0.6.0
[0.5.0]: https://github.com/Roedie84/StormchaseNL/releases/tag/v0.5.0
[0.4.0]: https://github.com/Roedie84/StormchaseNL/releases/tag/v0.4.0
[0.3.0]: https://github.com/Roedie84/StormchaseNL/releases/tag/v0.3.0
[0.2.3]: https://github.com/Roedie84/StormchaseNL/releases/tag/v0.2.3
[0.2.2]: https://github.com/Roedie84/StormchaseNL/releases/tag/v0.2.2
[0.2.1]: https://github.com/Roedie84/StormchaseNL/releases/tag/v0.2.1
[0.2.0]: https://github.com/Roedie84/StormchaseNL/releases/tag/v0.2.0
[0.1.0]: https://github.com/Roedie84/StormchaseNL/releases/tag/v0.1.0
