# Aquamedic 🌊
> Teil des **[ReefTech Project Ökosystems](https://elwinmage.github.io/reeftank/de.html)**
>
> <a href="https://elwinmage.github.io/elwintech/de/"><img src="https://raw.githubusercontent.com/Elwinmage/elwintech/main/assets/icones/ha-house-view-component.webp" height="24" align="absmiddle" alt="ElwinTech" /></a> ReefTech ist der Aquarium-Bereich von [**ElwinTech**](https://elwinmage.github.io/elwintech/de/) — das ganze Haus in Home Assistant, mit seiner animierten 3D-Ansicht.
<p align="center">
  <img src="../../icon.png" width="50%"/>
</p>

[![Marketplace Badge](https://img.shields.io/badge/Marketplace-Default-41BDF5.svg?style=flat-square)](https://github.com/hacs/default)
[![IoT Class](https://img.shields.io/badge/IoT%20Class-Cloud%20Polling-green?style=flat-square)](https://developers.home-assistant.io/docs/architecture_index/#branding)
[![GH-release](https://img.shields.io/github/v/release/Elwinmage/ha-aquamedic-component.svg?style=flat-square)](https://github.com/Elwinmage/ha-aquamedic-component/releases)
[![Ruff Status](https://github.com/Elwinmage/ha-aquamedic-component/actions/workflows/main.yml/badge.svg)](https://github.com/Elwinmage/ha-aquamedic-component/actions/workflows/main.yml)
[![HA & HACS Validation](https://github.com/Elwinmage/ha-aquamedic-component/actions/workflows/hass_and_hacs.yml/badge.svg)](https://github.com/Elwinmage/ha-aquamedic-component/actions/workflows/hass_and_hacs.yml)
[![Coverage](https://raw.githubusercontent.com/Elwinmage/ha-aquamedic-component/main/badges/coverage.svg)](https://app.codecov.io/gh/Elwinmage/ha-aquamedic-component)
[![GH-code-size](https://img.shields.io/github/languages/code-size/Elwinmage/ha-aquamedic-component.svg?color=red&style=flat-square)](https://github.com/Elwinmage/ha-aquamedic-component)
![Installations](https://img.shields.io/badge/dynamic/json?label=Active%20Installs&query=estimated&cacheSeconds=3600&url=https%3A%2F%2Fraw.githubusercontent.com%2FElwinmage%2Fha-aquamedic-component%2Fmain%2Fbadges%2Fstats.json&color=CE1126&logo=home-assistant)

# Supported Languages: [<img src="https://flagicons.lipis.dev/flags/4x3/gb.svg" width="5%"/>](https://github.com/Elwinmage/ha-aquamedic-component/blob/main/README.md) [<img src="https://flagicons.lipis.dev/flags/4x3/fr.svg" width="5%"/>](https://github.com/Elwinmage/ha-aquamedic-component/blob/main/doc/fr/README.fr.md) [<img src="https://flagicons.lipis.dev/flags/4x3/de.svg" width="5%"/>](https://github.com/Elwinmage/ha-aquamedic-component/blob/main/doc/de/README.de.md) [<img src="https://flagicons.lipis.dev/flags/4x3/es.svg" width="5%"/>](https://github.com/Elwinmage/ha-aquamedic-component/blob/main/doc/es/README.es.md) [<img src="https://flagicons.lipis.dev/flags/4x3/it.svg" width="5%"/>](https://github.com/Elwinmage/ha-aquamedic-component/blob/main/doc/it/README.it.md) [<img src="https://flagicons.lipis.dev/flags/4x3/pl.svg" width="5%"/>](https://github.com/Elwinmage/ha-aquamedic-component/blob/main/doc/pl/README.pl.md) [<img src="https://flagicons.lipis.dev/flags/4x3/pt.svg" width="5%"/>](https://github.com/Elwinmage/ha-aquamedic-component/blob/main/doc/pt/README.pt.md) [<img src="https://flagicons.lipis.dev/flags/4x3/nl.svg" width="5%"/>](https://github.com/Elwinmage/ha-aquamedic-component/blob/main/doc/nl/README.nl.md)

Steuern Sie Ihre Aqua Medic Pumpen über die Gizwits-Cloud-API mit Home Assistant.

---

<!-- generated:demo-videos:start -->

## 🎬 Demo-Videos

<table>
<tr>
<td><a href="https://www.youtube.com/watch?v=9Gh4YE6Ck9g"><img src="https://img.youtube.com/vi/9Gh4YE6Ck9g/0.jpg" alt="Aqua-Medic-Demo" width="300"/></a><br/><em>Aqua-Medic-Demo</em></td>
<td><a href="https://www.youtube.com/watch?v=NVk8CmkF0Xc"><img src="https://img.youtube.com/vi/NVk8CmkF0Xc/0.jpg" alt="Reefdoser-EVO-Demo" width="300"/></a><br/><em>Reefdoser-EVO-Demo</em></td>
</tr>
</table>

<!-- generated:demo-videos:end -->

<!-- ecosystem:start -->

## Verwandte Projekte

Die ReefTech-Projekte greifen ineinander: die Integrationen bringen Ihre Geräte in Home Assistant, die Karte zeigt und steuert sie, und das Backup hält sie bei einem Stromausfall am Laufen. Jedes funktioniert auch für sich allein.

<p align="center"><a href="https://elwinmage.github.io/reeftank/"><img src="https://raw.githubusercontent.com/Elwinmage/reeftank/main/assets/flower/ecosystem-flower.png" width="480" alt="ReefTech project ecosystem" /></a></p>

<table>
  <tr>
    <th width="100px"></th>
    <th>Projekt</th>
    <th>Funktion</th>
    <th>Arbeitet mit</th>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/ha-reefbeat-component/main/icon.png" width="64" alt="ha-reefbeat-component" /></td>
    <td>🐠<br /><a href="https://github.com/Elwinmage/ha-reefbeat-component"><b>ha-reefbeat-component</b></a></td>
    <td>Red Sea ReefBeat-Geräte, lokal gesteuert ohne Cloud: ReefATO+, ReefControl, ReefControl-Power, ReefDose, ReefLed, ReefMat, ReefRun und ReefWave.<br />Alarm-Blueprint für abweichende Modi, Kalibrierungen und niedrigen Akkustand. <a href="https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https://raw.githubusercontent.com/Elwinmage/ha-reefbeat-component/refs/heads/main/blueprints/automation/redsea_alerts.en.yaml"><img src="https://my.home-assistant.io/badges/blueprint_import.svg" alt="Open your Home Assistant instance and show the blueprint import dialog with a specific blueprint pre-filled." /></a></td>
    <td>ha-reef-card</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/ha-aquamedic-component/main/icon.png" width="64" alt="ha-aquamedic-component" /></td>
    <td>🌊<br /><b>ha-aquamedic-component</b><br /><i>(dieses Repository)</i></td>
    <td>Aqua Medic-Pumpen über die Gizwits-Cloud-API: EcoDrift- und SmartDrift-Strömungspumpen, DC Runner Rückförder- und Abschäumerpumpen, Reefdoser EVO 1, EVO 3 und EVO 5 Dosierpumpen.</td>
    <td>ha-reef-card</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/ha-vson-component/main/icon.png" width="64" alt="ha-vson-component" /></td>
    <td>🐟<br /><a href="https://github.com/Elwinmage/ha-vson-component"><b>ha-vson-component</b></a></td>
    <td>VSON-Futterautomaten über die VSON-Cloud-API: der WP8621 (Füttern, Akku, Warnung bei wenig Futter) und generische Erkennung jedes anderen VSON-Geräts. Der WP8621 kann auch vollständig lokal mit ESPHome laufen.</td>
    <td>ha-reef-card</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/ha-reef-maintenance-component/main/icon.png" width="64" alt="ha-reef-maintenance-component" /></td>
    <td>🐙<br /><a href="https://github.com/Elwinmage/ha-reef-maintenance-component"><b>ha-reef-maintenance-component</b></a></td>
    <td>Reinigungs- und Verschleißverfolgung für Geräte, die Home Assistant nicht erreicht: Strömungspumpen, Rückförderpumpen, Abschäumer, Reaktoren, alles was von Hand gewartet wird.</td>
    <td>ha-reef-card</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/ha-reef-card/main/icon.png" width="64" alt="ha-reef-card" /></td>
    <td>🪸<br /><a href="https://github.com/Elwinmage/ha-reef-card"><b>ha-reef-card</b></a></td>
    <td>Interaktive grafische Ansicht jedes Geräts auf Ihrem Dashboard und der einzige Weg, erweiterte Zeitpläne zu bearbeiten. Liest die vier Integrationen über den gemeinsamen <code>reef_role</code>-Vertrag, ohne Konfiguration auf Kartenseite. Zeichnet außerdem die Energieflüsse von reefbeatEnergyBackup. Ihre Aquariumkarte erweckt Ihr Becken mit ha-reeftank-component zum Leben.</td>
    <td>alle vier Integrationen und ha-reeftank-component für das Aquarium</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/ha-reeftank-component/main/icon.png" width="64" alt="ha-reeftank-component" /></td>
    <td>🐟<br /><a href="https://github.com/Elwinmage/ha-reeftank-component"><b>ha-reeftank-component</b></a></td>
    <td>Ein lebendiges Bild Ihres Beckens auf dem Dashboard: Ihr Foto, beleuchtet von Ihren echten Lampen, mit animierten Fischen und Korallen und Ihren Geräten und Entitäten darauf. Speichert die Aquarien und ihren Besatz, protokolliert die Fütterungen.</td>
    <td>ha-reef-card</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/reeftank-catalog/main/icon.png" width="64" alt="reeftank-catalog" /></td>
    <td>🐡<br /><a href="https://github.com/Elwinmage/reeftank-catalog"><b>reeftank-catalog</b></a></td>
    <td>Fische, Korallen und Texturen der Aquariumkarte, von ha-reeftank-component heruntergeladen und aktuell gehalten.</td>
    <td>ha-reeftank-component</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/reef-colorimeter/main/icon.png" width="64" alt="reef-colorimeter" /></td>
    <td>🧪<br /><a href="https://github.com/Elwinmage/reef-colorimeter"><b>reef-colorimeter</b></a></td>
    <td>🚧 <b>In Entwicklung.</b> Eine 3D-gedruckte Kammer und eine ESP32-S3-Kamera, die kolorimetrische Wassertests (Nitrat, Nitrit, Iod…) anstelle des Auges lesen, allein oder aus Home Assistant. Die Werte werden in ha-reeftank-component gespeichert, mit ihrer Tendenz und der Dosis, die eine ReefDose, ein Reefdoser EVO oder eine Chihiros-Pumpe in assistierter Dosierung daraus vorschlägt, angewendet nach Ihrem Ja.</td>
    <td>ha-reeftank-component, und ha-reefbeat-component oder ha-aquamedic-component für die assistierte Dosierung (Red Sea, Aqua Medic)</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/reef-co2-scrubber/main/icon.png" width="64" alt="reef-co2-scrubber" /></td>
    <td>🫧<br /><a href="https://github.com/Elwinmage/reef-co2-scrubber"><b>reef-co2-scrubber</b></a></td>
    <td>🚧 <b>In Entwicklung.</b> Ein 3D-gedruckter CO₂-Abscheider im Umluftbetrieb (Atemkalk): Die Luft aus dem Abschäumertopf läuft wieder durch den Atemkalk, statt in den Raum zu entweichen. Mit Wasserabscheider und Überwachung in Home Assistant: Verbrauch des Atemkalks per Kamera, Luftstrom und Füllstand des Abscheiders, eigene Lovelace-Karte und ein Blueprint für die drei Warnungen.</td>
    <td>eigenständig: Lovelace-Karte und Blueprint sind dabei</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/ha-reef-blueprints/main/icon.png" width="64" alt="ha-reef-blueprints" /></td>
    <td>🐬<br /><a href="https://github.com/Elwinmage/ha-reef-blueprints"><b>ha-reef-blueprints</b></a></td>
    <td>Automatisierungs-Blueprints für das gesamte Ökosystem: überfällige Wartungen, über den <code>reef_role</code>-Vertrag gefunden, nicht mehr erreichbare Geräte, ein regelmäßiger Heizertest und eine Relaisüberwachung. Acht Sprachen.</td>
    <td>alle vier Integrationen</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/reefbeatEnergyBackup/main/icon.png" width="64" alt="reefbeatEnergyBackup" /></td>
    <td>⚡<br /><a href="https://github.com/Elwinmage/reefbeatEnergyBackup"><b>reefbeatEnergyBackup</b></a></td>
    <td>Batterie-Backup bei Stromausfall. Ein 24V LiFePO₄-Pack, gesteuert von einem Raspberry Pi, mit schrittweiser Reduzierung der Pumpendrehzahl je nach Ladezustand.</td>
    <td>eigenständig oder zusammen mit ha-reefbeat-component und ha-reef-card</td>
  </tr>
</table>

Alle zusammen sind auf der [ReefTech-Projektseite](https://elwinmage.github.io/reeftank/) dokumentiert.

<!-- ecosystem:end -->

## Unterstützte Geräte

Ihr Gerät wird nicht unterstützt? Kontaktieren Sie mich.

> ✅ Unterstützt &nbsp;|&nbsp; 🧪 Ungetestet (könnte funktionieren) &nbsp;|&nbsp; ❌ Noch nicht unterstützt

| Gerät | | Interner Name | Produktschlüssel | Status |
|---|---|---|---|---|
| Aqua Medic EcoDrift / SmartDrift x.1 / x.3 | <img width="1024" height="1024" alt="image" src="https://github.com/user-attachments/assets/3cc74acc-aab7-4bbf-a386-51155cf11943" /> | `Current_Pump` | `63632f4902094055ab3fd994c0d612fa` | ✅ |
| Aqua Medic DC Runner x.1 / x.2 / x.3 (Rückförderpumpe) | <img width="368" height="441" alt="image" src="https://github.com/user-attachments/assets/99d5e986-a100-41b9-94dd-30b38d9b3661" /> | `DC_Runner` | `8879684725d14066922374e50889f893` | 🧪 |
| Aqua Medic DC Runner (Abschäumerpumpe) | <img alt="Abschäumer" src="../img/skimmer.png" width="200" /> | `DC_Runner` | `00276aa006684c05805c297f60058c3d` | ✅ |
| Aqua Medic Reefdoser EVO 5 (5-Kanal-Dosierpumpe) | <img alt="Reefdoser EVO 5" src="https://raw.githubusercontent.com/Elwinmage/ha-aquamedic-component/main/doc/img/reefdoser_evo5.png" width="200" /> | `Reef_Doser5` | `0c50e51476964bc18bf8efd9a7b5fc87` | ✅ |
| Aqua Medic Reefdoser EVO 3 (3-Kanal-Dosierpumpe) | <img alt="Reefdoser EVO 3" src="https://raw.githubusercontent.com/Elwinmage/ha-aquamedic-component/main/doc/img/reefdoser_evo3.png" width="200" /> | `Reef_Doser3` | `87c15434fa4b4f18a83e79e8890f2843` | ✅ |
| Aqua Medic Reefdoser EVO 1 (1-Kanal-Dosierpumpe) | <img alt="Reefdoser EVO 1" src="https://raw.githubusercontent.com/Elwinmage/ha-reef-card/main/src/img/aquamedic/am-reefdoser-evo1.png" width="110" /> | – | – | 🧪 |

Alle diese Geräte verwenden die Gizwits-IoT-Plattform (dasselbe Backend wie die offizielle Aqua Medic App). Die Unterstützung weiterer Geräte kann in zukünftigen Versionen hinzugefügt werden.

---

## Installation

### Über den Marketplace

Die Integration ist im Katalog. Suchen Sie einfach **Aqua Medic** in *Einstellungen > Marketplace* und installieren Sie sie.

> [!NOTE]
> Seit Home Assistant 2026.11 ist HACS als **Marketplace** Teil von Home Assistant (*Einstellungen > Marketplace*): Es muss nichts installiert werden, und eine bestehende HACS-Installation wird automatisch migriert. Bei einem älteren Home Assistant funktionieren dieselben Schritte in HACS.

Oder verwenden Sie die direkte Installationsschaltfläche:

[![Open your Home Assistant instance and open a repository inside the Home Assistant Community Store.](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=Elwinmage&repository=ha-aquamedic-component&category=integration)

Mit HACS auf einem älteren Home Assistant starten Sie Home Assistant danach neu.

---

## Entitäten

### EcoDrift / SmartDrift

#### Schalter

| Entität | Beschreibung |
|---|---|
| **Ein/Aus** | Hauptschalter |
| **Wellentyp** | Impulsmodus (aus) / Gezeitenmodus (ein) |
| **Fütterungsmodus** | Aktiviert die Fütterungspause |
| **Timer** | Aktiviert den Programmmodus |
| **0-10V-Steuermodus** | Wenn aktiv, wird der Durchflussregler deaktiviert |

#### Auswahllisten

| Entität | Optionen |
|---|---|
| **Wellenmodus** | Klassische Welle · Sinuswelle · Zufallswelle · Konstantfluss |
| **Kopplung** | Unabhängig · Master · Slave |

#### Zahlenwerte

| Entität | Bereich | Beschreibung |
|---|---|---|
| **Durchfluss** | 30–100 % | Motordurchfluss (im 0-10V-Modus deaktiviert, und solange der Timer aktiv ist: die Pumpe überschreibt den Durchfluss dann mit dem aktuellen Zeitfenster) |
| **Frequenz** | 0–100 % | Wellenfrequenz |
| **Fütterungsdauer** | 1–60 Min. | Dauer der Fütterungspause |

#### Binärsensoren (Diagnose)

| Entität | Beschreibung |
|---|---|
| **Überstromfehler** | Motorüberstrom / Kurzschluss |
| **Überspannungsfehler** | Motorüberspannung |
| **Übertemperaturfehler** | Motortemperatur zu hoch |
| **Unterspannungsfehler** | Motorunterspannung |
| **Blockierter Rotor** | Motor blockiert / klemmt |
| **Leerlauf-Fehler** | Pumpe läuft trocken |
| **UART-Kommunikationsfehler** | Kommunikationsfehler Modul ↔ Hauptplatine |

#### Schaltfläche (Diagnose)

| Entität | Beschreibung |
|---|---|
| **Aktualisieren** | Erzwingt eine sofortige Aktualisierung |

### DC Runner (Rückförderpumpe)

> 🧪 Unterstützung ist implementiert, aber **noch nicht auf echter Hardware getestet**. Feedback willkommen.

#### Schalter

| Entität | Beschreibung |
|---|---|
| **Ein/Aus** | Hauptschalter |
| **Fütterungsmodus** | Unterbricht den Durchfluss für 10 Minuten |
| **0-10V-Steuermodus** | Wenn aktiv, wird der Geschwindigkeitsregler deaktiviert (Pumpe über externes 0-10V-Signal gesteuert) |

#### Zahlenwerte

| Entität | Bereich | Beschreibung |
|---|---|---|
| **Durchfluss** | 30–100 % | Pumpengeschwindigkeit (Minimum 30 % — darunter kann der Motor blockieren) |

### DC Skimmer (DC-Runner-Abschäumerpumpe)

> ✅ Basiert auf einer echten Datapoint-Aufnahme des Geräts.

#### Schalter

| Entität | Beschreibung |
|---|---|
| **Ein/Aus** | Hauptschalter |
| **Fütterungsmodus** | Aktiviert die Fütterungspause |
| **Timer** | Aktiviert das Zeitprogramm |
| **0-10V-Steuermodus** | Wenn aktiv, wird der Geschwindigkeitsregler deaktiviert (Pumpe über externes 0-10V-Signal gesteuert) |

#### Auswahllisten

| Entität | Optionen |
|---|---|
| **Zeitmodus** | Stopp · Automatik · Fütterung |

#### Zahlenwerte

| Entität | Bereich | Beschreibung |
|---|---|---|
| **Motordrehzahl** | 30–100 % | Pumpengeschwindigkeit (Minimum 30 % — darunter kann der Motor blockieren; im 0-10V-Modus deaktiviert) |
| **Fütterungsdauer** | 1–60 Min. | Dauer der Fütterungspause |
| **Timer-Drehzahl** | 0–100 % | Im Zeitprogramm verwendete Drehzahl |
| **Timer-Fütterungsdauer** | 1–60 Min. | Im Zeitprogramm verwendete Fütterungsdauer |

#### Binärsensoren (Diagnose)

| Entität | Beschreibung |
|---|---|
| **Überstromfehler** | Motorüberstrom / Kurzschluss |
| **Überspannungsfehler** | Motorüberspannung |
| **Übertemperaturfehler** | Motortemperatur zu hoch |
| **Unterspannungsfehler** | Motorunterspannung |
| **Blockierter Rotor** | Motor blockiert / klemmt |
| **Leerlauf-Fehler** | Pumpe läuft trocken |
| **UART-Kommunikationsfehler** | Kommunikationsfehler Modul ↔ Hauptplatine |

#### Schaltfläche (Diagnose)

| Entität | Beschreibung |
|---|---|
| **Aktualisieren** | Erzwingt eine sofortige Aktualisierung |

> **Zum 0-10V-Steuermodus:** Jeder DC-Runner-Controller besitzt einen physischen 0-10V-Eingang für einen externen Aquariencomputer (Apex, GHL, …). Es ist ein Hardware-Anschluss, kein Cloud-Wert, und erscheint daher nicht als Geräteattribut — der Schalter *0-10V-Steuermodus* ist ein lokales Home-Assistant-Flag, das den Geschwindigkeitsregler deaktiviert, während die Pumpe extern gesteuert wird. Laut Aqua-Medic-Handbuch muss die Pumpe im 0-10V-Modus mit **≥ 60 %** laufen.

---

## Zeitfensterprogramm

Jede Pumpe mit Zeitsteuerung (EcoDrift / SmartDrift und die DC-Runner-Serie) speichert ein Programm mit bis zu **48 Zeitfenstern**. Die Pumpe folgt ihm, solange ihr Schalter **Timer** eingeschaltet ist.

#### Sensor

| Entität | Beschreibung |
|---|---|
| **Schedule** | Anzahl der programmierten Zeitfenster. Das Programm selbst steht im Attribut `schedule`. |

Jeder Eintrag von `schedule` beschreibt ein Zeitfenster, die Zeiten sind Minuten seit Mitternacht:

```yaml
- slot: 0
  start: 480        # 08:00
  end: 720          # 12:00
  mode: auto        # DC Runner series: stop · auto · feeding
  value: 60         # speed in %, or pause in minutes when feeding
```

Ein SmartDrift-Zeitfenster verwendet die Wellenmodi (`stop`, `classic_wave`, `sine_wave`, `random_wave`, `constant_flow`, `feeding`) und enthält außerdem `frequency` (%) und `tide` (`true` für Tide, `false` für Pulse).

#### Dienst `aquamedic.set_schedule`

Ersetzt das gesamte Programm einer oder mehrerer Pumpen. Zielen Sie auf den Sensor **Schedule** (`entity_id`) oder das Gerät (`device_id`).

```yaml
action: aquamedic.set_schedule
data:
  entity_id: sensor.skimmer_schedule
  slots:
    - { start: "08:00", end: "12:00", mode: auto, value: 60 }
    - { start: "12:00", end: "12:15", mode: feeding, value: 10 }
    - { start: "22:00", end: "23:59", mode: stop }
```

- `start` / `end` akzeptieren `"HH:MM"` oder Minuten seit Mitternacht; die Zeitfenster werden chronologisch gespeichert und jedes ungenutzte wird geleert, eine leere Liste löscht also das Programm.
- Zeitfenster dürfen sich nicht überlappen und nicht über Mitternacht gehen (schreiben Sie ein Nachtfenster als zwei Zeitfenster).
- Bei der DC-Runner-Serie muss ein laufendes Zeitfenster mindestens **30 %** betragen, wie der Geschwindigkeitsregler.
- Nur die tatsächlich geänderten Zeitfenster werden an die Cloud gesendet.

> Die Datenpunkte der Zeitfenster sind im Geräteschema dokumentiert, ihr Verhalten konnte aber nur mit dem lokalen Simulator geprüft werden: Kontrollieren Sie das erste geschriebene Programm in der Aqua-Medic-App.

---

## Reefdoser EVO 5 (Dosierpumpe)

> ✅ Hinzugefügt anhand der Datenpunktliste und einer Statusabfrage, die ein Nutzer von einem echten Gerät gemeldet hat (Cloud-Region EU). Entitäten und Dosierprogramm folgen dieser Aufzeichnung – bitte melden Sie abweichendes Verhalten Ihrer Pumpe. Die EVO 3 (3 Kanäle) wurde von einem Nutzer als funktionsfähig bestätigt: sie stellt nur die Kanäle 1–3 bereit.

#### Entitäten

| Entität | Beschreibung |
|---|---|
| **Ein/Aus** | Hauptschalter (Aus stoppt jede Dosierung) |
| **Kanal 1–5 Dosierung** | Manueller Lauf eines Kanals |
| **Kanal 1–5 Zeitplan** | Schaltet das Dosierprogramm eines Kanals ein oder aus (Konfiguration) |
| **Kalibrierung** / **Kalibrierkanal** / **Kalibriermenge** | Kalibriermodus, kalibrierter Kanal (1–5) und Menge (10–100) (Konfiguration) |
| **Kanal 1–5 Intervall** | Übersprungene Tage zwischen zwei Dosiertagen (0–30): `0` dosiert täglich, `1` jeden zweiten Tag (Konfiguration) |
| **Kanal 1–5 Dosierprogramm** | Sensor: pro Tag dosiertes Volumen in ml. Das Programm steht im Attribut `schedule` |
| **Kalibrierzeit** | Von der Pumpe gemeldete Kalibrierzeit in Sekunden (Diagnose) |
| **Offener Stromkreis** / **UART-Kommunikationsfehler** | Warnungen (Diagnose) |
| **Aktualisieren** | Erzwingt eine sofortige Aktualisierung |
| **Kanal 1–5 Ergänzung** | Ergänzung des Kopfes, aus dem Ergänzungskatalog gewählt (`none`: leerer Kopf). Das Attribut `supplement` beschreibt sie für die Karte |
| **Kanal 1–5 Flaschengröße** / **Kanal 1–5 verbleibende Ergänzung** | Größe einer vollen Flasche und Restmenge, in ml. Die Restmenge sinkt mit den Dosen des Programms; beim Nachfüllen neu setzen |
| **Kanal 1–5 Vorratsüberwachung** | Verfolgt den Vorrat des Kopfes (Füllstand, verbleibende Tage, Warnung) (Konfiguration) |
| **Vorratswarnung** | Verbleibende Tage, unter denen ein Kopf warnt (Konfiguration) |
| **Kanal 1–5 verbleibende Tage** / **heute dosiert** / **Dosen heute** | Tage, die die Flasche noch reicht (Attribut `low`: unter der Vorratswarnung), Menge und Anzahl der heute bereits fälligen Dosen des Programms |
| **Ergänzungskatalog** / **Automatische Aktualisierung** | Version des Ergänzungskatalogs ([reeftech-catalog](https://github.com/Elwinmage/reeftech-catalog)) und seine automatische Aktualisierung (am Konto mit einer Dosierpumpe) |

> Die Pumpe weiß nicht, was sie dosiert, und zählt keine Dosis: Ergänzung, Flasche und Vorrat führt die Integration, die jede Minute von jeder Flasche abzieht, was das Programm vorsah (Pumpe und Kanalprogramm an). Mit einem Intervall wird die geplante Menge auf alle Tage verteilt. Das zeigt die [ha-reef-card](https://github.com/Elwinmage/ha-reef-card) in der Reefdoser-Ansicht, wie bei einer ReefDose.

#### Dosierprogramm

Jeder Kanal speichert bis zu **24 Dosierungen**: Die Pumpe dosiert die angegebene Menge einmal täglich zur angegebenen Uhrzeit, solange der Zeitplan-Schalter des Kanals eingeschaltet ist. Jeder Eintrag von `schedule` ist eine Dosierung; die Zeit in Minuten seit Mitternacht, die Menge in ganzen ml:

```yaml
- slot: 0
  time: 915        # 15:15
  amount_ml: 2
```

#### Dienst `aquamedic.set_doser_schedule`

Ersetzt die gesamte Dosiertabelle eines oder mehrerer Kanäle. Zielen Sie auf den Sensor **Dosierprogramm** des Kanals (`entity_id`).

```yaml
action: aquamedic.set_doser_schedule
data:
  entity_id: sensor.reefdoser_kanal_1_dosierprogramm
  doses:
    - { time: "08:00", amount_ml: 2 }
    - { time: "20:00", amount_ml: 2 }
```

- `time` akzeptiert `"HH:MM"` oder Minuten seit Mitternacht; die Dosierungen werden chronologisch gespeichert und ungenutzte Plätze gelöscht, eine leere Liste löscht also das Programm.
- Zwei Dosierungen dürfen nicht in derselben Minute liegen, die Menge ist eine ganze Zahl in ml (1–65535).
- Es wird nichts gesendet, wenn die Pumpe die gewünschte Tabelle bereits enthält.

> Die Pumpe antwortet auch im lokalen Netz (siehe **Zugriff über das lokale Netzwerk** weiter unten): EVO 3 und EVO 5 werden lokal gelesen und gesteuert (Ein/Aus, manueller Lauf, Intervall und Dosierprogramm jedes Kanals). Diese Befehle wurden nur an einer echten EVO 3 geprüft.


#### Assistiertes Dosieren

Wie ein ReefDose-Kopf von [ha-reefbeat-component](https://github.com/Elwinmage/ha-reefbeat-component) kann jeder Kanal seine Tagesdosis aus Ihren Testergebnissen vorschlagen. Stellen Sie die Dosisregelung auf *Assistiertes Dosieren*, wählen Sie den Parameter und sein Ziel, geben Sie die Wirkung des Supplements (was 1 mL in 100 L anhebt) und das Wasservolumen an (oder lassen Sie es aus dem ReefTank-Aquarium kommen, in dem die Pumpe platziert ist). Nach jedem Test erfassen Sie ihn (oder `aquamedic.record_measurement`): Die Integration schätzt den Verbrauch aus den von den Tabellen dosierten Mengen und schlägt eine Dosis vor, die beim Anwenden die Dosistabelle zu denselben Uhrzeiten in ganzen mL skaliert. Innerhalb von 2 % der aktuellen Dosis wird die aktuelle Dosis bestätigt. In ReefTank erfasste Tests erreichen den Kanal sofort; `aquamedic.update_measurement` und `aquamedic.delete_measurement` korrigieren oder entfernen ein Ergebnis.

ReefTank kann die Kanäle auch fragen, was aus einem erfassten Test folgt (`reeftank.water_test` mit Antwort aufgerufen, oder `reeftank.dose_advice`): Jeder auf diese Chemie geregelte Kanal antwortet mit seiner aktuellen und der vorgeschlagenen Dosis – oder dass die aktuelle Dosis bestätigt ist, oder dass der Test zu wiederholen ist – und `reeftank.dose_apply` schreibt einen angenommenen Vorschlag auf die Pumpe, genau wie **Vorgeschlagene Dosis übernehmen**. So zeigt ein Gerät, das Tests erfasst (das [Reef Colorimeter](https://github.com/Elwinmage/reef-colorimeter)), die neue Dosis an und lässt sie direkt annehmen; abgelehnt bleibt der Vorschlag hier offen. Ein Vorschlag, der nicht mehr der offene ist (neuerer Test, inzwischen andere Dosis eingestellt), wird abgelehnt. ReefTank zählt Jod und Eisen in ppb, die Regelung in ppm (mg/L): Ihre Ergebnisse werden beim Eingang umgerechnet, und zurück, wenn sie am Kanal korrigiert werden (zuvor wurden sie unverändert gelesen: 60 ppb Jod kamen als 60 mg/L an).

---

## Mit ha-reef-card

[ha-reef-card](https://github.com/Elwinmage/ha-reef-card) zeigt jede Pumpe auf Ihrem Dashboard: ihre Geschwindigkeit auf dem Bild, die gemeldeten Fehler, das bewegte Wasser und ihr Zeitfenster-Programm, das in der Karte bearbeitet wird (über `aquamedic.set_schedule`). Eine DC Runner wird als Förderpumpe oder als Abschäumerpumpe gezeigt, je nach der in der Integration festgelegten Rolle. Siehe die [Aqua-Medic-Seite](https://github.com/Elwinmage/ha-reef-card/blob/main/doc/de/aquamedic.de.md#aqua-medic) der Karte.

<!-- maintenance-section:start -->

## Wartung

Die Integration verfolgt die Reinigungs- und Verschleißaufgaben jeder Pumpe. Jede Aufgabe hat drei Entitäten: einen **Button**, um die Erledigung zu erfassen, einen **Schieberegler** für das Intervall und einen **Schalter**, um ihre Meldungen stummzuschalten. Nichts wird in die Cloud gesendet — der Zustand wird lokal je Konfigurationseintrag gespeichert.

Die DC-Runner-Rückförderpumpe und die DC-Skimmer-Pumpe teilen sich Firmware und Gizwits-Product-Key, die API kann sie also nicht unterscheiden. Legen Sie es einmal über die Auswahl **Pumpenrolle** fest, die Aufgabenliste folgt (die Integration lädt sich dafür neu). Solange die Rolle *Nicht festgelegt* ist, hat eine DC Runner keine Aufgabe. EcoDrift / SmartDrift fragen nie.

| Pumpe | Aufgabe | Standard | Bereich |
|---|---|---|---|
| EcoDrift / SmartDrift | Rotor und Filterkorb reinigen | 2 | 1–3 |
| EcoDrift / SmartDrift | Pumpe entkalken | 6 | 3–9 |
| EcoDrift / SmartDrift | Rotor und Lager ersetzen | 18 | 12–24 |
| DC Runner (Rückförderung) | Ansaugkorb reinigen | 6 w | 3–9 w |
| DC Runner (Rückförderung) | Rotor und Pumpenkammer reinigen | 4 | 2–6 |
| DC Runner (Rückförderung) | Rotor und Lager ersetzen | 18 | 12–24 |
| DC Runner (Abschäumer) | Schaumtopf reinigen | 2 w | 1–4 w |
| DC Runner (Abschäumer) | Venturi und Luftschlauch reinigen | 4 w | 2–8 w |
| DC Runner (Abschäumer) | Nadelrad reinigen | 2 | 1–4 |
| DC Runner (Abschäumer) | Abschäumerkörper entkalken | 6 | 3–12 |
| DC Runner (Abschäumer) | Nadelrad und Lager ersetzen | 18 | 12–24 |

> Werte in Monaten, außer mit `w` (Wochen). Aqua Medic nennt keine Zahlenwerte; diese Vorgaben stammen aus der Riffaquaristik-Praxis und sind alle pro Pumpe einstellbar.

### Benachrichtigungen

Die Integration benachrichtigt bewusst nie selbst. Das übernimmt der Blueprint **Aqua Medic watch**, der auch Hardwarefehler und Pumpen ohne Verbindung abdeckt. Die Integration installiert ihn beim Start von Home Assistant, in dessen Sprache, unter `blueprints/automation/aquamedic/` und hält ihn aktuell (eine von Ihnen geänderte Kopie bleibt unberührt). Um ihn selbst zu importieren, nutzen Sie die Schaltfläche unten:

[![Open your Home Assistant instance and show the blueprint import dialog with a specific blueprint pre-filled.](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2FElwinmage%2Fha-aquamedic-component%2Fblob%2Fmain%2Fblueprints%2Fautomation%2Faquamedic_alerts.en.yaml)

Eine französische Fassung liegt als [`aquamedic_alerts.fr.yaml`](https://github.com/Elwinmage/ha-aquamedic-component/blob/main/blueprints/automation/aquamedic_alerts.fr.yaml) bei.

Die Aufgaben erscheinen auch in der Wartungsansicht von [ha-reef-card](https://github.com/Elwinmage/ha-reef-card), neben denen von Red Sea: beide Integrationen veröffentlichen denselben `reef_role`-Entitätsvertrag.

<!-- maintenance-section:end -->

## Konfiguration

Gehen Sie zu **Einstellungen → Geräte & Dienste → Integration hinzufügen → Aqua Medic**.

Wählen Sie dann **Mit meinem Aqua-Medic-Konto** (die Felder unten) oder **Nur lokales Netzwerk, ohne Konto** (siehe **Nur lokales Netzwerk** weiter unten).

| Feld | Beschreibung |
|---|---|
| **E-Mail** | E-Mail-Adresse Ihres Aqua Medic-Kontos |
| **Passwort** | Passwort Ihres Aqua Medic-Kontos |
| **Gizwits-Server** | Regionaler Server — **Europa** für EU-Nutzer wählen |
| **Aktualisierungsintervall** | Abfrageintervall (5–300 s, Standard 30 s) |

Der richtige Server wird automatisch anhand der Home Assistant-Sprache vorausgewählt.

Nach der Einrichtung kann das Aktualisierungsintervall über **Einstellungen → Geräte & Dienste → Aqua Medic → Konfigurieren** geändert werden.

### Zugriff über das lokale Netzwerk (optional)

Die Pumpen antworten auch in Ihrem lokalen Netzwerk. Sobald Sie ihre Adresse angeben, gehen Messwerte und die wichtigsten Steuerbefehle direkt an die Pumpe statt über die Cloud: schneller, und es funktioniert weiter, wenn die Cloud langsam ist oder ausfällt. Ihr Aqua-Medic-Konto wird weiterhin benötigt: Es listet Ihre Pumpen auf und dient als Ausweichlösung. Ganz ohne Konto geht es auch: siehe **Nur lokales Netzwerk** weiter unten.

1. Geben Sie jeder Pumpe eine feste Adresse (eine DHCP-Reservierung im Router).
2. Öffnen Sie **Einstellungen → Geräte & Dienste → Aqua Medic → Konfigurieren** und tragen Sie bei **Pumpenadressen im lokalen Netzwerk** die IP-Adresse jeder Pumpe ein, durch Kommas getrennt.

- Lokal gesendete Befehle bei EcoDrift / SmartDrift: Ein/Aus, Puls und Tide, Fütterung, Timer ein/aus, Wellenmodus, Kopplung, Durchfluss, Frequenz und Fütterungsdauer.
- Lokal gesendete Befehle beim DC Runner (Rückförder- und Abschäumerpumpe): Ein/Aus und Drehzahl.
- Lokal gesendete Befehle bei der Reefdoser EVO 3 und EVO 5: Ein/Aus, dazu manueller Lauf, Intervall und Dosierprogramm jedes Kanals.
- Alles andere läuft weiterhin über die Cloud: Zeitfenster, die übrigen Befehle des DC Runner, Kalibrierung und Zeitplan-Schalter der Reefdoser. Gelesen werden diese Werte trotzdem lokal.
- Antwortet eine Pumpe lokal nicht, wird sie wieder über die Cloud gelesen; sobald sie antwortet, kehrt die Integration zum lokalen Netzwerk zurück.
- Eine lokal gelesene Pumpe wird als online angezeigt, auch wenn die Cloud sie als offline meldet.
- Getestet an einer SmartDrift 11.1. Die Befehle für DC Runner 2.3 und Reefdoser EVO 3 sind die, die das Projekt [Aqua-Medic-Local](https://github.com/helmarw/Aqua-Medic-Local) an echten Pumpen geprüft hat. Die EVO 5 erhält die Befehle der EVO 3, ungeprüft an einer echten EVO 5: Ein Schreibvorgang, den die Pumpe nicht bestätigt, wird über die Cloud erneut gesendet.

### Nur lokales Netzwerk (ohne Konto)

Eine Pumpe lässt sich auch ganz ohne Aqua-Medic-Konto einrichten — etwa eine, die sich nicht in die App aufnehmen lässt. Home Assistant spricht dann nur in Ihrem Netzwerk mit ihr: Nichts läuft über die Cloud.

1. Geben Sie jeder Pumpe eine feste Adresse (eine DHCP-Reservierung im Router).
2. Fügen Sie die Integration hinzu, wählen Sie **Nur lokales Netzwerk, ohne Konto** und geben Sie die Adresse jeder Pumpe ein, durch Kommas getrennt.

- So einrichtbare Pumpen: EcoDrift / SmartDrift, DC Runner (Rückförder- und Abschäumerpumpe), Reefdoser EVO 3 und EVO 5. Die Beschreibung ihrer Datenpunkte wird mit der Integration ausgeliefert.
- Alle Befehle gehen an die Pumpe, auch die, die die Liste oben der Cloud überlässt (Zeitfenster, Kalibrierung …) und die nicht an echten Pumpen geprüft wurden. Ein Befehl, den die Pumpe nicht bestätigt, wird als Fehler gemeldet.
- Eine Pumpe gibt sich über die Gizwits-Erkennung (UDP 12414) zu erkennen oder ersatzweise über ihre Modulinformationen (TCP 12416). Sie heißt nach ihrem Modell und dem Ende ihrer MAC-Adresse (nach ihrer Adresse, wenn die Erkennung nicht antwortet): Benennen Sie sie in Home Assistant um.
- Eine Pumpe, die nicht antwortet, wird als nicht verfügbar angezeigt und kommt von selbst zurück.
- Zum Hinzufügen, Entfernen oder Umziehen einer Pumpe **⋮ → Neu konfigurieren** am Eintrag verwenden; unter **Konfigurieren** steht das Aktualisierungsintervall.
- Richten Sie so keine Pumpe ein, die bereits über Ihr Konto kommt: Tragen Sie ihre Adresse stattdessen in den Optionen des Konto-Eintrags ein (siehe oben). Ein Konto-Eintrag und ein lokaler Eintrag können für verschiedene Pumpen nebeneinander bestehen.

---

## Entwicklung

### Lokaler Simulator

Ein Gizwits-Simulator (`scripts/gizwits_simulator.py`) ermöglicht das Testen der Integration ohne echte Hardware oder Cloud-Zugang: Er spielt die Cloud-API und auf Wunsch die Pumpen im lokalen Netzwerk. Konfiguration über `scripts/gizwits_sim_config.json`:

| Schlüssel | Beschreibung |
|---|---|
| `username` / `password` | Anmeldedaten, die die Integration verwenden muss |
| `virtual_ip` | IP, an die der Simulator bindet (`127.0.0.1` überspringt die virtuelle IP) |
| `interface` | Netzwerkschnittstelle für die virtuelle IP (optional; wird sonst automatisch über die Standardroute erkannt, Fallback `eth0`; überschreibbar mit `-i/--interface`) |
| `port` | Port (Standard `8080`) |
| `devices` | Liste von `{ "type": ..., "count": N }`; Typen: `smartdrift`, `dc_runner` (alte, vermutete Variante), `dc_runner_return` (Rückförderpumpe der DC-Runner-Serie), `dc_skimmer` (Abschäumerpumpe der DC-Runner-Serie — gleiche Firmware wie `dc_runner_return`), `reefdoser` (Dosierpumpe Reefdoser EVO 5), `reefdoser3` (Reefdoser EVO 3, echter Product Key und echte Datenpunkte), `reefdoser1` (Reefdoser EVO 1, **angenommene** 1-Kanal-Variante mit erfundenem Product Key, um die Erkennung der Kanalzahl zu testen). Außer bei `dc_runner` werden die Datenpunkt-Dokumente der echten Pumpen ausgeliefert (`scripts/devices_datapoints/`) |
| `lan_ips` | Optional, in einem `devices`-Eintrag: eine Adresse pro Gerät des Eintrags, der Reihe nach. Das Gerät antwortet dann auch im lokalen Netzwerk wie eine echte Pumpe (UDP 12414, TCP 12416). Jede Adresse wird der Schnittstelle hinzugefügt und beim Beenden entfernt: freie Adressen wählen (Adressen aus `127.0.0.0/8` brauchen keine Einrichtung). Mit `"lan_udp": false` daneben ignorieren die Geräte des Eintrags die Erkennung und geben sich nur über ihre Modulinformationen zu erkennen |

Start: `sudo python3 scripts/gizwits_simulator.py` (Root nötig für die virtuelle IP).

Um nur die Dosierpumpen zu testen, startet `python3 scripts/gizwits_simulator.py -c scripts/gizwits_sim_config_evo.json` eine Reefdoser EVO 5, eine EVO 3 und eine EVO 1 (die EVO 3 auch im lokalen Netz, unter `127.0.0.13`), ohne Root, da nur Loopback-Adressen genutzt werden. Jeder Kanal hat ein anderes Demoprogramm (mehrere Dosen am Tag, ein ausgeschaltetes Programm, ein Intervall), die Uhr der Pumpe folgt der Zeit, und das Ausschalten der Kalibrierung meldet ihre Laufzeit (`time1`).

Zum Testen des lokalen Modus die `lan_ips`-Adressen bei **Pumpenadressen im lokalen Netzwerk** (Optionen der Integration) eintragen oder, ganz ohne Konto, die Integration mit **Nur lokales Netzwerk, ohne Konto** hinzufügen (die Flag-Datei des Simulators ist dafür nicht nötig). Beide Seiten teilen sich einen Zustand: Eine Änderung über die Cloud ist lokal sichtbar und umgekehrt. Der alte `dc_runner` hat keine lokale Seite.

Damit die Region **Simulator** im Konfigurationsdialog erscheint, lege die lokale Flag-Datei an (git-ignoriert, niemals committen):

```bash
cp custom_components/aquamedic/simulator_enabled.example custom_components/aquamedic/.simulator_enabled
```

Starte Home Assistant neu, füge die Integration hinzu und wähle *Simulator*; danach werden die Simulator-URL (Standard `http://localhost:8080`) und die Zugangsdaten abgefragt.

---

## Lizenz

MIT – siehe [LICENSE](../../LICENSE).

