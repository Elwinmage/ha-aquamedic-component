# Aquamedic 🌊
> Część **[Ekosystemu ReefTech Project](https://elwinmage.github.io/reeftank/pl.html)**
>
> <a href="https://elwinmage.github.io/elwintech/pl/"><img src="https://raw.githubusercontent.com/Elwinmage/elwintech/main/assets/icones/ha-house-view-component.webp" height="24" align="absmiddle" alt="ElwinTech" /></a> ReefTech to akwarystyczna część [**ElwinTech**](https://elwinmage.github.io/elwintech/pl/) — cały dom w Home Assistant, z animowanym widokiem 3D.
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

Steruj pompami Aqua Medic z Home Assistant przez API chmury Gizwits.

---

<!-- generated:demo-videos:start -->

## 🎬 Filmy demonstracyjne

<table>
<tr>
<td><a href="https://www.youtube.com/watch?v=9Gh4YE6Ck9g"><img src="https://img.youtube.com/vi/9Gh4YE6Ck9g/0.jpg" alt="Demo Aqua Medic" width="300"/></a><br/><em>Demo Aqua Medic</em></td>
<td><a href="https://www.youtube.com/watch?v=NVk8CmkF0Xc"><img src="https://img.youtube.com/vi/NVk8CmkF0Xc/0.jpg" alt="Demo Reefdoser EVO" width="300"/></a><br/><em>Demo Reefdoser EVO</em></td>
</tr>
</table>

<!-- generated:demo-videos:end -->

<!-- ecosystem:start -->

## Powiązane projekty

Projekty ReefTech uzupełniają się: integracje wprowadzają sprzęt do Home Assistant, karta go wyświetla i steruje nim, a zasilanie awaryjne utrzymuje go w ruchu podczas przerwy w zasilaniu. Każdy działa również samodzielnie.

<p align="center"><a href="https://elwinmage.github.io/reeftank/"><img src="https://raw.githubusercontent.com/Elwinmage/reeftank/main/assets/flower/ecosystem-flower.png" width="480" alt="ReefTech project ecosystem" /></a></p>

<table>
  <tr>
    <th width="100px"></th>
    <th>Projekt</th>
    <th>Rola</th>
    <th>Współpracuje z</th>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/ha-reefbeat-component/main/icon.png" width="64" alt="ha-reefbeat-component" /></td>
    <td>🐠<br /><a href="https://github.com/Elwinmage/ha-reefbeat-component"><b>ha-reefbeat-component</b></a></td>
    <td>Urządzenia Red Sea ReefBeat, sterowane lokalnie bez chmury: ReefATO+, ReefControl, ReefControl-Power, ReefDose, ReefLed, ReefMat, ReefRun i ReefWave.<br />blueprint alertów dla nietypowych trybów, kalibracji i niskiego poziomu baterii. <a href="https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https://raw.githubusercontent.com/Elwinmage/ha-reefbeat-component/refs/heads/main/blueprints/automation/redsea_alerts.en.yaml"><img src="https://my.home-assistant.io/badges/blueprint_import.svg" alt="Open your Home Assistant instance and show the blueprint import dialog with a specific blueprint pre-filled." /></a></td>
    <td>ha-reef-card</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/ha-aquamedic-component/main/icon.png" width="64" alt="ha-aquamedic-component" /></td>
    <td>🌊<br /><b>ha-aquamedic-component</b><br /><i>(to repozytorium)</i></td>
    <td>Pompy Aqua Medic przez chmurowe API Gizwits: pompy cyrkulacyjne EcoDrift i SmartDrift, pompy DC Runner obiegowe i do odpieniacza, pompy dozujące Reefdoser EVO 1, EVO 3 i EVO 5.</td>
    <td>ha-reef-card</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/ha-vson-component/main/icon.png" width="64" alt="ha-vson-component" /></td>
    <td>🐟<br /><a href="https://github.com/Elwinmage/ha-vson-component"><b>ha-vson-component</b></a></td>
    <td>Automatyczne karmniki VSON przez chmurowe API VSON: karmnik WP8621 (karmienie, bateria, alert niskiego poziomu karmy) i generyczne wykrywanie dowolnego innego urządzenia VSON. WP8621 może też działać w pełni lokalnie na ESPHome.</td>
    <td>ha-reef-card</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/ha-reef-maintenance-component/main/icon.png" width="64" alt="ha-reef-maintenance-component" /></td>
    <td>🐙<br /><a href="https://github.com/Elwinmage/ha-reef-maintenance-component"><b>ha-reef-maintenance-component</b></a></td>
    <td>Śledzenie czyszczenia i zużycia sprzętu, do którego Home Assistant nie ma dostępu: pompy cyrkulacyjne, pompy obiegowe, odpieniacze, reaktory, wszystko co obsługujesz ręcznie.</td>
    <td>ha-reef-card</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/ha-reef-card/main/icon.png" width="64" alt="ha-reef-card" /></td>
    <td>🪸<br /><a href="https://github.com/Elwinmage/ha-reef-card"><b>ha-reef-card</b></a></td>
    <td>Interaktywny widok graficzny każdego urządzenia na pulpicie i jedyny sposób edycji zaawansowanych harmonogramów. Odczytuje trzy integracje przez wspólny kontrakt <code>reef_role</code>, bez konfiguracji po stronie karty. Rysuje też przepływy energii z reefbeatEnergyBackup. Jej karta akwarium ożywia Twój zbiornik dzięki ha-reeftank-component.</td>
    <td>wszystkie cztery integracje oraz ha-reeftank-component dla akwarium</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/ha-reeftank-component/main/icon.png" width="64" alt="ha-reeftank-component" /></td>
    <td>🐟<br /><a href="https://github.com/Elwinmage/ha-reeftank-component"><b>ha-reeftank-component</b></a></td>
    <td>Żywy obraz Twojego zbiornika na pulpicie: Twoje zdjęcie, oświetlone prawdziwymi lampami, z animowanymi rybami i koralowcami oraz Twoimi urządzeniami i encjami. Przechowuje akwaria i ich obsadę, rejestruje karmienia.</td>
    <td>ha-reef-card</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/reeftank-catalog/main/icon.png" width="64" alt="reeftank-catalog" /></td>
    <td>🐡<br /><a href="https://github.com/Elwinmage/reeftank-catalog"><b>reeftank-catalog</b></a></td>
    <td>Ryby, koralowce i tekstury karty akwarium, pobierane i aktualizowane przez ha-reeftank-component.</td>
    <td>ha-reeftank-component</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/reef-colorimeter/main/icon.png" width="64" alt="reef-colorimeter" /></td>
    <td>🧪<br /><a href="https://github.com/Elwinmage/reef-colorimeter"><b>reef-colorimeter</b></a></td>
    <td>🚧 <b>W trakcie tworzenia.</b> Komora wydrukowana w 3D i kamera ESP32-S3, które zamiast oka odczytują kolorymetryczne testy wody (azotany, azotyny, jod…), samodzielnie lub z Home Assistant. Wartości zapisywane w ha-reeftank-component, z trendem i dawką, którą proponuje z nich ReefDose, Reefdoser EVO lub pompa Chihiros w dozowaniu wspomaganym, stosowaną po twoim „tak”.</td>
    <td>ha-reeftank-component, oraz ha-reefbeat-component lub ha-aquamedic-component do dozowania wspomaganego (Red Sea, Aqua Medic)</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/reef-co2-scrubber/main/icon.png" width="64" alt="reef-co2-scrubber" /></td>
    <td>🫧<br /><a href="https://github.com/Elwinmage/reef-co2-scrubber"><b>reef-co2-scrubber</b></a></td>
    <td>🚧 <b>W trakcie tworzenia.</b> Wydrukowany w 3D pochłaniacz CO₂ z recyrkulacją (wapno sodowane): powietrze z kubka odpieniacza wraca przez wapno sodowane, zamiast trafiać do pokoju. Z łapaczem wody i nadzorem w Home Assistant: zużycie wapna sodowanego widziane przez kamerę, przepływ powietrza i poziom łapacza, własna karta Lovelace i blueprint trzech alertów.</td>
    <td>samodzielnie: karta Lovelace i blueprint są w zestawie</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/ha-reef-blueprints/main/icon.png" width="64" alt="ha-reef-blueprints" /></td>
    <td>🐬<br /><a href="https://github.com/Elwinmage/ha-reef-blueprints"><b>ha-reef-blueprints</b></a></td>
    <td>Blueprinty automatyzacji wspólne dla całego ekosystemu: zaległe konserwacje znajdowane przez kontrakt <code>reef_role</code>, urządzenia, które przestały odpowiadać, okresowy test grzałek i nadzór przekaźników. Osiem języków.</td>
    <td>wszystkie cztery integracje</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/reefbeatEnergyBackup/main/icon.png" width="64" alt="reefbeatEnergyBackup" /></td>
    <td>⚡<br /><a href="https://github.com/Elwinmage/reefbeatEnergyBackup"><b>reefbeatEnergyBackup</b></a></td>
    <td>Zasilanie awaryjne na wypadek przerw w zasilaniu. Pakiet 24V LiFePO₄ sterowany przez Raspberry Pi, ze stopniowym obniżaniem prędkości pomp zależnie od stanu naładowania.</td>
    <td>samodzielnie lub razem z ha-reefbeat-component i ha-reef-card</td>
  </tr>
</table>

Wszystkie są udokumentowane razem na [stronie projektu ReefTech](https://elwinmage.github.io/reeftank/).

<!-- ecosystem:end -->

## Obsługiwane urządzenia

Twoje urządzenie nie jest obsługiwane? Skontaktuj się ze mną.

> ✅ Obsługiwane &nbsp;|&nbsp; 🧪 Niesprawdzone (może działać) &nbsp;|&nbsp; ❌ Jeszcze nie obsługiwane

| Urządzenie | | Nazwa wewnętrzna | Klucz produktu | Status |
|---|---|---|---|---|
| Aqua Medic EcoDrift / SmartDrift x.1 / x.3 | <img width="368" height="1024" alt="image" src="https://github.com/user-attachments/assets/3cc74acc-aab7-4bbf-a386-51155cf11943" /> | `Current_Pump` | `63632f4902094055ab3fd994c0d612fa` | ✅ |
| Aqua Medic DC Runner x.1 / x.2 / x.3 (pompa powrotna) | <img width="368" height="441" alt="image" src="https://github.com/user-attachments/assets/99d5e986-a100-41b9-94dd-30b38d9b3661" /> | `DC_Runner` | `8879684725d14066922374e50889f893` | 🧪 |
| Aqua Medic DC Runner (pompa odpieniacza) | <img alt="odpieniacza" src="../img/skimmer.png" width="200" /> | `DC_Runner` | `00276aa006684c05805c297f60058c3d` | ✅ |
| Aqua Medic Reefdoser EVO 5 (5-kanałowa pompa dozująca) | <img alt="Reefdoser EVO 5" src="https://raw.githubusercontent.com/Elwinmage/ha-aquamedic-component/main/doc/img/reefdoser_evo5.png" width="200" /> | `Reef_Doser5` | `0c50e51476964bc18bf8efd9a7b5fc87` | ✅ |
| Aqua Medic Reefdoser EVO 3 (3-kanałowa pompa dozująca) | <img alt="Reefdoser EVO 3" src="https://raw.githubusercontent.com/Elwinmage/ha-aquamedic-component/main/doc/img/reefdoser_evo3.png" width="200" /> | `Reef_Doser3` | `87c15434fa4b4f18a83e79e8890f2843` | ✅ |
| Aqua Medic Reefdoser EVO 1 (1-kanałowa pompa dozująca) | <img alt="Reefdoser EVO 1" src="https://raw.githubusercontent.com/Elwinmage/ha-reef-card/main/src/img/aquamedic/am-reefdoser-evo1.png" width="110" /> | – | – | 🧪 |

Wszystkie te urządzenia korzystają z platformy IoT Gizwits (ten sam backend co oficjalna aplikacja Aqua Medic). Obsługa dodatkowych urządzeń może zostać dodana w przyszłych wersjach.

---

## Instalacja

### Przez Marketplace

Integracja jest w katalogu. Po prostu wyszukaj **Aqua Medic** w *Ustawienia > Marketplace* i zainstaluj ją.

> [!NOTE]
> Od Home Assistant 2026.11 HACS jest częścią Home Assistant pod nazwą **Marketplace** (*Ustawienia > Marketplace*): nie trzeba niczego instalować, a istniejąca instalacja HACS jest migrowana automatycznie. W starszym Home Assistant te same kroki działają w HACS.

Lub użyj przycisku instalacji bezpośredniej:

[![Open your Home Assistant instance and open a repository inside the Home Assistant Community Store.](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=Elwinmage&repository=ha-aquamedic-component&category=integration)

Z HACS w starszym Home Assistant uruchom następnie Home Assistant ponownie.

---

## Encje

### EcoDrift / SmartDrift

#### Przełączniki

| Encja | Opis |
|---|---|
| **Zasilanie** | Główny włącznik/wyłącznik |
| **Typ fali** | Tryb impulsu (wył.) / Tryb pływów (wł.) |
| **Tryb karmienia** | Aktywuje przerwę karmienia |
| **Timer** | Włącza tryb programowy |
| **Tryb sterowania 0-10V** | Po włączeniu dezaktywuje suwak przepływu |

#### Listy wyboru

| Encja | Opcje |
|---|---|
| **Tryb fali** | Klasyczna fala · Fala sinusoidalna · Losowa fala · Stały przepływ |
| **Sprzężenie** | Niezależny · Master · Slave |

#### Liczby

| Encja | Zakres | Opis |
|---|---|---|
| **Przepływ** | 30–100 % | Przepływ silnika (wyłączony w trybie 0-10V oraz gdy program czasowy jest aktywny: pompa nadpisuje wtedy przepływ według bieżącego przedziału) |
| **Częstotliwość** | 0–100 % | Częstotliwość fal |
| **Czas karmienia** | 1–60 min | Czas trwania przerwy karmienia |

#### Czujniki binarne (diagnostyka)

| Encja | Opis |
|---|---|
| **Błąd nadprądu** | Nadprąd / zwarcie silnika |
| **Błąd nadnapięcia** | Nadnapięcie silnika |
| **Błąd przegrzania** | Temperatura silnika zbyt wysoka |
| **Błąd podnapięcia** | Podnapięcie silnika |
| **Błąd zablokowanego wirnika** | Silnik zablokowany / zakleszczony |
| **Błąd biegu jałowego** | Pompa pracuje na sucho |
| **Błąd komunikacji UART** | Błąd komunikacji moduł ↔ płyta główna |

#### Przycisk (diagnostyka)

| Encja | Opis |
|---|---|
| **Odśwież** | Wymusza natychmiastowe odświeżenie |

### DC Runner (pompa powrotna)

> 🧪 Wsparcie jest zaimplementowane, ale **jeszcze nie przetestowane na prawdziwym sprzęcie**. Opinie mile widziane.

#### Przełączniki

| Encja | Opis |
|---|---|
| **Zasilanie** | Główny włącznik/wyłącznik |
| **Tryb karmienia** | Wstrzymuje przepływ na 10 minut |
| **Tryb sterowania 0-10V** | Po włączeniu dezaktywuje suwak prędkości (pompa sterowana zewnętrznym sygnałem 0-10V) |

#### Liczby

| Encja | Zakres | Opis |
|---|---|---|
| **Przepływ** | 30–100 % | Prędkość pompy (minimum 30 % — poniżej silnik może się zatrzymać) |

### DC Skimmer (pompa odpieniacza DC Runner)

> ✅ Na podstawie rzeczywistego zrzutu datapointów urządzenia.

#### Przełączniki

| Encja | Opis |
|---|---|
| **Zasilanie** | Główny włącznik/wyłącznik |
| **Tryb karmienia** | Aktywuje przerwę karmienia |
| **Timer** | Włącza program harmonogramu |
| **Tryb sterowania 0-10V** | Po włączeniu dezaktywuje suwak prędkości (pompa sterowana zewnętrznym sygnałem 0-10V) |

#### Listy wyboru

| Encja | Opcje |
|---|---|
| **Tryb harmonogramu** | Stop · Automatyczny · Karmienie |

#### Liczby

| Encja | Zakres | Opis |
|---|---|---|
| **Prędkość silnika** | 30–100 % | Prędkość pompy (minimum 30 % — poniżej silnik może się zatrzymać; wyłączone w trybie 0-10V) |
| **Czas karmienia** | 1–60 min | Czas trwania przerwy karmienia |
| **Prędkość harmonogramu** | 0–100 % | Prędkość używana przez program harmonogramu |
| **Czas karmienia harmonogramu** | 1–60 min | Czas karmienia używany przez program harmonogramu |

#### Czujniki binarne (diagnostyka)

| Encja | Opis |
|---|---|
| **Błąd nadprądu** | Nadprąd / zwarcie silnika |
| **Błąd nadnapięcia** | Nadnapięcie silnika |
| **Błąd przegrzania** | Temperatura silnika zbyt wysoka |
| **Błąd podnapięcia** | Podnapięcie silnika |
| **Błąd zablokowanego wirnika** | Silnik zablokowany / zakleszczony |
| **Błąd biegu jałowego** | Pompa pracuje na sucho |
| **Błąd komunikacji UART** | Błąd komunikacji moduł ↔ płyta główna |

#### Przycisk (diagnostyka)

| Encja | Opis |
|---|---|
| **Odśwież** | Wymusza natychmiastowe odświeżenie |

> **O sterowaniu 0-10V:** każdy kontroler DC Runner ma fizyczne wejście 0-10V do zewnętrznego sterownika akwariowego (Apex, GHL, …). To port sprzętowy, a nie wartość w chmurze, więc nie pojawia się jako atrybut urządzenia — przełącznik *Tryb sterowania 0-10V* to lokalna flaga Home Assistant, która dezaktywuje suwak prędkości, gdy pompa jest sterowana zewnętrznie. Zgodnie z instrukcją Aqua Medic, w trybie 0-10V pompa musi pracować z mocą **≥ 60 %**.

---

## Program przedziałów czasowych

Każda pompa z harmonogramem (EcoDrift / SmartDrift i seria DC Runner) przechowuje program do **48 przedziałów**. Pompa wykonuje go, gdy jej przełącznik **Timer** jest włączony.

#### Sensor

| Encja | Opis |
|---|---|
| **Schedule** | Liczba zaprogramowanych przedziałów. Sam program znajduje się w atrybucie `schedule`. |

Każdy wpis `schedule` opisuje jeden przedział, a czasy to minuty od północy:

```yaml
- slot: 0
  start: 480        # 08:00
  end: 720          # 12:00
  mode: auto        # DC Runner series: stop · auto · feeding
  value: 60         # speed in %, or pause in minutes when feeding
```

Przedział SmartDrift używa trybów fali (`stop`, `classic_wave`, `sine_wave`, `random_wave`, `constant_flow`, `feeding`) i zawiera też `frequency` (%) oraz `tide` (`true` dla pływu, `false` dla pulsu).

#### Usługa `aquamedic.set_schedule`

Zastępuje cały program jednej lub kilku pomp. Wskaż sensor **Schedule** (`entity_id`) lub urządzenie (`device_id`).

```yaml
action: aquamedic.set_schedule
data:
  entity_id: sensor.skimmer_schedule
  slots:
    - { start: "08:00", end: "12:00", mode: auto, value: 60 }
    - { start: "12:00", end: "12:15", mode: feeding, value: 10 }
    - { start: "22:00", end: "23:59", mode: stop }
```

- `start` / `end` przyjmują `"HH:MM"` lub minuty od północy; przedziały są zapisywane chronologicznie, a każdy nieużywany jest czyszczony, więc pusta lista kasuje program.
- Przedziały nie mogą się nakładać ani przechodzić przez północ (zapisz okno nocne jako dwa przedziały).
- W serii DC Runner działający przedział musi mieć **30 % lub więcej**, jak suwak prędkości.
- Do chmury wysyłane są tylko przedziały, które faktycznie się zmieniają.

> Punkty danych przedziałów są opisane w schemacie urządzenia, ale ich działanie sprawdzono tylko na lokalnym symulatorze: sprawdź pierwszy zapisany program w aplikacji Aqua Medic.

---

## Reefdoser EVO 5 (pompa dozująca)

> ✅ Dodane na podstawie listy datapointów i odczytu stanu zgłoszonych przez użytkownika prawdziwego urządzenia (region chmury EU). Encje i program dozowania wynikają z tego zapisu – prosimy o zgłaszanie odmiennego zachowania Twojej pompy. EVO 3 (3 kanały) została potwierdzona jako działająca przez użytkownika: udostępnia tylko kanały 1–3.

#### Encje

| Encja | Opis |
|---|---|
| **Zasilanie** | Główny włącznik (wyłączenie zatrzymuje całe dozowanie) |
| **Dozowanie kanał 1–5** | Ręczne uruchomienie kanału |
| **Harmonogram kanał 1–5** | Włącza lub wyłącza program dozowania kanału (konfiguracja) |
| **Kalibracja** / **Kanał kalibracji** / **Ilość kalibracji** | Tryb kalibracji, kalibrowany kanał (1–5) i ilość (10–100) (konfiguracja) |
| **Interwał kanał 1–5** | Dni pomijane między dwoma dniami dozowania (0–30): `0` dozuje codziennie, `1` co drugi dzień (konfiguracja) |
| **Program dozowania kanał 1–5** | Czujnik: objętość dozowana dziennie, w ml. Program znajduje się w atrybucie `schedule` |
| **Czas kalibracji** | Czas kalibracji zgłaszany przez pompę, w sekundach (diagnostyka) |
| **Obwód otwarty** / **Błąd komunikacji UART** | Alarmy (diagnostyka) |
| **Odśwież** | Wymusza natychmiastowe odświeżenie |
| **Suplement kanału 1–5** | Suplement głowicy, wybrany z katalogu suplementów (`none`: pusta głowica). Atrybut `supplement` opisuje go dla karty |
| **Pojemność butelki kanału 1–5** / **Pozostały suplement kanału 1–5** | Pojemność pełnej butelki i pozostała objętość, w ml. Pozostała objętość maleje z dawkami programu; ustawić ponownie po napełnieniu |
| **Monitorowanie zapasu kanału 1–5** | Śledzi zapas głowicy (poziom, pozostałe dni, alert) (konfiguracja) |
| **Alert zapasu** | Liczba pozostałych dni, poniżej której głowica ostrzega (konfiguracja) |
| **Pozostałe dni** / **Dozowano dziś** / **Dawki dziś kanału 1–5** | Dni, na które wystarczy butelka (atrybut `low`: poniżej alertu), objętość i liczba dawek programu, które już dziś minęły |
| **Katalog suplementów** / **Automatyczna aktualizacja** | Wersja katalogu suplementów ([reeftech-catalog](https://github.com/Elwinmage/reeftech-catalog)) i jego automatyczna aktualizacja (na koncie z pompą dozującą) |

> Pompa nie wie, co dozuje, i nie liczy dawek: suplement, butelkę i zapas prowadzi integracja, która co minutę odejmuje od każdej butelki to, co przewidział program (pompa i program kanału włączone). Przy interwale planowana objętość jest rozkładana na wszystkie dni. To wyświetla [ha-reef-card](https://github.com/Elwinmage/ha-reef-card) w widoku Reefdoser, jak dla ReefDose.

#### Program dozowania

Każdy kanał przechowuje do **24 dawek**: pompa dozuje podaną ilość raz dziennie o podanej godzinie, dopóki przełącznik harmonogramu kanału jest włączony. Każdy wpis `schedule` to jedna dawka; czas w minutach od północy, ilość w pełnych ml:

```yaml
- slot: 0
  time: 915        # 15:15
  amount_ml: 2
```

#### Usługa `aquamedic.set_doser_schedule`

Zastępuje całą tabelę dawek jednego lub kilku kanałów. Wskaż czujnik **Program dozowania** kanału (`entity_id`).

```yaml
action: aquamedic.set_doser_schedule
data:
  entity_id: sensor.reefdoser_kanal_1_program_dozowania
  doses:
    - { time: "08:00", amount_ml: 2 }
    - { time: "20:00", amount_ml: 2 }
```

- `time` przyjmuje `"HH:MM"` lub minuty od północy; dawki są zapisywane chronologicznie, a nieużywane miejsca czyszczone, więc pusta lista kasuje program.
- Dwie dawki nie mogą przypadać na tę samą minutę, a ilość to liczba całkowita ml (1–65535).
- Nic nie jest wysyłane, jeśli pompa ma już żądaną tabelę.

> Pompa odpowiada też w sieci lokalnej (zob. **Dostęp przez sieć lokalną** poniżej): EVO 3 i EVO 5 są odczytywane i sterowane lokalnie (zasilanie, ręczne uruchomienie, interwał i program dozowania każdego kanału). Polecenia te sprawdzono tylko na prawdziwej EVO 3.


#### Dozowanie wspomagane

Tak jak głowica ReefDose z [ha-reefbeat-component](https://github.com/Elwinmage/ha-reefbeat-component), każdy kanał może proponować swoją dawkę dzienną na podstawie wyników testów. Ustaw regulację dawki na *Dozowanie wspomagane*, wybierz parametr i jego cel, podaj moc suplementu (o ile 1 mL podnosi w 100 L) i objętość wody (albo pozwól jej przyjść z akwarium ReefTank, w którym umieszczono pompę). Po każdym teście zapisz wynik (lub `aquamedic.record_measurement`): integracja szacuje zużycie z objętości dozowanych przez tabele i proponuje dawkę, której zastosowanie skaluje tabelę dawek w tych samych godzinach, w pełnych mL. W granicach 2 % obecnej dawki obecna dawka zostaje potwierdzona. Testy zapisane w ReefTank od razu trafiają do kanału; `aquamedic.update_measurement` i `aquamedic.delete_measurement` poprawiają lub usuwają wynik.

ReefTank może też zapytać kanały, co wynika z testu, który zapisuje (`reeftank.water_test` wywołane z odpowiedzią albo `reeftank.dose_advice`): każdy kanał regulowany na tę chemię odpowiada swoją aktualną dawką i tą, którą proponuje — albo że aktualna dawka jest potwierdzona, albo że test trzeba powtórzyć — a `reeftank.dose_apply` zapisuje zaakceptowaną propozycję w pompie, dokładnie tak jak **Zastosuj proponowaną dawkę**. W ten sposób urządzenie zapisujące testy ([Reef Colorimeter](https://github.com/Elwinmage/reef-colorimeter)) pokazuje nową dawkę i pozwala ją od razu zaakceptować; odrzucona propozycja pozostaje tutaj w oczekiwaniu. Propozycja, która nie jest już tą oczekującą (nowszy test, inna dawka ustawiona w międzyczasie), jest odrzucana. ReefTank liczy jod i żelazo w ppb, regulacja w ppm (mg/L): ich wyniki są przeliczane przy odbiorze, a w drugą stronę przy korekcie z kanału (wcześniej były czytane bez zmian: 60 ppb jodu docierało jako 60 mg/L).

---

## Z ha-reef-card

[ha-reef-card](https://github.com/Elwinmage/ha-reef-card) pokazuje każdą pompę na pulpicie: jej prędkość na obrazie, zgłaszane usterki, poruszaną wodę oraz program przedziałów czasowych, edytowany z karty (usługą `aquamedic.set_schedule`). DC Runner jest pokazywana jako pompa powrotna albo pompa odpieniacza, zgodnie z rolą zadeklarowaną w integracji. Zobacz [stronę Aqua Medic](https://github.com/Elwinmage/ha-reef-card/blob/main/doc/pl/aquamedic.pl.md#aqua-medic) karty.

<!-- maintenance-section:start -->

## Konserwacja

Integracja śledzi zadania czyszczenia i zużycia każdej pompy. Każde zadanie ma trzy encje: **przycisk** do odnotowania wykonania, **suwak** do zmiany interwału oraz **przełącznik** do wyciszenia jego powiadomień. Nic nie trafia do chmury — stan jest zapisywany lokalnie, dla każdego wpisu konfiguracji.

Pompa obiegowa DC Runner i pompa odpieniacza mają to samo oprogramowanie i ten sam product key Gizwits, więc API ich nie rozróżnia. Zadeklaruj to raz w selektorze **Rola pompy** — lista zadań się dostosuje (integracja przeładuje się, aby to zastosować). Dopóki rola to *Nieokreślona*, DC Runner nie ma żadnego zadania. EcoDrift / SmartDrift nigdy o to nie pytają.

| Pompa | Zadanie | Domyślnie | Zakres |
|---|---|---|---|
| EcoDrift / SmartDrift | Wyczyść wirnik i kosz filtra | 2 | 1–3 |
| EcoDrift / SmartDrift | Odkamień pompę | 6 | 3–9 |
| EcoDrift / SmartDrift | Wymień wirnik i łożyska | 18 | 12–24 |
| DC Runner (obieg) | Wyczyść kosz ssawny | 6 w | 3–9 w |
| DC Runner (obieg) | Wyczyść wirnik i komorę pompy | 4 | 2–6 |
| DC Runner (obieg) | Wymień wirnik i łożyska | 18 | 12–24 |
| DC Runner (odpieniacz) | Wyczyść kubek odpieniacza | 2 w | 1–4 w |
| DC Runner (odpieniacz) | Wyczyść venturi i wężyk powietrza | 4 w | 2–8 w |
| DC Runner (odpieniacz) | Wyczyść wirnik igiełkowy | 2 | 1–4 |
| DC Runner (odpieniacz) | Odkamień korpus odpieniacza | 6 | 3–12 |
| DC Runner (odpieniacz) | Wymień wirnik igiełkowy i łożyska | 18 | 12–24 |

> Wartości w miesiącach, chyba że z `w` (tygodnie). Aqua Medic nie podaje żadnych liczb: te wartości pochodzą z praktyki akwarystyki rafowej i można je zmienić dla każdej pompy.

### Powiadomienia

Integracja celowo nigdy sama nie wysyła powiadomień. Robi to blueprint **Aqua Medic watch**, który obejmuje też usterki sprzętu i pompy offline. Integracja instaluje go przy starcie Home Assistant, w jego języku, w `blueprints/automation/aquamedic/`, i utrzymuje aktualnym (zmieniona przez Ciebie kopia pozostaje nietknięta). Aby zaimportować go samodzielnie, użyj przycisku poniżej:

[![Open your Home Assistant instance and show the blueprint import dialog with a specific blueprint pre-filled.](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2FElwinmage%2Fha-aquamedic-component%2Fblob%2Fmain%2Fblueprints%2Fautomation%2Faquamedic_alerts.en.yaml)

Dostępna jest wersja francuska: [`aquamedic_alerts.fr.yaml`](https://github.com/Elwinmage/ha-aquamedic-component/blob/main/blueprints/automation/aquamedic_alerts.fr.yaml).

Zadania pojawiają się również w widoku konserwacji [ha-reef-card](https://github.com/Elwinmage/ha-reef-card), obok zadań Red Sea: obie integracje publikują ten sam kontrakt encji `reef_role`.

<!-- maintenance-section:end -->

## Konfiguracja

Przejdź do **Ustawienia → Urządzenia i usługi → Dodaj integrację → Aqua Medic**.

Następnie wybierz **Przez moje konto Aqua Medic** (pola poniżej) albo **Tylko sieć lokalna, bez konta** (zob. **Tylko sieć lokalna** niżej).

| Pole | Opis |
|---|---|
| **E-mail** | Adres e-mail konta Aqua Medic |
| **Hasło** | Hasło konta Aqua Medic |
| **Serwer Gizwits** | Serwer regionalny — **Europa** dla użytkowników UE |
| **Interwał odświeżania** | Częstotliwość odpytywania (5–300 s, domyślnie 30 s) |

Właściwy serwer jest automatycznie wybierany na podstawie języka Home Assistant.

Po konfiguracji interwał można zmienić w **Ustawienia → Urządzenia i usługi → Aqua Medic → Konfiguruj**.

### Dostęp przez sieć lokalną (opcjonalnie)

Pompy odpowiadają także w Twojej sieci lokalnej. Po podaniu ich adresu odczyty i najważniejsze polecenia trafiają bezpośrednio do pompy, a nie przez chmurę: szybciej, i działa nadal, gdy chmura jest wolna lub niedostępna. Konto Aqua Medic nadal jest potrzebne: wyświetla listę pomp i służy jako zapas. Aby całkowicie obejść się bez konta, zob. **Tylko sieć lokalna** poniżej.

1. Nadaj każdej pompie stały adres (rezerwacja DHCP w routerze).
2. Przejdź do **Ustawienia → Urządzenia i usługi → Aqua Medic → Konfiguruj** i w polu **Adresy pomp w sieci lokalnej** wpisz adres IP każdej pompy, oddzielone przecinkami.

- Polecenia wysyłane lokalnie w EcoDrift / SmartDrift: zasilanie, puls i pływ, karmienie, włączenie/wyłączenie programu, tryb fali, powiązanie, przepływ, częstotliwość i czas karmienia.
- Polecenia wysyłane lokalnie w DC Runner (pompa powrotna i pompa odpieniacza): zasilanie i prędkość.
- Polecenia wysyłane lokalnie w Reefdoser EVO 3 i EVO 5: zasilanie oraz ręczne uruchomienie, interwał i program dozowania każdego kanału.
- Cała reszta nadal idzie przez chmurę: przedziały czasowe, pozostałe polecenia DC Runner, kalibracja i przełączniki harmonogramu Reefdoser. Wartości te są mimo to odczytywane lokalnie.
- Pompa, która nie odpowiada lokalnie, jest znów odczytywana przez chmurę, a integracja wraca do sieci lokalnej, gdy tylko odpowie.
- Pompa odczytywana lokalnie jest pokazywana jako online, nawet gdy chmura podaje, że jest offline.
- Przetestowano na SmartDrift 11.1. Polecenia DC Runner 2.3 i Reefdoser EVO 3 to te, które projekt [Aqua-Medic-Local](https://github.com/helmarw/Aqua-Medic-Local) sprawdził na prawdziwych pompach. EVO 5 otrzymuje polecenia EVO 3, niesprawdzone na prawdziwej EVO 5: zapis, którego pompa nie potwierdzi, jest wysyłany ponownie przez chmurę.

### Tylko sieć lokalna (bez konta)

Pompę można też skonfigurować bez żadnego konta Aqua Medic — na przykład taką, której nie da się dodać do aplikacji. Home Assistant rozmawia z nią wtedy wyłącznie w Twojej sieci: nic nie przechodzi przez chmurę.

1. Nadaj każdej pompie stały adres (rezerwacja DHCP w routerze).
2. Dodaj integrację, wybierz **Tylko sieć lokalna, bez konta** i podaj adres każdej pompy, oddzielone przecinkami.

- Pompy, które można tak skonfigurować: EcoDrift / SmartDrift, DC Runner (pompa powrotna i pompa odpieniacza), Reefdoser EVO 3 i EVO 5. Opis ich datapointów jest dostarczany z integracją.
- Wszystkie polecenia trafiają do pompy, także te, które lista powyżej zostawia chmurze (przedziały czasowe, kalibracja…) i których nie sprawdzono na prawdziwych pompach. Polecenie, którego pompa nie potwierdzi, jest zgłaszane jako błąd.
- Pompa przedstawia się przez wykrywanie Gizwits (UDP 12414) albo, gdy ono nie odpowiada, przez informacje o module (TCP 12416). Otrzymuje nazwę modelu i końcówkę adresu MAC (swój adres, gdy wykrywanie nie odpowiada): zmień jej nazwę w Home Assistant.
- Pompa, która nie odpowiada, jest pokazywana jako niedostępna i wraca sama.
- Aby dodać, usunąć lub przenieść pompę, użyj **⋮ → Skonfiguruj ponownie** na wpisie; w **Konfiguruj** jest interwał odświeżania.
- Nie konfiguruj w ten sposób pompy, która przychodzi już z Twoim kontem: podaj raczej jej adres w opcjach wpisu konta (zob. wyżej). Wpis z kontem i wpis lokalny mogą istnieć obok siebie dla różnych pomp.

---

## Rozwój

### Lokalny symulator

Symulator Gizwits (`scripts/gizwits_simulator.py`) pozwala testować integrację bez prawdziwego sprzętu i dostępu do chmury: odgrywa API chmury oraz, na życzenie, pompy w sieci lokalnej. Konfiguruje się go w `scripts/gizwits_sim_config.json`:

| Klucz | Opis |
|---|---|
| `username` / `password` | Dane logowania, których ma użyć integracja |
| `virtual_ip` | IP, na którym nasłuchuje symulator (`127.0.0.1` pomija wirtualne IP) |
| `interface` | Interfejs sieciowy dla wirtualnego IP (opcjonalny; jeśli pominięty, interfejs trasy domyślnej jest wykrywany automatycznie, z `eth0` jako rezerwą; można nadpisać przez `-i/--interface`) |
| `port` | Port (domyślnie `8080`) |
| `devices` | Lista `{ "type": ..., "count": N }`; typy: `smartdrift`, `dc_runner` (dawny, przypuszczalny wariant), `dc_runner_return` (pompa powrotna serii DC Runner), `dc_skimmer` (pompa odpieniacza serii DC Runner — to samo oprogramowanie co `dc_runner_return`), `reefdoser` (pompa dozująca Reefdoser EVO 5), `reefdoser3` (Reefdoser EVO 3, prawdziwy product key i prawdziwe datapointy), `reefdoser1` (Reefdoser EVO 1, **przypuszczalny** wariant 1-kanałowy z wymyślonym product key, do sprawdzania wykrywania liczby kanałów). Poza `dc_runner` serwowane dokumenty datapointów pochodzą z prawdziwych pomp (`scripts/devices_datapoints/`) |
| `lan_ips` | Opcjonalne, we wpisie `devices`: jeden adres na urządzenie wpisu, po kolei. Urządzenie odpowiada wtedy także w sieci lokalnej jak prawdziwa pompa (UDP 12414, TCP 12416). Każdy adres jest dodawany do interfejsu i usuwany przy zamknięciu: wybierz wolne adresy (adresy z `127.0.0.0/8` nie wymagają konfiguracji). Z `"lan_udp": false` obok urządzenia wpisu ignorują wykrywanie i przedstawiają się tylko przez informacje o module |

Uruchomienie: `sudo python3 scripts/gizwits_simulator.py` (root wymagany do dodania wirtualnego IP).

Aby wypróbować same pompy dozujące, `python3 scripts/gizwits_simulator.py -c scripts/gizwits_sim_config_evo.json` uruchamia Reefdoser EVO 5, EVO 3 i EVO 1 (EVO 3 także w sieci lokalnej, pod `127.0.0.13`), bez roota, bo używa tylko adresów pętli zwrotnej. Każdy kanał ma inny program demonstracyjny (kilka dawek dziennie, wyłączony program, interwał), zegar pompy podąża za czasem, a wyłączenie kalibracji podaje, jak długo trwała (`time1`).

Aby przetestować tryb lokalny, wpisz adresy z `lan_ips` w polu **Adresy pomp w sieci lokalnej** (opcje integracji) albo, bez żadnego konta, dodaj integrację przez **Tylko sieć lokalna, bez konta** (plik-flaga symulatora nie jest do tego potrzebny). Obie strony mają wspólny stan: zmiana wykonana przez chmurę jest widoczna lokalnie i odwrotnie. Dawny `dc_runner` nie ma strony lokalnej.

Aby region **Symulator** pojawił się w kreatorze konfiguracji, utwórz lokalny plik-flagę (ignorowany przez git, nigdy go nie commituj):

```bash
cp custom_components/aquamedic/simulator_enabled.example custom_components/aquamedic/.simulator_enabled
```

Uruchom ponownie Home Assistant, dodaj integrację i wybierz *Symulator*; zostaniesz poproszony o adres URL symulatora (domyślnie `http://localhost:8080`) i dane logowania.

---

## Licencja

MIT – zobacz [LICENSE](../../LICENSE).

