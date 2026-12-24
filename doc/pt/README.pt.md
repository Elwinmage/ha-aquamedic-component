# Aquamedic 🌊
> Parte do **[Ecossistema ReefTech Project](https://elwinmage.github.io/reeftank/pt.html)**
>
> <a href="https://elwinmage.github.io/elwintech/pt/"><img src="https://raw.githubusercontent.com/Elwinmage/elwintech/main/assets/icones/ha-house-view-component.webp" height="24" align="absmiddle" alt="ElwinTech" /></a> O ReefTech é o polo de aquário do [**ElwinTech**](https://elwinmage.github.io/elwintech/pt/) — toda a casa no Home Assistant, com a sua vista 3D animada.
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

Controle suas bombas Aqua Medic a partir do Home Assistant através da API cloud Gizwits.

---

<!-- generated:demo-videos:start -->

## 🎬 Vídeos de demonstração

<table>
<tr>
<td><a href="https://www.youtube.com/watch?v=9Gh4YE6Ck9g"><img src="https://img.youtube.com/vi/9Gh4YE6Ck9g/0.jpg" alt="Demo Aqua Medic" width="300"/></a><br/><em>Demo Aqua Medic</em></td>
<td><a href="https://www.youtube.com/watch?v=NVk8CmkF0Xc"><img src="https://img.youtube.com/vi/NVk8CmkF0Xc/0.jpg" alt="Demo Reefdoser EVO" width="300"/></a><br/><em>Demo Reefdoser EVO</em></td>
</tr>
</table>

<!-- generated:demo-videos:end -->

<!-- ecosystem:start -->

## Projetos relacionados

Os projetos ReefTech encaixam-se entre si: as integrações trazem o seu equipamento para o Home Assistant, o cartão mostra-o e comanda-o, e o backup mantém-no a funcionar durante um corte. Cada um funciona também sozinho.

<p align="center"><a href="https://elwinmage.github.io/reeftank/"><img src="https://raw.githubusercontent.com/Elwinmage/reeftank/main/assets/flower/ecosystem-flower.png" width="480" alt="ReefTech project ecosystem" /></a></p>

<table>
  <tr>
    <th width="100px"></th>
    <th>Projeto</th>
    <th>Função</th>
    <th>Funciona com</th>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/ha-reefbeat-component/main/icon.png" width="64" alt="ha-reefbeat-component" /></td>
    <td>🐠<br /><a href="https://github.com/Elwinmage/ha-reefbeat-component"><b>ha-reefbeat-component</b></a></td>
    <td>Aparelhos Red Sea ReefBeat, comandados localmente sem cloud: ReefATO+, ReefControl, ReefControl-Power, ReefDose, ReefLed, ReefMat, ReefRun e ReefWave.<br />blueprint de alertas para modos anómalos, calibrações e bateria fraca. <a href="https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https://raw.githubusercontent.com/Elwinmage/ha-reefbeat-component/refs/heads/main/blueprints/automation/redsea_alerts.en.yaml"><img src="https://my.home-assistant.io/badges/blueprint_import.svg" alt="Open your Home Assistant instance and show the blueprint import dialog with a specific blueprint pre-filled." /></a></td>
    <td>ha-reef-card</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/ha-aquamedic-component/main/icon.png" width="64" alt="ha-aquamedic-component" /></td>
    <td>🌊<br /><b>ha-aquamedic-component</b><br /><i>(este repositório)</i></td>
    <td>Bombas Aqua Medic através da API cloud Gizwits: bombas de circulação EcoDrift e SmartDrift, bombas DC Runner de retorno e do escumador, bombas doseadoras Reefdoser EVO 1, EVO 3 e EVO 5.</td>
    <td>ha-reef-card</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/ha-vson-component/main/icon.png" width="64" alt="ha-vson-component" /></td>
    <td>🐟<br /><a href="https://github.com/Elwinmage/ha-vson-component"><b>ha-vson-component</b></a></td>
    <td>Alimentadores automáticos VSON através da API cloud VSON: o alimentador WP8621 (alimentar, bateria, aviso de pouca comida) e deteção genérica de qualquer outro dispositivo VSON. O WP8621 também pode funcionar totalmente local com ESPHome.</td>
    <td>ha-reef-card</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/ha-reef-maintenance-component/main/icon.png" width="64" alt="ha-reef-maintenance-component" /></td>
    <td>🐙<br /><a href="https://github.com/Elwinmage/ha-reef-maintenance-component"><b>ha-reef-maintenance-component</b></a></td>
    <td>Acompanhamento da limpeza e do desgaste do equipamento que o Home Assistant não consegue interrogar: bombas de circulação, bombas de retorno, escumadores, reatores, tudo o que trata à mão.</td>
    <td>ha-reef-card</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/ha-reef-card/main/icon.png" width="64" alt="ha-reef-card" /></td>
    <td>🪸<br /><a href="https://github.com/Elwinmage/ha-reef-card"><b>ha-reef-card</b></a></td>
    <td>Vista gráfica interativa de cada aparelho no seu painel, e a única forma de editar os programas avançados. Lê as três integrações através do contrato <code>reef_role</code> comum, sem configuração do lado do cartão. Desenha também os fluxos de energia do reefbeatEnergyBackup. O seu cartão de aquário dá vida ao seu aquário com o ha-reeftank-component.</td>
    <td>as quatro integrações, e o ha-reeftank-component para o aquário</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/ha-reeftank-component/main/icon.png" width="64" alt="ha-reeftank-component" /></td>
    <td>🐟<br /><a href="https://github.com/Elwinmage/ha-reeftank-component"><b>ha-reeftank-component</b></a></td>
    <td>Uma imagem viva do seu aquário no painel: a sua foto, iluminada pelas suas lâmpadas reais, com peixes e corais animados, e os seus dispositivos e entidades. Guarda os aquários e a sua fauna, regista as alimentações.</td>
    <td>ha-reef-card</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/reeftank-catalog/main/icon.png" width="64" alt="reeftank-catalog" /></td>
    <td>🐡<br /><a href="https://github.com/Elwinmage/reeftank-catalog"><b>reeftank-catalog</b></a></td>
    <td>Peixes, corais e texturas do cartão de aquário, transferidos e mantidos atualizados pelo ha-reeftank-component.</td>
    <td>ha-reeftank-component</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/reef-colorimeter/main/icon.png" width="64" alt="reef-colorimeter" /></td>
    <td>🧪<br /><a href="https://github.com/Elwinmage/reef-colorimeter"><b>reef-colorimeter</b></a></td>
    <td>🚧 <b>Em desenvolvimento.</b> Uma câmara impressa em 3D e uma câmara ESP32-S3 que leem no lugar do olho os testes colorimétricos da água (nitrato, nitrito, iodo…), sozinhas ou a partir do Home Assistant. Valores registados no ha-reeftank-component, com a sua tendência e a dose que uma ReefDose, um Reefdoser EVO ou uma bomba Chihiros em doseamento assistido propõe a partir deles, aplicada depois do seu sim.</td>
    <td>ha-reeftank-component, e ha-reefbeat-component ou ha-aquamedic-component para o doseamento assistido (Red Sea, Aqua Medic)</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/reef-co2-scrubber/main/icon.png" width="64" alt="reef-co2-scrubber" /></td>
    <td>🫧<br /><a href="https://github.com/Elwinmage/reef-co2-scrubber"><b>reef-co2-scrubber</b></a></td>
    <td>🚧 <b>Em desenvolvimento.</b> Um depurador de CO₂ com recirculação (cal sodada) impresso em 3D: o ar do copo do escumador volta a passar pela cal sodada em vez de sair para a divisão. Com o seu coletor de água e o seu acompanhamento no Home Assistant: consumo da cal sodada visto por uma câmara, fluxo de ar e nível do coletor, o seu próprio cartão Lovelace e um blueprint para os três alertas.</td>
    <td>sozinho: o cartão Lovelace e o blueprint vêm incluídos</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/ha-reef-blueprints/main/icon.png" width="64" alt="ha-reef-blueprints" /></td>
    <td>🐬<br /><a href="https://github.com/Elwinmage/ha-reef-blueprints"><b>ha-reef-blueprints</b></a></td>
    <td>Blueprints de automação comuns a todo o ecossistema: manutenções em atraso encontradas pelo contrato <code>reef_role</code>, aparelhos que ficaram inacessíveis, um teste periódico dos aquecedores e uma vigilância dos relés. Oito idiomas.</td>
    <td>as quatro integrações</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/reefbeatEnergyBackup/main/icon.png" width="64" alt="reefbeatEnergyBackup" /></td>
    <td>⚡<br /><a href="https://github.com/Elwinmage/reefbeatEnergyBackup"><b>reefbeatEnergyBackup</b></a></td>
    <td>Backup por bateria em caso de corte. Um pack 24V LiFePO₄ comandado por um Raspberry Pi, com degradação progressiva da velocidade das bombas conforme o estado de carga.</td>
    <td>sozinho, ou a par do ha-reefbeat-component e do ha-reef-card</td>
  </tr>
</table>

Estão todos documentados em conjunto na [página do projeto ReefTech](https://elwinmage.github.io/reeftank/).

<!-- ecosystem:end -->

## Dispositivos suportados

O seu dispositivo não é suportado? Entre em contato comigo.

> ✅ Suportado &nbsp;|&nbsp; 🧪 Não testado (pode funcionar) &nbsp;|&nbsp; ❌ Ainda não suportado

| Dispositivo | | Nome interno | Chave do produto | Estado |
|---|---|---|---|---|
| Aqua Medic EcoDrift / SmartDrift x.1 / x.3 | <img width="368" height="1024" alt="image" src="https://github.com/user-attachments/assets/3cc74acc-aab7-4bbf-a386-51155cf11943" /> | `Current_Pump` | `63632f4902094055ab3fd994c0d612fa` | ✅ |
| Aqua Medic DC Runner x.1 / x.2 / x.3 (bomba de retorno) | <img width="368" height="441" alt="image" src="https://github.com/user-attachments/assets/99d5e986-a100-41b9-94dd-30b38d9b3661" /> | `DC_Runner` | `8879684725d14066922374e50889f893` | 🧪 |
| Aqua Medic DC Runner (bomba de escumador) | <img alt="escumador" src="../img/skimmer.png" width="200" /> | `DC_Runner` | `00276aa006684c05805c297f60058c3d` | ✅ |
| Aqua Medic Reefdoser EVO 5 (bomba dosadora de 5 canais) | <img alt="Reefdoser EVO 5" src="https://raw.githubusercontent.com/Elwinmage/ha-aquamedic-component/main/doc/img/reefdoser_evo5.png" width="200" /> | `Reef_Doser5` | `0c50e51476964bc18bf8efd9a7b5fc87` | ✅ |
| Aqua Medic Reefdoser EVO 3 (bomba dosadora de 3 canais) | <img alt="Reefdoser EVO 3" src="https://raw.githubusercontent.com/Elwinmage/ha-aquamedic-component/main/doc/img/reefdoser_evo3.png" width="200" /> | `Reef_Doser3` | `87c15434fa4b4f18a83e79e8890f2843` | ✅ |
| Aqua Medic Reefdoser EVO 1 (bomba dosadora de 1 canal) | <img alt="Reefdoser EVO 1" src="https://raw.githubusercontent.com/Elwinmage/ha-reef-card/main/src/img/aquamedic/am-reefdoser-evo1.png" width="110" /> | – | – | 🧪 |

Todos estes dispositivos utilizam a plataforma IoT Gizwits (o mesmo backend que a aplicação oficial Aqua Medic). O suporte a dispositivos adicionais podrá ser adicionado em versões futuras.

---

## Instalação

### Pelo Marketplace

A integração está no catálogo. Basta pesquisar **Aqua Medic** em *Definições > Marketplace* e instalá-la.

> [!NOTE]
> Desde o Home Assistant 2026.11, o HACS faz parte do Home Assistant com o nome **Marketplace** (*Definições > Marketplace*): não há nada a instalar, e uma instalação HACS existente é migrada automaticamente. Num Home Assistant mais antigo, os mesmos passos funcionam no HACS.

Ou use o botão de instalação direta:

[![Open your Home Assistant instance and open a repository inside the Home Assistant Community Store.](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=Elwinmage&repository=ha-aquamedic-component&category=integration)

Com o HACS num Home Assistant mais antigo, reinicie depois o Home Assistant.

---

## Entidades

### EcoDrift / SmartDrift

#### Interruptores

| Entidade | Descrição |
|---|---|
| **Alimentação** | Ligar/desligar principal |
| **Tipo de onda** | Modo impulso (desligado) / Modo maré (ligado) |
| **Modo alimentação** | Ativa a pausa de alimentação |
| **Temporizador** | Ativa o modo de programa |
| **Modo controlo 0-10V** | Quando ativo, desativa o controlo de caudal |

#### Seletores

| Entidade | Opções |
|---|---|
| **Modo de onda** | Onda clássica · Onda sinusoidal · Onda aleatória · Fluxo constante |
| **Ligação** | Independente · Mestre · Escravo |

#### Números

| Entidade | Intervalo | Descrição |
|---|---|---|
| **Caudal** | 30–100 % | Caudal do motor (desativado no modo 0-10V, e enquanto o programa estiver ativo: a bomba reescreve então o caudal segundo o período em curso) |
| **Frequência** | 0–100 % | Frequência das ondas |
| **Duração da alimentação** | 1–60 min | Duração da pausa de alimentação |

#### Sensores binários (diagnóstico)

| Entidade | Descrição |
|---|---|
| **Falha de sobrecorrente** | Sobrecorrente / curto-circuito do motor |
| **Falha de sobretensão** | Sobretensão do motor |
| **Falha de sobretemperatura** | Temperatura do motor demasiado alta |
| **Falha de subtensão** | Subtensão do motor |
| **Falha de rotor bloqueado** | Motor encravado / bloqueado |
| **Falha sem carga** | Bomba a funcionar em seco |
| **Falha de comunicação UART** | Erro de comunicação módulo ↔ placa principal |

#### Botão (diagnóstico)

| Entidade | Descrição |
|---|---|
| **Atualizar** | Força uma atualização imediata |

### DC Runner (bomba de retorno)

> 🧪 O suporte está implementado mas **ainda não testado em hardware real**. Feedback bem-vindo.

#### Interruptores

| Entidade | Descrição |
|---|---|
| **Alimentação** | Ligar/desligar principal |
| **Modo alimentação** | Pausa o caudal durante 10 minutos |
| **Modo controlo 0-10V** | Quando ativo, desativa o controlo de velocidade (bomba controlada por sinal externo 0-10V) |

#### Números

| Entidade | Intervalo | Descrição |
|---|---|---|
| **Caudal** | 30–100 % | Velocidade da bomba (mínimo 30 % — abaixo disso o motor pode bloquear) |

### DC Skimmer (bomba de escumador DC Runner)

> ✅ Baseado numa captura real dos datapoints do dispositivo.

#### Interruptores

| Entidade | Descrição |
|---|---|
| **Alimentação** | Ligar/desligar principal |
| **Modo alimentação** | Ativa a pausa de alimentação |
| **Temporizador** | Ativa o programa horário |
| **Modo controlo 0-10V** | Quando ativo, desativa o controlo de velocidade (bomba controlada por sinal externo 0-10V) |

#### Seletores

| Entidade | Opções |
|---|---|
| **Modo programado** | Parar · Automático · Alimentação |

#### Números

| Entidade | Intervalo | Descrição |
|---|---|---|
| **Velocidade do motor** | 30–100 % | Velocidade da bomba (mínimo 30 % — abaixo disso o motor pode bloquear; desativado no modo 0-10V) |
| **Duração da alimentação** | 1–60 min | Duração da pausa de alimentação |
| **Velocidade programada** | 0–100 % | Velocidade usada pelo programa horário |
| **Duração da alimentação programada** | 1–60 min | Duração de alimentação usada pelo programa horário |

#### Sensores binários (diagnóstico)

| Entidade | Descrição |
|---|---|
| **Falha de sobrecorrente** | Sobrecorrente / curto-circuito do motor |
| **Falha de sobretensão** | Sobretensão do motor |
| **Falha de sobretemperatura** | Temperatura do motor demasiado alta |
| **Falha de subtensão** | Subtensão do motor |
| **Falha de rotor bloqueado** | Motor encravado / bloqueado |
| **Falha sem carga** | Bomba a funcionar em seco |
| **Falha de comunicação UART** | Erro de comunicação módulo ↔ placa principal |

#### Botão (diagnóstico)

| Entidade | Descrição |
|---|---|
| **Atualizar** | Força uma atualização imediata |

> **Sobre o controlo 0-10V:** cada controlador DC Runner tem uma entrada física 0-10V para um controlador de aquário externo (Apex, GHL, …). É uma porta de hardware, não um valor na nuvem, pelo que não aparece como atributo do dispositivo — o interruptor *Modo controlo 0-10V* é um sinalizador local do Home Assistant que desativa o controlo de velocidade enquanto a bomba é controlada externamente. De acordo com o manual da Aqua Medic, no modo 0-10V a bomba deve funcionar a **≥ 60 %**.

---

## Programa por períodos

Cada bomba com programador (EcoDrift / SmartDrift e a série DC Runner) guarda um programa de até **48 períodos**. A bomba segue-o enquanto o seu interruptor **Timer** estiver ligado.

#### Sensor

| Entidade | Descrição |
|---|---|
| **Schedule** | Número de períodos programados. O programa em si está no atributo `schedule`. |

Cada entrada de `schedule` descreve um período, com as horas em minutos desde a meia-noite:

```yaml
- slot: 0
  start: 480        # 08:00
  end: 720          # 12:00
  mode: auto        # DC Runner series: stop · auto · feeding
  value: 60         # speed in %, or pause in minutes when feeding
```

Um período SmartDrift usa os modos de onda (`stop`, `classic_wave`, `sine_wave`, `random_wave`, `constant_flow`, `feeding`) e inclui também `frequency` (%) e `tide` (`true` para maré, `false` para pulso).

#### Serviço `aquamedic.set_schedule`

Substitui todo o programa de uma ou várias bombas. Aponte para o sensor **Schedule** (`entity_id`) ou para o dispositivo (`device_id`).

```yaml
action: aquamedic.set_schedule
data:
  entity_id: sensor.skimmer_schedule
  slots:
    - { start: "08:00", end: "12:00", mode: auto, value: 60 }
    - { start: "12:00", end: "12:15", mode: feeding, value: 10 }
    - { start: "22:00", end: "23:59", mode: stop }
```

- `start` / `end` aceitam `"HH:MM"` ou minutos desde a meia-noite; os períodos são guardados por ordem cronológica e cada período sem uso é limpo, por isso uma lista vazia apaga o programa.
- Os períodos não podem sobrepor-se nem atravessar a meia-noite (escreva uma janela noturna como dois períodos).
- Na série DC Runner, um período em funcionamento tem de estar a **30 % ou mais**, como o controlo de velocidade.
- Só os períodos que mudam realmente são enviados para a cloud.

> Os pontos de dados dos períodos estão documentados no esquema do dispositivo, mas o seu comportamento só pôde ser validado com o simulador local: verifique o primeiro programa que escrever na app Aqua Medic.

---

## Reefdoser EVO 5 (bomba dosadora)

> ✅ Adicionada a partir da lista de datapoints e de uma leitura de estado enviadas por um utilizador de um equipamento real (região cloud EU). As entidades e o programa de dosagem seguem essa captura: reporte qualquer comportamento diferente na sua bomba. A EVO 3 (3 canais) foi confirmada como funcional por um utilizador: expõe apenas os canais 1 a 3.

#### Entidades

| Entidade | Descrição |
|---|---|
| **Alimentação** | Ligar/desligar geral (desligado pára toda a dosagem) |
| **Dosagem canal 1–5** | Execução manual de um canal |
| **Programação canal 1–5** | Ativa ou desativa o programa de dosagem de um canal (configuração) |
| **Calibração** / **Canal de calibração** / **Quantidade de calibração** | Modo de calibração, canal calibrado (1–5) e quantidade (10–100) (configuração) |
| **Intervalo canal 1–5** | Dias saltados entre dois dias de dosagem (0–30): `0` doseia todos os dias, `1` dia sim, dia não (configuração) |
| **Programa de dosagem canal 1–5** | Sensor: volume dosado por dia, em ml. O programa está no atributo `schedule` |
| **Tempo de calibração** | Tempo de calibração indicado pela bomba, em segundos (diagnóstico) |
| **Circuito aberto** / **Falha de comunicação UART** | Alertas (diagnóstico) |
| **Atualizar** | Força uma atualização imediata |
| **Suplemento canal 1–5** | Suplemento da cabeça, escolhido no catálogo de suplementos (`none`: cabeça vazia). O atributo `supplement` descreve-o para o cartão |
| **Tamanho do frasco canal 1–5** / **Suplemento restante canal 1–5** | Tamanho de um frasco cheio e volume restante, em ml. O volume restante desce com as doses do programa; definir de novo ao encher o frasco |
| **Monitorização do stock canal 1–5** | Segue o stock da cabeça (nível, dias restantes, alerta) (configuração) |
| **Alerta de stock** | Dias de suplemento restantes abaixo dos quais uma cabeça avisa (configuração) |
| **Dias restantes** / **Dosado hoje** / **Doses hoje canal 1–5** | Dias que o frasco ainda dura (atributo `low`: abaixo do alerta), volume e número de doses do programa já passadas hoje |
| **Catálogo de suplementos** / **Atualização automática** | Versão do catálogo de suplementos ([reeftech-catalog](https://github.com/Elwinmage/reeftech-catalog)) e a sua atualização automática (na conta com uma bomba doseadora) |

> A bomba não sabe o que dosa nem conta doses: suplemento, frasco e stock são mantidos pela integração, que retira a cada minuto de cada frasco o que o programa previu (bomba e programa do canal ligados). Com um intervalo, o volume previsto é repartido por todos os dias. É o que o [ha-reef-card](https://github.com/Elwinmage/ha-reef-card) mostra na vista Reefdoser, como para uma ReefDose.

#### Programa de dosagem

Cada canal guarda até **24 doses**: a bomba dosa a quantidade indicada uma vez por dia à hora indicada enquanto o interruptor de programação do canal estiver ligado. Cada entrada de `schedule` é uma dose; a hora em minutos desde a meia-noite e a quantidade em ml inteiros:

```yaml
- slot: 0
  time: 915        # 15:15
  amount_ml: 2
```

#### Serviço `aquamedic.set_doser_schedule`

Substitui toda a tabela de doses de um ou mais canais. Aponte para o sensor **Programa de dosagem** do canal (`entity_id`).

```yaml
action: aquamedic.set_doser_schedule
data:
  entity_id: sensor.reefdoser_canal_1_programa_de_dosagem
  doses:
    - { time: "08:00", amount_ml: 2 }
    - { time: "20:00", amount_ml: 2 }
```

- `time` aceita `"HH:MM"` ou minutos desde a meia-noite; as doses são guardadas por ordem cronológica e as posições não usadas apagadas, pelo que uma lista vazia apaga o programa.
- Duas doses não podem coincidir no mesmo minuto e a quantidade é um número inteiro de ml (1–65535).
- Nada é enviado se a bomba já contiver a tabela pedida.

> A bomba também responde na rede local (ver **Acesso pela rede local** mais abaixo): a EVO 3 e a EVO 5 são lidas e comandadas localmente (ligar/desligar, execução manual, intervalo e programa de dosagem de cada canal). Estes comandos só foram verificados numa EVO 3 real.


#### Dosagem assistida

Como uma cabeça ReefDose do [ha-reefbeat-component](https://github.com/Elwinmage/ha-reefbeat-component), cada canal pode propor a sua dose diária a partir dos seus resultados de teste. Coloque a regulação de dose em *Dosagem assistida*, escolha o parâmetro e o seu alvo, indique a potência do suplemento (o que 1 mL sobe em 100 L) e o volume de água (ou deixe-o vir do aquário ReefTank onde a bomba está colocada). Após cada teste, registe-o (ou `aquamedic.record_measurement`): a integração estima o consumo a partir dos volumes dosados pelas tabelas e propõe uma dose, que ao ser aplicada reescala a tabela de doses às mesmas horas, em mL inteiros. A menos de 2 % da dose atual, a dose atual é confirmada. Os testes registados no ReefTank chegam logo ao canal; `aquamedic.update_measurement` e `aquamedic.delete_measurement` corrigem ou removem um resultado.

O ReefTank também pode perguntar aos canais o que implica um teste que regista (`reeftank.water_test` chamado com resposta, ou `reeftank.dose_advice`): cada canal regulado nessa química responde com a sua dose atual e a que propõe — ou que a dose atual está confirmada, ou que o teste deve ser repetido — e `reeftank.dose_apply` escreve na bomba uma proposta aceite, exatamente como **Aplicar dose proposta**. É assim que um aparelho que regista os testes (o [Reef Colorimeter](https://github.com/Elwinmage/reef-colorimeter)) mostra a nova dose e permite aceitá-la no momento; recusada, a proposta fica pendente aqui. Uma proposta que já não é a pendente (teste mais recente, outra dose definida entretanto) é recusada. O ReefTank conta o iodo e o ferro em ppb, a regulação em ppm (mg/L): os seus resultados são convertidos à entrada, e no sentido inverso quando corrigidos a partir do canal (antes eram lidos tal como estavam: 60 ppb de iodo chegavam como 60 mg/L).

---

## Com ha-reef-card

O [ha-reef-card](https://github.com/Elwinmage/ha-reef-card) mostra cada bomba no seu painel: a sua velocidade sobre a imagem, as falhas que assinala, a água que movimenta e o seu programa por intervalos, editado a partir do cartão (através de `aquamedic.set_schedule`). Uma DC Runner é mostrada como bomba de retorno ou como bomba do escumador, consoante a função declarada na integração. Veja a [página Aqua Medic](https://github.com/Elwinmage/ha-reef-card/blob/main/doc/pt/aquamedic.pt.md#aqua-medic) do cartão.

<!-- maintenance-section:start -->

## Manutenção

A integração acompanha as tarefas de limpeza e desgaste de cada bomba. Cada tarefa tem três entidades: um **botão** para registar que está feita, um **cursor** para ajustar o intervalo e um **interruptor** para silenciar os seus alertas. Nada é enviado para a nuvem — o estado é guardado localmente, por entrada de configuração.

A bomba de retorno DC Runner e a bomba do escumador partilham o mesmo firmware e a mesma product key Gizwits, por isso a API não as distingue. Declare-o uma vez no seletor **Função da bomba**: a lista de tarefas acompanha (a integração recarrega para o aplicar). Enquanto a função for *Não definido*, uma DC Runner não tem qualquer tarefa. As EcoDrift / SmartDrift nunca perguntam.

| Bomba | Tarefa | Predefinição | Intervalo |
|---|---|---|---|
| EcoDrift / SmartDrift | Limpar o rotor e o cesto de filtragem | 2 | 1–3 |
| EcoDrift / SmartDrift | Descalcificar a bomba | 6 | 3–9 |
| EcoDrift / SmartDrift | Substituir o rotor e os rolamentos | 18 | 12–24 |
| DC Runner (retorno) | Limpar o cesto de aspiração | 6 w | 3–9 w |
| DC Runner (retorno) | Limpar o rotor e a câmara da bomba | 4 | 2–6 |
| DC Runner (retorno) | Substituir o rotor e os rolamentos | 18 | 12–24 |
| DC Runner (escumador) | Limpar o copo coletor | 2 w | 1–4 w |
| DC Runner (escumador) | Limpar o venturi e o tubo de ar | 4 w | 2–8 w |
| DC Runner (escumador) | Limpar o rotor de agulhas | 2 | 1–4 |
| DC Runner (escumador) | Descalcificar o corpo do escumador | 6 | 3–12 |
| DC Runner (escumador) | Substituir o rotor de agulhas e os rolamentos | 18 | 12–24 |

> Valores em meses, exceto se seguidos de `w` (semanas). A Aqua Medic não publica qualquer intervalo numérico: estes valores vêm da prática em aquário de recife e são ajustáveis bomba a bomba.

### Notificações

A integração nunca notifica por si só, de propósito. Fá-lo o blueprint **Aqua Medic watch**, que cobre também as falhas de hardware e as bombas offline. A integração instala-o no arranque do Home Assistant, no seu idioma, em `blueprints/automation/aquamedic/`, e mantém-no atualizado (uma cópia que modifique não é tocada). Para o importar você mesmo, use o botão abaixo:

[![Open your Home Assistant instance and show the blueprint import dialog with a specific blueprint pre-filled.](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2FElwinmage%2Fha-aquamedic-component%2Fblob%2Fmain%2Fblueprints%2Fautomation%2Faquamedic_alerts.en.yaml)

Está disponível uma versão francesa: [`aquamedic_alerts.fr.yaml`](https://github.com/Elwinmage/ha-aquamedic-component/blob/main/blueprints/automation/aquamedic_alerts.fr.yaml).

As tarefas aparecem também na vista de manutenção do [ha-reef-card](https://github.com/Elwinmage/ha-reef-card), ao lado das do Red Sea: ambas as integrações publicam o mesmo contrato de entidades `reef_role`.

<!-- maintenance-section:end -->

## Configuração

Ir a **Definições → Dispositivos e serviços → Adicionar integração → Aqua Medic**.

Escolha depois **Com a minha conta Aqua Medic** (os campos abaixo) ou **Apenas rede local, sem conta** (ver **Apenas rede local** mais abaixo).

| Campo | Descrição |
|---|---|
| **E-mail** | Endereço de e-mail da conta Aqua Medic |
| **Palavra-passe** | Palavra-passe da conta Aqua Medic |
| **Servidor Gizwits** | Servidor regional — **Europa** para utilizadores da UE |
| **Intervalo de atualização** | Frequência de polling (5–300 s, predefinição 30 s) |

O servidor correto é pré-selecionado automaticamente com base no idioma do Home Assistant.

Após a configuração, o intervalo pode ser alterado em **Definições → Dispositivos e serviços → Aqua Medic → Configurar**.

### Acesso pela rede local (opcional)

As bombas também respondem na sua rede local. Depois de indicar o endereço, as leituras e os comandos principais vão diretamente à bomba em vez de passarem pela nuvem: mais rápido, e continua a funcionar quando a nuvem está lenta ou em baixo. A conta Aqua Medic continua a ser necessária: lista as suas bombas e serve de alternativa. Para dispensar por completo a conta, ver **Apenas rede local** mais abaixo.

1. Atribua a cada bomba um endereço fixo (uma reserva DHCP no router).
2. Vá a **Definições → Dispositivos e serviços → Aqua Medic → Configurar** e preencha **Endereços das bombas na rede local** com o endereço IP de cada bomba, separados por vírgulas.

- Comandos enviados localmente nas EcoDrift / SmartDrift: ligar, pulso e maré, alimentação, programa ligado/desligado, modo de onda, ligação, caudal, frequência e duração da alimentação.
- Comandos enviados localmente nas DC Runner (bomba de retorno e bomba do escumador): ligar/desligar e velocidade.
- Comandos enviados localmente nas Reefdoser EVO 3 e EVO 5: ligar/desligar e ainda a execução manual, o intervalo e o programa de dosagem de cada canal.
- Tudo o resto continua a passar pela nuvem: períodos, os outros comandos das DC Runner, a calibração e os interruptores de programação das Reefdoser. Estes valores são lidos localmente mesmo assim.
- Uma bomba que não responde localmente volta a ser lida pela nuvem, e a integração regressa à rede local assim que ela responder.
- Uma bomba lida localmente é mostrada online mesmo que a nuvem a dê como offline.
- Testado numa SmartDrift 11.1. Os comandos da DC Runner 2.3 e da Reefdoser EVO 3 são os que o projeto [Aqua-Medic-Local](https://github.com/helmarw/Aqua-Medic-Local) verificou em bombas reais. A EVO 5 recebe os comandos da EVO 3, não verificados numa EVO 5 real: uma escrita que a bomba não confirma é reenviada pela nuvem.

### Apenas rede local (sem conta)

Uma bomba também pode ser configurada sem qualquer conta Aqua Medic — por exemplo, uma que não se consegue adicionar à aplicação. O Home Assistant fala então com ela apenas na sua rede: nada passa pela nuvem.

1. Atribua a cada bomba um endereço fixo (uma reserva DHCP no router).
2. Adicione a integração, escolha **Apenas rede local, sem conta** e indique o endereço de cada bomba, separados por vírgulas.

- Bombas que podem ser configuradas assim: EcoDrift / SmartDrift, DC Runner (bomba de retorno e bomba do escumador), Reefdoser EVO 3 e EVO 5. A descrição dos seus datapoints vem com a integração.
- Todos os comandos são enviados à bomba, incluindo os que a lista acima deixa à nuvem (períodos, calibração…), que não foram verificados em bombas reais. Um comando que a bomba não confirma é assinalado como erro.
- Uma bomba diz o que é através da descoberta Gizwits (UDP 12414) ou, na falta dela, através da sua informação de módulo (TCP 12416). Recebe o nome do modelo seguido do fim do seu endereço MAC (do seu endereço se a descoberta não responder): mude-lhe o nome no Home Assistant.
- Uma bomba que não responde é mostrada como indisponível e volta por si.
- Para adicionar, remover ou mudar uma bomba, use **⋮ → Reconfigurar** na entrada; **Configurar** contém o intervalo de atualização.
- Não configure assim uma bomba que já vem com a sua conta: indique antes o seu endereço nas opções da entrada da conta (ver acima). Uma entrada com conta e uma entrada local podem coexistir para bombas diferentes.

---

## Desenvolvimento

### Simulador local

Um simulador Gizwits (`scripts/gizwits_simulator.py`) permite testar a integração sem hardware real nem acesso à nuvem: simula a API da nuvem e, a pedido, as bombas na rede local. Configura-se através de `scripts/gizwits_sim_config.json`:

| Chave | Descrição |
|---|---|
| `username` / `password` | Credenciais que a integração deve usar |
| `virtual_ip` | IP onde o simulador escuta (`127.0.0.1` ignora o IP virtual) |
| `interface` | Interface de rede para o IP virtual (opcional; se omitido, a interface da rota predefinida é detetada automaticamente, com `eth0` como recurso; substituível com `-i/--interface`) |
| `port` | Porta (predefinição `8080`) |
| `devices` | Lista de `{ "type": ..., "count": N }`; tipos: `smartdrift`, `dc_runner` (antiga variante suposta), `dc_runner_return` (bomba de retorno da série DC Runner), `dc_skimmer` (bomba do escumador da série DC Runner — mesmo firmware que `dc_runner_return`), `reefdoser` (bomba doseadora Reefdoser EVO 5), `reefdoser3` (Reefdoser EVO 3, product key e datapoints reais), `reefdoser1` (Reefdoser EVO 1, variante **suposta** de 1 canal com uma product key inventada, para testar a deteção do número de canais). Exceto para `dc_runner`, os documentos de datapoints servidos são os das bombas reais (`scripts/devices_datapoints/`) |
| `lan_ips` | Opcional, numa entrada de `devices`: um endereço por dispositivo da entrada, por ordem. O dispositivo passa então a responder também na rede local como uma bomba real (UDP 12414, TCP 12416). Cada endereço é adicionado à interface e removido ao sair: escolha endereços livres (os de `127.0.0.0/8` não precisam de configuração). Com `"lan_udp": false` ao lado, os dispositivos da entrada ignoram a descoberta e só dizem o que são através da sua informação de módulo |

Execução: `sudo python3 scripts/gizwits_simulator.py` (root necessário para adicionar o IP virtual).

Para testar só as bombas doseadoras, `python3 scripts/gizwits_simulator.py -c scripts/gizwits_sim_config_evo.json` arranca uma Reefdoser EVO 5, uma EVO 3 e uma EVO 1 (a EVO 3 também na rede local, em `127.0.0.13`), sem root porque só usa endereços de loopback. Cada canal tem um programa de demonstração diferente (várias doses por dia, um programa desligado, um intervalo), o relógio da bomba segue a hora, e desligar a calibração indica quanto tempo funcionou (`time1`).

Para testar o modo local, indique os endereços de `lan_ips` em **Endereços das bombas na rede local** (opções da integração) ou, sem qualquer conta, adicione a integração com **Apenas rede local, sem conta** (o ficheiro-sinalizador do simulador não é necessário para isso). Os dois lados partilham o mesmo estado: uma alteração feita pela nuvem vê-se localmente, e vice-versa. O antigo `dc_runner` não tem lado local.

Para que a região **Simulador** apareça no fluxo de configuração, crie o ficheiro de sinalização local (ignorado pelo git, nunca o submeta):

```bash
cp custom_components/aquamedic/simulator_enabled.example custom_components/aquamedic/.simulator_enabled
```

Reinicie o Home Assistant, adicione a integração e selecione *Simulador*; ser-lhe-á pedido o URL do simulador (predefinição `http://localhost:8080`) e as credenciais.

---

## Licença

MIT – ver [LICENSE](../../LICENSE).

