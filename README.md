<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/profile_header_dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/profile_header_light.svg">
  <img alt="Oktafian Bayu Prakosa Engineering Workspace Header" src="assets/profile_header_light.svg" width="880">
</picture>

# Oktafian Bayu Prakosa, S.T.

**Electrical, Automation & Industrial Software Engineer (OT-IT)**

**[Portfolio (oktafianbp.github.io)](https://oktafianbp.github.io/)** · **[Master CV (EN PDF)](https://oktafianbp.github.io/assets/docs/CV_Oktafian_Bayu_Prakosa_Master_EN.pdf)** · **[Master CV (ID PDF)](https://oktafianbp.github.io/assets/docs/CV_Oktafian_Bayu_Prakosa_Master_ID.pdf)** · **[Case Studies](https://oktafianbp.github.io/projects/)** · **[9 Colab Labs (+2 WASM)](https://oktafianbp.github.io/labs/)** · **[LinkedIn](https://linkedin.com/in/oktafianbp)** · **[ETS TOEFL 590 PDF](https://oktafianbp.github.io/assets/docs/TOEFL_ITP_590_Silver_Certificate_Public.pdf)**

[![Profile CI](https://github.com/oktafianbp/oktafianbp/actions/workflows/verify-profile.yml/badge.svg)](https://github.com/oktafianbp/oktafianbp/actions/workflows/verify-profile.yml) [![Portfolio CI](https://github.com/oktafianbp/oktafianbp.github.io/actions/workflows/ci-verify.yml/badge.svg)](https://github.com/oktafianbp/oktafianbp.github.io/actions/workflows/ci-verify.yml)

B.Eng. in Electrical Engineering from Universitas Islam Indonesia (IABEE Cert. 00083.A Washington Accord Full Signatory; BAN-PT & LAM Teknik Unggul, GPA 3.20 / 4.00, 144 SKS), SMK Telkom Malang TKJ (Akreditasi A, 89.94/100, UKK Network Technician PT BEON x MikroTik [SRK/479]), and ETS TOEFL ITP 590 Silver [Listening 63/68 C1, Cert. No. 1507638]. Builds industrial motor protection panels, 20 kV utility reliability analyses, Siemens S7-1200 / TwinCAT 3 PLC logic, embedded IIoT hardware, and tested Laravel 11 web applications. *(GitLab mirror: [gitlab.com/oktafianbp](https://gitlab.com/oktafianbp)).*

---

## Core Industrial Projects (4 Flagship Systems)

| # | Project & Case Study | Domain & Core Stack | Verified Outcome & Scope | CI |
| :-: | :--- | :--- | :--- | :---: |
| 01 | [`industrial-3phase-motor-protection-scada`](https://github.com/oktafianbp/industrial-3phase-motor-protection-scada) · [Case Study](https://oktafianbp.github.io/projects/motor-scada/) · [SCADA Room](https://oktafianbp.github.io/scada/) | 15 kW 380 VAC Motor Protection, Schneider PM2230 (Modbus RS-485), 3-Wire PT100, Fuji SC-N2 `40 A AC-3`, ESP32 Dual-Core FreeRTOS (PT Industri Kereta Api (Persero)) | **Bench / CI:** Core 0 HMI `10 ms` tick, Core 1 `500 ms` poll, `25.64 A` baseline / `>= 29.49 A` trip, `7.0 s` bench debounce + NVS latch (`180 A` DOL **Simulation**) | [![CI](https://github.com/oktafianbp/industrial-3phase-motor-protection-scada/actions/workflows/ci.yml/badge.svg)](https://github.com/oktafianbp/industrial-3phase-motor-protection-scada/actions/workflows/ci.yml) |
| 02 | [`enterprise-manufacturing-cost-governance`](https://github.com/oktafianbp/enterprise-manufacturing-cost-governance) · [Case Study](https://oktafianbp.github.io/projects/enterprise-cost-governance/) · [Lab 04](https://oktafianbp.github.io/labs/04-cost-governance-var-sha256/) | Manufacturing Cost Governance & Pricing Platform (Laravel 11 / PHP 8.3 / MySQL 8.0 / OWASP Top 10; anonymized public samples, PT Industri Kereta Api (Persero)) | **Team / Private CI:** **394 automated tests (`> 6,255` assertions, 100% pass)**, `-85%` ETag 304 savings, HTTP 409/422 locks & SHA-256 audit chain | [![CI](https://github.com/oktafianbp/enterprise-manufacturing-cost-governance/actions/workflows/ci.yml/badge.svg)](https://github.com/oktafianbp/enterprise-manufacturing-cost-governance/actions/workflows/ci.yml) |
| 03 | [`power-grid-pdkb-and-solar-pv-engineering`](https://github.com/oktafianbp/power-grid-pdkb-and-solar-pv-engineering) · [Case Study](https://oktafianbp.github.io/projects/pln-20kv-pdkb/) · [Digital Twin](https://oktafianbp.github.io/twin/) | PT PLN (Persero) 20 kV Distribution Operations & Live-Line PDKB Reliability Analysis (`IEEE 1366`) | **Field / CI:** 5 complete baseline months (`Jan + Mar-Jun`): **`-53.4%` SAIDI**, **`-68.4%` SAIFI**, **`0` HSE/K3 incidents** during PEPARNAS XVII standby | [![CI](https://github.com/oktafianbp/power-grid-pdkb-and-solar-pv-engineering/actions/workflows/ci.yml/badge.svg)](https://github.com/oktafianbp/power-grid-pdkb-and-solar-pv-engineering/actions/workflows/ci.yml) |
| 04 | [`siemens-s7-1200-plc-automation-suite`](https://github.com/oktafianbp/siemens-s7-1200-plc-automation-suite) · [Case Study](https://oktafianbp.github.io/projects/s7-1200-plc-suite/) · [PLC Studio](https://oktafianbp.github.io/plc-studio/) | Siemens SIMATIC S7-1200 (`CPU 1214`, TIA Portal LAD/FBD/SCL) & Beckhoff TwinCAT 3 | **Offline PLC / Simulation:** Bottling interlocks (`5.0 s` dwell, `< 63.0 °C` heater, NC E-Stop, [Video](https://youtu.be/XCzKxR5flfQ)) + `10,000`-scan Python fuzzer (`0` violations) | [![CI](https://github.com/oktafianbp/siemens-s7-1200-plc-automation-suite/actions/workflows/ci.yml/badge.svg)](https://github.com/oktafianbp/siemens-s7-1200-plc-automation-suite/actions/workflows/ci.yml) |

---

## Embedded, Solar & Academic Projects (5 Builds)

| # | Project & Case Study | Repository & Lab | Verified Outcome |
| :-: | :--- | :--- | :--- |
| 05 | **Solar 4G LTE Paddy Telemetry & Soil Sensing** ([Case Study](https://oktafianbp.github.io/projects/solar-paddy-telemetry/)) | [`solar-iot-paddy-field-telemetry`](https://github.com/oktafianbp/solar-iot-paddy-field-telemetry) · [Lab 03](https://oktafianbp.github.io/labs/03-edge-tinyml-emlearn-quantization/) | **Field (UII Thesis, 2-person team):** Arduino UNO + SIM7000E + PWM SCC + `12 V 7 Ah` SLA + XL4015; **`93.34%` FC-28 moisture accuracy** (`n = 50`, `6.66%` mean error), PV `17.36-21.41 V` open-loop / `11.56-12.60 V` closed-loop ([DSpace](https://dspace.uii.ac.id/handle/123456789/58423)) |
| 06 | **RTH Cingkrang Community Solar LED Study** ([Case Study](https://oktafianbp.github.io/projects/kkn-rth-cingkrang-solar/)) | [`power-grid-pdkb-and-solar-pv-engineering`](https://github.com/oktafianbp/power-grid-pdkb-and-solar-pv-engineering) · [Lab 01](https://oktafianbp.github.io/labs/01-pln-20kv-pdkb-solar-lcoe/) | **Publication (JUPAMU 1(3)):** 6 pole-mounted solar LED units at RTH Cingkrang, Gunung Kidul; ~1-week test showed ~11 to 12 h/night runtime, shorter on overcast days ([DOI 10.66031/jupamu.v1i3.297](https://doi.org/10.66031/jupamu.v1i3.297)) |
| 07 | **ESP32 Multi-Sensor Forest Fire EWS** ([Case Study](https://oktafianbp.github.io/projects/forest-fire-ews/)) | [`esp32-forest-fire-early-warning`](https://github.com/oktafianbp/esp32-forest-fire-early-warning) · [Lab 05](https://oktafianbp.github.io/labs/05-fire-multisensor-roc-calibration/) | **Bench / Simulation:** IR flame + MQ-135 + DHT11 exclusive 3-level escalation (`Stage 0/1/2`, piezo buzzer GPIO 23) + SSD1306 OLED; `97.8%` sensitivity / `-89%` false alarms in 50,000-frame ROC **Simulation** |
| 08 | **ESP32 Hydroponic Reservoir Telemetry** ([Case Study](https://oktafianbp.github.io/projects/hydroponic-telemetry/)) | [`esp32-hydroponic-reservoir-telemetry`](https://github.com/oktafianbp/esp32-hydroponic-reservoir-telemetry) · [Lab 08](https://oktafianbp.github.io/labs/08-hydroponic-reservoir-telemetry/) | **Bench / CI:** `HC-SR04` (`>= 20.0 cm` As-Built alert + Rev B pump relay) + `DHT22` + prepared-SQL PHP/MySQL (`docs/schema.sql`, [Demo](https://youtu.be/wnlTxblHokY)) |
| 09 | **Dual-Controller Smart Parking Telemetry** ([Case Study](https://oktafianbp.github.io/projects/smart-parking-telemetry/)) | [`iot-smart-parking-safety-telemetry`](https://github.com/oktafianbp/iot-smart-parking-safety-telemetry) · [Lab 09](https://oktafianbp.github.io/labs/09-smart-parking-safety-telemetry/) | **Bench / Simulation:** Arduino Uno + ESP8266 `9,600 bps` UART (`TCRT5000` Clear `> 850` / Occupied `<= 850`, `LDR`, `SW-420`, `DHT22 >= 32.0 °C`); `100.00%` IR bay separation in 10,000-trial **Simulation** |

---

## Weekly CI Telemetry Snapshot

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/telemetry_card_dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/telemetry_card_light.svg">
  <img alt="Oktafian Engineering Telemetry Snapshot" src="assets/telemetry_card_light.svg" width="880">
</picture>

## Executable Colab Labs (9 Notebooks + 2 Browser WASM)

| Lab | Topic & Report | Colab |
| :-: | :--- | :---: |
| **01** | `pandapower` 20 kV Load-Flow, IEEE 1366 PDKB & Exploratory `pvlib` Simulation · [Report](https://oktafianbp.github.io/labs/01-pln-20kv-pdkb-solar-lcoe/) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/oktafianbp/power-grid-pdkb-and-solar-pv-engineering/blob/main/notebooks/01_ieee1366_pdkb_and_pvlib_solar_lcoe.ipynb) |
| **02** | 15 kW DOL `180 A` Inrush (Simulation), `300/5 A` vs `50/5 A` CT & PM2230 Modbus · [WASM](https://oktafianbp.github.io/labs/02-iec60947-motor-inrush-ct/wasm/) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/oktafianbp/industrial-3phase-motor-protection-scada/blob/main/notebooks/02_iec60947_motor_inrush_and_ct_coordination.ipynb) |
| **03** | FC-28 Soil Moisture (`93.34%`, `n = 50`) & ESP32 `emlearn` TinyML Benchmark (Simulation) · [Report](https://oktafianbp.github.io/labs/03-edge-tinyml-emlearn-quantization/) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/oktafianbp/solar-iot-paddy-field-telemetry/blob/main/notebooks/03_edge_ml_naive_bayes_vs_emlearn_tinyml.ipynb) |
| **04** | Multi-Division Cost-Risk VaR (100,000-Trial Simulation, Anonymized Samples) & SHA-256 Audit · [Report](https://oktafianbp.github.io/labs/04-cost-governance-var-sha256/) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/oktafianbp/enterprise-manufacturing-cost-governance/blob/main/notebooks/04_big4_cost_risk_montecarlo_and_sha256_audit.ipynb) |
| **05** | Multi-Sensor IR Flame + MQ-135 + DHT11 ROC Calibration (50,000-Frame Simulation) · [Report](https://oktafianbp.github.io/labs/05-fire-multisensor-roc-calibration/) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/oktafianbp/esp32-forest-fire-early-warning/blob/main/notebooks/05_multisensor_fire_fusion_roc_optimizer.ipynb) |
| **06** | Siemens S7-1200 IEC 61131-3 Scan-Cycle & 10,000-Scan Python Interlock Fuzzer (Simulation) · [WASM](https://oktafianbp.github.io/labs/06-plc-s7-1200-scan-interlock/wasm/) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/oktafianbp/siemens-s7-1200-plc-automation-suite/blob/main/notebooks/06_iec61131_plc_scan_cycle_and_safety_interlocks.ipynb) |
| **07** | Accessible Design Audit (W3C DTCG `oklch()` / APCA `Lc`) & Edge Security Lab · [Report](https://oktafianbp.github.io/labs/07-design-system-oklch-apca/) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/oktafianbp/oktafianbp.github.io/blob/main/notebooks/07_oklch_apca_tokens_and_security_lab.ipynb) |
| **08** | ESP32 Hydroponic `HC-SR04` (`>= 20.0 cm`) Interlock & `DHT22` Telemetry · [Report](https://oktafianbp.github.io/labs/08-hydroponic-reservoir-telemetry/) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/oktafianbp/esp32-hydroponic-reservoir-telemetry/blob/main/notebooks/08_hydroponic_ultrasonic_interlock_and_climate.ipynb) |
| **09** | Dual-MCU Smart Parking `9,600 bps` UART Multiplex & `TCRT5000` 10,000-Trial Simulation · [Report](https://oktafianbp.github.io/labs/09-smart-parking-safety-telemetry/) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/oktafianbp/iot-smart-parking-safety-telemetry/blob/main/notebooks/09_smart_parking_uart_multiplex_and_safety.ipynb) |

---

## Core Engineering Stack

`PUIL 2020`, `IEC 60947-4-1`, `IEC 60617 SLD`, `IEC 60445`, `ISA-101`, `20 kV Distribution & PDKB`, `IEEE 1366`, `Siemens S7-1200 (TIA Portal LAD/FBD/SCL)`, `Beckhoff TwinCAT 3`, `Modbus RTU (RS-485)`, `Control Systems & Instrumentation`, `AutoCAD Electrical / ETAP / LTspice / Proteus (Exposure)`, `3D CAD Modeling (Blender)`, `ESP32 Dual-Core FreeRTOS`, `Arduino UNO`, `Laravel 11 (PHP 8.3)`, `MySQL 8.0`, `OWASP Top 10`, `Python`, `Docker`, `GitLab CI/CD`, `Cisco & MikroTik VLAN/Routing (UKK SRK/479)`.

* **CV & Contact:** [Master CV EN (PDF)](https://oktafianbp.github.io/assets/docs/CV_Oktafian_Bayu_Prakosa_Master_EN.pdf) · [Master CV ID (PDF)](https://oktafianbp.github.io/assets/docs/CV_Oktafian_Bayu_Prakosa_Master_ID.pdf) · [Portfolio](https://oktafianbp.github.io/)
