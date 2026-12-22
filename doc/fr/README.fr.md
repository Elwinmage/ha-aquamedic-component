# Aquamedic 🌊
> Fait partie de l'**[Écosystème ReefTech Project](https://elwinmage.github.io/reeftank/fr.html)**
>
> <a href="https://elwinmage.github.io/elwintech/"><img src="https://raw.githubusercontent.com/Elwinmage/elwintech/main/assets/icones/ha-house-view-component.webp" height="24" align="absmiddle" alt="ElwinTech" /></a> ReefTech est le pôle aquarium d'[**ElwinTech**](https://elwinmage.github.io/elwintech/) — toute la maison dans Home Assistant, avec sa vue 3D animée.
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

Contrôlez vos pompes Aqua Medic depuis Home Assistant via l'API cloud Gizwits.

---

<!-- generated:demo-videos:start -->

## 🎬 Vidéos de démonstration

<table>
<tr>
<td><a href="https://www.youtube.com/watch?v=9Gh4YE6Ck9g"><img src="https://img.youtube.com/vi/9Gh4YE6Ck9g/0.jpg" alt="Démo Aqua Medic" width="300"/></a><br/><em>Démo Aqua Medic</em></td>
<td><a href="https://www.youtube.com/watch?v=NVk8CmkF0Xc"><img src="https://img.youtube.com/vi/NVk8CmkF0Xc/0.jpg" alt="Démo Reefdoser EVO" width="300"/></a><br/><em>Démo Reefdoser EVO</em></td>
</tr>
</table>

<!-- generated:demo-videos:end -->

<!-- ecosystem:start -->

## Projets liés

Les projets ReefTech s'articulent entre eux : les intégrations font entrer votre matériel dans Home Assistant, la carte l'affiche et le pilote, et le secours le maintient en marche pendant une coupure. Chacun fonctionne aussi seul.

<p align="center"><a href="https://elwinmage.github.io/reeftank/"><img src="https://raw.githubusercontent.com/Elwinmage/reeftank/main/assets/flower/ecosystem-flower.png" width="480" alt="ReefTech project ecosystem" /></a></p>

