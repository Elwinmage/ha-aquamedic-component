# Aquamedic 🌊
> Parte del **[Ecosistema ReefTech Project](https://elwinmage.github.io/reeftank/es.html)**
>
> <a href="https://elwinmage.github.io/elwintech/es/"><img src="https://raw.githubusercontent.com/Elwinmage/elwintech/main/assets/icones/ha-house-view-component.webp" height="24" align="absmiddle" alt="ElwinTech" /></a> ReefTech es la parte de acuario de [**ElwinTech**](https://elwinmage.github.io/elwintech/es/) — toda la casa en Home Assistant, con su vista 3D animada.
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

Controle sus bombas Aqua Medic desde Home Assistant a través de la API cloud de Gizwits.

---

<!-- generated:demo-videos:start -->

## 🎬 Vídeos de demostración

<table>
<tr>
<td><a href="https://www.youtube.com/watch?v=9Gh4YE6Ck9g"><img src="https://img.youtube.com/vi/9Gh4YE6Ck9g/0.jpg" alt="Demo Aqua Medic" width="300"/></a><br/><em>Demo Aqua Medic</em></td>
<td><a href="https://www.youtube.com/watch?v=NVk8CmkF0Xc"><img src="https://img.youtube.com/vi/NVk8CmkF0Xc/0.jpg" alt="Demo Reefdoser EVO" width="300"/></a><br/><em>Demo Reefdoser EVO</em></td>
</tr>
</table>

<!-- generated:demo-videos:end -->

<!-- ecosystem:start -->

## Proyectos relacionados

Los proyectos ReefTech encajan entre sí: las integraciones traen tu equipo a Home Assistant, la tarjeta lo muestra y lo controla, y el respaldo lo mantiene en marcha durante un corte. Cada uno funciona también por su cuenta.

<p align="center"><a href="https://elwinmage.github.io/reeftank/"><img src="https://raw.githubusercontent.com/Elwinmage/reeftank/main/assets/flower/ecosystem-flower.png" width="480" alt="ReefTech project ecosystem" /></a></p>

<table>
  <tr>
    <th width="100px"></th>
    <th>Proyecto</th>
    <th>Función</th>
    <th>Funciona con</th>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/ha-reefbeat-component/main/icon.png" width="64" alt="ha-reefbeat-component" /></td>
    <td>🐠<br /><a href="https://github.com/Elwinmage/ha-reefbeat-component"><b>ha-reefbeat-component</b></a></td>
    <td>Dispositivos Red Sea ReefBeat, controlados localmente sin cloud: ReefATO+, ReefControl, ReefControl-Power, ReefDose, ReefLed, ReefMat, ReefRun y ReefWave.<br />blueprint de alertas para modos anómalos, calibraciones y batería baja. <a href="https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https://raw.githubusercontent.com/Elwinmage/ha-reefbeat-component/refs/heads/main/blueprints/automation/redsea_alerts.en.yaml"><img src="https://my.home-assistant.io/badges/blueprint_import.svg" alt="Open your Home Assistant instance and show the blueprint import dialog with a specific blueprint pre-filled." /></a></td>
    <td>ha-reef-card</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/ha-aquamedic-component/main/icon.png" width="64" alt="ha-aquamedic-component" /></td>
    <td>🌊<br /><b>ha-aquamedic-component</b><br /><i>(este repositorio)</i></td>
    <td>Bombas Aqua Medic a través de la API cloud Gizwits: bombas de movimiento EcoDrift y SmartDrift, bombas DC Runner de retorno y de skimmer, bombas dosificadoras Reefdoser EVO 1, EVO 3 y EVO 5.</td>
    <td>ha-reef-card</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/ha-vson-component/main/icon.png" width="64" alt="ha-vson-component" /></td>
    <td>🐟<br /><a href="https://github.com/Elwinmage/ha-vson-component"><b>ha-vson-component</b></a></td>
    <td>Comederos automáticos VSON a través de la API cloud VSON: el comedero WP8621 (alimentar, batería, aviso de poca comida) y detección genérica de cualquier otro dispositivo VSON. El WP8621 también puede funcionar totalmente local con ESPHome.</td>
    <td>ha-reef-card</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/ha-reef-maintenance-component/main/icon.png" width="64" alt="ha-reef-maintenance-component" /></td>
    <td>🐙<br /><a href="https://github.com/Elwinmage/ha-reef-maintenance-component"><b>ha-reef-maintenance-component</b></a></td>
    <td>Seguimiento de limpieza y desgaste del equipo que Home Assistant no puede consultar: bombas de movimiento, bombas de retorno, skimmers, reactores, todo lo que mantienes a mano.</td>
    <td>ha-reef-card</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/ha-reef-card/main/icon.png" width="64" alt="ha-reef-card" /></td>
    <td>🪸<br /><a href="https://github.com/Elwinmage/ha-reef-card"><b>ha-reef-card</b></a></td>
    <td>Vista gráfica interactiva de cada dispositivo en tu panel, y la única forma de editar programaciones avanzadas. Lee las tres integraciones mediante el contrato <code>reef_role</code> común, sin configuración del lado de la tarjeta. También dibuja los flujos de energía de reefbeatEnergyBackup. Su tarjeta de acuario da vida a su acuario con ha-reeftank-component.</td>
    <td>las cuatro integraciones, y ha-reeftank-component para el acuario</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/ha-reeftank-component/main/icon.png" width="64" alt="ha-reeftank-component" /></td>
    <td>🐟<br /><a href="https://github.com/Elwinmage/ha-reeftank-component"><b>ha-reeftank-component</b></a></td>
    <td>Una imagen viva de su acuario en el panel: su foto, iluminada por sus lámparas reales, con peces y corales animados, y sus dispositivos y entidades encima. Guarda los acuarios y su fauna, registra las alimentaciones.</td>
    <td>ha-reef-card</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/reeftank-catalog/main/icon.png" width="64" alt="reeftank-catalog" /></td>
    <td>🐡<br /><a href="https://github.com/Elwinmage/reeftank-catalog"><b>reeftank-catalog</b></a></td>
    <td>Peces, corales y texturas de la tarjeta de acuario, descargados y mantenidos al día por ha-reeftank-component.</td>
    <td>ha-reeftank-component</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/reef-colorimeter/main/icon.png" width="64" alt="reef-colorimeter" /></td>
    <td>🧪<br /><a href="https://github.com/Elwinmage/reef-colorimeter"><b>reef-colorimeter</b></a></td>
    <td>🚧 <b>En desarrollo.</b> Una cámara impresa en 3D y una cámara ESP32-S3 que leen en lugar del ojo los tests colorimétricos del agua (nitrato, nitrito, yodo…), solas o desde Home Assistant. Valores registrados en ha-reeftank-component, con su tendencia y la dosis que una ReefDose, una Reefdoser EVO o una bomba Chihiros en dosificación asistida propone a partir de ellos, aplicada tras su sí.</td>
    <td>ha-reeftank-component, y ha-reefbeat-component o ha-aquamedic-component para la dosificación asistida (Red Sea, Aqua Medic)</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/reef-co2-scrubber/main/icon.png" width="64" alt="reef-co2-scrubber" /></td>
    <td>🫧<br /><a href="https://github.com/Elwinmage/reef-co2-scrubber"><b>reef-co2-scrubber</b></a></td>
    <td>🚧 <b>En desarrollo.</b> Un depurador de CO₂ con recirculación (cal sodada) impreso en 3D: el aire del vaso del skimmer vuelve a pasar por la cal sodada en lugar de salir a la habitación. Con su trampa de agua y su seguimiento en Home Assistant: desgaste de la cal sodada visto por una cámara, caudal de aire y nivel de la trampa, su propia tarjeta Lovelace y un blueprint para las tres alertas.</td>
    <td>por su cuenta: incluye su tarjeta Lovelace y su blueprint</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/ha-reef-blueprints/main/icon.png" width="64" alt="ha-reef-blueprints" /></td>
    <td>🐬<br /><a href="https://github.com/Elwinmage/ha-reef-blueprints"><b>ha-reef-blueprints</b></a></td>
    <td>Blueprints de automatización comunes a todo el ecosistema: mantenimientos vencidos encontrados por el contrato <code>reef_role</code>, dispositivos que dejaron de responder, una prueba periódica de calentadores y una vigilancia de relés. Ocho idiomas.</td>
    <td>las cuatro integraciones</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/reefbeatEnergyBackup/main/icon.png" width="64" alt="reefbeatEnergyBackup" /></td>
    <td>⚡<br /><a href="https://github.com/Elwinmage/reefbeatEnergyBackup"><b>reefbeatEnergyBackup</b></a></td>
    <td>Respaldo por batería ante cortes de luz. Un pack 24V LiFePO₄ gobernado por una Raspberry Pi, con degradación progresiva de la velocidad de las bombas según el estado de carga.</td>
    <td>por su cuenta, o junto a ha-reefbeat-component y ha-reef-card</td>
  </tr>
</table>

Todos están documentados juntos en la [página del proyecto ReefTech](https://elwinmage.github.io/reeftank/).

<!-- ecosystem:end -->

## Dispositivos compatibles

¿Su dispositivo no es compatible? Contácteme.

> ✅ Compatible &nbsp;|&nbsp; 🧪 Sin probar (puede funcionar) &nbsp;|&nbsp; ❌ Aún no compatible

| Dispositivo | | Nombre interno | Clave de producto | Estado |
|---|---|---|---|---|
| Aqua Medic EcoDrift / SmartDrift x.1 / x.3 | <img width="368" height="1024" alt="image" src="https://github.com/user-attachments/assets/3cc74acc-aab7-4bbf-a386-51155cf11943" /> | `Current_Pump` | `63632f4902094055ab3fd994c0d612fa` | ✅ |
| Aqua Medic DC Runner x.1 / x.2 / x.3 (bomba de retorno) | <img width="368" height="441" alt="image" src="https://github.com/user-attachments/assets/99d5e986-a100-41b9-94dd-30b38d9b3661" /> | `DC_Runner` | `8879684725d14066922374e50889f893` | 🧪 |
| Aqua Medic DC Runner (bomba de espumador) | <img alt="espumador" src="../img/skimmer.png" width="200" /> | `DC_Runner` | `00276aa006684c05805c297f60058c3d` | ✅ |
| Aqua Medic Reefdoser EVO 5 (bomba dosificadora de 5 canales) | <img alt="Reefdoser EVO 5" src="https://raw.githubusercontent.com/Elwinmage/ha-aquamedic-component/main/doc/img/reefdoser_evo5.png" width="200" /> | `Reef_Doser5` | `0c50e51476964bc18bf8efd9a7b5fc87` | ✅ |
| Aqua Medic Reefdoser EVO 3 (bomba dosificadora de 3 canales) | <img alt="Reefdoser EVO 3" src="https://raw.githubusercontent.com/Elwinmage/ha-aquamedic-component/main/doc/img/reefdoser_evo3.png" width="200" /> | `Reef_Doser3` | `87c15434fa4b4f18a83e79e8890f2843` | ✅ |
| Aqua Medic Reefdoser EVO 1 (bomba dosificadora de 1 canal) | <img alt="Reefdoser EVO 1" src="https://raw.githubusercontent.com/Elwinmage/ha-reef-card/main/src/img/aquamedic/am-reefdoser-evo1.png" width="110" /> | – | – | 🧪 |

Todos estos dispositivos utilizan la plataforma IoT Gizwits (el mismo backend que la aplicación oficial Aqua Medic). La compatibilidad con dispositivos adicionales podrá añadirse en futuras versiones.

---

## Instalación

### Por el Marketplace

La integración está en el catálogo. Busque simplemente **Aqua Medic** en *Ajustes > Marketplace* e instálela.

> [!NOTE]
> Desde Home Assistant 2026.11, HACS forma parte de Home Assistant con el nombre de **Marketplace** (*Ajustes > Marketplace*): no hay nada que instalar, y una instalación de HACS existente se migra automáticamente. En un Home Assistant más antiguo, los mismos pasos funcionan en HACS.

O use el botón de instalación directa:

[![Open your Home Assistant instance and open a repository inside the Home Assistant Community Store.](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=Elwinmage&repository=ha-aquamedic-component&category=integration)

Con HACS en un Home Assistant más antiguo, reinicie Home Assistant después.

---

## Entidades

### EcoDrift / SmartDrift

#### Interruptores

| Entidad | Descripción |
|---|---|
| **Encendido** | Encendido/apagado principal |
| **Tipo de ola** | Modo impulso (apagado) / Modo marea (encendido) |
| **Modo alimentación** | Activa la pausa de alimentación |
| **Temporizador** | Activa el modo de programa |
| **Modo control 0-10V** | Cuando está activo, desactiva el control de caudal |

#### Selectores

| Entidad | Opciones |
|---|---|
| **Modo de ola** | Ola clásica · Ola sinusoidal · Ola aleatoria · Flujo constante |
| **Enlace** | Independiente · Maestro · Esclavo |

#### Números

| Entidad | Rango | Descripción |
|---|---|---|
| **Caudal** | 30–100 % | Caudal del motor (desactivado en modo 0-10V, y mientras el programa esté activo: la bomba reescribe entonces el caudal según la franja en curso) |
| **Frecuencia** | 0–100 % | Frecuencia de las olas |
| **Duración de alimentación** | 1–60 min | Duración de la pausa de alimentación |

#### Sensores binarios (diagnóstico)

| Entidad | Descripción |
|---|---|
| **Fallo de sobrecorriente** | Sobrecorriente / cortocircuito del motor |
| **Fallo de sobretensión** | Sobretensión del motor |
| **Fallo de sobretemperatura** | Temperatura del motor demasiado alta |
| **Fallo de subtensión** | Subtensión del motor |
| **Fallo de rotor bloqueado** | Motor atascado / bloqueado |
| **Fallo sin carga** | Bomba funcionando en seco |
| **Fallo de comunicación UART** | Error de comunicación módulo ↔ placa principal |

#### Botón (diagnóstico)

| Entidad | Descripción |
|---|---|
| **Actualizar** | Fuerza una actualización inmediata |

### DC Runner (bomba de retorno)

> 🧪 El soporte está implementado pero **aún no probado en hardware real**. Se agradecen comentarios.

#### Interruptores

| Entidad | Descripción |
|---|---|
| **Encendido** | Encendido/apagado principal |
| **Modo alimentación** | Detiene el caudal durante 10 minutos |
| **Modo control 0-10V** | Cuando está activo, desactiva el control de velocidad (bomba controlada por señal externa 0-10V) |

#### Números

| Entidad | Rango | Descripción |
|---|---|---|
| **Caudal** | 30–100 % | Velocidad de la bomba (mínimo 30 % — por debajo el motor puede bloquearse) |

### DC Skimmer (bomba de espumador DC Runner)

> ✅ Basado en una captura real de los datapoints del dispositivo.

#### Interruptores

| Entidad | Descripción |
|---|---|
| **Encendido** | Encendido/apagado principal |
| **Modo alimentación** | Activa la pausa de alimentación |
| **Temporizador** | Activa el programa horario |
| **Modo control 0-10V** | Cuando está activo, desactiva el control de velocidad (bomba controlada por señal externa 0-10V) |

#### Selectores

| Entidad | Opciones |
|---|---|
| **Modo programado** | Parada · Automático · Alimentación |

#### Números

| Entidad | Rango | Descripción |
|---|---|---|
| **Velocidad del motor** | 30–100 % | Velocidad de la bomba (mínimo 30 % — por debajo el motor puede bloquearse; desactivado en modo 0-10V) |
| **Duración de alimentación** | 1–60 min | Duración de la pausa de alimentación |
| **Velocidad programada** | 0–100 % | Velocidad usada por el programa horario |
| **Duración de alimentación programada** | 1–60 min | Duración de alimentación usada por el programa horario |

#### Sensores binarios (diagnóstico)

| Entidad | Descripción |
|---|---|
| **Fallo de sobrecorriente** | Sobrecorriente / cortocircuito del motor |
| **Fallo de sobretensión** | Sobretensión del motor |
| **Fallo de sobretemperatura** | Temperatura del motor demasiado alta |
| **Fallo de subtensión** | Subtensión del motor |
| **Fallo de rotor bloqueado** | Motor atascado / bloqueado |
| **Fallo sin carga** | Bomba funcionando en seco |
| **Fallo de comunicación UART** | Error de comunicación módulo ↔ placa principal |

#### Botón (diagnóstico)

| Entidad | Descripción |
|---|---|
| **Actualizar** | Fuerza una actualización inmediata |

> **Sobre el control 0-10V:** cada controlador DC Runner tiene una entrada física 0-10V para un controlador de acuario externo (Apex, GHL, …). Es un puerto de hardware, no un valor en la nube, por lo que no aparece como atributo del dispositivo — el interruptor *Modo control 0-10V* es un indicador local de Home Assistant que desactiva el control de velocidad mientras la bomba se controla externamente. Según el manual de Aqua Medic, en modo 0-10V la bomba debe funcionar al **≥ 60 %**.

---

## Programa por franjas

Cada bomba con programador (EcoDrift / SmartDrift y la serie DC Runner) guarda un programa de hasta **48 franjas**. La bomba lo sigue mientras su interruptor **Timer** está activado.

#### Sensor

| Entidad | Descripción |
|---|---|
| **Schedule** | Número de franjas programadas. El programa en sí está en el atributo `schedule`. |

Cada entrada de `schedule` describe una franja, con las horas en minutos desde medianoche:

```yaml
- slot: 0
  start: 480        # 08:00
  end: 720          # 12:00
  mode: auto        # DC Runner series: stop · auto · feeding
  value: 60         # speed in %, or pause in minutes when feeding
```

Una franja SmartDrift usa los modos de ola (`stop`, `classic_wave`, `sine_wave`, `random_wave`, `constant_flow`, `feeding`) y también lleva `frequency` (%) y `tide` (`true` para marea, `false` para pulso).

#### Servicio `aquamedic.set_schedule`

Sustituye todo el programa de una o varias bombas. Apunte al sensor **Schedule** (`entity_id`) o al dispositivo (`device_id`).

```yaml
action: aquamedic.set_schedule
data:
  entity_id: sensor.skimmer_schedule
  slots:
    - { start: "08:00", end: "12:00", mode: auto, value: 60 }
    - { start: "12:00", end: "12:15", mode: feeding, value: 10 }
    - { start: "22:00", end: "23:59", mode: stop }
```

- `start` / `end` aceptan `"HH:MM"` o minutos desde medianoche; las franjas se guardan en orden cronológico y cada franja sin usar se borra, así que una lista vacía borra el programa.
- Las franjas no deben solaparse ni cruzar la medianoche (escriba una franja nocturna como dos franjas).
- En la serie DC Runner, una franja en marcha debe estar al **30 % o más**, como el control de velocidad.
- Solo se envían a la nube las franjas que cambian realmente.

> Los puntos de datos de las franjas están documentados en el esquema del dispositivo, pero su comportamiento solo pudo validarse con el simulador local: compruebe el primer programa que escriba en la app Aqua Medic.

---

## Reefdoser EVO 5 (bomba dosificadora)

> ✅ Añadida a partir de la lista de datapoints y de una lectura de estado aportadas por un usuario de un equipo real (región cloud EU). Las entidades y el programa de dosificación siguen esa captura: avise de cualquier comportamiento distinto en su bomba. La EVO 3 (3 canales) ha sido confirmada por un usuario: solo expone los canales 1 a 3.

#### Entidades

| Entidad | Descripción |
|---|---|
| **Alimentación** | Encendido/apagado general (apagado detiene toda dosificación) |
| **Dosificación canal 1–5** | Ejecución manual de un canal |
| **Programa canal 1–5** | Activa o desactiva el programa de dosificación de un canal (configuración) |
| **Calibración** / **Canal de calibración** / **Cantidad de calibración** | Modo de calibración, canal calibrado (1–5) y cantidad (10–100) (configuración) |
| **Intervalo canal 1–5** | Días que se saltan entre dos días de dosificación (0–30): `0` dosifica todos los días, `1` un día sí y otro no (configuración) |
| **Programa de dosificación canal 1–5** | Sensor: volumen dosificado al día, en ml. El programa está en el atributo `schedule` |
| **Tiempo de calibración** | Tiempo de calibración indicado por la bomba, en segundos (diagnóstico) |
| **Circuito abierto** / **Fallo de comunicación UART** | Alertas (diagnóstico) |
| **Actualizar** | Fuerza una actualización inmediata |
| **Suplemento canal 1–5** | Suplemento del cabezal, elegido en el catálogo de suplementos (`none`: cabezal vacío). El atributo `supplement` lo describe para la tarjeta |
| **Tamaño de la botella canal 1–5** / **Suplemento restante canal 1–5** | Tamaño de una botella llena y volumen restante, en ml. El volumen restante baja con las dosis del programa; volver a fijarlo al rellenar la botella |
| **Seguimiento del stock canal 1–5** | Sigue el stock del cabezal (nivel, días restantes, alerta) (configuración) |
| **Alerta de stock** | Días de suplemento restantes por debajo de los cuales un cabezal avisa (configuración) |
| **Días restantes** / **Dosificado hoy** / **Dosis hoy canal 1–5** | Días que aún dura la botella (atributo `low`: por debajo de la alerta), volumen y número de dosis del programa ya pasadas hoy |
| **Catálogo de suplementos** / **Actualización automática** | Versión del catálogo de suplementos ([reeftech-catalog](https://github.com/Elwinmage/reeftech-catalog)) y su actualización automática (en la cuenta con una dosificadora) |

> La bomba no sabe lo que dosifica ni cuenta dosis: suplemento, botella y stock los lleva la integración, que resta cada minuto de cada botella lo previsto por el programa (bomba y programa del canal encendidos). Con un intervalo, el volumen previsto se reparte sobre todos los días. Es lo que muestra la [ha-reef-card](https://github.com/Elwinmage/ha-reef-card) en la vista Reefdoser, como para una ReefDose.

#### Programa de dosificación

Cada canal guarda hasta **24 dosis**: la bomba dosifica la cantidad indicada una vez al día a la hora indicada mientras el interruptor de programa del canal esté activado. Cada entrada de `schedule` es una dosis; la hora en minutos desde medianoche y la cantidad en ml enteros:

```yaml
- slot: 0
  time: 915        # 15:15
  amount_ml: 2
```

#### Servicio `aquamedic.set_doser_schedule`

Sustituye toda la tabla de dosis de uno o varios canales. Apunte al sensor **Programa de dosificación** del canal (`entity_id`).

```yaml
action: aquamedic.set_doser_schedule
data:
  entity_id: sensor.reefdoser_canal_1_programa_de_dosificacion
  doses:
    - { time: "08:00", amount_ml: 2 }
    - { time: "20:00", amount_ml: 2 }
```

- `time` acepta `"HH:MM"` o minutos desde medianoche; las dosis se guardan en orden cronológico y las posiciones sin usar se borran, así que una lista vacía borra el programa.
- Dos dosis no pueden coincidir en el mismo minuto y la cantidad es un número entero de ml (1–65535).
- No se envía nada si la bomba ya contiene la tabla solicitada.

> La bomba también responde en la red local (véase **Acceso por la red local** más abajo): la EVO 3 y la EVO 5 se leen y se controlan en local (encendido, ejecución manual, intervalo y programa de dosificación de cada canal). Estos controles solo se comprobaron en una EVO 3 real.


#### Dosificación asistida

Como un cabezal de ReefDose de [ha-reefbeat-component](https://github.com/Elwinmage/ha-reefbeat-component), cada canal puede proponer su dosis diaria a partir de sus resultados de prueba. Ponga la regulación de dosis en *Dosificación asistida*, elija el parámetro y su objetivo, indique la potencia del suplemento (lo que 1 mL sube en 100 L) y el volumen de agua (o deje que venga del acuario ReefTank donde está la bomba). Tras cada prueba, regístrela (o `aquamedic.record_measurement`): la integración estima el consumo a partir de los volúmenes dosificados por las tablas y propone una dosis, que al aplicarla reescala la tabla de dosis a las mismas horas, en mL enteros. A menos del 5 % de la dosis actual, se confirma la dosis actual. Las pruebas registradas en ReefTank llegan al canal de inmediato; `aquamedic.update_measurement` y `aquamedic.delete_measurement` corrigen o eliminan un resultado.

ReefTank también puede preguntar a los canales qué implica una prueba que registra (`reeftank.water_test` llamado con respuesta, o `reeftank.dose_advice`): cada canal regulado sobre esa química responde con su dosis actual y la que propone —o que la dosis actual queda confirmada, o que hay que repetir la prueba— y `reeftank.dose_apply` escribe en la bomba una propuesta aceptada, exactamente como **Aplicar dosis propuesta**. Así, un aparato que registra las pruebas (el [Reef Colorimeter](https://github.com/Elwinmage/reef-colorimeter)) muestra la nueva dosis y permite aceptarla en el momento; rechazada, la propuesta queda pendiente aquí. Una propuesta que ya no es la pendiente (prueba más reciente, otra dosis ajustada entretanto) se rechaza. ReefTank cuenta el yodo y el hierro en ppb, la regulación en ppm (mg/L): sus resultados se convierten al entrar, y a la inversa cuando se corrigen desde el canal (antes se leían tal cual: 60 ppb de yodo llegaban como 60 mg/L).

---

## Con ha-reef-card

[ha-reef-card](https://github.com/Elwinmage/ha-reef-card) muestra cada bomba en su panel: su velocidad sobre la imagen, los fallos que señala, el agua que mueve y su programa por tramos, que se edita desde la tarjeta (mediante `aquamedic.set_schedule`). Una DC Runner se muestra como bomba de retorno o como bomba de skimmer, según el rol declarado en la integración. Consulte la [página Aqua Medic](https://github.com/Elwinmage/ha-reef-card/blob/main/doc/es/aquamedic.es.md#aqua-medic) de la tarjeta.

<!-- maintenance-section:start -->

## Mantenimiento

La integración realiza el seguimiento de las tareas de limpieza y desgaste de cada bomba. Cada tarea ofrece tres entidades: un **botón** para registrar que está hecha, un **deslizador** para ajustar el intervalo y un **interruptor** para silenciar sus avisos. No se envía nada a la nube: el estado se guarda localmente, por entrada de configuración.

La bomba de retorno DC Runner y la bomba de skimmer comparten firmware y product key de Gizwits, por lo que la API no puede distinguirlas. Decláralo una vez con el selector **Función de la bomba** y la lista de tareas se adapta (la integración se recarga para aplicarlo). Mientras la función sea *Sin definir*, una DC Runner no tiene ninguna tarea. Las EcoDrift / SmartDrift nunca lo preguntan.

| Bomba | Tarea | Por defecto | Rango |
|---|---|---|---|
| EcoDrift / SmartDrift | Limpiar el rotor y la cesta de filtración | 2 | 1–3 |
| EcoDrift / SmartDrift | Descalcificar la bomba | 6 | 3–9 |
| EcoDrift / SmartDrift | Sustituir el rotor y los rodamientos | 18 | 12–24 |
| DC Runner (retorno) | Limpiar la cesta de aspiración | 6 w | 3–9 w |
| DC Runner (retorno) | Limpiar el rotor y la cámara de la bomba | 4 | 2–6 |
| DC Runner (retorno) | Sustituir el rotor y los rodamientos | 18 | 12–24 |
| DC Runner (skimmer) | Limpiar el vaso colector | 2 w | 1–4 w |
| DC Runner (skimmer) | Limpiar el venturi y el tubo de aire | 4 w | 2–8 w |
| DC Runner (skimmer) | Limpiar el rotor de agujas | 2 | 1–4 |
| DC Runner (skimmer) | Descalcificar el cuerpo del skimmer | 6 | 3–12 |
| DC Runner (skimmer) | Sustituir el rotor de agujas y los rodamientos | 18 | 12–24 |

> Valores en meses salvo si van seguidos de `w` (semanas). Aqua Medic no publica ningún intervalo numérico: estos valores vienen de la práctica en acuarios de arrecife y son ajustables bomba por bomba.

### Notificaciones

La integración nunca notifica por sí misma, a propósito. Lo hace el blueprint **Aqua Medic watch**, que también cubre los fallos de hardware y las bombas desconectadas. La integración lo instala al arrancar Home Assistant, en su idioma, en `blueprints/automation/aquamedic/`, y lo mantiene al día (una copia que usted modifique no se toca). Para importarlo usted mismo, use el botón de abajo:

[![Open your Home Assistant instance and show the blueprint import dialog with a specific blueprint pre-filled.](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2FElwinmage%2Fha-aquamedic-component%2Fblob%2Fmain%2Fblueprints%2Fautomation%2Faquamedic_alerts.en.yaml)

Hay una versión en francés: [`aquamedic_alerts.fr.yaml`](https://github.com/Elwinmage/ha-aquamedic-component/blob/main/blueprints/automation/aquamedic_alerts.fr.yaml).

Las tareas también aparecen en la vista de mantenimiento de [ha-reef-card](https://github.com/Elwinmage/ha-reef-card), junto a las de Red Sea: ambas integraciones publican el mismo contrato de entidades `reef_role`.

<!-- maintenance-section:end -->

## Configuración

Ir a **Configuración → Dispositivos y servicios → Añadir integración → Aqua Medic**.

Elija después **Con mi cuenta de Aqua Medic** (los campos de abajo) o **Solo red local, sin cuenta** (véase **Solo red local** más abajo).

| Campo | Descripción |
|---|---|
| **E-mail** | Correo de su cuenta Aqua Medic |
| **Contraseña** | Contraseña de su cuenta Aqua Medic |
| **Servidor Gizwits** | Servidor regional — **Europa** para usuarios de la UE |
| **Intervalo de actualización** | Frecuencia de sondeo (5–300 s, predeterminado 30 s) |

El servidor correcto se preselecciona automáticamente según el idioma de Home Assistant.

Tras la configuración, el intervalo puede modificarse en **Configuración → Dispositivos y servicios → Aqua Medic → Configurar**.

### Acceso por la red local (opcional)

Las bombas también responden en su red local. Una vez indicada su dirección, las lecturas y los controles principales van directamente a la bomba en lugar de pasar por la nube: más rápido, y sigue funcionando cuando la nube va lenta o cae. Su cuenta de Aqua Medic sigue siendo necesaria: lista sus bombas y sirve de respaldo. Para prescindir por completo de la cuenta, véase **Solo red local** más abajo.

1. Dé a cada bomba una dirección fija (una reserva DHCP en su router).
2. Vaya a **Ajustes → Dispositivos y servicios → Aqua Medic → Configurar** e indique en **Direcciones de las bombas en la red local** la dirección IP de cada bomba, separadas por comas.

- Controles enviados en local en las EcoDrift / SmartDrift: encendido, pulso y marea, alimentación, programa activado/desactivado, modo de oleaje, enlace, caudal, frecuencia y duración de la alimentación.
- Controles enviados en local en las DC Runner (bomba de retorno y bomba de skimmer): encendido y velocidad.
- Controles enviados en local en las Reefdoser EVO 3 y EVO 5: encendido, y además la ejecución manual, el intervalo y el programa de dosificación de cada canal.
- Todo lo demás sigue pasando por la nube: franjas, los demás controles de las DC Runner, la calibración y los interruptores de programa de las Reefdoser. Aun así, estos valores se leen en local.
- Una bomba que no responde en local vuelve a leerse por la nube, y la integración regresa a la red local en cuanto responde.
- Una bomba leída en local se muestra en línea aunque la nube la dé como desconectada.
- Probado en una SmartDrift 11.1. Los controles de la DC Runner 2.3 y de la Reefdoser EVO 3 son los que el proyecto [Aqua-Medic-Local](https://github.com/helmarw/Aqua-Medic-Local) comprobó en bombas reales. La EVO 5 recibe los controles de la EVO 3, sin comprobar en una EVO 5 real: una escritura que la bomba no confirma se vuelve a enviar por la nube.

### Solo red local (sin cuenta)

Una bomba también puede configurarse sin ninguna cuenta de Aqua Medic; por ejemplo, una que no se consigue añadir a la aplicación. Home Assistant le habla entonces solo en su red: nada pasa por la nube.

1. Dé a cada bomba una dirección fija (una reserva DHCP en su router).
2. Añada la integración, elija **Solo red local, sin cuenta** e indique la dirección de cada bomba, separadas por comas.

- Bombas que pueden configurarse así: EcoDrift / SmartDrift, DC Runner (bomba de retorno y bomba de skimmer), Reefdoser EVO 3 y EVO 5. La descripción de sus datapoints viene con la integración.
- Todos los controles se envían a la bomba, incluidos los que la lista anterior deja a la nube (franjas, calibración…), que no se comprobaron en bombas reales. Un control que la bomba no confirma se indica como error.
- Una bomba dice lo que es mediante el descubrimiento de Gizwits (UDP 12414) o, en su defecto, mediante su información de módulo (TCP 12416). Lleva el nombre de su modelo seguido del final de su dirección MAC (de su dirección si el descubrimiento no responde): cámbiele el nombre en Home Assistant.
- Una bomba que no responde se muestra como no disponible y vuelve por sí sola.
- Para añadir, quitar o mover una bomba, use **⋮ → Reconfigurar** en la entrada; **Configurar** contiene el intervalo de actualización.
- No configure así una bomba que ya llega con su cuenta: indique más bien su dirección en las opciones de la entrada de la cuenta (véase arriba). Una entrada con cuenta y una entrada local pueden convivir para bombas distintas.

---

## Desarrollo

### Simulador local

Un simulador de Gizwits (`scripts/gizwits_simulator.py`) permite probar la integración sin hardware real ni acceso a la nube: simula la API de la nube y, si se pide, las bombas en la red local. Se configura mediante `scripts/gizwits_sim_config.json`:

| Clave | Descripción |
|---|---|
| `username` / `password` | Credenciales que la integración debe usar |
| `virtual_ip` | IP a la que se enlaza el simulador (`127.0.0.1` omite la IP virtual) |
| `interface` | Interfaz de red para la IP virtual (opcional; si se omite, se autodetecta la interfaz de la ruta por defecto, con `eth0` como reserva; se puede forzar con `-i/--interface`) |
| `port` | Puerto (por defecto `8080`) |
| `devices` | Lista de `{ "type": ..., "count": N }`; tipos: `smartdrift`, `dc_runner` (antigua variante supuesta), `dc_runner_return` (bomba de retorno de la serie DC Runner), `dc_skimmer` (bomba de skimmer de la serie DC Runner — mismo firmware que `dc_runner_return`), `reefdoser` (bomba dosificadora Reefdoser EVO 5), `reefdoser3` (Reefdoser EVO 3, product key y datapoints reales), `reefdoser1` (Reefdoser EVO 1, variante **supuesta** de 1 canal con una product key inventada, para probar la detección del número de canales). Salvo para `dc_runner`, los documentos de datapoints servidos son los de las bombas reales (`scripts/devices_datapoints/`) |
| `lan_ips` | Opcional, en una entrada de `devices`: una dirección por dispositivo de la entrada, en orden. El dispositivo responde entonces también en la red local como una bomba real (UDP 12414, TCP 12416). Cada dirección se añade a la interfaz y se retira al salir: elija direcciones libres (las de `127.0.0.0/8` no necesitan configuración). Con `"lan_udp": false` al lado, los dispositivos de la entrada ignoran el descubrimiento y solo dicen lo que son mediante su información de módulo |

Ejecución: `sudo python3 scripts/gizwits_simulator.py` (se requiere root para añadir la IP virtual).

Para probar solo las bombas dosificadoras, `python3 scripts/gizwits_simulator.py -c scripts/gizwits_sim_config_evo.json` lanza una Reefdoser EVO 5, una EVO 3 y una EVO 1 (la EVO 3 también en la red local, en `127.0.0.13`), sin root ya que solo usa direcciones de bucle local. Cada canal lleva un programa de demostración distinto (varias dosis al día, un programa apagado, un intervalo), el reloj de la bomba sigue la hora, y apagar la calibración indica cuánto tiempo funcionó (`time1`).

Para probar el modo local, indique las direcciones de `lan_ips` en **Direcciones de las bombas en la red local** (opciones de la integración) o, sin ninguna cuenta, añada la integración con **Solo red local, sin cuenta** (para ello no hace falta el archivo indicador del simulador). Ambos lados comparten un mismo estado: un cambio hecho por la nube se ve en local, y a la inversa. El antiguo `dc_runner` no tiene lado local.

Para que la región **Simulador** aparezca en el flujo de configuración, crea el archivo indicador local (ignorado por git, nunca lo subas):

```bash
cp custom_components/aquamedic/simulator_enabled.example custom_components/aquamedic/.simulator_enabled
```

Reinicia Home Assistant, añade la integración y selecciona *Simulador*; se te pedirá la URL del simulador (por defecto `http://localhost:8080`) y las credenciales.

---

## Licencia

MIT – ver [LICENSE](../../LICENSE).

