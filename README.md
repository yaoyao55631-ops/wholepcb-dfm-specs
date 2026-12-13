# WholePCB DFM & Fabrication Specifications (`wholepcb-dfm-specs`)

[![License: CC BY 4.0](https://img.shields.io/badge/License-CC%20BY%204.0-emerald.svg)](LICENSE)
[![Standards: IPC-2221 / IPC-A-610](https://img.shields.io/badge/Standards-IPC--2221%20%7C%20IPC--A--610-0F5132.svg)](https://wholepcb.com/products/)
[![Interactive Calculator](https://img.shields.io/badge/Web%20Tool-IPC--2221%20Calculator-B45309.svg)](https://wholepcb.com/calculator/)

Open-access **PCB fabrication, turnkey PCBA/SMT assembly, HDI microvia, heavy copper, rigid-flex, and DFM engineering specifications** published by [WholePCB Engineering](https://wholepcb.com/) (backed by [CHIZHEN PCB](https://pcbrebuild.com/) — ISO 9001, IATF 16949, ISO 13485, ISO 14001 & UL Certified).

All 21 Markdown engineering guides in [`specs/`](specs/) are structured for direct reading by hardware engineers, CAM reviewers, and AI engineering assistants (see [`llms.txt`](llms.txt) or [`https://wholepcb.com/llms-full.txt`](https://wholepcb.com/llms-full.txt)).

---

## Core Manufacturing Capability Matrix

| Parameter | Standard Production | Advanced / High-Reliability |
| :--- | :--- | :--- |
| **Layer Count** | 2 – 12 Layers | Up to 24 Layers (HDI 1+N+1 / 2+N+2) |
| **Laminates** | Shengyi S1000-2M (TG170), KB-6167F | Isola 370HR / FR408HR, Rogers RO4350B Hybrid, Polyimide, Al/Cu MCPCB |
| **Copper Weight** | 1 oz – 2 oz finished | 3 oz – 6 oz Heavy Copper (power stages 30 A – 150 A+) |
| **Min Trace / Space** | 4 / 4 mil (0.10 mm) | 3 / 3 mil (0.075 mm) inner & outer |
| **Min Drill / Microvia** | 0.20 mm mechanical | 0.15 mm mechanical · 0.10 mm laser microvia (IPC-4761 Type VII VIPPO) |
| **Controlled Impedance** | ±10% standard | ±5% TDR-verified (50 Ω SE / 90 Ω USB / 100 Ω Ethernet & DDR) |
| **Surface Finishes** | ENIG (2–3 µ" Au), Lead-Free HASL, OSP | Immersion Silver, Hard Gold Fingers, ENEPIG |
| **Assembly & Inspection** | IPC-A-610 Class 2, 3D SPI, AOI | IPC-A-610 Class 3, 0.35/0.4 mm BGA X-Ray, Functional ICT/FCT |

---

## Included Engineering Specifications (`specs/`)

### Core Fabrication & Assembly Hubs (6 Guides)
1. [Multi-Layer PCB Fabrication (4–24 Layers)](specs/multi-layer-pcb-fabrication.md)
2. [Turnkey PCBA, SMT & BGA Assembly](specs/turnkey-pcba-smt-assembly.md)
3. [HDI Microvia & Controlled-Impedance PCB](specs/hdi-impedance-controlled-pcb.md)
4. [Heavy Copper (3–6 oz) & Aluminum MCPCB](specs/heavy-copper-mcpcb-power-boards.md)
5. [Rigid-Flex & Polyimide Flexible PCB](specs/rigid-flex-flexible-pcb.md)
6. [PCB Cloning, Reverse Engineering & BOM Optimization](specs/pcb-cloning-reverse-engineering.md)

### DFM, Stackup, Thermal & Compliance Guides (15 Guides)
7. [Planar Transformer Winding PCB Fabrication (2–4 oz Heavy Copper & EILP Core Cutouts)](specs/planar-transformer-winding-pcb-fabrication.md)
8. [4-Layer vs. 6-Layer PCB Stackup & Impedance Guide](specs/4-layer-vs-6-layer-pcb-stackup-impedance.md)
9. [6-Layer 1.6 mm FR-4 Stackup (7628 vs. 2116 vs. 1080 Prepreg) & Impedance Table](specs/6-layer-fr4-7628-2116-1080-prepreg-impedance-stackup.md)
10. [ENIG vs. Lead-Free HASL vs. Immersion Silver Surface Finish](specs/enig-vs-hasl-vs-immersion-silver-surface-finish.md)
11. [IPC-A-610 Class 2 vs. Class 3 PCBA Inspection Criteria](specs/ipc-a-610-class-2-vs-class-3-pcba-inspection.md)
12. [0.4 mm Pitch BGA & Copper-Filled Via-in-Pad (VIPPO) DFM Rules](specs/bga-04mm-pitch-via-in-pad-dfm-rules.md)
13. [Heavy Copper 3–6 oz Thermal & Chemical Etch Rules](specs/heavy-copper-3oz-6oz-thermal-design-guide.md)
14. [Microstrip & Differential Impedance Design Rules](specs/pcb-trace-width-impedance-design-rules.md)
15. [Rogers RO4350B vs. High-Tg FR-4 RF Laminate Selection](specs/rogers-vs-high-tg-fr4-rf-pcb-selection.md)
16. [7 DFM Moves That Cut PCBA Prototype Cost by 30%](specs/how-to-cut-pcba-prototype-cost-30-percent.md)
17. [SMT Solder Bridging & Tombstoning Troubleshooting](specs/pcb-solder-bridging-tombstoning-troubleshooting.md)
18. [Aluminum MCPCB vs. FR-4 with Thermal Via Arrays](specs/aluminum-mcpcb-vs-fr4-thermal-vias.md)
19. [Pre-Production Gerber RS-274X & ODB++ Release Checklist](specs/gerber-rs274x-odb-pre-production-checklist.md)
20. [IEC 60601 & IEC 62368 PCB Creepage & Clearance Rules](specs/iec-60601-medical-pcb-creepage-clearance-rules.md)
21. [Rigid-Flex Bend Radius, Stiffener & ZIF Design Rules](specs/rigid-flex-bend-radius-stiffener-design-rules.md)

---

## Standalone Python CLI: IPC-2221 Trace Width & 50 Ω Microstrip Calculator

This repository includes a zero-dependency Python 3 engineering utility in [`tools/ipc2221_trace_calculator.py`](tools/ipc2221_trace_calculator.py) implementing the standard IPC-2221 thermal ampacity formula (`I = k * dT^0.44 * A^0.725`) and the IPC-2141A microstrip impedance approximation.

```bash
# Calculate minimum trace width for 5 A, 10 °C rise, 2 oz outer copper
python tools/ipc2221_trace_calculator.py --current 5 --temp-rise 10 --copper-oz 2 --layer external

# Estimate 50 Ohm microstrip impedance for 7.2 mil trace over 4.0 mil FR-4 prepreg (Er = 4.1)
python tools/ipc2221_trace_calculator.py --microstrip --width-mil 7.2 --height-mil 4.0 --copper-oz 1 --er 4.1

# Run unit tests
python -m unittest discover -s tests -v
```

Prefer an interactive browser calculator? Use the live web tool at **[https://wholepcb.com/calculator/](https://wholepcb.com/calculator/)**.

---

## License & Contact

- **License**: Creative Commons Attribution 4.0 International ([CC BY 4.0](LICENSE)). You may cite, adapt, and embed these tables in internal design checklists with attribution to `WholePCB Engineering (https://wholepcb.com/)`.
- **Engineering & Gerber DFM Review**: `sales@wholepcb.com` · [https://wholepcb.com/](https://wholepcb.com/)
