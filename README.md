<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/profile_header_dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/profile_header_light.svg">
  <img alt="Oktafian Bayu Prakosa Engineering Workspace Header" src="assets/profile_header_light.svg" width="880">
</picture>

# Oktafian Bayu Prakosa, S.T.

**Electrical, Automation & Industrial Software Engineer (OT-IT)**

**[Portfolio (oktafianbp.github.io)](https://oktafianbp.github.io/)** · **[Master CV (EN PDF)](https://oktafianbp.github.io/assets/docs/CV_Oktafian_Bayu_Prakosa_Master_EN.pdf)** · **[Master CV (ID PDF)](https://oktafianbp.github.io/assets/docs/CV_Oktafian_Bayu_Prakosa_Master_ID.pdf)** · **[Case Studies (/projects/)](https://oktafianbp.github.io/projects/)** · **[9 Colab Labs (+2 WASM)](https://oktafianbp.github.io/labs/)** · **[LinkedIn](https://linkedin.com/in/oktafianbp)** · **[ETS TOEFL 590 PDF](https://oktafianbp.github.io/assets/docs/TOEFL_ITP_590_Silver_Certificate_Public.pdf)**

[![Profile CI](https://github.com/oktafianbp/oktafianbp/actions/workflows/verify-profile.yml/badge.svg)](https://github.com/oktafianbp/oktafianbp/actions/workflows/verify-profile.yml) [![Portfolio CI](https://github.com/oktafianbp/oktafianbp.github.io/actions/workflows/ci-verify.yml/badge.svg)](https://github.com/oktafianbp/oktafianbp.github.io/actions/workflows/ci-verify.yml) [![Cloudflare Edge APIs](https://oktafianbp-portfolio.pages.dev/api/badge.svg?metric=edge)](https://api.minutes.my.id/api/dossier)

![Siemens S7-1200](https://img.shields.io/badge/Siemens-S7--1200%20PLC-0B5D4E?style=flat-square) ![TwinCAT 3](https://img.shields.io/badge/Beckhoff-TwinCAT%203-11161C?style=flat-square) ![IEC 60947](https://img.shields.io/badge/IEC%2060947-20%20kV%20%26%20SCADA-0B5D4E?style=flat-square) ![ESP32 FreeRTOS](https://img.shields.io/badge/ESP32-Dual--Core%20FreeRTOS-1D4ED8?style=flat-square) ![Laravel 11](https://img.shields.io/badge/Laravel%2011-PHP%208.3%20%2F%20MySQL%208.0-11161C?style=flat-square) ![Python Colab](https://img.shields.io/badge/Python-9%20Colab%20%2B%202%20WASM%20Labs-A14B08?style=flat-square) ![IABEE Washington Accord](https://img.shields.io/badge/IABEE-Washington%20Accord-0B5D4E?style=flat-square) ![TOEFL 590](https://img.shields.io/badge/ETS%20TOEFL%20ITP-590%20(C1%20Listening)-1D4ED8?style=flat-square)

B.Eng. in Electrical Engineering from Universitas Islam Indonesia (**BAN-PT Unggul & IABEE Accredited, Washington Accord**, **GPA 3.20 / 4.00**, **ETS TOEFL ITP 590 Silver, CEFR B2 [Cert. No. 1507638; Listening 63/68 C1]**, **UKK Network Technician PT BEON x MikroTik [SRK/479]**). Designs industrial electrical protection, 20 kV utility reliability analyses, PLC/SCADA automation, embedded IIoT hardware, and OWASP-hardened enterprise software with CI-verified tests and transparent evidence boundaries. *(Canonical host: [github.com/oktafianbp](https://github.com/oktafianbp) · Edge API: [`api.minutes.my.id`](https://api.minutes.my.id/) · GitLab mirror: [gitlab.com/oktafianbp](https://gitlab.com/oktafianbp)).*

---

## Flagship Engineering Systems (4 Core OT-IT Projects)

| # | Project & Live Case Study | Domain & Core Stack | Verified Outcome & Evidence Tier | CI |
| :-: | :--- | :--- | :--- | :---: |
| 01 | [`industrial-3phase-motor-protection-scada`](https://github.com/oktafianbp/industrial-3phase-motor-protection-scada) · [Case Study](https://oktafianbp.github.io/projects/motor-scada/) · [SCADA Room](https://oktafianbp.github.io/scada/) | 15 kW 380 VAC Motor Protection, Schneider PM2230 (Modbus RS485), 3-Wire PT100, Fuji SC-N2 `40 A AC-3` (`Ith 60 A`), ESP32 Dual-Core FreeRTOS at PT INKA (Persero) | **Bench / CI:** Core 0 HMI `10 ms` tick, Core 1 `500 ms` poll, as-built `25.64 A / >= 29.49 A` + custom `7.0 s` debounce (IE3 `29.14 A` audit & `180 A` DOL **Simulation**) | [![CI](https://github.com/oktafianbp/industrial-3phase-motor-protection-scada/actions/workflows/ci.yml/badge.svg)](https://github.com/oktafianbp/industrial-3phase-motor-protection-scada/actions/workflows/ci.yml) |
| 02 | [`enterprise-manufacturing-cost-governance`](https://github.com/oktafianbp/enterprise-manufacturing-cost-governance) · [Case Study](https://oktafianbp.github.io/projects/enterprise-cost-governance/) · [Lab 04](https://oktafianbp.github.io/labs/04-cost-governance-var-sha256/) | Enterprise Cost Governance & Pricing Automation (PHP 8.3 / Laravel 11 / MySQL 8.0 / OWASP Top 10:2025; anonymized sample parameters for NDA compliance, PT INKA) | **Bench / Private CI:** **394 automated tests (`> 6,255` assertions, 100% pass)**, 29 Chromium checks, `-85%` ETag cut, SoD locks & SHA-256 chain (DBA rewrite caveat & Rev B KMS/WORM documented) | [![CI](https://github.com/oktafianbp/enterprise-manufacturing-cost-governance/actions/workflows/ci.yml/badge.svg)](https://github.com/oktafianbp/enterprise-manufacturing-cost-governance/actions/workflows/ci.yml) |
| 03 | [`power-grid-pdkb-and-solar-pv-engineering`](https://github.com/oktafianbp/power-grid-pdkb-and-solar-pv-engineering) · [Case Study](https://oktafianbp.github.io/projects/pln-20kv-pdkb/) · [Digital Twin](https://oktafianbp.github.io/twin/) | PT PLN (Persero) 20 kV Distribution Operations & Live-Line PDKB Reliability Analysis (`IEEE 1366`) | **Field / CI:** Window A (`Jan + Mar-Jun`, 5 complete months): **`-53.4%` SAIDI**, **`-68.4%` SAIFI**, **`0` HSE/K3 incidents**, `0` PEPARNAS XVII outages | [![CI](https://github.com/oktafianbp/power-grid-pdkb-and-solar-pv-engineering/actions/workflows/ci.yml/badge.svg)](https://github.com/oktafianbp/power-grid-pdkb-and-solar-pv-engineering/actions/workflows/ci.yml) |
| 04 | [`siemens-s7-1200-plc-automation-suite`](https://github.com/oktafianbp/siemens-s7-1200-plc-automation-suite) · [Case Study](https://oktafianbp.github.io/projects/s7-1200-plc-suite/) · [PLC Studio](https://oktafianbp.github.io/plc-studio/) | Siemens SIMATIC S7-1200 (`CPU 1214`, TIA Portal LAD/FBD/SCL) & Beckhoff TwinCAT 3 | **Bench / Simulation:** Bottle-filling interlocks (`5.0 s` dwell, `< 63.0 C` heater, NC E-Stop, [Video](https://youtu.be/XCzKxR5flfQ)) + `10,000`-scan Python fuzzer **Simulation** (`0` violations) | [![CI](https://github.com/oktafianbp/siemens-s7-1200-plc-automation-suite/actions/workflows/ci.yml/badge.svg)](https://github.com/oktafianbp/siemens-s7-1200-plc-automation-suite/actions/workflows/ci.yml) |

---

## Standalone Engineering & Research Projects (5 Documented Builds)

| # | Project & Live Case Study | Repository & Lab | Verified Outcome & Evidence Tier |
| :-: | :--- | :--- | :--- |
| 05 | **Solar 4G LTE Paddy Telemetry & Soil Sensing** ([Case Study](https://oktafianbp.github.io/projects/solar-paddy-telemetry/)) | [`solar-iot-paddy-field-telemetry`](https://github.com/oktafianbp/solar-iot-paddy-field-telemetry) · [Lab 03](https://oktafianbp.github.io/labs/03-edge-tinyml-emlearn-quantization/) | **Field (UII Thesis, 2-person team):** Arduino UNO + SIM7000E + PWM SCC + `12 V 7 Ah` SLA + XL4015; **`93.34%` FC-28 moisture accuracy** (`n = 50`, `6.66%` mean error), TCS3200 6 samples, PV `17.36-21.41 V` open-loop / `11.56-12.60 V` closed-loop ([DSpace](https://dspace.uii.ac.id/handle/123456789/58423)) |
| 06 | **RTH Cingkrang Community Solar LED Study** ([Case Study](https://oktafianbp.github.io/projects/kkn-rth-cingkrang-solar/)) | [`power-grid-pdkb-and-solar-pv-engineering`](https://github.com/oktafianbp/power-grid-pdkb-and-solar-pv-engineering) · [Lab 01](https://oktafianbp.github.io/labs/01-pln-20kv-pdkb-solar-lcoe/) | **Publication (JUPAMU 1(3)):** Co-authored a community-service study on six solar-powered LED lighting points at RTH Cingkrang, Gunung Kidul. Over about one week of testing, the lamps ran roughly 11 to 12 hours per night, and less on overcast days ([DOI 10.66031/jupamu.v1i3.297](https://doi.org/10.66031/jupamu.v1i3.297)). |
| 07 | **ESP32 Multi-Sensor Forest Fire EWS** ([Case Study](https://oktafianbp.github.io/projects/forest-fire-ews/)) | [`esp32-forest-fire-early-warning`](https://github.com/oktafianbp/esp32-forest-fire-early-warning) · [Lab 05](https://oktafianbp.github.io/labs/05-fire-multisensor-roc-calibration/) | **Bench / Simulation:** IR flame + MQ-135 + DHT11 3-stage voting + SSD1306 OLED; `97.8%` sensitivity / `-89%` false alarms in 50,000-frame ROC **Simulation** |
| 08 | **ESP32 Hydroponic Reservoir Telemetry** ([Case Study](https://oktafianbp.github.io/projects/hydroponic-telemetry/)) | [`esp32-hydroponic-reservoir-telemetry`](https://github.com/oktafianbp/esp32-hydroponic-reservoir-telemetry) · [Lab 08](https://oktafianbp.github.io/labs/08-hydroponic-reservoir-telemetry/) | **Bench / CI:** `HC-SR04` (`>= 20.0 cm` interlock) + `DHT22` + prepared-SQL PHP/MySQL (`docs/schema.sql`, [Demo](https://youtu.be/wnlTxblHokY)) |
| 09 | **Dual-Controller Smart Parking Telemetry** ([Case Study](https://oktafianbp.github.io/projects/smart-parking-telemetry/)) | [`iot-smart-parking-safety-telemetry`](https://github.com/oktafianbp/iot-smart-parking-safety-telemetry) · [Lab 09](https://oktafianbp.github.io/labs/09-smart-parking-safety-telemetry/) | **Bench / Simulation:** Arduino Uno + ESP8266 `9,600 bps` UART (`TCRT5000`, `LDR`, `SW-420`, `DHT22 >= 32 C`); `100.00%` IR bay separation in 10,000-trial Monte Carlo **Simulation** |

---

## Self-Hosted Telemetry Snapshot (Weekly CI Verified)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/telemetry_card_dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/telemetry_card_light.svg">
  <img alt="Oktafian Engineering Telemetry Snapshot" src="assets/telemetry_card_light.svg" width="880">
</picture>

## Executable Computational Labs (9 Google Colab + 2 Browser WASM)

| Lab | Engineering Domain & Stack | Launch |
| :-: | :--- | :---: |
| **01** | `pandapower` 20 kV Load-Flow, IEEE 1366 Window A PDKB & Exploratory `pvlib` Simulation · [Report](https://oktafianbp.github.io/labs/01-pln-20kv-pdkb-solar-lcoe/) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/oktafianbp/power-grid-pdkb-and-solar-pv-engineering/blob/main/notebooks/01_ieee1366_pdkb_and_pvlib_solar_lcoe.ipynb) |
| **02** | 15 kW DOL `180 A` Inrush (Simulation), `300/5 A` vs `50/5 A` CT & PM2230 Modbus · [WASM](https://oktafianbp.github.io/labs/02-iec60947-motor-inrush-ct/wasm/) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/oktafianbp/industrial-3phase-motor-protection-scada/blob/main/notebooks/02_iec60947_motor_inrush_and_ct_coordination.ipynb) |
| **03** | FC-28 Soil Moisture (`93.34%`, `n = 50`) & ESP32 `emlearn` TinyML Benchmark (Simulation) · [Report](https://oktafianbp.github.io/labs/03-edge-tinyml-emlearn-quantization/) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/oktafianbp/solar-iot-paddy-field-telemetry/blob/main/notebooks/03_edge_ml_naive_bayes_vs_emlearn_tinyml.ipynb) |
| **04** | Multi-Division Cost-Risk VaR (100,000-Trial Simulation, Anonymized Sample Parameters) & SHA-256 Audit · [Report](https://oktafianbp.github.io/labs/04-cost-governance-var-sha256/) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/oktafianbp/enterprise-manufacturing-cost-governance/blob/main/notebooks/04_big4_cost_risk_montecarlo_and_sha256_audit.ipynb) |
| **05** | Multi-Sensor IR Flame + MQ-135 + DHT11 ROC Calibration (50,000-Frame Simulation) · [Report](https://oktafianbp.github.io/labs/05-fire-multisensor-roc-calibration/) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/oktafianbp/esp32-forest-fire-early-warning/blob/main/notebooks/05_multisensor_fire_fusion_roc_optimizer.ipynb) |
| **06** | Siemens S7-1200 IEC 61131-3 Scan-Cycle & 10,000-Scan Python Interlock Fuzzer (Simulation) · [WASM](https://oktafianbp.github.io/labs/06-plc-s7-1200-scan-interlock/wasm/) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/oktafianbp/siemens-s7-1200-plc-automation-suite/blob/main/notebooks/06_iec61131_plc_scan_cycle_and_safety_interlocks.ipynb) |
| **07** | Accessible Design Audit (W3C DTCG `oklch()` / APCA `Lc`) & Edge Security Lab · [Report](https://oktafianbp.github.io/labs/07-design-system-oklch-apca/) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/oktafianbp/oktafianbp.github.io/blob/main/notebooks/07_oklch_apca_tokens_and_security_lab.ipynb) |
| **08** | ESP32 Hydroponic `HC-SR04` (`>= 20.0 cm`) Interlock & `DHT22` Telemetry · [Report](https://oktafianbp.github.io/labs/08-hydroponic-reservoir-telemetry/) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/oktafianbp/esp32-hydroponic-reservoir-telemetry/blob/main/notebooks/08_hydroponic_ultrasonic_interlock_and_climate.ipynb) |
| **09** | Dual-MCU Smart Parking `9,600 bps` UART Multiplex & `TCRT5000` 10,000-Trial Simulation · [Report](https://oktafianbp.github.io/labs/09-smart-parking-safety-telemetry/) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/oktafianbp/iot-smart-parking-safety-telemetry/blob/main/notebooks/09_smart_parking_uart_multiplex_and_safety.ipynb) |

---

## Core Engineering Stack & Unified CV Dossier

`PUIL 2020`, `IEC 60947-4-1`, `ISA-101 (IEC 63303)`, `20 kV Distribution & PDKB`, `IEEE 1366`, `Siemens S7-1200 (TIA Portal LAD/FBD/SCL)`, `Beckhoff TwinCAT 3`, `Modbus RTU (RS485)`, `AutoCAD Electrical`, `ETAP`, `MATLAB/Simulink`, `LTspice`, `ESP32 Dual-Core FreeRTOS`, `Arduino UNO`, `Laravel 11 (PHP 8.3)`, `MySQL 8.0`, `OWASP Top 10:2025`, `Python`, `Docker`, `GitLab CI/CD`, `MikroTik VLAN/Routing (UKK SRK/479)`.

* **Unified Master CV:** [English ATS PDF](https://oktafianbp.github.io/assets/docs/CV_Oktafian_Bayu_Prakosa_Master_EN.pdf) · [Bahasa Indonesia ATS PDF](https://oktafianbp.github.io/assets/docs/CV_Oktafian_Bayu_Prakosa_Master_ID.pdf) · [Live Edge Dossier API](https://api.minutes.my.id/api/dossier)