<table>
  <tr>
    <th width="100px"></th>
    <th>Projet</th>
    <th>Rôle</th>
    <th>Fonctionne avec</th>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/ha-reefbeat-component/main/icon.png" width="64" alt="ha-reefbeat-component" /></td>
    <td>🐠<br /><a href="https://github.com/Elwinmage/ha-reefbeat-component"><b>ha-reefbeat-component</b></a></td>
    <td>Appareils Red Sea ReefBeat, pilotés en local sans cloud : ReefATO+, ReefControl, ReefControl-Power, ReefDose, ReefLed, ReefMat, ReefRun et ReefWave.<br />blueprint d'alertes pour les modes anormaux, les calibrations et les batteries faibles. <a href="https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https://raw.githubusercontent.com/Elwinmage/ha-reefbeat-component/refs/heads/main/blueprints/automation/redsea_alerts.en.yaml"><img src="https://my.home-assistant.io/badges/blueprint_import.svg" alt="Open your Home Assistant instance and show the blueprint import dialog with a specific blueprint pre-filled." /></a></td>
    <td>ha-reef-card</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/ha-aquamedic-component/main/icon.png" width="64" alt="ha-aquamedic-component" /></td>
    <td>🌊<br /><b>ha-aquamedic-component</b><br /><i>(ce dépôt)</i></td>
    <td>Pompes Aqua Medic via l'API cloud Gizwits : brasseurs EcoDrift et SmartDrift, pompes DC Runner de remontée et d'écumeur, pompes doseuses Reefdoser EVO 1, EVO 3 et EVO 5.</td>
    <td>ha-reef-card</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/ha-vson-component/main/icon.png" width="64" alt="ha-vson-component" /></td>
    <td>🐟<br /><a href="https://github.com/Elwinmage/ha-vson-component"><b>ha-vson-component</b></a></td>
    <td>Distributeurs de nourriture VSON via l'API cloud VSON : le distributeur WP8621 (nourrir, batterie, alerte réserve basse) et la détection générique de tout autre appareil VSON. Le WP8621 peut aussi fonctionner 100 % en local sous ESPHome.</td>
    <td>ha-reef-card</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/ha-reef-maintenance-component/main/icon.png" width="64" alt="ha-reef-maintenance-component" /></td>
    <td>🐙<br /><a href="https://github.com/Elwinmage/ha-reef-maintenance-component"><b>ha-reef-maintenance-component</b></a></td>
    <td>Suivi du nettoyage et de l'usure du matériel que Home Assistant ne peut pas interroger : pompes de brassage, pompes de remontée, écumeurs, réacteurs, tout ce que vous entretenez à la main.</td>
    <td>ha-reef-card</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/ha-reef-card/main/icon.png" width="64" alt="ha-reef-card" /></td>
    <td>🪸<br /><a href="https://github.com/Elwinmage/ha-reef-card"><b>ha-reef-card</b></a></td>
    <td>Vue graphique interactive de chaque appareil sur votre tableau de bord, et seul moyen d'éditer les programmes avancés. Lit les quatre intégrations ci-dessus via le contrat <code>reef_role</code> commun, sans configuration côté carte. Dessine aussi les flux d'énergie de reefbeatEnergyBackup. Sa carte aquarium donne vie à votre bac avec ha-reeftank-component.</td>
    <td>les quatre intégrations, et ha-reeftank-component pour l'aquarium</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/ha-reeftank-component/main/icon.png" width="64" alt="ha-reeftank-component" /></td>
    <td>🐟<br /><a href="https://github.com/Elwinmage/ha-reeftank-component"><b>ha-reeftank-component</b></a></td>
    <td>Une image vivante de votre bac sur le tableau de bord : votre photo, éclairée par vos vraies lampes, avec des poissons et des coraux animés, et vos appareils et entités dessus. Stocke les aquariums et leur population, enregistre les nourrissages.</td>
    <td>ha-reef-card</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/reeftank-catalog/main/icon.png" width="64" alt="reeftank-catalog" /></td>
    <td>🐡<br /><a href="https://github.com/Elwinmage/reeftank-catalog"><b>reeftank-catalog</b></a></td>
    <td>Poissons, coraux et textures de la carte aquarium, téléchargés et tenus à jour par ha-reeftank-component.</td>
    <td>ha-reeftank-component</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/reef-colorimeter/main/icon.png" width="64" alt="reef-colorimeter" /></td>
    <td>🧪<br /><a href="https://github.com/Elwinmage/reef-colorimeter"><b>reef-colorimeter</b></a></td>
    <td>🚧 <b>En cours de développement.</b> Une chambre imprimée en 3D et une caméra ESP32-S3 qui lisent à la place de l'œil les tests d'eau colorimétriques (nitrate, nitrite, iode…), seules ou depuis Home Assistant. Valeurs enregistrées dans ha-reeftank-component, avec leur tendance et la dose qu'une ReefDose, une Reefdoser EVO ou une pompe Chihiros en dosage assisté en déduit, appliquée après votre accord.</td>
    <td>ha-reeftank-component, et ha-reefbeat-component ou ha-aquamedic-component pour le dosage assisté (Red Sea, Aqua Medic)</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/reef-co2-scrubber/main/icon.png" width="64" alt="reef-co2-scrubber" /></td>
    <td>🫧<br /><a href="https://github.com/Elwinmage/reef-co2-scrubber"><b>reef-co2-scrubber</b></a></td>
    <td>🚧 <b>En cours de développement.</b> Un épurateur de CO₂ à recirculation (chaux sodée) imprimé en 3D : l'air du godet de l'écumeur repasse par la chaux sodée au lieu d'être rejeté dans la pièce. Avec son piège à eau et son suivi dans Home Assistant : usure de la chaux sodée vue par une caméra, débit d'air et niveau du piège, sa propre carte Lovelace et un blueprint pour les trois alertes.</td>
    <td>seul : sa carte Lovelace et son blueprint sont fournis</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/ha-reef-blueprints/main/icon.png" width="64" alt="ha-reef-blueprints" /></td>
    <td>🐬<br /><a href="https://github.com/Elwinmage/ha-reef-blueprints"><b>ha-reef-blueprints</b></a></td>
    <td>Blueprints d'automatisation communs à tout l'écosystème : entretiens en retard trouvés via le contrat <code>reef_role</code>, appareils devenus injoignables, test périodique des chauffages et surveillance des relais. Huit langues.</td>
    <td>les quatre intégrations</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/reefbeatEnergyBackup/main/icon.png" width="64" alt="reefbeatEnergyBackup" /></td>
    <td>⚡<br /><a href="https://github.com/Elwinmage/reefbeatEnergyBackup"><b>reefbeatEnergyBackup</b></a></td>
    <td>Secours sur batterie en cas de coupure. Pack 24V LiFePO₄ piloté par un Raspberry Pi, avec dégradation progressive de la vitesse des pompes selon l'état de charge.</td>
    <td>seul, ou avec ha-reefbeat-component et ha-reef-card</td>
  </tr>
</table>

L'ensemble est documenté sur la [page du projet ReefTech](https://elwinmage.github.io/reeftank/).

<!-- ecosystem:end -->

## Appareils compatibles

Votre appareil n'est pas supporté ? Contactez-moi.

> ✅ Supporté &nbsp;|&nbsp; 🧪 Non testé (peut fonctionner) &nbsp;|&nbsp; ❌ Pas encore supporté

