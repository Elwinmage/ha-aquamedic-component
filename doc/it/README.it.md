# Aquamedic 🌊
> Fa parte dell'**[Ecosistema ReefTech Project](https://elwinmage.github.io/reeftank/it.html)**
>
> <a href="https://elwinmage.github.io/elwintech/it/"><img src="https://raw.githubusercontent.com/Elwinmage/elwintech/main/assets/icones/ha-house-view-component.webp" height="24" align="absmiddle" alt="ElwinTech" /></a> ReefTech è il polo acquario di [**ElwinTech**](https://elwinmage.github.io/elwintech/it/) — tutta la casa in Home Assistant, con la sua vista 3D animata.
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

Controlla le tue pompe Aqua Medic da Home Assistant tramite l'API cloud Gizwits.

---

<!-- generated:demo-videos:start -->

## 🎬 Video dimostrativi

<table>
<tr>
<td><a href="https://www.youtube.com/watch?v=9Gh4YE6Ck9g"><img src="https://img.youtube.com/vi/9Gh4YE6Ck9g/0.jpg" alt="Demo Aqua Medic" width="300"/></a><br/><em>Demo Aqua Medic</em></td>
<td><a href="https://www.youtube.com/watch?v=NVk8CmkF0Xc"><img src="https://img.youtube.com/vi/NVk8CmkF0Xc/0.jpg" alt="Demo Reefdoser EVO" width="300"/></a><br/><em>Demo Reefdoser EVO</em></td>
</tr>
</table>

<!-- generated:demo-videos:end -->

<!-- ecosystem:start -->

## Progetti correlati

I progetti ReefTech si incastrano tra loro: le integrazioni portano la tua attrezzatura in Home Assistant, la scheda la mostra e la pilota, e il backup la mantiene in funzione durante un blackout. Ognuno funziona anche da solo.

<p align="center"><a href="https://elwinmage.github.io/reeftank/"><img src="https://raw.githubusercontent.com/Elwinmage/reeftank/main/assets/flower/ecosystem-flower.png" width="480" alt="ReefTech project ecosystem" /></a></p>

<table>
  <tr>
    <th width="100px"></th>
    <th>Progetto</th>
    <th>Ruolo</th>
    <th>Funziona con</th>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/ha-reefbeat-component/main/icon.png" width="64" alt="ha-reefbeat-component" /></td>
    <td>🐠<br /><a href="https://github.com/Elwinmage/ha-reefbeat-component"><b>ha-reefbeat-component</b></a></td>
    <td>Dispositivi Red Sea ReefBeat, pilotati in locale senza cloud: ReefATO+, ReefControl, ReefControl-Power, ReefDose, ReefLed, ReefMat, ReefRun e ReefWave.<br />blueprint di allerta per modalità anomale, calibrazioni e batteria scarica. <a href="https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https://raw.githubusercontent.com/Elwinmage/ha-reefbeat-component/refs/heads/main/blueprints/automation/redsea_alerts.en.yaml"><img src="https://my.home-assistant.io/badges/blueprint_import.svg" alt="Open your Home Assistant instance and show the blueprint import dialog with a specific blueprint pre-filled." /></a></td>
    <td>ha-reef-card</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/ha-aquamedic-component/main/icon.png" width="64" alt="ha-aquamedic-component" /></td>
    <td>🌊<br /><b>ha-aquamedic-component</b><br /><i>(questo repository)</i></td>
    <td>Pompe Aqua Medic tramite l'API cloud Gizwits: pompe di movimento EcoDrift e SmartDrift, pompe DC Runner di risalita e dello schiumatoio, pompe dosometriche Reefdoser EVO 1, EVO 3 ed EVO 5.</td>
    <td>ha-reef-card</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/ha-vson-component/main/icon.png" width="64" alt="ha-vson-component" /></td>
    <td>🐟<br /><a href="https://github.com/Elwinmage/ha-vson-component"><b>ha-vson-component</b></a></td>
    <td>Alimentatori automatici VSON tramite l'API cloud VSON: l'alimentatore WP8621 (alimenta, batteria, avviso cibo scarso) e rilevamento generico di qualsiasi altro dispositivo VSON. Il WP8621 può anche funzionare totalmente in locale con ESPHome.</td>
    <td>ha-reef-card</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/ha-reef-maintenance-component/main/icon.png" width="64" alt="ha-reef-maintenance-component" /></td>
    <td>🐙<br /><a href="https://github.com/Elwinmage/ha-reef-maintenance-component"><b>ha-reef-maintenance-component</b></a></td>
    <td>Tracciamento di pulizia e usura per l'attrezzatura che Home Assistant non può interrogare: pompe di movimento, pompe di risalita, schiumatoi, reattori, tutto ciò che curi a mano.</td>
    <td>ha-reef-card</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/ha-reef-card/main/icon.png" width="64" alt="ha-reef-card" /></td>
    <td>🪸<br /><a href="https://github.com/Elwinmage/ha-reef-card"><b>ha-reef-card</b></a></td>
    <td>Vista grafica interattiva di ogni dispositivo sulla tua dashboard, e unico modo per modificare le programmazioni avanzate. Legge le quattro integrazioni tramite il contratto <code>reef_role</code> comune, senza configurazione lato scheda. Disegna anche i flussi di energia di reefbeatEnergyBackup. La sua scheda acquario dà vita alla vostra vasca con ha-reeftank-component.</td>
    <td>tutte e quattro le integrazioni, e ha-reeftank-component per l'acquario</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/ha-reeftank-component/main/icon.png" width="64" alt="ha-reeftank-component" /></td>
    <td>🐟<br /><a href="https://github.com/Elwinmage/ha-reeftank-component"><b>ha-reeftank-component</b></a></td>
    <td>Un'immagine viva della vostra vasca sulla plancia: la vostra foto, illuminata dalle vostre vere lampade, con pesci e coralli animati, e sopra i vostri dispositivi ed entità. Conserva gli acquari e la loro fauna, registra le alimentazioni.</td>
    <td>ha-reef-card</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/reeftank-catalog/main/icon.png" width="64" alt="reeftank-catalog" /></td>
    <td>🐡<br /><a href="https://github.com/Elwinmage/reeftank-catalog"><b>reeftank-catalog</b></a></td>
    <td>Pesci, coralli e texture della scheda acquario, scaricati e tenuti aggiornati da ha-reeftank-component.</td>
    <td>ha-reeftank-component</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/reef-colorimeter/main/icon.png" width="64" alt="reef-colorimeter" /></td>
    <td>🧪<br /><a href="https://github.com/Elwinmage/reef-colorimeter"><b>reef-colorimeter</b></a></td>
    <td>🚧 <b>In fase di sviluppo.</b> Una camera stampata in 3D e una fotocamera ESP32-S3 che leggono al posto dell'occhio i test colorimetrici dell'acqua (nitrato, nitrito, iodio…), da sole o da Home Assistant. Valori registrati in ha-reeftank-component, con la loro tendenza e la dose che una ReefDose, una Reefdoser EVO o una pompa Chihiros in dosaggio assistito ne ricava, applicata dopo il vostro sì.</td>
    <td>ha-reeftank-component, e ha-reefbeat-component o ha-aquamedic-component per il dosaggio assistito (Red Sea, Aqua Medic)</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/reef-co2-scrubber/main/icon.png" width="64" alt="reef-co2-scrubber" /></td>
    <td>🫧<br /><a href="https://github.com/Elwinmage/reef-co2-scrubber"><b>reef-co2-scrubber</b></a></td>
    <td>🚧 <b>In fase di sviluppo.</b> Uno scrubber di CO₂ a ricircolo (calce sodata) stampato in 3D: l'aria del bicchiere dello schiumatoio ripassa nella calce sodata invece di uscire nella stanza. Con la sua trappola per l'acqua e il monitoraggio in Home Assistant: consumo della calce sodata visto da una fotocamera, flusso d'aria e livello della trappola, la sua scheda Lovelace e un blueprint per i tre avvisi.</td>
    <td>da solo: scheda Lovelace e blueprint sono inclusi</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/ha-reef-blueprints/main/icon.png" width="64" alt="ha-reef-blueprints" /></td>
    <td>🐬<br /><a href="https://github.com/Elwinmage/ha-reef-blueprints"><b>ha-reef-blueprints</b></a></td>
    <td>Blueprint di automazione comuni a tutto l'ecosistema: manutenzioni scadute trovate tramite il contratto <code>reef_role</code>, dispositivi diventati irraggiungibili, un test periodico dei riscaldatori e una sorveglianza dei relè. Otto lingue.</td>
    <td>tutte e quattro le integrazioni</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/reefbeatEnergyBackup/main/icon.png" width="64" alt="reefbeatEnergyBackup" /></td>
    <td>⚡<br /><a href="https://github.com/Elwinmage/reefbeatEnergyBackup"><b>reefbeatEnergyBackup</b></a></td>
    <td>Backup a batteria in caso di blackout. Un pacco 24V LiFePO₄ gestito da un Raspberry Pi, con degrado progressivo della velocità delle pompe in base allo stato di carica.</td>
    <td>da solo, o insieme a ha-reefbeat-component e ha-reef-card</td>
  </tr>
</table>

Sono tutti documentati insieme sulla [pagina del progetto ReefTech](https://elwinmage.github.io/reeftank/).

<!-- ecosystem:end -->

## Dispositivi supportati

Il tuo dispositivo non è supportato? Contattami.

> ✅ Supportato &nbsp;|&nbsp; 🧪 Non testato (potrebbe funzionare) &nbsp;|&nbsp; ❌ Non ancora supportato

| Dispositivo | | Nome interno | Chiave prodotto | Stato |
|---|---|---|---|---|
| Aqua Medic EcoDrift / SmartDrift x.1 / x.3 | <img width="368" height="1024" alt="image" src="https://github.com/user-attachments/assets/3cc74acc-aab7-4bbf-a386-51155cf11943" /> | `Current_Pump` | `63632f4902094055ab3fd994c0d612fa` | ✅ |
| Aqua Medic DC Runner x.1 / x.2 / x.3 (pompa di ritorno) | <img width="368" height="441" alt="image" src="https://github.com/user-attachments/assets/99d5e986-a100-41b9-94dd-30b38d9b3661" /> | `DC_Runner` | `8879684725d14066922374e50889f893` | 🧪 |
| Aqua Medic DC Runner (pompa per schiumatoio) | <img alt="schiumatoio" src="../img/skimmer.png" width="200" /> | `DC_Runner` | `00276aa006684c05805c297f60058c3d` | ✅ |
| Aqua Medic Reefdoser EVO 5 (pompa dosatrice a 5 canali) | <img alt="Reefdoser EVO 5" src="https://raw.githubusercontent.com/Elwinmage/ha-aquamedic-component/main/doc/img/reefdoser_evo5.png" width="200" /> | `Reef_Doser5` | `0c50e51476964bc18bf8efd9a7b5fc87` | ✅ |
| Aqua Medic Reefdoser EVO 3 (pompa dosatrice a 3 canali) | <img alt="Reefdoser EVO 3" src="https://raw.githubusercontent.com/Elwinmage/ha-aquamedic-component/main/doc/img/reefdoser_evo3.png" width="200" /> | `Reef_Doser3` | `87c15434fa4b4f18a83e79e8890f2843` | ✅ |
| Aqua Medic Reefdoser EVO 1 (pompa dosatrice a 1 canale) | <img alt="Reefdoser EVO 1" src="https://raw.githubusercontent.com/Elwinmage/ha-reef-card/main/src/img/aquamedic/am-reefdoser-evo1.png" width="110" /> | – | – | 🧪 |

Tutti questi dispositivi utilizzano la piattaforma IoT Gizwits (lo stesso backend dell'app ufficiale Aqua Medic). Il supporto per ulteriori dispositivi potrà essere aggiunto nelle versioni future.

---

## Installazione

### Tramite il Marketplace

L'integrazione è nel catalogo. Cerca semplicemente **Aqua Medic** in *Impostazioni > Marketplace* e installala.

> [!NOTE]
> Da Home Assistant 2026.11, HACS fa parte di Home Assistant con il nome di **Marketplace** (*Impostazioni > Marketplace*): non c'è nulla da installare e un'installazione HACS esistente viene migrata automaticamente. Su un Home Assistant più vecchio, gli stessi passaggi funzionano in HACS.

Oppure utilizza il pulsante di installazione diretta:

[![Open your Home Assistant instance and open a repository inside the Home Assistant Community Store.](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=Elwinmage&repository=ha-aquamedic-component&category=integration)

Con HACS su un Home Assistant più vecchio, riavvia poi Home Assistant.

---

## Entità

### EcoDrift / SmartDrift

#### Interruttori

| Entità | Descrizione |
|---|---|
| **Alimentazione** | Accensione/spegnimento principale |
| **Tipo di onda** | Modalità impulso (spento) / Modalità marea (acceso) |
| **Modalità alimentazione** | Attiva la pausa di alimentazione |
| **Timer** | Attiva la modalità programmata |
| **Modalità controllo 0-10V** | Quando attiva, disabilita il cursore di portata |

#### Selezioni

| Entità | Opzioni |
|---|---|
| **Modalità onda** | Onda classica · Onda sinusoidale · Onda casuale · Flusso costante |
| **Collegamento** | Indipendente · Master · Slave |

#### Numeri

| Entità | Intervallo | Descrizione |
|---|---|---|
| **Portata** | 30–100 % | Portata motore (disabilitata in modalità 0-10V e finché il programma è attivo: la pompa riscrive allora la portata in base alla fascia in corso) |
| **Frequenza** | 0–100 % | Frequenza delle onde |
| **Durata alimentazione** | 1–60 min | Durata della pausa di alimentazione |

#### Sensori binari (diagnostica)

| Entità | Descrizione |
|---|---|
| **Guasto sovracorrente** | Sovracorrente / cortocircuito motore |
| **Guasto sovratensione** | Sovratensione motore |
| **Guasto sovratemperatura** | Temperatura motore troppo alta |
| **Guasto sottotensione** | Sottotensione motore |
| **Guasto rotore bloccato** | Motore inceppato / bloccato |
| **Guasto senza carico** | Pompa in funzionamento a secco |
| **Guasto comunicazione UART** | Errore di comunicazione modulo ↔ scheda principale |

#### Pulsante (diagnostica)

| Entità | Descrizione |
|---|---|
| **Aggiorna** | Forza un aggiornamento immediato |

### DC Runner (pompa di ritorno)

> 🧪 Il supporto è implementato ma **non ancora testato su hardware reale**. Feedback benvenuto.

#### Interruttori

| Entità | Descrizione |
|---|---|
| **Alimentazione** | Accensione/spegnimento principale |
| **Modalità alimentazione** | Mette in pausa il flusso per 10 minuti |
| **Modalità controllo 0-10V** | Quando attiva, disabilita il cursore di velocità (pompa controllata da segnale esterno 0-10V) |

#### Numeri

| Entità | Intervallo | Descrizione |
|---|---|---|
| **Portata** | 30–100 % | Velocità pompa (minimo 30 % — al di sotto il motore può bloccarsi) |

### DC Skimmer (pompa per schiumatoio DC Runner)

> ✅ Basato su una cattura reale dei datapoint del dispositivo.

#### Interruttori

| Entità | Descrizione |
|---|---|
| **Alimentazione** | Accensione/spegnimento principale |
| **Modalità alimentazione** | Attiva la pausa di alimentazione |
| **Timer** | Attiva il programma orario |
| **Modalità controllo 0-10V** | Quando attiva, disabilita il cursore di velocità (pompa controllata da segnale esterno 0-10V) |

#### Selezioni

| Entità | Opzioni |
|---|---|
| **Modalità programmata** | Arresto · Automatico · Alimentazione |

#### Numeri

| Entità | Intervallo | Descrizione |
|---|---|---|
| **Velocità del motore** | 30–100 % | Velocità pompa (minimo 30 % — al di sotto il motore può bloccarsi; disabilitata in modalità 0-10V) |
| **Durata alimentazione** | 1–60 min | Durata della pausa di alimentazione |
| **Velocità programmata** | 0–100 % | Velocità usata dal programma orario |
| **Durata alimentazione programmata** | 1–60 min | Durata di alimentazione usata dal programma orario |

#### Sensori binari (diagnostica)

| Entità | Descrizione |
|---|---|
| **Guasto sovracorrente** | Sovracorrente / cortocircuito motore |
| **Guasto sovratensione** | Sovratensione motore |
| **Guasto sovratemperatura** | Temperatura motore troppo alta |
| **Guasto sottotensione** | Sottotensione motore |
| **Guasto rotore bloccato** | Motore inceppato / bloccato |
| **Guasto senza carico** | Pompa in funzionamento a secco |
| **Guasto comunicazione UART** | Errore di comunicazione modulo ↔ scheda principale |

#### Pulsante (diagnostica)

| Entità | Descrizione |
|---|---|
| **Aggiorna** | Forza un aggiornamento immediato |

> **Informazioni sul controllo 0-10V:** ogni controller DC Runner ha un ingresso fisico 0-10V per un controller per acquario esterno (Apex, GHL, …). È una porta hardware, non un valore cloud, quindi non appare come attributo del dispositivo — l'interruttore *Modalità controllo 0-10V* è un flag locale di Home Assistant che disabilita il cursore di velocità mentre la pompa è controllata esternamente. Secondo il manuale Aqua Medic, in modalità 0-10V la pompa deve funzionare al **≥ 60 %**.

---

## Programma a fasce orarie

Ogni pompa con programmatore (EcoDrift / SmartDrift e la serie DC Runner) memorizza un programma fino a **48 fasce**. La pompa lo segue finché il suo interruttore **Timer** è attivo.

#### Sensore

| Entità | Descrizione |
|---|---|
| **Schedule** | Numero di fasce programmate. Il programma stesso è nell'attributo `schedule`. |

Ogni voce di `schedule` descrive una fascia, con gli orari in minuti dalla mezzanotte:

```yaml
- slot: 0
  start: 480        # 08:00
  end: 720          # 12:00
  mode: auto        # DC Runner series: stop · auto · feeding
  value: 60         # speed in %, or pause in minutes when feeding
```

Una fascia SmartDrift usa le modalità d'onda (`stop`, `classic_wave`, `sine_wave`, `random_wave`, `constant_flow`, `feeding`) e riporta anche `frequency` (%) e `tide` (`true` per marea, `false` per impulso).

#### Servizio `aquamedic.set_schedule`

Sostituisce l'intero programma di una o più pompe. Punta al sensore **Schedule** (`entity_id`) o al dispositivo (`device_id`).

```yaml
action: aquamedic.set_schedule
data:
  entity_id: sensor.skimmer_schedule
  slots:
    - { start: "08:00", end: "12:00", mode: auto, value: 60 }
    - { start: "12:00", end: "12:15", mode: feeding, value: 10 }
    - { start: "22:00", end: "23:59", mode: stop }
```

- `start` / `end` accettano `"HH:MM"` o minuti dalla mezzanotte; le fasce sono salvate in ordine cronologico e ogni fascia inutilizzata viene cancellata, quindi una lista vuota cancella il programma.
- Le fasce non devono sovrapporsi né attraversare la mezzanotte (scrivi una fascia notturna come due fasce).
- Sulla serie DC Runner una fascia in funzione deve essere al **30 % o più**, come il cursore della velocità.
- Al cloud vengono inviate solo le fasce che cambiano davvero.

> I datapoint delle fasce sono documentati nello schema del dispositivo, ma il loro comportamento è stato convalidato solo con il simulatore locale: controlla il primo programma scritto nell'app Aqua Medic.

---

## Reefdoser EVO 5 (pompa dosatrice)

> ✅ Aggiunta in base all'elenco dei datapoint e a una lettura di stato segnalati da un utente di un dispositivo reale (regione cloud EU). Le entità e il programma di dosaggio seguono quella cattura: segnalate ogni comportamento diverso sulla vostra pompa. La EVO 3 (3 canali) è stata confermata funzionante da un utente: espone solo i canali da 1 a 3.

#### Entità

| Entità | Descrizione |
|---|---|
| **Alimentazione** | Accensione/spegnimento generale (spento ferma ogni dosaggio) |
| **Dosaggio canale 1–5** | Avvio manuale di un canale |
| **Programma canale 1–5** | Attiva o disattiva il programma di dosaggio di un canale (configurazione) |
| **Calibrazione** / **Canale di calibrazione** / **Quantità di calibrazione** | Modalità di calibrazione, canale calibrato (1–5) e quantità (10–100) (configurazione) |
| **Intervallo canale 1–5** | Giorni saltati tra due giorni di dosaggio (0–30): `0` dosa ogni giorno, `1` un giorno sì e uno no (configurazione) |
| **Programma di dosaggio canale 1–5** | Sensore: volume dosato al giorno, in ml. Il programma è nell'attributo `schedule` |
| **Tempo di calibrazione** | Tempo di calibrazione riportato dalla pompa, in secondi (diagnostica) |
| **Circuito aperto** / **Errore di comunicazione UART** | Allarmi (diagnostica) |
| **Aggiorna** | Forza un aggiornamento immediato |
| **Integratore canale 1–5** | Integratore della testa, scelto nel catalogo degli integratori (`none`: testa vuota). L'attributo `supplement` lo descrive per la scheda |
| **Dimensione flacone canale 1–5** / **Integratore rimanente canale 1–5** | Dimensione di un flacone pieno e volume rimanente, in ml. Il volume rimanente scende con le dosi del programma; reimpostarlo quando si riempie il flacone |
| **Monitoraggio scorte canale 1–5** | Segue le scorte della testa (livello, giorni rimanenti, avviso) (configurazione) |
| **Avviso scorte** | Giorni di integratore rimanenti sotto i quali una testa avvisa (configurazione) |
| **Giorni rimanenti** / **Dosato oggi** / **Dosi oggi canale 1–5** | Giorni che il flacone dura ancora (attributo `low`: sotto l'avviso), volume e numero di dosi del programma già passate oggi |
| **Catalogo degli integratori** / **Aggiornamento automatico** | Versione del catalogo degli integratori ([reeftech-catalog](https://github.com/Elwinmage/reeftech-catalog)) e il suo aggiornamento automatico (sull'account con una pompa dosatrice) |

> La pompa non sa cosa dosa e non conta alcuna dose: integratore, flacone e scorte sono tenuti dall'integrazione, che toglie ogni minuto da ogni flacone quanto previsto dal programma (pompa e programma del canale accesi). Con un intervallo, il volume previsto è ripartito su tutti i giorni. È quanto mostra la [ha-reef-card](https://github.com/Elwinmage/ha-reef-card) nella vista Reefdoser, come per una ReefDose.

#### Programma di dosaggio

Ogni canale contiene fino a **24 dosi**: la pompa dosa la quantità indicata una volta al giorno all'ora indicata finché l'interruttore di programma del canale è attivo. Ogni voce di `schedule` è una dose; l'ora in minuti dalla mezzanotte e la quantità in ml interi:

```yaml
- slot: 0
  time: 915        # 15:15
  amount_ml: 2
```

#### Servizio `aquamedic.set_doser_schedule`

Sostituisce l'intera tabella delle dosi di uno o più canali. Puntare al sensore **Programma di dosaggio** del canale (`entity_id`).

```yaml
action: aquamedic.set_doser_schedule
data:
  entity_id: sensor.reefdoser_canale_1_programma_di_dosaggio
  doses:
    - { time: "08:00", amount_ml: 2 }
    - { time: "20:00", amount_ml: 2 }
```

- `time` accetta `"HH:MM"` o minuti dalla mezzanotte; le dosi sono memorizzate in ordine cronologico e le posizioni inutilizzate cancellate, quindi un elenco vuoto cancella il programma.
- Due dosi non possono avere lo stesso minuto e la quantità è un numero intero di ml (1–65535).
- Non viene inviato nulla se la pompa contiene già la tabella richiesta.

> La pompa risponde anche sulla rete locale (vedi **Accesso tramite rete locale** più sotto): la EVO 3 e la EVO 5 vengono lette e comandate in locale (accensione, avvio manuale, intervallo e programma di dosaggio di ogni canale). Questi comandi sono stati verificati solo su una EVO 3 reale.


#### Dosaggio assistito

Come una testa ReefDose di [ha-reefbeat-component](https://github.com/Elwinmage/ha-reefbeat-component), ogni canale può proporre la sua dose giornaliera dai vostri risultati di test. Impostate la regolazione della dose su *Dosaggio assistito*, scegliete il parametro e il suo obiettivo, indicate la potenza dell'integratore (quanto 1 mL alza in 100 L) e il volume d'acqua (o lasciatelo venire dall'acquario ReefTank in cui è posta la pompa). Dopo ogni test, registratelo (o `aquamedic.record_measurement`): l'integrazione stima il consumo dai volumi dosati dalle tabelle e propone una dose, che applicandola riscala la tabella delle dosi agli stessi orari, in mL interi. Entro il 2 % della dose attuale, la dose attuale viene confermata. I test registrati in ReefTank arrivano subito al canale; `aquamedic.update_measurement` e `aquamedic.delete_measurement` correggono o rimuovono un risultato.

ReefTank può anche chiedere ai canali che cosa comporta un test che registra (`reeftank.water_test` chiamato con risposta, oppure `reeftank.dose_advice`): ogni canale regolato su quella chimica risponde con la dose attuale e quella che propone — oppure che la dose attuale è confermata, o che il test va rifatto — e `reeftank.dose_apply` scrive sulla pompa una proposta accettata, esattamente come **Applica dose proposta**. È così che un dispositivo che registra i test (il [Reef Colorimeter](https://github.com/Elwinmage/reef-colorimeter)) mostra la nuova dose e permette di accettarla sul posto; rifiutata, la proposta resta in attesa qui. Una proposta che non è più quella in attesa (test più recente, altra dose impostata nel frattempo) viene rifiutata. ReefTank conta iodio e ferro in ppb, la regolazione in ppm (mg/L): i loro risultati sono convertiti in ingresso, e al contrario quando vengono corretti dal canale (prima erano letti così com'erano: 60 ppb di iodio arrivavano come 60 mg/L).

---

## Con ha-reef-card

[ha-reef-card](https://github.com/Elwinmage/ha-reef-card) mostra ogni pompa sulla dashboard: la sua velocità sull'immagine, i guasti che segnala, l'acqua che muove e il suo programma a fasce, modificabile dalla card (tramite `aquamedic.set_schedule`). Una DC Runner viene mostrata come pompa di risalita o come pompa dello schiumatoio, secondo il ruolo dichiarato nell'integrazione. Vedi la [pagina Aqua Medic](https://github.com/Elwinmage/ha-reef-card/blob/main/doc/it/aquamedic.it.md#aqua-medic) della card.

<!-- maintenance-section:start -->

## Manutenzione

L'integrazione tiene traccia delle attività di pulizia e usura di ogni pompa. Ogni attività espone tre entità: un **pulsante** per registrare che è fatta, un **cursore** per regolare l'intervallo e un **interruttore** per silenziarne gli avvisi. Nulla viene inviato al cloud: lo stato è salvato in locale, per voce di configurazione.

La pompa di risalita DC Runner e la pompa dello schiumatoio condividono firmware e product key Gizwits, quindi l'API non può distinguerle. Dichiaralo una volta con il selettore **Ruolo della pompa**: l'elenco delle attività si adegua (l'integrazione si ricarica per applicarlo). Finché il ruolo è *Non definito*, una DC Runner non ha alcuna attività. Le EcoDrift / SmartDrift non lo chiedono mai.

| Pompa | Attività | Predefinito | Intervallo |
|---|---|---|---|
| EcoDrift / SmartDrift | Pulire il rotore e il cestello filtrante | 2 | 1–3 |
| EcoDrift / SmartDrift | Decalcificare la pompa | 6 | 3–9 |
| EcoDrift / SmartDrift | Sostituire il rotore e i cuscinetti | 18 | 12–24 |
| DC Runner (risalita) | Pulire il cestello di aspirazione | 6 w | 3–9 w |
| DC Runner (risalita) | Pulire il rotore e la camera della pompa | 4 | 2–6 |
| DC Runner (risalita) | Sostituire il rotore e i cuscinetti | 18 | 12–24 |
| DC Runner (schiumatoio) | Pulire il bicchiere di raccolta | 2 w | 1–4 w |
| DC Runner (schiumatoio) | Pulire il venturi e il tubo dell'aria | 4 w | 2–8 w |
| DC Runner (schiumatoio) | Pulire la girante ad aghi | 2 | 1–4 |
| DC Runner (schiumatoio) | Decalcificare il corpo dello schiumatoio | 6 | 3–12 |
| DC Runner (schiumatoio) | Sostituire la girante ad aghi e i cuscinetti | 18 | 12–24 |

> Valori in mesi salvo se seguiti da `w` (settimane). Aqua Medic non pubblica alcun intervallo numerico: questi valori derivano dalla pratica in acquario di barriera e sono regolabili pompa per pompa.

### Notifiche

L'integrazione non invia mai notifiche da sola, di proposito. Lo fa il blueprint **Aqua Medic watch**, che copre anche i guasti hardware e le pompe offline. L'integrazione lo installa all'avvio di Home Assistant, nella sua lingua, in `blueprints/automation/aquamedic/`, e lo tiene aggiornato (una copia che modificate non viene toccata). Per importarlo voi stessi, usate il pulsante qui sotto:

[![Open your Home Assistant instance and show the blueprint import dialog with a specific blueprint pre-filled.](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2FElwinmage%2Fha-aquamedic-component%2Fblob%2Fmain%2Fblueprints%2Fautomation%2Faquamedic_alerts.en.yaml)

È disponibile una versione francese: [`aquamedic_alerts.fr.yaml`](https://github.com/Elwinmage/ha-aquamedic-component/blob/main/blueprints/automation/aquamedic_alerts.fr.yaml).

Le attività compaiono anche nella vista manutenzione di [ha-reef-card](https://github.com/Elwinmage/ha-reef-card), accanto a quelle Red Sea: entrambe le integrazioni pubblicano lo stesso contratto di entità `reef_role`.

<!-- maintenance-section:end -->

## Configurazione

Andare su **Impostazioni → Dispositivi e servizi → Aggiungi integrazione → Aqua Medic**.

Scegli poi **Con il mio account Aqua Medic** (i campi qui sotto) oppure **Solo rete locale, senza account** (vedi **Solo rete locale** più sotto).

| Campo | Descrizione |
|---|---|
| **E-mail** | Indirizzo e-mail account Aqua Medic |
| **Password** | Password account Aqua Medic |
| **Server Gizwits** | Server regionale — **Europa** per gli utenti EU |
| **Intervallo di aggiornamento** | Frequenza di polling (5–300 s, predefinito 30 s) |

Il server corretto viene preselezionato automaticamente in base alla lingua di Home Assistant.

Dopo la configurazione, l'intervallo può essere modificato tramite **Impostazioni → Dispositivi e servizi → Aqua Medic → Configura**.

### Accesso tramite rete locale (facoltativo)

Le pompe rispondono anche nella tua rete locale. Una volta indicato il loro indirizzo, le letture e i comandi principali vanno direttamente alla pompa invece di passare dal cloud: più veloce, e continua a funzionare quando il cloud è lento o non disponibile. L'account Aqua Medic resta necessario: elenca le tue pompe e fa da riserva. Per fare del tutto a meno dell'account, vedi **Solo rete locale** più sotto.

1. Assegna a ogni pompa un indirizzo fisso (una prenotazione DHCP nel router).
2. Vai su **Impostazioni → Dispositivi e servizi → Aqua Medic → Configura** e compila **Indirizzi delle pompe nella rete locale** con l'indirizzo IP di ogni pompa, separati da virgole.

- Comandi inviati in locale su EcoDrift / SmartDrift: accensione, impulso e marea, alimentazione, programma attivo/disattivo, modalità onda, collegamento, portata, frequenza e durata dell'alimentazione.
- Comandi inviati in locale sulle DC Runner (pompa di ritorno e pompa dello schiumatoio): accensione e velocità.
- Comandi inviati in locale sulle Reefdoser EVO 3 ed EVO 5: accensione, più l'avvio manuale, l'intervallo e il programma di dosaggio di ogni canale.
- Tutto il resto passa ancora dal cloud: fasce orarie, gli altri comandi delle DC Runner, calibrazione e interruttori di programma delle Reefdoser. Questi valori vengono comunque letti in locale.
- Una pompa che non risponde in locale viene di nuovo letta dal cloud, e l'integrazione torna alla rete locale appena risponde.
- Una pompa letta in locale è mostrata online anche se il cloud la segnala offline.
- Testato su una SmartDrift 11.1. I comandi della DC Runner 2.3 e della Reefdoser EVO 3 sono quelli che il progetto [Aqua-Medic-Local](https://github.com/helmarw/Aqua-Medic-Local) ha verificato su pompe reali. La EVO 5 riceve i comandi della EVO 3, non verificati su una EVO 5 reale: una scrittura che la pompa non conferma viene rimandata dal cloud.

### Solo rete locale (senza account)

Una pompa può essere configurata anche senza alcun account Aqua Medic, per esempio una che non si riesce ad aggiungere all'app. Home Assistant le parla allora solo sulla tua rete: nulla passa dal cloud.

1. Assegna a ogni pompa un indirizzo fisso (una prenotazione DHCP nel router).
2. Aggiungi l'integrazione, scegli **Solo rete locale, senza account** e inserisci l'indirizzo di ogni pompa, separati da virgole.

- Pompe configurabili così: EcoDrift / SmartDrift, DC Runner (pompa di ritorno e pompa dello schiumatoio), Reefdoser EVO 3 ed EVO 5. La descrizione dei loro datapoint è fornita con l'integrazione.
- Tutti i comandi vengono inviati alla pompa, compresi quelli che l'elenco qui sopra lascia al cloud (fasce orarie, calibrazione…), che non sono stati verificati su pompe reali. Un comando che la pompa non conferma viene segnalato come errore.
- Una pompa dice che cos'è tramite la scoperta Gizwits (UDP 12414) o, in mancanza, tramite le sue informazioni di modulo (TCP 12416). Prende il nome del modello seguito dalla fine del suo indirizzo MAC (dal suo indirizzo se la scoperta non risponde): rinominala in Home Assistant.
- Una pompa che non risponde è mostrata come non disponibile e torna da sola.
- Per aggiungere, togliere o spostare una pompa usa **⋮ → Riconfigura** sulla voce; **Configura** contiene l'intervallo di aggiornamento.
- Non configurare così una pompa che arriva già con il tuo account: indica piuttosto il suo indirizzo nelle opzioni della voce dell'account (vedi sopra). Una voce con account e una locale possono coesistere per pompe diverse.

---

## Sviluppo

### Simulatore locale

Un simulatore Gizwits (`scripts/gizwits_simulator.py`) consente di testare l'integrazione senza hardware reale né accesso al cloud: simula l'API cloud e, su richiesta, le pompe sulla rete locale. Si configura tramite `scripts/gizwits_sim_config.json`:

| Chiave | Descrizione |
|---|---|
| `username` / `password` | Credenziali che l'integrazione deve usare |
| `virtual_ip` | IP a cui il simulatore si lega (`127.0.0.1` salta l'IP virtuale) |
| `interface` | Interfaccia di rete per l'IP virtuale (opzionale; se omessa viene rilevata automaticamente l'interfaccia della rotta predefinita, con fallback `eth0`; sovrascrivibile con `-i/--interface`) |
| `port` | Porta (predefinita `8080`) |
| `devices` | Elenco di `{ "type": ..., "count": N }`; tipi: `smartdrift`, `dc_runner` (vecchia variante ipotizzata), `dc_runner_return` (pompa di ritorno della serie DC Runner), `dc_skimmer` (pompa dello schiumatoio della serie DC Runner — stesso firmware di `dc_runner_return`), `reefdoser` (pompa dosatrice Reefdoser EVO 5), `reefdoser3` (Reefdoser EVO 3, product key e datapoint reali), `reefdoser1` (Reefdoser EVO 1, variante **ipotizzata** a 1 canale con una product key inventata, per provare il rilevamento del numero di canali). Tranne che per `dc_runner`, i documenti dei datapoint serviti sono quelli delle pompe reali (`scripts/devices_datapoints/`) |
| `lan_ips` | Facoltativo, in una voce di `devices`: un indirizzo per dispositivo della voce, in ordine. Il dispositivo risponde allora anche sulla rete locale come una pompa reale (UDP 12414, TCP 12416). Ogni indirizzo viene aggiunto all'interfaccia e rimosso all'uscita: scegli indirizzi liberi (quelli di `127.0.0.0/8` non richiedono configurazione). Con `"lan_udp": false` accanto, i dispositivi della voce ignorano la scoperta e dicono che cosa sono solo tramite le informazioni di modulo |

Avvio: `sudo python3 scripts/gizwits_simulator.py` (root necessario per aggiungere l'IP virtuale).

Per provare solo le pompe dosatrici, `python3 scripts/gizwits_simulator.py -c scripts/gizwits_sim_config_evo.json` avvia una Reefdoser EVO 5, una EVO 3 e una EVO 1 (la EVO 3 anche sulla rete locale, in `127.0.0.13`), senza root perché usa solo indirizzi di loopback. Ogni canale ha un programma demo diverso (più dosi al giorno, un programma spento, un intervallo), l'orologio della pompa segue l'ora, e spegnere la calibrazione indica per quanto tempo ha girato (`time1`).

Per provare la modalità locale, inserisci gli indirizzi di `lan_ips` in **Indirizzi delle pompe nella rete locale** (opzioni dell'integrazione) oppure, senza alcun account, aggiungi l'integrazione con **Solo rete locale, senza account** (per questo non serve il file-flag del simulatore). I due lati condividono lo stesso stato: una modifica fatta dal cloud si vede in locale, e viceversa. Il vecchio `dc_runner` non ha un lato locale.

Per far apparire la regione **Simulatore** nel flusso di configurazione, crea il file flag locale (ignorato da git, non committarlo mai):

```bash
cp custom_components/aquamedic/simulator_enabled.example custom_components/aquamedic/.simulator_enabled
```

Riavvia Home Assistant, aggiungi l'integrazione e seleziona *Simulatore*; verranno richiesti l'URL del simulatore (predefinito `http://localhost:8080`) e le credenziali.

---

## Licenza

MIT – vedere [LICENSE](../../LICENSE).

