<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/profile_header_dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/profile_header_light.svg">
  <img alt="Oktafian Bayu Prakosa Engineering Workspace Header" src="assets/profile_header_light.svg" width="880">
</picture>

# Oktafian Bayu Prakosa, S.T.

**[Live Interactive Workspace (oktafianbp.github.io)](https://oktafianbp.github.io/)** · **[Cloudflare Edge Mirror](https://oktafianbp-portfolio.pages.dev/)** · **[Case Studies](https://oktafianbp.github.io/#work)** · **[7 Zero-Login Colab Labs](https://oktafianbp.github.io/labs/)** · **[Hiring Brief &amp; Dossier](https://oktafianbp.github.io/#dossier)** · **[Apply Studio PWA](https://oktafianbp.github.io/cover-letter-studio/)** · **[Notion Portfolio](https://bit.ly/oktafianbp-portfolio)** · **[LinkedIn](https://linkedin.com/in/oktafianbp)** · **[GitLab](https://gitlab.com/oktafianbp)** · **[ETS TOEFL 590 PDF](https://oktafianbp.github.io/assets/docs/TOEFL_ITP_590_Silver_Certificate_Public.pdf)**

[![Profile CI](https://github.com/oktafianbp/oktafianbp/actions/workflows/verify-profile.yml/badge.svg)](https://github.com/oktafianbp/oktafianbp/actions/workflows/verify-profile.yml) [![Portfolio CI](https://github.com/oktafianbp/oktafianbp.github.io/actions/workflows/ci-verify.yml/badge.svg)](https://github.com/oktafianbp/oktafianbp.github.io/actions/workflows/ci-verify.yml) [![Apply Studio CI](https://github.com/oktafianbp/cover-letter-studio/actions/workflows/ci-verify.yml/badge.svg)](https://github.com/oktafianbp/cover-letter-studio/actions/workflows/ci-verify.yml)

![Siemens S7-1200](https://img.shields.io/badge/Siemens-S7--1200%20PLC-009999?style=flat-square) ![TwinCAT 3](https://img.shields.io/badge/Beckhoff-TwinCAT%203-0A2420?style=flat-square) ![IEC 60947](https://img.shields.io/badge/IEC%2060947-20%20kV%20%26%20SCADA-047857?style=flat-square) ![ESP32 FreeRTOS](https://img.shields.io/badge/ESP32-Dual--Core%20FreeRTOS-1D4ED8?style=flat-square) ![Laravel 11](https://img.shields.io/badge/Laravel%2011-PHP%208.3%20%2F%20MySQL%208.0-B91C1C?style=flat-square) ![Python Colab](https://img.shields.io/badge/Python-7%20Colab%20Cloud%20Labs-B45309?style=flat-square) ![IABEE Washington Accord](https://img.shields.io/badge/IABEE-Washington%20Accord-065F46?style=flat-square) ![TOEFL 590](https://img.shields.io/badge/ETS%20TOEFL%20ITP-590%20(C1%20Listening)-1E40AF?style=flat-square)

**OT-IT Systems Engineer: Industrial Power Protection to Audited Enterprise Software.** B.Eng. in Electrical Engineering graduate from Universitas Islam Indonesia (**BAN-PT Unggul & IABEE Accredited, Full Signatory of the Washington Accord**, **GPA 3.20 / 4.00**, **Official ETS TOEFL ITP 590 Silver, overall CEFR B2 [Cert. No. 1507638; Listening 63/68 C1]**). Builds live industrial power, protection, and automation systems (15 kW 3-phase motor protection, 20 kV utility distribution, Siemens S7-1200 & Beckhoff TwinCAT 3 PLC/SCADA, off-grid solar PV) alongside CI-verified enterprise software and IIoT telemetry. *(Canonical code host: GitHub · Mirror/DevSecOps profile: [gitlab.com/oktafianbp](https://gitlab.com/oktafianbp)).*

---

## Featured Engineering Repositories (Live Demos + Automated CI)

| # | Repository & Live Lab | Engineering Domain & Stack | Verified Technical Outcome | CI Status |
| :-: | :--- | :--- | :--- | :---: |
| 01 | [`industrial-3phase-motor-protection-scada`](https://github.com/oktafianbp/industrial-3phase-motor-protection-scada) · [Case Study](https://oktafianbp.github.io/projects/motor-scada/) · [SCADA Twin](https://oktafianbp.github.io/#sim-motor-scada) | 15 kW 380 VAC Motor Protection, Schneider PM2230 (Modbus RS485), 3-Wire PT100, ESP32 Dual-Core FreeRTOS | Sub-10 ms Web SCADA HMI, 5-parameter auto-trip (`>= 29.49 A`, `7.0 s` DOL debounce), NVS fault latch | [![CI](https://github.com/oktafianbp/industrial-3phase-motor-protection-scada/actions/workflows/ci.yml/badge.svg)](https://github.com/oktafianbp/industrial-3phase-motor-protection-scada/actions/workflows/ci.yml) |
| 02 | [`power-grid-pdkb-and-solar-pv-engineering`](https://github.com/oktafianbp/power-grid-pdkb-and-solar-pv-engineering) · [Case Study](https://oktafianbp.github.io/projects/pln-20kv-pdkb-solar/) · [Grid Lab](https://oktafianbp.github.io/#sim-power-pdkb) | PT PLN 20 kV PDKB Reliability (`IEEE 1366`) & 600 W Off-Grid LiFePO4 Solar PV Street Lighting | **347 PDKB jobs**, **18,143.197 kWh** (`Rp 20.57M`) preserved, **87.6% Solar CAPEX cut** ([JUPAMU DOI](https://doi.org/10.66031/jupamu.v1i3.297)) | [![CI](https://github.com/oktafianbp/power-grid-pdkb-and-solar-pv-engineering/actions/workflows/ci.yml/badge.svg)](https://github.com/oktafianbp/power-grid-pdkb-and-solar-pv-engineering/actions/workflows/ci.yml) |
| 03 | [`siemens-s7-1200-plc-automation-suite`](https://github.com/oktafianbp/siemens-s7-1200-plc-automation-suite) · [Case Study](https://oktafianbp.github.io/projects/s7-1200-plc-edge-iiot/) · [PLC Stepper](https://oktafianbp.github.io/#sim-plc-s7) | Siemens SIMATIC S7-1200 (`CPU 1214`), TIA Portal (LAD/FBD/SCL) & Beckhoff TwinCAT 3 | Automated bottle-filling line (`5 s` dwell, `< 63 C` heater, E-Stop drop) & 10 control modules ([Video](https://youtu.be/XCzKxR5flfQ)) | [![CI](https://github.com/oktafianbp/siemens-s7-1200-plc-automation-suite/actions/workflows/ci.yml/badge.svg)](https://github.com/oktafianbp/siemens-s7-1200-plc-automation-suite/actions/workflows/ci.yml) |
| 04 | [`enterprise-manufacturing-cost-governance`](https://github.com/oktafianbp/enterprise-manufacturing-cost-governance) · [Case Study](https://oktafianbp.github.io/projects/enterprise-cost-governance/) · [Dummy Demo](https://oktafianbp.github.io/#sim-cost-governance) | Clean-room reference architecture for 6-division bid estimation & approval governance (PHP 8.3 / Laravel 11) | **394 production tests (>6,255 assertions, 100% pass)**, 85% ETag payload cut, Zero-Trust IAM & SHA-256 audit chain | [![CI](https://github.com/oktafianbp/enterprise-manufacturing-cost-governance/actions/workflows/ci.yml/badge.svg)](https://github.com/oktafianbp/enterprise-manufacturing-cost-governance/actions/workflows/ci.yml) |
| 05 | [`solar-iot-paddy-field-telemetry`](https://github.com/oktafianbp/solar-iot-paddy-field-telemetry) · [Bayes Lab](https://oktafianbp.github.io/#sim-naive-bayes) | Off-grid Solar PV + SIM7000E 4G LTE/NB-IoT + TCS3200/FC-28 + On-Device Gaussian Naive Bayes (UII Thesis) | **93.34% field moisture accuracy** (`n = 50`), `21.41 V` solar peak, `~2.8-day` autonomy ([UII DSpace](https://dspace.uii.ac.id/handle/123456789/58423)) | [![CI](https://github.com/oktafianbp/solar-iot-paddy-field-telemetry/actions/workflows/ci.yml/badge.svg)](https://github.com/oktafianbp/solar-iot-paddy-field-telemetry/actions/workflows/ci.yml) |
| 06 | [`esp32-forest-fire-early-warning`](https://github.com/oktafianbp/esp32-forest-fire-early-warning) · [Case Study](https://oktafianbp.github.io/#work-forest-fire) | Standalone ESP32 hardware fusing IR Flame (`< 2000`), DHT11 (`>= 30.0 C`), and MQ-135 (`> 1800`) | 3-stage multi-sensor fusion escalation with live SSD1306 OLED telemetry and acoustic/strobe alarms | [![CI](https://github.com/oktafianbp/esp32-forest-fire-early-warning/actions/workflows/ci.yml/badge.svg)](https://github.com/oktafianbp/esp32-forest-fire-early-warning/actions/workflows/ci.yml) |

Additional documented builds: [`esp32-hydroponic-reservoir-telemetry`](https://github.com/oktafianbp/esp32-hydroponic-reservoir-telemetry) ([Demo](https://youtu.be/wnlTxblHokY)) · [`iot-smart-parking-safety-telemetry`](https://github.com/oktafianbp/iot-smart-parking-safety-telemetry)

---

## Industrial Experience & Academic Credentials

* **PT Industri Kereta Api (Persero), Engineering Development Center (`Aug 2026 - Present`):** Built and bench-validated the 15 kW 3-phase compressor motor protection & Web SCADA panel (`PROD_PM2230_V19`), and co-architected a 6-division rolling stock cost-estimation & executive approval platform (Zero-Trust IAM, OWASP Top 10, GitLab CI/CD, 394 automated tests).
* **PT PLN (Persero) UP3 Surakarta, ULP Kartasura (`Oct 2024 - Nov 2024`):** Assisted live 20 kV distribution inspections (transformers, MV cables, PMT breakers, LBS/DS switches, protection relays) with zero K3 incidents and zero outages during PEPARNAS standby; evaluated **347 live-line (PDKB) maintenance jobs** across **908,834 customers** preserving **18,143.197 kWh** (`Rp 20,566,420.53`).
* **Peer-Reviewed Publication (`JUPAMU Vol. 1 No. 3, May 2026`):** Led a 5-member team deploying six 100 Wp (600 W total) off-grid LiFePO4 solar street lights (**87.6% capital cost savings**). DOI: [`10.66031/jupamu.v1i3.297`](https://doi.org/10.66031/jupamu.v1i3.297).
* **Core Competencies:** `IEC 60947`, `20 kV Distribution & PDKB`, `IEEE 1366`, `Siemens S7-1200 (TIA Portal LAD/FBD/SCL)`, `Beckhoff TwinCAT 3`, `Modbus RTU (RS485)`, `AutoCAD Electrical`, `ETAP`, `MATLAB/Simulink`, `LTspice`, `ESP32 Dual-Core FreeRTOS`, `Laravel 11 (PHP 8.3)`, `Python`, `Docker`, `GitLab CI/CD`, `MikroTik VLAN/Routing (UKK Certified)`.

---

## Self-Hosted Telemetry Snapshot (Weekly CI Verified)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/telemetry_card_dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/telemetry_card_light.svg">
  <img alt="Oktafian Engineering Telemetry Snapshot" src="assets/telemetry_card_light.svg" width="880">
</picture>


## Executable Computational Labs (Google Colab)

No-install interactive `#@param` notebooks reproducing all headline reliability, protection, edge ML, and cost-risk governance curves:

| Lab | Engineering Domain & Stack | Launch in Browser |
| :--- | :--- | :--- |
| **01** | `pandapower` 20 kV Load-Flow, IEEE 1366 PDKB & `pvlib` 25k-Trial LCOE · [Zero-Login Report](https://oktafianbp.github.io/labs/01-pln-20kv-pdkb-solar-lcoe/) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/oktafianbp/power-grid-pdkb-and-solar-pv-engineering/blob/main/notebooks/01_ieee1366_pdkb_and_pvlib_solar_lcoe.ipynb) |
| **02** | 15 kW DOL `180 A` Inrush, `300/5 A` vs `50/5 A` CT & PM2230 Modbus Twin · [Zero-Login Report](https://oktafianbp.github.io/labs/02-iec60947-motor-inrush-ct/) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/oktafianbp/industrial-3phase-motor-protection-scada/blob/main/notebooks/02_iec60947_motor_inrush_and_ct_coordination.ipynb) |
| **03** | Gaussian Naive Bayes (`93.34%`) vs `emlearn` C99 ESP32 TinyML Benchmark · [Zero-Login Report](https://oktafianbp.github.io/labs/03-edge-tinyml-emlearn-quantization/) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/oktafianbp/solar-iot-paddy-field-telemetry/blob/main/notebooks/03_edge_ml_naive_bayes_vs_emlearn_tinyml.ipynb) |
| **04** | `[DUMMY EXAMPLE]` 100k-Trial FX/Incoterms VaR & SHA-256 Tamper Audit · [Zero-Login Report](https://oktafianbp.github.io/labs/04-cost-governance-var-sha256/) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/oktafianbp/enterprise-manufacturing-cost-governance/blob/main/notebooks/04_big4_cost_risk_montecarlo_and_sha256_audit.ipynb) |
| **05** | Multi-Sensor IR Flame + MQ-135 + DHT11 ROC Early Warning Thresholds · [Zero-Login Report](https://oktafianbp.github.io/labs/05-fire-multisensor-roc-calibration/) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/oktafianbp/esp32-forest-fire-early-warning/blob/main/notebooks/05_multisensor_fire_fusion_roc_optimizer.ipynb) |
| **06** | IEC 61131-3 Siemens S7-1200 Scan-Cycle Timing & Mutual-Exclusion Interlocks · [Zero-Login Report](https://oktafianbp.github.io/labs/06-plc-s7-1200-scan-interlock/) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/oktafianbp/siemens-s7-1200-plc-automation-suite/blob/main/notebooks/06_iec61131_plc_scan_cycle_and_safety_interlocks.ipynb) |
| **07** | W3C DTCG `oklch()` / APCA `Lc` Contrast Matrix & Fail-Closed Security Lab · [Zero-Login Report](https://oktafianbp.github.io/labs/07-design-system-oklch-apca/) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/oktafianbp/cover-letter-studio/blob/main/notebooks/07_oklch_apca_tokens_and_security_lab.ipynb) |