| Appareil | | Nom interne | Clé produit | Statut |
|---|---|---|---|---|
| Aqua Medic EcoDrift / SmartDrift x.1 / x.3 | <img width="368" height="1024" alt="image" src="https://github.com/user-attachments/assets/3cc74acc-aab7-4bbf-a386-51155cf11943" /> | `Current_Pump` | `63632f4902094055ab3fd994c0d612fa` | ✅ |
| Aqua Medic DC Runner x.1 / x.2 / x.3 (pompe de remontée) | <img width="368" height="441" alt="image" src="https://github.com/user-attachments/assets/99d5e986-a100-41b9-94dd-30b38d9b3661" /> | `DC_Runner` | `8879684725d14066922374e50889f893` | 🧪 |
| Aqua Medic DC Runner (pompe d'écumeur) | <img alt="écumeur" src="../img/skimmer.png" width="200" /> | `DC_Runner` | `00276aa006684c05805c297f60058c3d` | ✅ |
| Aqua Medic Reefdoser EVO 5 (pompe doseuse 5 canaux) | <img alt="Reefdoser EVO 5" src="https://raw.githubusercontent.com/Elwinmage/ha-aquamedic-component/main/doc/img/reefdoser_evo5.png" width="200" /> | `Reef_Doser5` | `0c50e51476964bc18bf8efd9a7b5fc87` | ✅ |
| Aqua Medic Reefdoser EVO 3 (pompe doseuse 3 canaux) | <img alt="Reefdoser EVO 3" src="https://raw.githubusercontent.com/Elwinmage/ha-aquamedic-component/main/doc/img/reefdoser_evo3.png" width="200" /> | `Reef_Doser3` | `87c15434fa4b4f18a83e79e8890f2843` | ✅ |
| Aqua Medic Reefdoser EVO 1 (pompe doseuse 1 canal) | <img alt="Reefdoser EVO 1" src="https://raw.githubusercontent.com/Elwinmage/ha-reef-card/main/src/img/aquamedic/am-reefdoser-evo1.png" width="110" /> | – | – | 🧪 |

Tous ces appareils utilisent la plateforme IoT Gizwits (même backend que l'application officielle Aqua Medic). La prise en charge d'appareils supplémentaires pourra être ajoutée dans de futures versions.

---

## Installation

### Via la Marketplace

L'intégration est dans le catalogue. Cherchez simplement **Aqua Medic** dans *Paramètres > Marketplace* et installez-la.

> [!NOTE]
> Depuis Home Assistant 2026.11, HACS fait partie de Home Assistant sous le nom de **Marketplace** (*Paramètres > Marketplace*) : rien à installer, et une installation HACS existante est migrée automatiquement. Sur un Home Assistant plus ancien, les mêmes étapes fonctionnent dans HACS.

Ou utilisez le bouton d'installation directe :

[![Open your Home Assistant instance and open a repository inside the Home Assistant Community Store.](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=Elwinmage&repository=ha-aquamedic-component&category=integration)

Avec HACS sur un Home Assistant plus ancien, redémarrez ensuite Home Assistant.

---

## Entités

### EcoDrift / SmartDrift

#### Interrupteurs

| Entité | Description |
|---|---|
| **Alimentation** | Marche/arrêt principal |
| **Type de vague** | Mode impulsion (off) / Mode marée (on) |
| **Mode nourrissage** | Active la pause de nourrissage |
| **Minuterie** | Active le mode programme |
| **Mode contrôle 0-10V** | Quand activé, désactive le curseur de débit (pompe pilotée par signal externe 0-10V) |

#### Listes de sélection

| Entité | Options |
|---|---|
| **Mode vague** | Vague classique · Vague sinusoïdale · Vague aléatoire · Débit constant |
| **Couplage** | Indépendant · Maître · Esclave |

#### Nombres

| Entité | Plage | Description |
|---|---|---|
| **Débit** | 30–100 % | Débit moteur (désactivé en mode 0-10V, et tant que la programmation est active : la pompe réécrit alors le débit d'après le créneau en cours) |
| **Fréquence** | 0–100 % | Fréquence des vagues |
| **Durée de nourrissage** | 1–60 min | Durée de la pause de nourrissage |

#### Capteurs binaires (diagnostic)

| Entité | Description |
|---|---|
| **Défaut surintensité** | Surintensité / court-circuit moteur |
| **Défaut surtension** | Surtension moteur |
| **Défaut surchauffe** | Température moteur trop élevée |
| **Défaut sous-tension** | Sous-tension moteur |
| **Défaut rotor bloqué** | Moteur grippé / bloqué |
| **Défaut marche à vide** | Pompe fonctionnant à sec |
| **Défaut communication UART** | Erreur de communication module ↔ carte principale |

#### Bouton (diagnostic)

| Entité | Description |
|---|---|
| **Actualiser** | Force une actualisation immédiate sans attendre le prochain cycle d'interrogation |

### DC Runner (pompe de remontée)

> 🧪 Le support est implémenté mais **pas encore testé sur matériel réel**. Retours bienvenus.

#### Interrupteurs

| Entité | Description |
|---|---|
| **Alimentation** | Marche/arrêt principal |
| **Mode nourrissage** | Coupe le débit pendant 10 minutes |
| **Mode contrôle 0-10V** | Quand activé, désactive le curseur de vitesse (pompe pilotée par signal externe 0-10V) |

#### Nombres

| Entité | Plage | Description |
|---|---|---|
| **Débit** | 30–100 % | Vitesse de la pompe (minimum 30 % — en dessous le moteur peut caler) |

### DC Skimmer (pompe d'écumeur DC Runner)

> ✅ Basé sur une capture réelle des datapoints de l'appareil.

#### Interrupteurs

| Entité | Description |
|---|---|
| **Alimentation** | Marche/arrêt principal |
| **Mode nourrissage** | Active la pause de nourrissage |
| **Minuterie** | Active le programme horaire |
| **Mode contrôle 0-10V** | Quand activé, désactive le curseur de vitesse (pompe pilotée par signal externe 0-10V) |

#### Listes de sélection

| Entité | Options |
|---|---|
| **Mode programmé** | Arrêt · Automatique · Nourrissage |

#### Nombres

| Entité | Plage | Description |
|---|---|---|
| **Vitesse du moteur** | 30–100 % | Vitesse de la pompe (minimum 30 % — en dessous le moteur peut caler ; désactivé en mode 0-10V) |
| **Durée de nourrissage** | 1–60 min | Durée de la pause de nourrissage |
| **Vitesse programmée** | 0–100 % | Vitesse utilisée par le programme horaire |
| **Durée de nourrissage programmée** | 1–60 min | Durée de nourrissage utilisée par le programme horaire |

#### Capteurs binaires (diagnostic)

| Entité | Description |
|---|---|
| **Défaut surintensité** | Surintensité moteur / court-circuit |
| **Défaut surtension** | Surtension moteur |
| **Défaut surchauffe** | Température moteur trop élevée |
| **Défaut sous-tension** | Sous-tension moteur |
| **Défaut rotor bloqué** | Moteur coincé / bloqué |
| **Défaut marche à vide** | Pompe tournant à sec |
| **Défaut communication UART** | Erreur de communication module ↔ carte principale |

#### Bouton (diagnostic)

| Entité | Description |
|---|---|
| **Actualiser** | Force une actualisation immédiate des données |

> **À propos du contrôle 0-10V :** chaque contrôleur DC Runner possède une entrée physique 0-10V destinée à un contrôleur d'aquarium externe (Apex, GHL, …). C'est un port matériel, pas une valeur cloud : il n'apparaît donc pas comme attribut de l'appareil — l'interrupteur *Mode contrôle 0-10V* est un drapeau local Home Assistant qui désactive le curseur de vitesse pendant que la pompe est pilotée en externe. D'après le manuel Aqua Medic, en mode 0-10V la pompe doit tourner à **≥ 60 %**.

---

## Programmation par créneaux

Chaque pompe dotée d'un programmateur (EcoDrift / SmartDrift et la série DC Runner) mémorise un programme de **48 créneaux** au maximum. La pompe le suit tant que son interrupteur **Minuterie** est activé.

#### Capteur

| Entité | Description |
|---|---|
| **Programmation** | Nombre de créneaux programmés. Le programme lui-même est dans l'attribut `schedule`. |

Chaque entrée de `schedule` décrit un créneau, les heures étant exprimées en minutes depuis minuit :

```yaml
- slot: 0
  start: 480        # 08:00
  end: 720          # 12:00
  mode: auto        # série DC Runner : stop · auto · feeding
  value: 60         # vitesse en %, ou pause en minutes en mode nourrissage
```

Un créneau SmartDrift utilise les modes de brassage (`stop`, `classic_wave`, `sine_wave`, `random_wave`, `constant_flow`, `feeding`) et porte aussi `frequency` (%) et `tide` (`true` pour marée, `false` pour impulsion).

#### Service `aquamedic.set_schedule`

Remplace tout le programme d'une ou plusieurs pompes. Ciblez le capteur **Programmation** (`entity_id`) ou l'appareil (`device_id`).

```yaml
action: aquamedic.set_schedule
data:
  entity_id: sensor.ecumeur_programmation
  slots:
    - { start: "08:00", end: "12:00", mode: auto, value: 60 }
    - { start: "12:00", end: "12:15", mode: feeding, value: 10 }
    - { start: "22:00", end: "23:59", mode: stop }
```

- `start` / `end` acceptent `"HH:MM"` ou des minutes depuis minuit ; les créneaux sont rangés par ordre chronologique et tout créneau inutilisé est effacé : une liste vide supprime donc le programme.
- Les créneaux ne doivent ni se chevaucher ni passer minuit (écrivez une plage de nuit en deux créneaux).
- Sur la série DC Runner, un créneau en marche doit être à **30 % ou plus**, comme le curseur de vitesse.
- Seuls les créneaux réellement modifiés sont envoyés au cloud.

> Les datapoints des créneaux sont décrits par le schéma de l'appareil, mais leur comportement n'a pu être validé que sur le simulateur local : vérifiez dans l'application Aqua Medic le premier programme que vous écrivez.

---

## Reefdoser EVO 5 (pompe doseuse)

> ✅ Ajoutée d'après la liste des datapoints et une lecture d'état remontées par un utilisateur d'un appareil réel (région cloud EU). Les entités et le programme de dosage suivent cette capture : signalez tout comportement différent sur votre pompe. L'EVO 3 (3 canaux) a été confirmée fonctionnelle par un utilisateur : elle n'expose que les canaux 1 à 3.

#### Entités

| Entité | Description |
|---|---|
| **Alimentation** | Marche/arrêt général (l'arrêt stoppe tous les dosages) |
| **Dosage canal 1–5** | Lancement manuel d'un canal |
| **Programme canal 1–5** | Active ou désactive le programme de dosage d'un canal (configuration) |
| **Calibration** / **Canal de calibration** / **Quantité de calibration** | Mode calibration, canal calibré (1–5) et quantité (10–100) (configuration) |
| **Intervalle canal 1–5** | Jours sautés entre deux jours de dosage (0–30) : `0` dose tous les jours, `1` un jour sur deux (configuration) |
| **Programme de dosage canal 1–5** | Capteur : volume dosé par jour, en ml. Le programme est dans l'attribut `schedule` |
| **Durée de calibration** | Durée de calibration remontée par la pompe, en secondes (diagnostic) |
| **Circuit ouvert** / **Défaut de communication UART** | Alertes (diagnostic) |
| **Actualiser** | Force un rafraîchissement immédiat |
| **Supplément canal 1–5** | Supplément de la tête, choisi dans le catalogue des suppléments (`none` : tête vide). L'attribut `supplement` le décrit pour la carte |
| **Taille du flacon canal 1–5** / **Supplément restant canal 1–5** | Taille d'un flacon plein et volume restant, en ml. Le volume restant baisse au fil des doses du programme ; le remettre quand le flacon est rempli |
| **Suivi du stock canal 1–5** | Suit le stock de la tête (niveau, jours restants, alerte) (configuration) |
| **Alerte de stock** | Nombre de jours de supplément restants sous lequel une tête alerte (configuration) |
| **Jours restants** / **Dosé aujourd'hui** / **Doses aujourd'hui canal 1–5** | Jours que dure encore le flacon (attribut `low` : sous l'alerte de stock), volume et nombre de doses du programme déjà passées aujourd'hui |
| **Catalogue des suppléments** / **Mise à jour automatique** | Version du catalogue des suppléments ([reeftech-catalog](https://github.com/Elwinmage/reeftech-catalog)) et sa mise à jour automatique (sur le compte qui a une pompe doseuse) |

> La pompe ne sait pas ce qu'elle dose et ne compte aucune dose : supplément, flacon et stock sont tenus par l'intégration, qui retire chaque minute de chaque flacon ce que le programme a prévu (pompe et programme du canal en marche). Avec un intervalle, le volume prévu est réparti sur tous les jours. C'est ce que la [ha-reef-card](https://github.com/Elwinmage/ha-reef-card) affiche sur la vue Reefdoser, comme pour une ReefDose.

#### Programme de dosage

Chaque canal contient jusqu'à **24 doses** : la pompe dose la quantité indiquée une fois par jour à l'heure indiquée, tant que l'interrupteur de programme du canal est activé. Chaque entrée de `schedule` est une dose, l'heure étant en minutes depuis minuit et la quantité en ml entiers :

```yaml
- slot: 0
  time: 915        # 15:15
  amount_ml: 2
```

#### Service `aquamedic.set_doser_schedule`

Remplace toute la table de doses d'un ou plusieurs canaux. Ciblez le capteur **Programme de dosage** du canal (`entity_id`).

```yaml
action: aquamedic.set_doser_schedule
data:
  entity_id: sensor.reefdoser_canal_1_programme_de_dosage
  doses:
    - { time: "08:00", amount_ml: 2 }
    - { time: "20:00", amount_ml: 2 }
```

- `time` accepte `"HH:MM"` ou des minutes depuis minuit ; les doses sont rangées par ordre chronologique et les emplacements inutilisés effacés : une liste vide efface le programme.
- Deux doses ne peuvent pas tomber la même minute, et la quantité est un nombre entier de ml (1–65535).
- Rien n'est envoyé si la pompe contient déjà la table demandée.

> La pompe répond aussi sur le réseau local (voir **Accès par le réseau local** plus bas) : l'EVO 3 et l'EVO 5 sont lues et commandées en local (marche/arrêt, lancement manuel, intervalle et programme de dosage de chaque canal). Ces commandes n'ont été vérifiées que sur une EVO 3 réelle.


#### Dosage assisté

Comme une tête de ReefDose d'[ha-reefbeat-component](https://github.com/Elwinmage/ha-reefbeat-component), chaque canal peut proposer sa dose journalière à partir de vos résultats de test. Mettez **Régulation du dosage** sur *Dosage assisté*, choisissez le **Paramètre régulé** et sa **Cible de régulation**, donnez la **Puissance du supplément** (ce que 1 mL fait monter dans 100 L) et le **Volume d'eau du bac** (ou laissez-le venir de l'aquarium ReefTank où la pompe est placée). Après chaque test, enregistrez-le (**Résultat de test** puis **Enregistrer le résultat de test**, un kit de test du catalogue et le réactif utilisé ou ce qu'il reste dans la seringue de 1 mL, ou `aquamedic.record_measurement`) : l'intégration estime ce que consomme le bac à partir des volumes dosés par les tables et propose une dose, que **Appliquer la dose proposée** écrit en remettant la table des doses à l'échelle, aux mêmes heures, en mL entiers. À moins de 5 % de la dose actuelle, la dose actuelle est confirmée. Les tests enregistrés dans ReefTank arrivent aussitôt sur le canal ; `aquamedic.update_measurement` et `aquamedic.delete_measurement` corrigent ou suppriment un résultat. Le calcul est celui de la ReefDose.

ReefTank peut aussi demander aux canaux ce qu'implique un test qu'il enregistre (`reeftank.water_test` appelé avec une réponse, ou `reeftank.dose_advice`) : chaque canal régulé sur cette chimie répond avec sa dose actuelle et celle qu'il propose — ou que la dose actuelle est confirmée, ou que le test est à refaire — et `reeftank.dose_apply` écrit sur la pompe une proposition acceptée, exactement comme **Appliquer la dose proposée**. C'est ainsi qu'un appareil qui enregistre les tests (le [Reef Colorimeter](https://github.com/Elwinmage/reef-colorimeter)) affiche la nouvelle dose et permet de l'accepter sur place ; refusée, la proposition reste en attente ici. Une proposition qui n'est plus celle en attente (test plus récent, autre dose réglée entre-temps) est refusée. ReefTank compte l'iode et le fer en ppb, la régulation en ppm (mg/L) : leurs résultats sont convertis à l'arrivée, et en sens inverse quand ils sont corrigés depuis le canal (auparavant ils étaient lus tels quels : 60 ppb d'iode arrivaient comme 60 mg/L).

---

## Avec ha-reef-card

[ha-reef-card](https://github.com/Elwinmage/ha-reef-card) affiche chaque pompe sur votre tableau de bord : sa vitesse sur l'image, les défauts qu'elle remonte, l'eau qu'elle déplace et son programme par créneaux, modifiable depuis la carte (via `aquamedic.set_schedule`). Une DC Runner est affichée en pompe de remontée ou en pompe d'écumeur, selon le rôle déclaré dans l'intégration. Voir la [page Aqua Medic](https://github.com/Elwinmage/ha-reef-card/blob/main/doc/fr/aquamedic.fr.md#aqua-medic) de la carte.

<!-- maintenance-section:start -->

## Maintenance

L'intégration suit les tâches de nettoyage et d'usure de chaque pompe. Chaque tâche expose trois entités : un **bouton** pour enregistrer que c'est fait, un **curseur** pour ajuster l'intervalle, et un **interrupteur** pour couper ses alertes. Rien n'est envoyé au cloud — l'état est stocké localement, par entrée de configuration.

La pompe de remontée DC Runner et l'écumeur DC Skimmer partagent le même firmware et la même product key Gizwits : l'API ne peut pas les distinguer. Déclarez-le une fois via le select **Rôle de la pompe**, la liste des tâches suit (l'intégration se recharge pour l'appliquer). Tant que le rôle est *Non défini*, une DC Runner n'a aucune tâche. Les EcoDrift / SmartDrift ne posent jamais la question.

| Pompe | Tâche | Défaut | Plage |
|---|---|---|---|
| EcoDrift / SmartDrift | Nettoyer le rotor et le panier de filtration | 2 | 1–3 |
| EcoDrift / SmartDrift | Détartrer la pompe | 6 | 3–9 |
| EcoDrift / SmartDrift | Remplacer le rotor et les roulements | 18 | 12–24 |
| DC Runner (remontée) | Nettoyer la crépine d'aspiration | 6 w | 3–9 w |
| DC Runner (remontée) | Nettoyer le rotor et la chambre de pompe | 4 | 2–6 |
| DC Runner (remontée) | Remplacer le rotor et les roulements | 18 | 12–24 |
| DC Runner (écumeur) | Nettoyer le gobelet | 2 w | 1–4 w |
| DC Runner (écumeur) | Nettoyer le venturi et le tuyau d'air | 4 w | 2–8 w |
| DC Runner (écumeur) | Nettoyer le rotor à aiguilles | 2 | 1–4 |
| DC Runner (écumeur) | Détartrer le corps de l'écumeur | 6 | 3–12 |
| DC Runner (écumeur) | Remplacer le rotor à aiguilles et les roulements | 18 | 12–24 |

> Valeurs en mois sauf si suivies de `w` (semaines). Aqua Medic ne publie aucun intervalle chiffré : ces valeurs viennent de la pratique récifale et sont toutes ajustables pompe par pompe.

### Notifications

L'intégration ne notifie jamais d'elle-même, volontairement. C'est le rôle du blueprint **Aqua Medic watch**, qui couvre aussi les défauts matériels et les pompes hors ligne. L'intégration l'installe au démarrage de Home Assistant, dans sa langue, dans `blueprints/automation/aquamedic/`, et le tient à jour (une copie que vous modifiez n'est plus touchée). Pour l'importer vous-même, utilisez le bouton ci-dessous :

[![Open your Home Assistant instance and show the blueprint import dialog with a specific blueprint pre-filled.](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2FElwinmage%2Fha-aquamedic-component%2Fblob%2Fmain%2Fblueprints%2Fautomation%2Faquamedic_alerts.en.yaml)

Une version française est disponible : [`aquamedic_alerts.fr.yaml`](https://github.com/Elwinmage/ha-aquamedic-component/blob/main/blueprints/automation/aquamedic_alerts.fr.yaml).

Les tâches remontent aussi dans la vue maintenance de [ha-reef-card](https://github.com/Elwinmage/ha-reef-card), à côté de celles de Red Sea : les deux intégrations publient le même contrat d'entités `reef_role`.

<!-- maintenance-section:end -->

## Configuration

Aller dans **Paramètres → Appareils et services → Ajouter une intégration → Aqua Medic**.

Choisissez ensuite **Avec mon compte Aqua Medic** (les champs ci-dessous) ou **Réseau local uniquement, sans compte** (voir **Réseau local uniquement** plus bas).

| Champ | Description |
|---|---|
| **E-mail** | Adresse e-mail de votre compte Aqua Medic |
| **Mot de passe** | Mot de passe de votre compte Aqua Medic |
| **Serveur Gizwits** | Serveur régional — sélectionner **Europe** pour les utilisateurs EU |
| **Intervalle d'actualisation** | Fréquence d'interrogation de l'appareil (5–300 s, défaut 30 s) |

Le serveur correct est présélectionné automatiquement en fonction de la langue de Home Assistant.

Après configuration, l'intervalle d'actualisation peut être modifié via **Paramètres → Appareils et services → Aqua Medic → Configurer**.

### Accès par le réseau local (facultatif)

Les pompes répondent aussi sur votre réseau local. Une fois leur adresse renseignée, les lectures et les commandes principales vont directement à la pompe au lieu de passer par le cloud : plus rapide, et cela continue de marcher quand le cloud est lent ou en panne. Votre compte Aqua Medic reste nécessaire : il liste vos pompes et sert de secours. Pour vous passer complètement de compte, voir **Réseau local uniquement** ci-dessous.

1. Donnez à chaque pompe une adresse fixe (une réservation DHCP dans votre box ou routeur).
2. Allez dans **Paramètres → Appareils et services → Aqua Medic → Configurer** et renseignez **Adresses des pompes sur le réseau local** avec l'adresse IP de chaque pompe, séparées par des virgules.

- Commandes envoyées en local sur les EcoDrift / SmartDrift : marche/arrêt, pulse et marée, nourrissage, programmation activée/désactivée, mode de vague, liaison, débit, fréquence et durée du nourrissage.
- Commandes envoyées en local sur les DC Runner (pompe de remontée et pompe d'écumeur) : marche/arrêt et vitesse.
- Commandes envoyées en local sur les Reefdoser EVO 3 et EVO 5 : marche/arrêt, puis le lancement manuel, l'intervalle et le programme de dosage de chaque canal.
- Tout le reste passe toujours par le cloud : créneaux, autres commandes des DC Runner, calibration et interrupteurs de programme des Reefdoser. Ces valeurs sont lues en local malgré tout.
- Une pompe qui ne répond pas en local est de nouveau lue par le cloud, et l'intégration revient au réseau local dès qu'elle répond.
- Une pompe lue en local est affichée en ligne même si le cloud la dit hors ligne.
- Testé sur une SmartDrift 11.1. Les commandes de la DC Runner 2.3 et de la Reefdoser EVO 3 sont celles que le projet [Aqua-Medic-Local](https://github.com/helmarw/Aqua-Medic-Local) a vérifiées sur des pompes réelles. L'EVO 5 reçoit les commandes de l'EVO 3, non vérifiées sur une EVO 5 réelle : une écriture que la pompe ne confirme pas est renvoyée par le cloud.

### Réseau local uniquement (sans compte)

Une pompe peut aussi être configurée sans aucun compte Aqua Medic — par exemple une pompe qu'on n'arrive pas à ajouter dans l'application. Home Assistant ne lui parle alors que sur votre réseau : rien ne passe par le cloud.

1. Donnez à chaque pompe une adresse fixe (une réservation DHCP dans votre box ou routeur).
2. Ajoutez l'intégration, choisissez **Réseau local uniquement, sans compte** et indiquez l'adresse de chaque pompe, séparées par des virgules.

- Pompes configurables ainsi : EcoDrift / SmartDrift, DC Runner (pompe de remontée et pompe d'écumeur), Reefdoser EVO 3 et EVO 5. La description de leurs datapoints est livrée avec l'intégration.
- Toutes les commandes sont envoyées à la pompe, y compris celles que la liste ci-dessus laisse au cloud (créneaux, calibration…), qui n'ont pas été vérifiées sur des pompes réelles. Une commande que la pompe ne confirme pas est signalée en erreur.
- Une pompe dit ce qu'elle est par la découverte Gizwits (UDP 12414) ou, à défaut, par ses informations de module (TCP 12416). Elle porte le nom de son modèle suivi de la fin de son adresse MAC (de son adresse si la découverte ne répond pas) : renommez-la dans Home Assistant.
- Une pompe qui ne répond pas est affichée indisponible et revient d'elle-même.
- Pour ajouter, retirer ou déplacer une pompe, utilisez **⋮ → Reconfigurer** sur l'entrée ; **Configurer** contient l'intervalle d'actualisation.
- Ne configurez pas ainsi une pompe déjà apportée par votre compte : indiquez plutôt son adresse dans les options de l'entrée du compte (voir ci-dessus). Une entrée avec compte et une entrée locale peuvent cohabiter pour des pompes différentes.

---

## Développement

### Simulateur local

Un simulateur Gizwits (`scripts/gizwits_simulator.py`) permet de tester l'intégration sans matériel réel ni accès au cloud : il joue l'API cloud et, à la demande, les pompes sur le réseau local. Il se configure via `scripts/gizwits_sim_config.json` :

| Clé | Description |
|---|---|
| `username` / `password` | Identifiants que l'intégration doit utiliser pour se connecter |
| `virtual_ip` | IP sur laquelle le simulateur écoute (`127.0.0.1` ignore la configuration d'IP virtuelle) |
| `interface` | Interface réseau pour l'IP virtuelle (optionnel ; si omis, l'interface de la route par défaut est auto-détectée, avec repli sur `eth0` ; surchargeable avec `-i/--interface`) |
| `port` | Port d'écoute (défaut `8080`) |
| `devices` | Liste de `{ "type": ..., "count": N }` ; types disponibles : `smartdrift`, `dc_runner` (ancienne variante supposée), `dc_runner_return` (pompe de remontée de la série DC Runner), `dc_skimmer` (pompe d'écumeur de la série DC Runner — même firmware que `dc_runner_return`), `reefdoser` (pompe doseuse Reefdoser EVO 5), `reefdoser3` (Reefdoser EVO 3, product key et datapoints réels), `reefdoser1` (Reefdoser EVO 1, variante **supposée** à 1 canal avec une product key inventée, pour tester la détection du nombre de canaux). Sauf pour `dc_runner`, les documents de datapoints servis sont ceux des pompes réelles (`scripts/devices_datapoints/`) |
| `lan_ips` | Optionnel, dans une entrée de `devices` : une adresse par appareil de l'entrée, dans l'ordre. L'appareil répond alors aussi sur le réseau local comme une vraie pompe (UDP 12414, TCP 12416). Chaque adresse est ajoutée à l'interface et retirée à l'arrêt : choisissez des adresses libres (celles de `127.0.0.0/8` ne demandent aucun réglage). Avec `"lan_udp": false` à côté, les appareils de l'entrée ignorent la découverte et ne disent ce qu'ils sont que par leurs informations de module |

Lancement : `sudo python3 scripts/gizwits_simulator.py` (root requis pour ajouter l'IP virtuelle).

Pour essayer les pompes doseuses seules, `python3 scripts/gizwits_simulator.py -c scripts/gizwits_sim_config_evo.json` lance une Reefdoser EVO 5, une EVO 3 et une EVO 1 (l'EVO 3 aussi sur le réseau local, en `127.0.0.13`), sans root car elle n'utilise que des adresses de bouclage. Chaque canal a un programme de démo différent (plusieurs doses par jour, un programme arrêté, un intervalle), l'horloge de la pompe suit l'heure, et éteindre la calibration indique combien de temps elle a tourné (`time1`).

Pour tester le mode local, renseignez les adresses de `lan_ips` dans **Adresses des pompes sur le réseau local** (options de l'intégration) ou, sans aucun compte, ajoutez l'intégration avec **Réseau local uniquement, sans compte** (le fichier-drapeau du simulateur n'est pas nécessaire pour cela). Les deux côtés partagent le même état : un changement fait par le cloud se voit en local, et inversement. L'ancien `dc_runner` n'a pas de côté local.

Pour faire apparaître la région **Simulateur** dans le config flow, créez le fichier-drapeau local (git-ignoré, ne jamais le commiter) :

```bash
cp custom_components/aquamedic/simulator_enabled.example custom_components/aquamedic/.simulator_enabled
```

Redémarrez Home Assistant, ajoutez l'intégration et sélectionnez *Simulateur* ; l'URL du simulateur (défaut `http://localhost:8080`) et les identifiants du fichier de config vous seront alors demandés.

---

## Licence

MIT – voir [LICENSE](../../LICENSE).

