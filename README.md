# Aquamedic 🌊
> Part of the [**ReefTech Project Ecosystem**](https://elwinmage.github.io/reeftank/)
>
> <a href="https://elwinmage.github.io/elwintech/en/"><img src="https://raw.githubusercontent.com/Elwinmage/elwintech/main/assets/icones/ha-house-view-component.webp" height="24" align="absmiddle" alt="ElwinTech" /></a> ReefTech is the aquarium side of [**ElwinTech**](https://elwinmage.github.io/elwintech/en/) — the whole house in Home Assistant, with its animated 3D view.
<p align="center">
  <img src="icon.png"  width="50%"/>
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

Control your Aqua Medic pumps from Home Assistant via the Gizwits cloud API.

---

<!-- generated:demo-videos:start -->

## 🎬 Demo videos

<table>
<tr>
<td><a href="https://www.youtube.com/watch?v=9Gh4YE6Ck9g"><img src="https://img.youtube.com/vi/9Gh4YE6Ck9g/0.jpg" alt="Aqua Medic demo" width="300"/></a><br/><em>Aqua Medic demo</em></td>
<td><a href="https://www.youtube.com/watch?v=NVk8CmkF0Xc"><img src="https://img.youtube.com/vi/NVk8CmkF0Xc/0.jpg" alt="Reefdoser EVO demo" width="300"/></a><br/><em>Reefdoser EVO demo</em></td>
</tr>
</table>

<!-- generated:demo-videos:end -->

<!-- ecosystem:start -->

## Related projects

The ReefTech projects fit together: the integrations bring your equipment into Home Assistant, the card displays and drives it, and the backup keeps it running through an outage. Each one also works on its own.

<p align="center"><a href="https://elwinmage.github.io/reeftank/"><img src="https://raw.githubusercontent.com/Elwinmage/reeftank/main/assets/flower/ecosystem-flower.png" width="480" alt="ReefTech project ecosystem" /></a></p>

<table>
  <tr>
    <th width="100px"></th>
    <th>Project</th>
    <th>What it does</th>
    <th>Works with</th>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/ha-reefbeat-component/main/icon.png" width="64" alt="ha-reefbeat-component" /></td>
    <td>🐠<br /><a href="https://github.com/Elwinmage/ha-reefbeat-component"><b>ha-reefbeat-component</b></a></td>
    <td>Red Sea ReefBeat devices, controlled locally with no cloud: ReefATO+, ReefControl, ReefControl-Power, ReefDose, ReefLed, ReefMat, ReefRun and ReefWave.<br />alert blueprint for abnormal modes, calibrations and low battery. <a href="https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https://raw.githubusercontent.com/Elwinmage/ha-reefbeat-component/refs/heads/main/blueprints/automation/redsea_alerts.en.yaml"><img src="https://my.home-assistant.io/badges/blueprint_import.svg" alt="Open your Home Assistant instance and show the blueprint import dialog with a specific blueprint pre-filled." /></a></td>
    <td>ha-reef-card</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/ha-aquamedic-component/main/icon.png" width="64" alt="ha-aquamedic-component" /></td>
    <td>🌊<br /><b>ha-aquamedic-component</b><br /><i>(this repository)</i></td>
    <td>Aqua Medic pumps through the Gizwits cloud API: EcoDrift and SmartDrift wavemakers, DC Runner return and skimmer pumps, Reefdoser EVO 1, EVO 3 and EVO 5 dosing pumps.</td>
    <td>ha-reef-card</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/ha-vson-component/main/icon.png" width="64" alt="ha-vson-component" /></td>
    <td>🐟<br /><a href="https://github.com/Elwinmage/ha-vson-component"><b>ha-vson-component</b></a></td>
    <td>VSON automatic fish feeders through the VSON cloud API: the WP8621 feeder (feed now, battery, low-food alert), plus generic detection of any other VSON device. The WP8621 can also run fully local on ESPHome.</td>
    <td>ha-reef-card</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/ha-reef-maintenance-component/main/icon.png" width="64" alt="ha-reef-maintenance-component" /></td>
    <td>🐙<br /><a href="https://github.com/Elwinmage/ha-reef-maintenance-component"><b>ha-reef-maintenance-component</b></a></td>
    <td>Cleaning and wear tracking for the equipment Home Assistant cannot talk to: flow pumps, return pumps, skimmers, media reactors, anything you service by hand.</td>
    <td>ha-reef-card</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/ha-reef-card/main/icon.png" width="64" alt="ha-reef-card" /></td>
    <td>🪸<br /><a href="https://github.com/Elwinmage/ha-reef-card"><b>ha-reef-card</b></a></td>
    <td>Interactive graphical view of each device on your dashboard, and the only way to edit advanced schedules. Reads the three integrations above through the shared <code>reef_role</code> contract, with no card-side configuration. Also draws the power flows of reefbeatEnergyBackup. Its aquarium card brings your tank to life with ha-reeftank-component.</td>
    <td>all four integrations, and ha-reeftank-component for the aquarium</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/ha-reeftank-component/main/icon.png" width="64" alt="ha-reeftank-component" /></td>
    <td>🐟<br /><a href="https://github.com/Elwinmage/ha-reeftank-component"><b>ha-reeftank-component</b></a></td>
    <td>A living picture of your tank on the dashboard: your photo, lit by your real lamps, with animated fish and corals, and your devices and entities on it. Stores the aquariums and their livestock, records the feedings.</td>
    <td>ha-reef-card</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/reeftank-catalog/main/icon.png" width="64" alt="reeftank-catalog" /></td>
    <td>🐡<br /><a href="https://github.com/Elwinmage/reeftank-catalog"><b>reeftank-catalog</b></a></td>
    <td>Fish, corals and textures of the aquarium card, downloaded and kept up to date by ha-reeftank-component.</td>
    <td>ha-reeftank-component</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/reef-colorimeter/main/icon.png" width="64" alt="reef-colorimeter" /></td>
    <td>🧪<br /><a href="https://github.com/Elwinmage/reef-colorimeter"><b>reef-colorimeter</b></a></td>
    <td>🚧 <b>In development.</b> A 3D-printed chamber and an ESP32-S3 camera that read colorimetric water tests (nitrate, nitrite, iodine...) in place of the eye, on its own or from Home Assistant. Values recorded in ha-reeftank-component, with their trend and the dose a ReefDose, Reefdoser EVO or Chihiros pump in assisted dosing proposes from them, applied after your yes.</td>
    <td>ha-reeftank-component, and ha-reefbeat-component or ha-aquamedic-component for assisted dosing (Red Sea, Aqua Medic)</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/reef-co2-scrubber/main/icon.png" width="64" alt="reef-co2-scrubber" /></td>
    <td>🫧<br /><a href="https://github.com/Elwinmage/reef-co2-scrubber"><b>reef-co2-scrubber</b></a></td>
    <td>🚧 <b>In development.</b> A 3D-printed recirculating CO₂ scrubber (soda lime): the air of the skimmer cup goes back through the soda lime instead of being released in the room. With its water trap and its monitoring in Home Assistant: soda lime usage seen by a camera, air flow and trap level, its own Lovelace card and a blueprint for the three alerts.</td>
    <td>on its own: its Lovelace card and its blueprint come with it</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/ha-reef-blueprints/main/icon.png" width="64" alt="ha-reef-blueprints" /></td>
    <td>🐬<br /><a href="https://github.com/Elwinmage/ha-reef-blueprints"><b>ha-reef-blueprints</b></a></td>
    <td>Automation blueprints shared by the whole ecosystem: overdue maintenance found through the <code>reef_role</code> contract, devices that went unreachable, a periodic heater test and a relay watch. Eight languages.</td>
    <td>all four integrations</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/reefbeatEnergyBackup/main/icon.png" width="64" alt="reefbeatEnergyBackup" /></td>
    <td>⚡<br /><a href="https://github.com/Elwinmage/reefbeatEnergyBackup"><b>reefbeatEnergyBackup</b></a></td>
    <td>Battery backup for power outages. A 24V LiFePO₄ pack driven by a Raspberry Pi, with pump speed degraded progressively according to the state of charge.</td>
    <td>standalone, or alongside ha-reefbeat-component and ha-reef-card</td>
  </tr>
</table>

All of them are documented together on the [ReefTech project page](https://elwinmage.github.io/reeftank/).

<!-- ecosystem:end -->

## Supported Devices

Your device is not supported? Please contact me.

> ✅ Supported &nbsp;|&nbsp; 🚧 In progress &nbsp;|&nbsp; 🧪 Untested (may work) &nbsp;|&nbsp; ❌ Not yet supported

| Device | | Internal Name | Product Key | Status |
|---|---|---|---|---|
| Aqua Medic EcoDrift / SmartDrift x.1 / x.3 | <img alt="EcoDrift / SmartDrift" src="https://raw.githubusercontent.com/Elwinmage/ha-aquamedic-component/main/doc/img/drift.png" width="200" /> | `Current_Pump` | `63632f4902094055ab3fd994c0d612fa` | ✅ |
| Aqua Medic DC Runner series — return pump | <img alt="DC Runner" src="https://raw.githubusercontent.com/Elwinmage/ha-aquamedic-component/main/doc/img/runner.png" width="200" /> | `DC_Runner` | `00276aa006684c05805c297f60058c3d` | ✅ |
| Aqua Medic DC Runner series — skimmer pump | <img alt="skimmer" src="https://raw.githubusercontent.com/Elwinmage/ha-aquamedic-component/main/doc/img/skimmer.png" width="200" /> | `DC_Runner` | `00276aa006684c05805c297f60058c3d` | ✅ |
| Aqua Medic DC Runner (legacy / speculative) | | `DC_Runner` | `8879684725d14066922374e50889f893` | 🧪 |
| Aqua Medic Reefdoser EVO 5 (5-channel dosing pump) | <img alt="Reefdoser EVO 5" src="https://raw.githubusercontent.com/Elwinmage/ha-aquamedic-component/main/doc/img/reefdoser_evo5.png" width="200" /> | `Reef_Doser5` | `0c50e51476964bc18bf8efd9a7b5fc87` | ✅ |
| Aqua Medic Reefdoser EVO 3 (3-channel dosing pump) | <img alt="Reefdoser EVO 3" src="https://raw.githubusercontent.com/Elwinmage/ha-aquamedic-component/main/doc/img/reefdoser_evo3.png" width="200" /> | `Reef_Doser3` | `87c15434fa4b4f18a83e79e8890f2843` | ✅ |
| Aqua Medic Reefdoser EVO 1 (1-channel dosing pump) | <img alt="Reefdoser EVO 1" src="https://raw.githubusercontent.com/Elwinmage/ha-reef-card/main/src/img/aquamedic/am-reefdoser-evo1.png" width="110" /> | – | – | 🧪 |

> The DC Runner **return pump** and **skimmer pump** share the same firmware and Gizwits product key. They expose an identical datapoint set (verified against two independent real-device captures) and are handled by the same code path — the two rows above are the same device with different pump heads. In Home Assistant they both appear as model *DC Runner*; use the device alias to distinguish which pump is which.
>
> The `8879684725…` product key is a speculative simpler variant that has not (yet) been observed on real hardware; the code path is kept in place in case a device advertising this key shows up.

All these devices use the Gizwits IoT platform (same backend as the official Aqua Medic app). Support for additional devices may be added in future releases.

---

## Installation

### Via the Marketplace

The integration is in the catalog. Simply search for **Aqua Medic** in *Settings > Marketplace* and install it.

> [!NOTE]
> Since Home Assistant 2026.11, HACS is part of Home Assistant as the **Marketplace** (*Settings > Marketplace*): nothing to install, and an existing HACS installation is migrated automatically. On an older Home Assistant, the same steps work in HACS.

Or use the direct installation button:

[![Open your Home Assistant instance and open a repository inside the Home Assistant Community Store.](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=Elwinmage&repository=ha-aquamedic-component&category=integration)

With HACS on an older Home Assistant, restart Home Assistant afterwards.

---

## Entities

### EcoDrift / SmartDrift

#### Switches

| Entity | Description |
|---|---|
| **Power** | Main on/off |
| **Wave type** | Pulse mode (off) / Tide mode (on) |
| **Feeding mode** | Activates feeding pause |
| **Timer** | Enables program mode |
| **0-10V control mode** | When on, disables the Flow rate slider (pump driven by external 0-10V signal) |

#### Selects

| Entity | Options |
|---|---|
| **Wave mode** | Classic wave · Sine wave · Random wave · Constant flow |
| **Linkage** | Independent · Master · Slave |

#### Numbers

| Entity | Range | Description |
|---|---|---|
| **Flow rate** | 30–100 % | Motor flow (disabled in 0-10V mode, and while the timer is on: the pump then rewrites the flow from the active time slot) |
| **Frequency** | 0–100 % | Wave frequency |
| **Feeding duration** | 1–60 min | Duration of feeding pause |

#### Binary Sensors (diagnostic)

| Entity | Description |
|---|---|
| **Overcurrent fault** | Motor overcurrent / short circuit |
| **Overvoltage fault** | Motor overvoltage |
| **Overtemperature fault** | Motor temperature too high |
| **Undervoltage fault** | Motor undervoltage |
| **Locked rotor fault** | Motor jammed / blocked |
| **No load fault** | Pump running dry |
| **UART communication fault** | Module ↔ mainboard communication error |

#### Button (diagnostic)

| Entity | Description |
|---|---|
| **Refresh** | Forces an immediate data refresh without waiting for the next poll interval |

### DC Runner series (return pump *and* skimmer pump)

> ✅ Confirmed against two real device captures (return pump + skimmer). The two variants share the same firmware — Home Assistant displays them both as model *DC Runner*; the exact pump role (return / skimmer) is only distinguishable from your device alias.

> A legacy simpler variant with product key `8879684725…` (single `Flow` control, no scheduler) is also handled by the integration but has not been confirmed on real hardware.

#### Switches

| Entity | Description |
|---|---|
| **Power** | Main on/off |
| **Feeding mode** | Activates feeding pause |
| **Timer** | Enables the timer / schedule program |
| **0-10V control mode** | When on, disables the speed slider (pump driven by external 0-10V signal) |

#### Selects

| Entity | Options |
|---|---|
| **Timer mode** | Stop · Auto · Feeding |

#### Numbers

| Entity | Range | Description |
|---|---|---|
| **Motor speed** | 30–100 % | Pump speed (minimum 30 % — below this the motor may stall; disabled in 0-10V mode) |
| **Feeding duration** | 1–60 min | Duration of the feeding pause |
| **Timer speed** | 0–100 % | Speed used by the scheduled program |
| **Timer feeding time** | 1–60 min | Feeding duration used by the scheduled program |

#### Binary Sensors (diagnostic)

| Entity | Description |
|---|---|
| **Overcurrent fault** | Motor overcurrent / short circuit |
| **Overvoltage fault** | Motor overvoltage |
| **Overtemperature fault** | Motor temperature too high |
| **Undervoltage fault** | Motor undervoltage |
| **Locked rotor fault** | Motor jammed / blocked |
| **No load fault** | Pump running dry |
| **UART communication fault** | Module ↔ mainboard communication error |

#### Button (diagnostic)

| Entity | Description |
|---|---|
| **Refresh** | Forces an immediate data refresh |

> **About 0-10V control:** every DC Runner controller has a physical 0-10V input for an external aquarium controller (Apex, GHL, …). It is a hardware port, not a cloud value, so it does not appear as a device attribute — the *0-10V control mode* switch is a local Home Assistant flag that disables the speed slider while the pump is driven externally. Per Aqua Medic's manual, in 0-10V mode the pump must run at **≥ 60 %**.

---

## Time-slot schedule

Every pump with a scheduler (EcoDrift / SmartDrift and the DC Runner series) stores a program of up to **48 time slots**. The pump follows it while its **Timer** switch is on.

#### Sensor

| Entity | Description |
|---|---|
| **Schedule** | Number of programmed slots. The program itself is in the `schedule` attribute. |

Each entry of `schedule` describes one slot, times being minutes since midnight:

```yaml
- slot: 0
  start: 480        # 08:00
  end: 720          # 12:00
  mode: auto        # DC Runner series: stop · auto · feeding
  value: 60         # speed in %, or pause in minutes when feeding
```

A SmartDrift slot uses the wave modes (`stop`, `classic_wave`, `sine_wave`, `random_wave`, `constant_flow`, `feeding`) and also carries `frequency` (%) and `tide` (`true` for tide, `false` for pulse).

#### Service `aquamedic.set_schedule`

Replaces the whole program of one or several pumps. Target the **Schedule** sensor (`entity_id`) or the device (`device_id`).

```yaml
action: aquamedic.set_schedule
data:
  entity_id: sensor.skimmer_schedule
  slots:
    - { start: "08:00", end: "12:00", mode: auto, value: 60 }
    - { start: "12:00", end: "12:15", mode: feeding, value: 10 }
    - { start: "22:00", end: "23:59", mode: stop }
```

- `start` / `end` accept `"HH:MM"` or minutes since midnight; slots are stored in chronological order and every unused slot is cleared, so an empty list erases the program.
- Slots must not overlap and must not cross midnight (write a night window as two slots).
- A running slot must be at **30 % or more** (DC Runner series and EcoDrift / SmartDrift): the pumps clamp anything lower, like the flow and speed sliders.
- A slot from `00:00` to `00:00` is a whole-day program (the factory program of a pump), reported with `end: 1440`. `end: "24:00"` (or `1440`) is accepted for it, from `00:00` only.
- Unused slots are cleared with `0xEE` filler bytes, like the Aqua Medic app does, never with zeros.
- Only the slots that actually change are sent to the cloud.

> The slot datapoints are documented by the device schema but their behaviour could only be validated against the local simulator: check the first program you write in the Aqua Medic app.

---

## Reefdoser EVO 5 (dosing pump)

> ✅ Added from the datapoint list and a status read reported by a user of a real unit (cloud region EU). Entities and the dose program follow that capture; please report anything that behaves differently on your pump. The EVO 3 (3 channels) has been confirmed working by a user: it exposes channels 1–3 only.

#### Entities

| Entity | Description |
|---|---|
| **Power** | Main on/off (off stops all dosing) |
| **Channel 1–5 dosing** | Manual run of a channel |
| **Channel 1–5 schedule** | Turns the dose program of a channel on or off (configuration) |
| **Calibration** / **Calibration channel** / **Calibration amount** | Calibration mode, channel being calibrated (1–5) and amount (10–100) (configuration) |
| **Channel 1–5 interval** | Days skipped between two dosing days (0–30): `0` doses every day, `1` every other day (configuration) |
| **Channel 1–5 dosing program** | Sensor: volume dosed per day, in ml. The program is in the `schedule` attribute |
| **Calibration time** | Calibration time reported by the pump, in seconds (diagnostic) |
| **Open circuit** / **UART communication fault** | Alerts (diagnostic) |
| **Refresh** | Forces an immediate data refresh |
| **Channel 1–5 supplement** | Supplement of the head, chosen in the supplements catalog (`none`: empty head). The `supplement` attribute describes it for the card |
| **Channel 1–5 bottle size** / **Channel 1–5 supplement left** | Size of a full bottle and volume left, in ml. The volume left goes down as the program doses; set it again when the bottle is refilled |
| **Channel 1–5 stock monitoring** | Follows the stock of the head (level, days left, alert) (configuration) |
| **Stock alert** | Days of supplement left below which a head warns (configuration) |
| **Channel 1–5 days left** / **dosed today** / **doses today** | Days the bottle still lasts (`low` attribute: under the stock alert), volume and number of doses of the program already due today |
| **Supplements catalog** / **Automatic update** | Release of the supplements catalog ([reeftech-catalog](https://github.com/Elwinmage/reeftech-catalog)) and its automatic update (on the account holding a doser) |

> The pump knows nothing of what it doses and counts no dose: supplement, bottle and stock are kept by the integration, which takes every minute from each bottle what the program planned (pump and channel schedule on). With an interval, the planned volume is spread over every day. This is what the [ha-reef-card](https://github.com/Elwinmage/ha-reef-card) draws on the Reefdoser view, like a ReefDose.

#### Dose program

Each channel holds up to **24 doses**: the pump doses the given amount once a day at the given time while the channel schedule switch is on. Each entry of `schedule` is one dose, times being minutes since midnight and amounts whole millilitres:

```yaml
- slot: 0
  time: 915        # 15:15
  amount_ml: 2
```

#### Service `aquamedic.set_doser_schedule`

Replaces the whole dose table of one or several channels. Target the **dosing program** sensor of the channel (`entity_id`).

```yaml
action: aquamedic.set_doser_schedule
data:
  entity_id: sensor.reefdoser_channel_1_dosing_program
  doses:
    - { time: "08:00", amount_ml: 2 }
    - { time: "20:00", amount_ml: 2 }
```

- `time` accepts `"HH:MM"` or minutes since midnight; doses are stored in chronological order and unused slots are cleared, so an empty list erases the program.
- Two doses cannot share the same minute, and the amount is a whole number of ml (1–65535).
- Nothing is sent when the pump already holds the requested table.

> The pump also answers on the local network (see **Local network access** below): the EVO 3 and the EVO 5 are read and controlled locally (power, manual run, interval and dose program of each channel). These controls were checked on a real EVO 3 only.


#### Assisted dosing

Like a ReefDose head of [ha-reefbeat-component](https://github.com/Elwinmage/ha-reefbeat-component), each channel can propose its daily dose from your test results. Set **Dose regulation** to *Assisted dosing*, choose the **Regulated parameter** and its **Regulation target**, give the **Supplement potency** (what 1 mL raises in 100 L) and the **Tank water volume** (or let it come from the ReefTank aquarium the pump is placed in). After each test, record it (**Test result** then **Record test result**, a catalog test kit and the reagent used or what is left in the 1 mL syringe, or `aquamedic.record_measurement`): the integration estimates what the tank consumes from the volumes the tables dosed and proposes a dose, which **Apply proposed dose** writes by rescaling the dose table at its times, in whole mL. Within 2 % of the current dose, the current dose is confirmed. Tests recorded in ReefTank reach the channel at once; `aquamedic.update_measurement` and `aquamedic.delete_measurement` correct or remove a result. The computation is the one of the ReefDose.

ReefTank can also ask the channels what a test it records leads to (`reeftank.water_test` called with a response, or `reeftank.dose_advice`): each channel regulated on that chemistry answers with its current dose and the one it proposes — or that the current dose is confirmed, or that the test should be done again — and `reeftank.dose_apply` writes an accepted proposal to the pump, exactly as **Apply proposed dose** does. That is how a device that records tests (the [Reef Colorimeter](https://github.com/Elwinmage/reef-colorimeter)) shows the new dose and lets you accept it on the spot; declined, the proposal stays pending here. A proposal that is no longer the pending one (a newer test, another dose set meanwhile) is refused. ReefTank counts iodine and iron in ppb, the regulation in ppm (mg/L): their results are converted on the way in, and back when corrected from the channel (before, they were read as they were: 60 ppb of iodine arrived as 60 mg/L).

---

## With ha-reef-card

[ha-reef-card](https://github.com/Elwinmage/ha-reef-card) shows each pump on your dashboard: its speed on the picture, the faults it raises, the water it moves and its time-slot program, which is edited from the card (through `aquamedic.set_schedule`). A DC Runner is shown as a return pump or as a skimmer pump, following the role declared in the integration. See the [Aqua Medic page](https://github.com/Elwinmage/ha-reef-card/blob/main/doc/en/aquamedic.md#aqua-medic) of the card.

<!-- maintenance-section:start -->

## Maintenance

The integration tracks the cleaning and wear tasks of each pump. Every task comes with three entities: a **button** to record that the job is done, a **slider** to adjust the interval, and a **switch** to mute its alerts. Nothing is sent to the cloud — the state is stored locally, per config entry.

The DC Runner return pump and the DC Skimmer share the same firmware and the same Gizwits product key, so the API cannot tell them apart. Declare it once with the **Pump role** select: the task list follows (the integration reloads itself to apply it). As long as the role is *Not set*, a DC Runner carries no maintenance task. EcoDrift / SmartDrift pumps never ask.

| Pump | Task | Default | Range |
|---|---|---|---|
| EcoDrift / SmartDrift | Clean impeller and filter basket | 2 | 1–3 |
| EcoDrift / SmartDrift | Descale pump | 6 | 3–9 |
| EcoDrift / SmartDrift | Replace impeller and bearings | 18 | 12–24 |
| DC Runner (return) | Clean suction strainer | 6 w | 3–9 w |
| DC Runner (return) | Clean impeller and pump chamber | 4 | 2–6 |
| DC Runner (return) | Replace impeller and bearings | 18 | 12–24 |
| DC Runner (skimmer) | Clean collection cup | 2 w | 1–4 w |
| DC Runner (skimmer) | Clean venturi and air line | 4 w | 2–8 w |
| DC Runner (skimmer) | Clean needle wheel | 2 | 1–4 |
| DC Runner (skimmer) | Descale skimmer body | 6 | 3–12 |
| DC Runner (skimmer) | Replace needle wheel and bearings | 18 | 12–24 |

> Values in months unless followed by `w` (weeks). Aqua Medic publishes no numeric interval, so these defaults come from reef keeping practice — every one of them is adjustable per pump.

### Notifications

The integration never notifies by itself, on purpose. The **Aqua Medic watch** blueprint does it, and also covers hardware faults and offline pumps. The integration installs it when Home Assistant starts, in its language, in `blueprints/automation/aquamedic/`, and keeps it up to date (a copy you edit is left alone). To import it yourself instead, use the button below:

[![Open your Home Assistant instance and show the blueprint import dialog with a specific blueprint pre-filled.](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2FElwinmage%2Fha-aquamedic-component%2Fblob%2Fmain%2Fblueprints%2Fautomation%2Faquamedic_alerts.en.yaml)

A French version is available as [`aquamedic_alerts.fr.yaml`](https://github.com/Elwinmage/ha-aquamedic-component/blob/main/blueprints/automation/aquamedic_alerts.fr.yaml).

Tasks are also picked up by the maintenance view of [ha-reef-card](https://github.com/Elwinmage/ha-reef-card), next to the Red Sea ones: both integrations publish the same `reef_role` entity contract.

<!-- maintenance-section:end -->

## Configuration

Go to **Settings → Devices & Services → Add Integration → Aqua Medic**.

Then choose **With my Aqua Medic account** (the fields below) or **Local network only, without an account** (see **Local network only** further down).

| Field | Description |
|---|---|
| **E-mail** | Your Aqua Medic app account e-mail |
| **Password** | Your Aqua Medic app password |
| **Gizwits server** | Region server — select **Europe** for EU users |
| **Refresh interval** | How often device state is polled (5–300 s, default 30 s) |

The correct server is pre-selected automatically based on your Home Assistant language.

After setup, options (refresh interval) can be changed via **Settings → Devices & Services → Aqua Medic → Configure**.

### Local network access (optional)

The pumps also answer on your local network. Once you give their address, readings and the main controls go straight to the pump instead of through the cloud: faster, and they keep working when the cloud is slow or down. Your Aqua Medic account is still needed: it lists your pumps and serves as a fallback. To do without an account altogether, see **Local network only** below.

1. Give each pump a fixed address (a DHCP reservation in your router).
2. Go to **Settings → Devices & Services → Aqua Medic → Configure** and fill **Pump addresses on the local network** with the IP address of each pump, separated by commas.

- Controls sent locally on the EcoDrift / SmartDrift: power, pulse and tide, feeding, timer on/off, wave mode, linkage, flow, frequency and feeding duration.
- Controls sent locally on the DC Runner (return and skimmer pumps): power and speed.
- Controls sent locally on the Reefdoser EVO 3 and EVO 5: power, then the manual run, the interval and the dose program of each channel.
- Everything else still goes through the cloud: time slots, the other DC Runner controls, calibration and schedule switches of the Reefdoser. These values are read locally all the same.
- A pump that does not answer locally is read through the cloud again, and the integration goes back to the local network as soon as it answers.
- A pump read locally is shown online even when the cloud reports it offline.
- Tested on a SmartDrift 11.1. The DC Runner 2.3 and Reefdoser EVO 3 controls are the ones the [Aqua-Medic-Local](https://github.com/helmarw/Aqua-Medic-Local) project checked on real pumps. The EVO 5 gets the controls of the EVO 3, not checked on a real EVO 5: a write the pump does not confirm is sent again through the cloud.

### Local network only (no account)

A pump can also be set up without any Aqua Medic account — one that cannot be added to the app, for instance. Home Assistant then talks to it on your network only: nothing goes through the cloud.

1. Give each pump a fixed address (a DHCP reservation in your router).
2. Add the integration, choose **Local network only, without an account** and enter the address of each pump, separated by commas.

- Pumps that can be set up this way: EcoDrift / SmartDrift, DC Runner (return and skimmer pumps), Reefdoser EVO 3 and EVO 5. Their datapoint layouts ship with the integration.
- Every control is sent to the pump, including those the list above leaves to the cloud (time slots, calibration…), which were not checked on real pumps. A control the pump does not confirm is reported as an error.
- A pump tells what it is through the Gizwits discovery (UDP 12414) or, failing that, through its module information (TCP 12416). It is named after its model and the end of its MAC address (its address when the discovery is not answered): rename it in Home Assistant.
- A pump that does not answer is shown unavailable and comes back by itself.
- To add, remove or move a pump, use **⋮ → Reconfigure** on the entry; **Configure** holds the refresh interval.
- Do not set up this way a pump that already comes with your account: give its address in the options of the account entry instead (see above). An account entry and a local one can sit side by side for different pumps.

---

## Development

### Local simulator

A Gizwits simulator (`scripts/gizwits_simulator.py`) lets you test the integration without real hardware or cloud access: it plays the cloud API and, on request, the pumps on the local network. It is configured via `scripts/gizwits_sim_config.json`:

| Key | Description |
|---|---|
| `username` / `password` | Credentials the integration must use to log in |
| `virtual_ip` | IP the simulator binds to (`127.0.0.1` skips virtual-IP setup) |
| `interface` | Network interface for the virtual IP (optional; if omitted, the default-route interface is auto-detected, falling back to `eth0`; can be overridden with `-i/--interface`) |
| `port` | Listening port (default `8080`) |
| `devices` | List of `{ "type": ..., "count": N }`; available types: `smartdrift`, `dc_runner` (legacy speculative variant), `dc_runner_return` (DC Runner series return pump), `dc_skimmer` (DC Runner series skimmer pump — same firmware as `dc_runner_return`), `reefdoser` (Reefdoser EVO 5 dosing pump), `reefdoser3` (Reefdoser EVO 3, real product key and datapoints), `reefdoser1` (Reefdoser EVO 1, **assumed** 1-channel variant with a made-up product key, to exercise the channel-count detection). Except for `dc_runner`, the datapoint documents served are those of the real pumps (`scripts/devices_datapoints/`) |
| `lan_ips` | Optional, in a `devices` entry: one address per device of the entry, in order. The device then also answers on the local network like a real pump (UDP 12414, TCP 12416). Each address is added to the interface and removed on exit, so pick free ones (addresses in `127.0.0.0/8` need no setup). With `"lan_udp": false` next to it, the devices of the entry ignore the discovery and only tell what they are through their module information |

Run it with `sudo python3 scripts/gizwits_simulator.py` (root is required to add the virtual IP).

To try the dosing pumps alone, `python3 scripts/gizwits_simulator.py -c scripts/gizwits_sim_config_evo.json` starts a Reefdoser EVO 5, an EVO 3 and an EVO 1 (the EVO 3 also on the local network, at `127.0.0.13`), without root since it only uses loopback addresses. Each channel carries a different demo program (several doses a day, a schedule off, an interval), the pump clock follows the time, and switching the calibration off reports how long it ran (`time1`).

To test the local mode, give the `lan_ips` addresses in **Pump addresses on the local network** (options of the integration) or, without any account, add the integration with **Local network only, without an account** (the simulator flag file is not needed for that). Both sides share one state: a change made through the cloud is seen locally, and the other way round. The legacy `dc_runner` has no local side.

To make the **Simulator** region appear in the config flow, create the local flag file (git-ignored, never commit it):

```bash
cp custom_components/aquamedic/simulator_enabled.example custom_components/aquamedic/.simulator_enabled
```

Restart Home Assistant, add the integration and select *Simulator*; you will then be asked for the simulator host URL (default `http://localhost:8080`) and the credentials from the config file.

---

## License

MIT – see [LICENSE](LICENSE).

***

[buymecoffee]: https://paypal.me/Elwinmage
[buymecoffeebadge]: https://img.shields.io/badge/buy%20me%20a%20coffee-donate-yellow.svg?style=flat-square
[ruff-shield]: https://github.com/Elwinmage/ha-aquamedic-component/actions/workflows/ruff.yml/badge.svg
[ruff-link]: https://github.com/Elwinmage/ha-aquamedic-component/actions/workflows/ruff.yml
[pyright-shield]: https://github.com/Elwinmage/ha-aquamedic-component/actions/workflows/pyright.yml/badge.svg
[pyright-link]: https://github.com/Elwinmage/ha-aquamedic-component/actions/workflows/pyright.yml
[coverage-shield]: https://raw.githubusercontent.com/Elwinmage/ha-aquamedic-component/main/badges/coverage.svg
[coverage-link]: https://app.codecov.io/gh/Elwinmage/ha-aquamedic-component
