# Aquamedic 🌊
> Onderdeel van het **[ReefTech Project-ecosysteem](https://elwinmage.github.io/reeftank/)**
>
> <a href="https://elwinmage.github.io/elwintech/nl/"><img src="https://raw.githubusercontent.com/Elwinmage/elwintech/main/assets/icones/ha-house-view-component.webp" height="24" align="absmiddle" alt="ElwinTech" /></a> ReefTech is het aquariumdeel van [**ElwinTech**](https://elwinmage.github.io/elwintech/nl/) — het hele huis in Home Assistant, met zijn geanimeerde 3D-weergave.
<p align="center">
  <img src="../../icon.png" width="50%"/>
</p>

[![Marketplace Badge](https://img.shields.io/badge/Marketplace-Default-41BDF5.svg?style=flat-square)](https://github.com/hacs/default)
[![IoT Class](https://img.shields.io/badge/IoT%20Class-Cloud%20Polling-green?style=flat-square)](https://developers.home-assistant.io/docs/architecture_index/#branding)
[![GH-release](https://img.shields.io/github/v/release/Elwinmage/ha-aquamedic-component.svg?style=flat-square)](https://github.com/Elwinmage/ha-aquamedic-component/releases)
![Installations](https://img.shields.io/badge/dynamic/json?label=Active%20Installs&query=estimated&cacheSeconds=3600&url=https%3A%2F%2Fraw.githubusercontent.com%2FElwinmage%2Fha-aquamedic-component%2Fmain%2Fbadges%2Fstats.json&color=CE1126&logo=home-assistant)
[![Ruff Status](https://github.com/Elwinmage/ha-aquamedic-component/actions/workflows/main.yml/badge.svg)](https://github.com/Elwinmage/ha-aquamedic-component/actions/workflows/main.yml)
[![HA & HACS Validation](https://github.com/Elwinmage/ha-aquamedic-component/actions/workflows/hass_and_hacs.yml/badge.svg)](https://github.com/Elwinmage/ha-aquamedic-component/actions/workflows/hass_and_hacs.yml)
[![Coverage](https://raw.githubusercontent.com/Elwinmage/ha-aquamedic-component/main/badges/coverage.svg)](https://app.codecov.io/gh/Elwinmage/ha-aquamedic-component)
[![GH-code-size](https://img.shields.io/github/languages/code-size/Elwinmage/ha-aquamedic-component.svg?color=red&style=flat-square)](https://github.com/Elwinmage/ha-aquamedic-component)

# Supported Languages: [<img src="https://flagicons.lipis.dev/flags/4x3/gb.svg" width="5%"/>](https://github.com/Elwinmage/ha-aquamedic-component/blob/main/README.md) [<img src="https://flagicons.lipis.dev/flags/4x3/fr.svg" width="5%"/>](https://github.com/Elwinmage/ha-aquamedic-component/blob/main/doc/fr/README.fr.md) [<img src="https://flagicons.lipis.dev/flags/4x3/de.svg" width="5%"/>](https://github.com/Elwinmage/ha-aquamedic-component/blob/main/doc/de/README.de.md) [<img src="https://flagicons.lipis.dev/flags/4x3/es.svg" width="5%"/>](https://github.com/Elwinmage/ha-aquamedic-component/blob/main/doc/es/README.es.md) [<img src="https://flagicons.lipis.dev/flags/4x3/it.svg" width="5%"/>](https://github.com/Elwinmage/ha-aquamedic-component/blob/main/doc/it/README.it.md) [<img src="https://flagicons.lipis.dev/flags/4x3/pl.svg" width="5%"/>](https://github.com/Elwinmage/ha-aquamedic-component/blob/main/doc/pl/README.pl.md) [<img src="https://flagicons.lipis.dev/flags/4x3/pt.svg" width="5%"/>](https://github.com/Elwinmage/ha-aquamedic-component/blob/main/doc/pt/README.pt.md) [<img src="https://flagicons.lipis.dev/flags/4x3/nl.svg" width="5%"/>](https://github.com/Elwinmage/ha-aquamedic-component/blob/main/doc/nl/README.nl.md)

Bedien uw Aqua Medic-pompen vanuit Home Assistant via de Gizwits-cloud-API.

---

<!-- generated:demo-videos:start -->

## 🎬 Demovideo's

<table>
<tr>
<td><a href="https://www.youtube.com/watch?v=9Gh4YE6Ck9g"><img src="https://img.youtube.com/vi/9Gh4YE6Ck9g/0.jpg" alt="Aqua Medic-demo" width="300"/></a><br/><em>Aqua Medic-demo</em></td>
<td><a href="https://www.youtube.com/watch?v=NVk8CmkF0Xc"><img src="https://img.youtube.com/vi/NVk8CmkF0Xc/0.jpg" alt="Reefdoser EVO-demo" width="300"/></a><br/><em>Reefdoser EVO-demo</em></td>
</tr>
</table>

<!-- generated:demo-videos:end -->

<!-- ecosystem:start -->

## Verwante projecten

De ReefTech-projecten grijpen in elkaar: de integraties brengen uw apparatuur in Home Assistant, de kaart toont en bedient ze, en de back-up houdt alles draaiend tijdens een stroomuitval. Elk werkt ook op zichzelf.

<p align="center"><a href="https://elwinmage.github.io/reeftank/"><img src="https://raw.githubusercontent.com/Elwinmage/reeftank/main/assets/flower/ecosystem-flower.png" width="480" alt="ReefTech project ecosystem" /></a></p>

<table>
  <tr>
    <th width="100px"></th>
    <th>Project</th>
    <th>Rol</th>
    <th>Werkt samen met</th>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/ha-reefbeat-component/main/icon.png" width="64" alt="ha-reefbeat-component" /></td>
    <td>🐠<br /><a href="https://github.com/Elwinmage/ha-reefbeat-component"><b>ha-reefbeat-component</b></a></td>
    <td>Red Sea ReefBeat-apparaten, lokaal aangestuurd zonder cloud: ReefATO+, ReefControl, ReefControl-Power, ReefDose, ReefLed, ReefMat, ReefRun en ReefWave.<br />blueprint met meldingen voor afwijkende modi, kalibraties en lage accu. <a href="https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https://raw.githubusercontent.com/Elwinmage/ha-reefbeat-component/refs/heads/main/blueprints/automation/redsea_alerts.en.yaml"><img src="https://my.home-assistant.io/badges/blueprint_import.svg" alt="Open your Home Assistant instance and show the blueprint import dialog with a specific blueprint pre-filled." /></a></td>
    <td>ha-reef-card</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/ha-aquamedic-component/main/icon.png" width="64" alt="ha-aquamedic-component" /></td>
    <td>🌊<br /><b>ha-aquamedic-component</b><br /><i>(deze repository)</i></td>
    <td>Aqua Medic-pompen via de Gizwits-cloud-API: EcoDrift- en SmartDrift-stromingspompen, DC Runner opvoer- en afschuimerpompen, Reefdoser EVO 1, EVO 3 en EVO 5 doseerpompen.</td>
    <td>ha-reef-card</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/ha-vson-component/main/icon.png" width="64" alt="ha-vson-component" /></td>
    <td>🐟<br /><a href="https://github.com/Elwinmage/ha-vson-component"><b>ha-vson-component</b></a></td>
    <td>VSON automatische voederautomaten via de VSON-cloud-API: de WP8621-voederautomaat (voeren, accu, waarschuwing bij weinig voer) en generieke detectie van elk ander VSON-apparaat. De WP8621 kan ook volledig lokaal draaien op ESPHome.</td>
    <td>ha-reef-card</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/ha-reef-maintenance-component/main/icon.png" width="64" alt="ha-reef-maintenance-component" /></td>
    <td>🐙<br /><a href="https://github.com/Elwinmage/ha-reef-maintenance-component"><b>ha-reef-maintenance-component</b></a></td>
    <td>Schoonmaak- en slijtageopvolging voor apparatuur die Home Assistant niet kan uitlezen: stromingspompen, opvoerpompen, eiwitafschuimers, reactoren, alles wat u met de hand onderhoudt.</td>
    <td>ha-reef-card</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/ha-reef-card/main/icon.png" width="64" alt="ha-reef-card" /></td>
    <td>🪸<br /><a href="https://github.com/Elwinmage/ha-reef-card"><b>ha-reef-card</b></a></td>
    <td>Interactieve grafische weergave van elk apparaat op uw dashboard, en de enige manier om geavanceerde schema's te bewerken. Leest de drie integraties via het gedeelde <code>reef_role</code>-contract, zonder configuratie aan de kaartzijde. Tekent ook de energiestromen van reefbeatEnergyBackup. De aquariumkaart brengt uw bak tot leven met ha-reeftank-component.</td>
    <td>alle vier de integraties, en ha-reeftank-component voor het aquarium</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/ha-reeftank-component/main/icon.png" width="64" alt="ha-reeftank-component" /></td>
    <td>🐟<br /><a href="https://github.com/Elwinmage/ha-reeftank-component"><b>ha-reeftank-component</b></a></td>
    <td>Een levend beeld van uw bak op het dashboard: uw foto, verlicht door uw echte lampen, met geanimeerde vissen en koralen, en uw apparaten en entiteiten erop. Bewaart de aquaria en hun bezetting, legt de voederingen vast.</td>
    <td>ha-reef-card</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/reeftank-catalog/main/icon.png" width="64" alt="reeftank-catalog" /></td>
    <td>🐡<br /><a href="https://github.com/Elwinmage/reeftank-catalog"><b>reeftank-catalog</b></a></td>
    <td>Vissen, koralen en texturen van de aquariumkaart, gedownload en bijgehouden door ha-reeftank-component.</td>
    <td>ha-reeftank-component</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/reef-colorimeter/main/icon.png" width="64" alt="reef-colorimeter" /></td>
    <td>🧪<br /><a href="https://github.com/Elwinmage/reef-colorimeter"><b>reef-colorimeter</b></a></td>
    <td>🚧 <b>In ontwikkeling.</b> Een 3D-geprinte kamer en een ESP32-S3-camera die colorimetrische watertests (nitraat, nitriet, jodium…) lezen in plaats van het oog, zelfstandig of vanuit Home Assistant. Waarden vastgelegd in ha-reeftank-component, met hun trend en de dosis die een ReefDose, Reefdoser EVO of Chihiros-pomp in geassisteerd doseren ervan voorstelt, toegepast na uw ja.</td>
    <td>ha-reeftank-component, en ha-reefbeat-component of ha-aquamedic-component voor geassisteerd doseren (Red Sea, Aqua Medic)</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/reef-co2-scrubber/main/icon.png" width="64" alt="reef-co2-scrubber" /></td>
    <td>🫧<br /><a href="https://github.com/Elwinmage/reef-co2-scrubber"><b>reef-co2-scrubber</b></a></td>
    <td>🚧 <b>In ontwikkeling.</b> Een 3D-geprinte CO₂-scrubber met recirculatie (natronkalk): de lucht uit de beker van de afschuimer gaat weer door de natronkalk in plaats van de kamer in. Met een waterafscheider en opvolging in Home Assistant: verbruik van de natronkalk gezien door een camera, luchtstroom en niveau van de afscheider, een eigen Lovelace-kaart en een blueprint voor de drie meldingen.</td>
    <td>zelfstandig: de Lovelace-kaart en de blueprint zitten erbij</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/ha-reef-blueprints/main/icon.png" width="64" alt="ha-reef-blueprints" /></td>
    <td>🐬<br /><a href="https://github.com/Elwinmage/ha-reef-blueprints"><b>ha-reef-blueprints</b></a></td>
    <td>Automatiserings-blueprints voor het hele ecosysteem: achterstallig onderhoud gevonden via het <code>reef_role</code>-contract, apparaten die onbereikbaar zijn geworden, een periodieke verwarmertest en relaisbewaking. Acht talen.</td>
    <td>alle vier de integraties</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/reefbeatEnergyBackup/main/icon.png" width="64" alt="reefbeatEnergyBackup" /></td>
    <td>⚡<br /><a href="https://github.com/Elwinmage/reefbeatEnergyBackup"><b>reefbeatEnergyBackup</b></a></td>
    <td>Accuback-up bij stroomuitval. Een 24V LiFePO₄-pakket aangestuurd door een Raspberry Pi, met de pompsnelheid die geleidelijk zakt met de laadtoestand.</td>
    <td>zelfstandig, of samen met ha-reefbeat-component en ha-reef-card</td>
  </tr>
</table>

Alles staat samen gedocumenteerd op de [ReefTech-projectpagina](https://elwinmage.github.io/reeftank/).

<!-- ecosystem:end -->

## Ondersteunde apparaten

Wordt uw apparaat niet ondersteund? Neem contact met mij op.

> ✅ Ondersteund &nbsp;|&nbsp; 🚧 In ontwikkeling &nbsp;|&nbsp; 🧪 Niet getest (werkt mogelijk) &nbsp;|&nbsp; ❌ Nog niet ondersteund

| Apparaat | | Interne naam | Product key | Status |
|---|---|---|---|---|
| Aqua Medic EcoDrift / SmartDrift x.1 / x.3 | <img alt="EcoDrift / SmartDrift" src="../img/drift.png" width="200" /> | `Current_Pump` | `63632f4902094055ab3fd994c0d612fa` | ✅ |
| Aqua Medic DC Runner-serie — opvoerpomp | <img alt="DC Runner" src="../img/runner.png" width="200" /> | `DC_Runner` | `00276aa006684c05805c297f60058c3d` | ✅ |
| Aqua Medic DC Runner-serie — skimmerpomp | <img alt="skimmer" src="../img/skimmer.png" width="200" /> | `DC_Runner` | `00276aa006684c05805c297f60058c3d` | ✅ |
| Aqua Medic DC Runner (oud / vermoedelijk) | | `DC_Runner` | `8879684725d14066922374e50889f893` | 🧪 |
| Aqua Medic Reefdoser EVO 5 (doseerpomp met 5 kanalen) | <img alt="Reefdoser EVO 5" src="../img/reefdoser_evo5.png" width="200" /> | `Reef_Doser5` | `0c50e51476964bc18bf8efd9a7b5fc87` | ✅ |
| Aqua Medic Reefdoser EVO 3 (doseerpomp met 3 kanalen) | <img alt="Reefdoser EVO 3" src="../img/reefdoser_evo3.png" width="200" /> | `Reef_Doser3` | `87c15434fa4b4f18a83e79e8890f2843` | ✅ |
| Aqua Medic Reefdoser EVO 1 (doseerpomp met 1 kanaal) | <img alt="Reefdoser EVO 1" src="https://raw.githubusercontent.com/Elwinmage/ha-reef-card/main/src/img/aquamedic/am-reefdoser-evo1.png" width="110" /> | – | – | 🧪 |

> De **opvoerpomp** en de **skimmerpomp** van de DC Runner delen dezelfde firmware en dezelfde Gizwits-product key. Ze bieden een identieke set datapoints (gecontroleerd aan de hand van twee onafhankelijke opnames van echte apparaten) en worden door hetzelfde codepad afgehandeld — de twee rijen hierboven zijn hetzelfde apparaat met een andere pompkop. In Home Assistant verschijnen ze allebei als model *DC Runner*; gebruik de alias van het apparaat om te zien welke pomp welke is.
>
> De product key `8879684725…` is een vermoedelijke eenvoudigere variant die (nog) niet op echte hardware is gezien; het codepad blijft staan voor het geval er een apparaat met deze sleutel opduikt.

Al deze apparaten gebruiken het Gizwits-IoT-platform (dezelfde backend als de officiële Aqua Medic-app). In latere versies kan ondersteuning voor meer apparaten volgen.

---

## Installatie

### Via de Marketplace

De integratie staat in de catalogus. Zoek gewoon naar **Aqua Medic** in *Instellingen > Marketplace* en installeer ze.

> [!NOTE]
> Sinds Home Assistant 2026.11 maakt HACS als **Marketplace** deel uit van Home Assistant (*Instellingen > Marketplace*): er valt niets te installeren, en een bestaande HACS-installatie wordt automatisch gemigreerd. Op een oudere Home Assistant werken dezelfde stappen in HACS.

Of gebruik de knop voor directe installatie:

[![Open your Home Assistant instance and open a repository inside the Home Assistant Community Store.](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=Elwinmage&repository=ha-aquamedic-component&category=integration)

Met HACS op een oudere Home Assistant herstart u Home Assistant daarna.

---

## Entiteiten

> De Nederlandse vertaling van de integratie is nog niet volledig: een deel van de entiteiten en van de configuratievelden heeft in Home Assistant nog een Engelse naam. Deze pagina geeft de namen zoals ze op het scherm verschijnen.

### EcoDrift / SmartDrift

#### Schakelaars

| Entiteit | Beschrijving |
|---|---|
| **Power** | Hoofdschakelaar aan/uit |
| **Pulse** | Golftype: pulsmodus (uit) / getijdenmodus (aan) |
| **Feeding Switch** | Activeert de voederpauze |
| **Pause switch** | Schakelt de programmamodus (timer) in |
| **0-10V control mode** | Schakelt, indien aan, de schuifregelaar voor het debiet uit (pomp aangestuurd door een extern 0-10V-signaal) |

#### Keuzelijsten

| Entiteit | Opties |
|---|---|
| **Wave mode** | Classic Wave Mode · Sine Wave Mode · Random Wave Mode · Constant wave |
| **Linkage** | Independent · Master pump · Slave pump |

#### Getallen

| Entiteit | Bereik | Beschrijving |
|---|---|---|
| **Flow** | 30–100 % | Debiet van de motor (uitgeschakeld in 0-10V-modus, en zolang de timer aan staat: de pomp overschrijft het debiet dan vanuit het actieve tijdvak) |
| **Frequency** | 0–100 % | Golffrequentie |
| **Feeding pause time** | 1–60 min | Duur van de voederpauze |

#### Binaire sensoren (diagnose)

| Entiteit | Beschrijving |
|---|---|
| **Overcurrent fault** | Overstroom / kortsluiting van de motor |
| **Overvoltage fault** | Overspanning van de motor |
| **Overtemperature fault** | Motortemperatuur te hoog |
| **Undervoltage fault** | Onderspanning van de motor |
| **Locked rotor fault** | Motor vastgelopen / geblokkeerd |
| **No load fault** | Pomp loopt droog |
| **UART communication fault** | Communicatiefout tussen module en moederbord |

#### Knop (diagnose)

| Entiteit | Beschrijving |
|---|---|
| **Refresh** | Forceert een onmiddellijke verversing van de gegevens, zonder te wachten op het volgende pollinginterval |

### DC Runner-serie (opvoerpomp *en* skimmerpomp)

> ✅ Bevestigd met twee opnames van echte apparaten (opvoerpomp + skimmer). De twee varianten delen dezelfde firmware — Home Assistant toont ze allebei als model *DC Runner*; de precieze rol van de pomp (opvoer / skimmer) is alleen af te leiden uit de alias van uw apparaat.

> Een oudere, eenvoudigere variant met product key `8879684725…` (één enkele `Flow`-regeling, geen planner) wordt ook door de integratie afgehandeld, maar is niet bevestigd op echte hardware.

#### Schakelaars

| Entiteit | Beschrijving |
|---|---|
| **Power** | Hoofdschakelaar aan/uit |
| **Feeding Switch** | Activeert de voederpauze |
| **Pause switch** | Schakelt het timer- / schemaprogramma in |
| **0-10V control mode** | Schakelt, indien aan, de schuifregelaar voor de snelheid uit (pomp aangestuurd door een extern 0-10V-signaal) |

#### Keuzelijsten

| Entiteit | Opties |
|---|---|
| **Timermodus** | Stop · Automatisch · Voeren |

#### Getallen

| Entiteit | Bereik | Beschrijving |
|---|---|---|
| **Motorsnelheid** | 30–100 % | Pompsnelheid (minimaal 30 % — daaronder kan de motor afslaan; uitgeschakeld in 0-10V-modus) |
| **Feeding pause time** | 1–60 min | Duur van de voederpauze |
| **Timersnelheid** | 0–100 % | Snelheid die het geplande programma gebruikt |
| **Timer-voedertijd** | 1–60 min | Voederduur die het geplande programma gebruikt |

#### Binaire sensoren (diagnose)

| Entiteit | Beschrijving |
|---|---|
| **Overcurrent fault** | Overstroom / kortsluiting van de motor |
| **Overvoltage fault** | Overspanning van de motor |
| **Overtemperature fault** | Motortemperatuur te hoog |
| **Undervoltage fault** | Onderspanning van de motor |
| **Locked rotor fault** | Motor vastgelopen / geblokkeerd |
| **No load fault** | Pomp loopt droog |
| **UART communication fault** | Communicatiefout tussen module en moederbord |

#### Knop (diagnose)

| Entiteit | Beschrijving |
|---|---|
| **Refresh** | Forceert een onmiddellijke verversing van de gegevens |

> **Over de 0-10V-sturing:** elke DC Runner-controller heeft een fysieke 0-10V-ingang voor een externe aquariumcontroller (Apex, GHL, …). Het is een hardwarepoort, geen cloudwaarde, en verschijnt dus niet als attribuut van het apparaat — de schakelaar *0-10V control mode* is een lokale vlag in Home Assistant die de schuifregelaar voor de snelheid uitschakelt zolang de pomp extern wordt aangestuurd. Volgens de handleiding van Aqua Medic moet de pomp in 0-10V-modus op **≥ 60 %** draaien.

---

## Schema met tijdvakken

Elke pomp met een planner (EcoDrift / SmartDrift en de DC Runner-serie) bewaart een programma van maximaal **48 tijdvakken**. De pomp volgt het zolang zijn schakelaar **Pause switch** (timer) aan staat.

#### Sensor

| Entiteit | Beschrijving |
|---|---|
| **Schema** | Aantal geprogrammeerde tijdvakken. Het programma zelf staat in het attribuut `schedule`. |

Elk item van `schedule` beschrijft één tijdvak; de tijden zijn minuten sinds middernacht:

```yaml
- slot: 0
  start: 480        # 08:00
  end: 720          # 12:00
  mode: auto        # DC Runner-serie: stop · auto · feeding
  value: 60         # snelheid in %, of pauze in minuten bij feeding
```

Een SmartDrift-tijdvak gebruikt de golfmodi (`stop`, `classic_wave`, `sine_wave`, `random_wave`, `constant_flow`, `feeding`) en bevat ook `frequency` (%) en `tide` (`true` voor getij, `false` voor puls).

#### Service `aquamedic.set_schedule`

Vervangt het volledige programma van één of meer pompen. Richt u op de sensor **Schema** (`entity_id`) of op het apparaat (`device_id`).

```yaml
action: aquamedic.set_schedule
data:
  entity_id: sensor.skimmer_schedule
  slots:
    - { start: "08:00", end: "12:00", mode: auto, value: 60 }
    - { start: "12:00", end: "12:15", mode: feeding, value: 10 }
    - { start: "22:00", end: "23:59", mode: stop }
```

- `start` / `end` aanvaarden `"HH:MM"` of minuten sinds middernacht; de tijdvakken worden in chronologische volgorde opgeslagen en elk ongebruikt tijdvak wordt gewist, dus een lege lijst wist het programma.
- Tijdvakken mogen elkaar niet overlappen en niet over middernacht lopen (schrijf een nachtvenster als twee tijdvakken).
- Een actief tijdvak moet op **30 % of meer** staan (DC Runner-serie en EcoDrift / SmartDrift): de pompen begrenzen alles wat lager is, net als de schuifregelaars voor debiet en snelheid.
- Een tijdvak van `00:00` tot `00:00` is een programma voor de hele dag (het fabrieksprogramma van een pomp), gemeld met `end: 1440`. Daarvoor wordt `end: "24:00"` (of `1440`) aanvaard, alleen vanaf `00:00`.
- Ongebruikte tijdvakken worden gewist met `0xEE`-opvulbytes, zoals de Aqua Medic-app doet, nooit met nullen.
- Alleen de tijdvakken die echt veranderen worden naar de cloud gestuurd.

> De datapoints van de tijdvakken staan in het schema van het apparaat, maar hun gedrag kon alleen tegen de lokale simulator worden gevalideerd: controleer het eerste programma dat u schrijft in de Aqua Medic-app.

---

## Reefdoser EVO 5 (doseerpomp)

> ✅ Toegevoegd op basis van de datapointlijst en een statusuitlezing die een gebruiker van een echt toestel heeft doorgegeven (cloudregio EU). De entiteiten en het doseerprogramma volgen die opname; meld het als iets zich op uw pomp anders gedraagt. De EVO 3 (3 kanalen) is door een gebruiker als werkend bevestigd: ze biedt alleen kanaal 1 t/m 3.

#### Entiteiten

| Entiteit | Beschrijving |
|---|---|
| **Power** | Hoofdschakelaar aan/uit (uit stopt alle dosering) |
| **Kanaal 1–5 dosering** | Handmatig laten lopen van een kanaal |
| **Kanaal 1–5 schema** | Zet het doseerprogramma van een kanaal aan of uit (configuratie) |
| **Kalibratie** / **Kalibratiekanaal** / **Kalibratiehoeveelheid** | Kalibratiemodus, kanaal dat gekalibreerd wordt (1–5) en hoeveelheid (10–100) (configuratie) |
| **Kanaal 1–5 interval** | Overgeslagen dagen tussen twee doseerdagen (0–30): `0` doseert elke dag, `1` om de dag (configuratie) |
| **Kanaal 1–5 doseerprogramma** | Sensor: gedoseerd volume per dag, in ml. Het programma staat in het attribuut `schedule` |
| **Kalibratietijd** | Kalibratietijd die de pomp meldt, in seconden (diagnose) |
| **Open circuit** / **UART communication fault** | Waarschuwingen (diagnose) |
| **Refresh** | Forceert een onmiddellijke verversing van de gegevens |
| **Kanaal 1–5 supplement** | Supplement van de kop, gekozen in de supplementencatalogus (`none`: lege kop). Het attribuut `supplement` beschrijft het voor de kaart |
| **Kanaal 1–5 flesgrootte** / **Kanaal 1–5 resterend supplement** | Grootte van een volle fles en resterend volume, in ml. Het resterend volume daalt met de doses van het programma; opnieuw instellen bij het bijvullen |
| **Kanaal 1–5 voorraadbewaking** | Volgt de voorraad van de kop (niveau, resterende dagen, waarschuwing) (configuratie) |
| **Voorraadwaarschuwing** | Resterende dagen waaronder een kop waarschuwt (configuratie) |
| **Kanaal 1–5 resterende dagen** / **vandaag gedoseerd** / **doses vandaag** | Dagen dat de fles nog meegaat (attribuut `low`: onder de waarschuwing), volume en aantal doses van het programma die vandaag al geweest zijn |
| **Supplementencatalogus** / **Automatisch bijwerken** | Versie van de supplementencatalogus ([reeftech-catalog](https://github.com/Elwinmage/reeftech-catalog)) en het automatisch bijwerken ervan (op het account met een doseerpomp) |

> De pomp weet niet wat hij doseert en telt geen doses: supplement, fles en voorraad worden door de integratie bijgehouden, die elke minuut van elke fles aftrekt wat het programma voorzag (pomp en kanaalprogramma aan). Met een interval wordt het geplande volume over alle dagen verdeeld. Dat toont de [ha-reef-card](https://github.com/Elwinmage/ha-reef-card) in de Reefdoser-weergave, zoals bij een ReefDose.

#### Doseerprogramma

Elk kanaal bevat maximaal **24 doseringen**: de pomp doseert de opgegeven hoeveelheid één keer per dag op het opgegeven tijdstip, zolang de schemaschakelaar van het kanaal aan staat. Elk item van `schedule` is één dosering; de tijden zijn minuten sinds middernacht en de hoeveelheden hele milliliters:

```yaml
- slot: 0
  time: 915        # 15:15
  amount_ml: 2
```

#### Service `aquamedic.set_doser_schedule`

Vervangt de volledige doseertabel van één of meer kanalen. Richt u op de sensor **doseerprogramma** van het kanaal (`entity_id`).

```yaml
action: aquamedic.set_doser_schedule
data:
  entity_id: sensor.reefdoser_channel_1_dosing_program
  doses:
    - { time: "08:00", amount_ml: 2 }
    - { time: "20:00", amount_ml: 2 }
```

- `time` aanvaardt `"HH:MM"` of minuten sinds middernacht; de doseringen worden in chronologische volgorde opgeslagen en ongebruikte plaatsen worden gewist, dus een lege lijst wist het programma.
- Twee doseringen kunnen niet op dezelfde minuut vallen, en de hoeveelheid is een heel aantal ml (1–65535).
- Er wordt niets verstuurd als de pomp de gevraagde tabel al bevat.

> De pomp antwoordt ook op het lokale netwerk (zie **Toegang via het lokale netwerk** verderop): de EVO 3 en de EVO 5 worden lokaal uitgelezen en bediend (aan/uit, handmatig laten lopen, interval en doseerprogramma van elk kanaal). Deze bedieningen zijn alleen op een echte EVO 3 gecontroleerd.


#### Geassisteerd doseren

Net als een ReefDose-kop van [ha-reefbeat-component](https://github.com/Elwinmage/ha-reefbeat-component) kan elk kanaal zijn dagdosis voorstellen op basis van uw testresultaten. Zet de dosisregeling op *Geassisteerd doseren*, kies de parameter en het doel, geef de sterkte van het supplement (wat 1 mL in 100 L verhoogt) en het watervolume op (of laat het komen van het ReefTank-aquarium waarin de pomp staat). Leg na elke test het resultaat vast (of `aquamedic.record_measurement`): de integratie schat het verbruik uit de door de tabellen gedoseerde volumes en stelt een dosis voor, die bij toepassen de dosistabel op dezelfde tijden schaalt, in hele mL. Binnen 2 % van de huidige dosis wordt de huidige dosis bevestigd. In ReefTank vastgelegde tests komen meteen bij het kanaal; `aquamedic.update_measurement` en `aquamedic.delete_measurement` corrigeren of verwijderen een resultaat.

ReefTank kan de kanalen ook vragen wat een vastgelegde test betekent (`reeftank.water_test` aangeroepen met een antwoord, of `reeftank.dose_advice`): elk kanaal dat op die chemie geregeld is antwoordt met zijn huidige dosis en de dosis die het voorstelt — of dat de huidige dosis bevestigd is, of dat de test opnieuw moet — en `reeftank.dose_apply` schrijft een aanvaard voorstel naar de pomp, precies zoals **Voorgestelde dosis toepassen**. Zo toont een apparaat dat tests vastlegt (de [Reef Colorimeter](https://github.com/Elwinmage/reef-colorimeter)) de nieuwe dosis en laat het die ter plekke aanvaarden; geweigerd blijft het voorstel hier openstaan. Een voorstel dat niet meer het openstaande is (nieuwere test, intussen een andere dosis ingesteld) wordt geweigerd. ReefTank telt jodium en ijzer in ppb, de regeling in ppm (mg/L): hun resultaten worden bij binnenkomst omgerekend, en terug wanneer ze vanaf het kanaal worden gecorrigeerd (voorheen werden ze ongewijzigd gelezen: 60 ppb jodium kwam aan als 60 mg/L).

---

## Met ha-reef-card

[ha-reef-card](https://github.com/Elwinmage/ha-reef-card) toont elke pomp op uw dashboard: haar snelheid op de afbeelding, de fouten die ze meldt, het water dat ze verplaatst en haar programma met tijdvakken, dat u vanuit de kaart bewerkt (via `aquamedic.set_schedule`). Een DC Runner wordt als opvoerpomp of als skimmerpomp getoond, volgens de rol die in de integratie is opgegeven. Zie de [Aqua Medic-pagina](https://github.com/Elwinmage/ha-reef-card/blob/main/doc/nl/aquamedic.nl.md#aqua-medic) van de kaart (in het Engels).

<!-- maintenance-section:start -->

## Onderhoud

De integratie houdt de reinigings- en slijtagetaken van elke pomp bij. Elke taak heeft drie entiteiten: een **knop** om vast te leggen dat het werk gedaan is, een **schuifregelaar** om het interval aan te passen en een **schakelaar** om de meldingen ervan te dempen. Er gaat niets naar de cloud — de toestand wordt lokaal opgeslagen, per configuratie-item.

De DC Runner-opvoerpomp en de DC Skimmer delen dezelfde firmware en dezelfde Gizwits-product key, de API kan ze dus niet uit elkaar houden. Geef het één keer op met de keuzelijst **Pomprol**: de takenlijst volgt (de integratie herlaadt zichzelf om dit toe te passen). Zolang de rol *Niet ingesteld* is, heeft een DC Runner geen onderhoudstaak. EcoDrift / SmartDrift-pompen vragen er nooit om.

| Pomp | Taak | Standaard | Bereik |
|---|---|---|---|
| EcoDrift / SmartDrift | Rotor en filterkorf reinigen | 2 | 1–3 |
| EcoDrift / SmartDrift | Pomp ontkalken | 6 | 3–9 |
| EcoDrift / SmartDrift | Rotor en lagers vervangen | 18 | 12–24 |
| DC Runner (opvoer) | Aanzuigkorf reinigen | 6 w | 3–9 w |
| DC Runner (opvoer) | Rotor en pompkamer reinigen | 4 | 2–6 |
| DC Runner (opvoer) | Rotor en lagers vervangen | 18 | 12–24 |
| DC Runner (skimmer) | Opvangbeker reinigen | 2 w | 1–4 w |
| DC Runner (skimmer) | Venturi en luchtslang reinigen | 4 w | 2–8 w |
| DC Runner (skimmer) | Naaldrotor reinigen | 2 | 1–4 |
| DC Runner (skimmer) | Skimmerbehuizing ontkalken | 6 | 3–12 |
| DC Runner (skimmer) | Naaldrotor en lagers vervangen | 18 | 12–24 |

> Waarden in maanden, tenzij gevolgd door `w` (weken). Aqua Medic publiceert geen interval in cijfers; deze standaardwaarden komen uit de praktijk van het rifaquarium en zijn allemaal per pomp aan te passen.

### Meldingen

De integratie stuurt bewust nooit zelf meldingen. Dat doet de blueprint **Aqua Medic watch**, die ook hardwarefouten en offline pompen dekt. De integratie installeert hem bij het starten van Home Assistant, in de taal ervan, in `blueprints/automation/aquamedic/`, en houdt hem bij (een kopie die u wijzigt, blijft ongemoeid). Om hem zelf te importeren, gebruikt u de knop hieronder:

[![Open your Home Assistant instance and show the blueprint import dialog with a specific blueprint pre-filled.](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2FElwinmage%2Fha-aquamedic-component%2Fblob%2Fmain%2Fblueprints%2Fautomation%2Faquamedic_alerts.en.yaml)

Een Franse versie is beschikbaar als [`aquamedic_alerts.fr.yaml`](https://github.com/Elwinmage/ha-aquamedic-component/blob/main/blueprints/automation/aquamedic_alerts.fr.yaml).

De taken verschijnen ook in de onderhoudsweergave van [ha-reef-card](https://github.com/Elwinmage/ha-reef-card), naast die van Red Sea: beide integraties publiceren hetzelfde `reef_role`-entiteitscontract.

<!-- maintenance-section:end -->

## Configuratie

Ga naar **Instellingen → Apparaten en diensten → Integratie toevoegen → Aqua Medic**.

Kies daarna **Met mijn Aqua Medic-account** (de velden hieronder) of **Alleen lokaal netwerk, zonder account** (zie **Alleen lokaal netwerk** verderop).

| Veld | Beschrijving |
|---|---|
| **E-mail** | Het e-mailadres van uw account in de Aqua Medic-app |
| **Password** | Het wachtwoord van uw Aqua Medic-app |
| **Gizwits server** | Regioserver — kies **Europe** voor gebruikers in de EU |
| **Refresh interval** | Hoe vaak de toestand van de apparaten wordt opgevraagd (5–300 s, standaard 30 s) |

De juiste server wordt automatisch voorgeselecteerd op basis van de taal van uw Home Assistant.

Na de installatie kunt u de opties (verversingsinterval) wijzigen via **Instellingen → Apparaten en diensten → Aqua Medic → Configureren**.

### Toegang via het lokale netwerk (optioneel)

De pompen antwoorden ook op uw lokale netwerk. Zodra u hun adres opgeeft, gaan de metingen en de belangrijkste bedieningen rechtstreeks naar de pomp in plaats van via de cloud: sneller, en ze blijven werken als de cloud traag of onbereikbaar is. Uw Aqua Medic-account blijft nodig: het levert de lijst van uw pompen en dient als terugval. Helemaal zonder account kan ook: zie **Alleen lokaal netwerk** verderop.

1. Geef elke pomp een vast adres (een DHCP-reservering in uw router).
2. Ga naar **Instellingen → Apparaten en diensten → Aqua Medic → Configureren** en vul bij **Adressen van de pompen op het lokale netwerk** het IP-adres van elke pomp in, gescheiden door komma's.

- Bedieningen die lokaal naar de EcoDrift / SmartDrift gaan: aan/uit, puls en getij, voeren, timer aan/uit, golfmodus, koppeling, debiet, frequentie en voederduur.
- Bedieningen die lokaal naar de DC Runner gaan (opvoerpomp en skimmerpomp): aan/uit en snelheid.
- Bedieningen die lokaal naar de Reefdoser EVO 3 en EVO 5 gaan: aan/uit, en verder handmatig laten lopen, interval en doseerprogramma van elk kanaal.
- Al het andere gaat nog via de cloud: tijdvakken, de overige bedieningen van de DC Runner, kalibratie en schemaschakelaars van de Reefdoser. Deze waarden worden wel lokaal uitgelezen.
- Een pomp die lokaal niet antwoordt, wordt opnieuw via de cloud uitgelezen, en de integratie keert terug naar het lokale netwerk zodra ze antwoordt.
- Een pomp die lokaal wordt uitgelezen, wordt als online getoond, ook als de cloud ze als offline meldt.
- Getest op een SmartDrift 11.1. De bedieningen van de DC Runner 2.3 en de Reefdoser EVO 3 zijn die welke het project [Aqua-Medic-Local](https://github.com/helmarw/Aqua-Medic-Local) op echte pompen heeft gecontroleerd. De EVO 5 krijgt de bedieningen van de EVO 3, niet gecontroleerd op een echte EVO 5: een schrijfactie die de pomp niet bevestigt, wordt opnieuw via de cloud verstuurd.

### Alleen lokaal netwerk (zonder account)

Een pomp kan ook zonder enig Aqua Medic-account worden ingesteld, bijvoorbeeld een pomp die niet aan de app toe te voegen is. Home Assistant praat er dan alleen op uw netwerk mee: niets gaat via de cloud.

1. Geef elke pomp een vast adres (een DHCP-reservering in uw router).
2. Voeg de integratie toe, kies **Alleen lokaal netwerk, zonder account** en vul het adres van elke pomp in, gescheiden door komma's.

- Pompen die zo ingesteld kunnen worden: EcoDrift / SmartDrift, DC Runner (opvoerpomp en skimmerpomp), Reefdoser EVO 3 en EVO 5. De beschrijving van hun datapunten wordt met de integratie meegeleverd.
- Alle bedieningen gaan naar de pomp, ook die welke de lijst hierboven aan de cloud overlaat (tijdvakken, kalibratie…) en die niet op echte pompen zijn gecontroleerd. Een bediening die de pomp niet bevestigt, wordt als fout gemeld.
- Een pomp laat weten wat ze is via de Gizwits-detectie (UDP 12414) of, als die uitblijft, via haar module-informatie (TCP 12416). Ze krijgt de naam van haar model gevolgd door het einde van haar MAC-adres (door haar adres als de detectie niet antwoordt): geef haar een andere naam in Home Assistant.
- Een pomp die niet antwoordt, wordt als niet beschikbaar getoond en komt vanzelf terug.
- Gebruik **⋮ → Opnieuw configureren** op het item om een pomp toe te voegen, te verwijderen of te verplaatsen; onder **Configureren** staat het verversingsinterval.
- Stel zo geen pomp in die al met uw account meekomt: vul haar adres liever in bij de opties van het accountitem (zie hierboven). Een item met account en een lokaal item kunnen naast elkaar bestaan voor verschillende pompen.

---

## Ontwikkeling

### Lokale simulator

Met een Gizwits-simulator (`scripts/gizwits_simulator.py`) kunt u de integratie testen zonder echte hardware of cloudtoegang: hij speelt de cloud-API en, op verzoek, de pompen op het lokale netwerk. Hij wordt ingesteld via `scripts/gizwits_sim_config.json`:

| Sleutel | Beschrijving |
|---|---|
| `username` / `password` | Inloggegevens die de integratie moet gebruiken om in te loggen |
| `virtual_ip` | IP-adres waaraan de simulator zich bindt (`127.0.0.1` slaat het opzetten van het virtuele IP over) |
| `interface` | Netwerkinterface voor het virtuele IP (optioneel; indien weggelaten wordt de interface van de standaardroute automatisch gedetecteerd, met `eth0` als terugval; te overschrijven met `-i/--interface`) |
| `port` | Luisterpoort (standaard `8080`) |
| `devices` | Lijst van `{ "type": ..., "count": N }`; beschikbare types: `smartdrift`, `dc_runner` (oude vermoedelijke variant), `dc_runner_return` (opvoerpomp van de DC Runner-serie), `dc_skimmer` (skimmerpomp van de DC Runner-serie — dezelfde firmware als `dc_runner_return`), `reefdoser` (doseerpomp Reefdoser EVO 5), `reefdoser3` (Reefdoser EVO 3, echte product key en datapunten), `reefdoser1` (Reefdoser EVO 1, **veronderstelde** variant met 1 kanaal en een verzonnen product key, om de detectie van het aantal kanalen te testen). Behalve voor `dc_runner` worden de datapuntdocumenten van de echte pompen geserveerd (`scripts/devices_datapoints/`) |
| `lan_ips` | Optioneel, in een `devices`-item: één adres per apparaat van het item, in volgorde. Het apparaat antwoordt dan ook op het lokale netwerk zoals een echte pomp (UDP 12414, TCP 12416). Elk adres wordt aan de interface toegevoegd en bij het afsluiten verwijderd: kies vrije adressen (adressen in `127.0.0.0/8` vragen geen instelling). Met `"lan_udp": false` ernaast negeren de apparaten van het item de detectie en laten ze alleen via hun module-informatie weten wat ze zijn |

Start hem met `sudo python3 scripts/gizwits_simulator.py` (root is nodig om het virtuele IP toe te voegen).

Om alleen de doseerpompen te proberen, start `python3 scripts/gizwits_simulator.py -c scripts/gizwits_sim_config_evo.json` een Reefdoser EVO 5, een EVO 3 en een EVO 1 (de EVO 3 ook op het lokale netwerk, op `127.0.0.13`), zonder root omdat alleen loopback-adressen worden gebruikt. Elk kanaal heeft een ander demoprogramma (meerdere doses per dag, een uitgeschakeld programma, een interval), de klok van de pomp volgt de tijd, en het uitschakelen van de kalibratie meldt hoe lang die liep (`time1`).

Om de lokale modus te testen vult u de `lan_ips`-adressen in bij **Adressen van de pompen op het lokale netwerk** (opties van de integratie) of voegt u, zonder enig account, de integratie toe met **Alleen lokaal netwerk, zonder account** (het vlagbestand van de simulator is daarvoor niet nodig). Beide kanten delen één toestand: een wijziging via de cloud is lokaal zichtbaar, en omgekeerd. De oude `dc_runner` heeft geen lokale kant.

Om de regio **Simulator** in de configuratiestroom te laten verschijnen, maakt u het lokale vlagbestand aan (door git genegeerd, commit het nooit):

```bash
cp custom_components/aquamedic/simulator_enabled.example custom_components/aquamedic/.simulator_enabled
```

Herstart Home Assistant, voeg de integratie toe en kies *Simulator*; daarna wordt gevraagd naar de host-URL van de simulator (standaard `http://localhost:8080`) en de inloggegevens uit het configuratiebestand.

---

## Licentie

MIT – zie [LICENSE](../../LICENSE).

***

[buymecoffee]: https://paypal.me/Elwinmage
[buymecoffeebadge]: https://img.shields.io/badge/buy%20me%20a%20coffee-donate-yellow.svg?style=flat-square
[ruff-shield]: https://github.com/Elwinmage/ha-aquamedic-component/actions/workflows/ruff.yml/badge.svg
[ruff-link]: https://github.com/Elwinmage/ha-aquamedic-component/actions/workflows/ruff.yml
[pyright-shield]: https://github.com/Elwinmage/ha-aquamedic-component/actions/workflows/pyright.yml/badge.svg
[pyright-link]: https://github.com/Elwinmage/ha-aquamedic-component/actions/workflows/pyright.yml
[coverage-shield]: https://raw.githubusercontent.com/Elwinmage/ha-aquamedic-component/main/badges/coverage.svg
[coverage-link]: https://app.codecov.io/gh/Elwinmage/ha-aquamedic-component
