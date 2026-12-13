# Planar Transformer Winding PCB Fabrication: 4–12 Layer 2–4 oz Heavy Copper, ±0.05 mm Core Cutouts & 4 kVAC Isolation

- **Canonical URL**: https://wholepcb.com/planar-transformer-winding-pcb-fabrication/
- **Category**: Power & Magnetics PCB
- **Direct Answer (AEO Summary)**: Planar transformer winding PCBs replace hand-wound magnet wire with precision 4–12 layer heavy-copper circuit boards (2 oz–4 oz per layer) routed with ±0.05 mm ferrite core window cutouts (EILP18–EILP102, EQ, ER). Achieving high efficiency and 4 kVAC safety compliance requires matching copper thickness to switching skin depth, pressing void-free resin-rich prepreg around thick inner copper, and holding >=0.40 mm solid dielectric barriers between interleaved primary and secondary turns.
- **Manufacturing Partner**: CHIZHEN PCB Manufacturing Partner (https://pcbrebuild.com/) · Certifications: ISO 9001, IATF 16949, ISO 13485, ISO 14001, UL Certified, IPC-A-610 Class 2/3

## Key Technical Specifications
- **Supported Core Footprints**: EILP18, EILP22, EILP32, EILP38, EILP43, EILP58, EILP64, EILP102, EQ25–EQ38, ER14.5–ER32
- **Copper Thickness & Etch**: 2 oz (70 µm) to 4 oz (140 µm) finished inner & outer · Min 6/6 mil (2 oz) / 8/8 mil (3 oz) / 10/10 mil (4 oz)
- **Core Window Slot Tolerance**: ±0.05 mm to ±0.08 mm precision CNC milling · Clean burr-free vertical walls
- **Reinforced Isolation Barrier**: >= 0.40 mm solid FR-4/Kapton distance through insulation (DTI) for IEC 62368-1 / IEC 60601 2xMOPP
- **Laminate & Thermal Rating**: Shengyi S1000-2M / Isola 370HR (TG170–TG180, CTI 600V option, UL 94V-0)
- **Prototype Turnaround**: 5–7 working days (MOQ 5 pcs) · 100% E-Test + optional 3–5 kVAC HiPot screening

## Planar Transformer Winding PCB Stackup Guide by Converter Power Class (100 kHz – 500 kHz)

| Power Class & Core | Typical PCB Stackup | Optimal Copper / Layer | Interleaving Pattern | Target Isolation / Barrier |
| --- | --- | --- | --- | --- |
| 50 W – 300 W (EILP18 / EILP22) | 4 – 6 Layer (0.8 – 1.2 mm) | 2 oz (70 µm) @ 300–500 kHz | P – S – P – S | 1.5 – 3.0 kVAC Functional/Basic |
| 300 W – 1.5 kW (EILP32 / EILP43) | 6 – 8 Layer (1.6 – 2.0 mm) | 2 oz – 3 oz @ 150–300 kHz | P – S – P – S – P – S | 3.75 – 4.0 kVAC Reinforced (>=0.40 mm DTI) |
| 1.5 kW – 3.7 kW (EILP58 / EILP64) | 8 – 10 Layer (2.0 – 2.4 mm) | 3 oz (105 µm) @ 100–250 kHz | Dual-stack or 10L interleaved | 4.2 kVAC EV OBC / IEC 60601 2xMOPP |
| 3.7 kW – 11 kW (EILP102 / Dual Stack) | 8 – 12 Layer (2.4 – 3.2 mm) | 3 oz – 4 oz + Heavy Via Bus | Modular P-S-P-S + Faraday Shield | 4.5 – 5.0 kVAC 800 V SiC EV / ESS |

## Shop-Floor Engineering Note

Thicker copper is NOT always better in a planar transformer winding PCB: at 250 kHz, copper skin depth is only 0.13 mm (≈3.7 oz), and AC proximity losses explode when a single 4 oz layer carries high-frequency ripple. Splitting the winding into interleaved 2 oz or 3 oz layers (P-S-P-S) cuts AC winding resistance by up to 60%, reduces resin-starvation risk during lamination, and keeps leakage inductance repeatable within ±5% across thousands of units.

## DFM Checkpoints
1. Pull all copper winding spirals back at least 0.40 mm (functional) to 1.0–1.5 mm (400 V / 800 V reinforced) from routed ferrite core slot edges—MnZn ferrite is semiconductive and can fail HiPot if raw copper touches the slot wall.
2. Specify high-resin prepreg plies (e.g., 2 × 1080 or 2116 high-resin) between 3 oz–4 oz inner winding layers so zero micro-voids form inside turn-to-turn channels (preventing partial discharge under 800 V SiC dv/dt).
3. Replace narrow single connecting vias between series spiral layers with parallel arrays of 0.30–0.40 mm copper-plated vias (or heavy copper edge-castellations/pins) sized for full RMS secondary current.
4. Keep panel breakaway mouse-bites completely outside the ferrite core seating area so flush EILP/EQ core halves close with zero unwanted air gap.

## Frequently Asked Questions

### How much clearance do I need between planar PCB winding copper and the routed ferrite core cutout?

MnZn ferrite cores are partially conductive (~1–10 Ω·m). Maintain >=0.40 mm copper-to-slot edge clearance for low-voltage functional boards, and >=1.0–1.5 mm (plus epoxy edge sealing or Kapton core insulation) for 400 V–800 V reinforced HiPot barriers.

### Should I use 2 oz, 3 oz, or 4 oz copper for a 200 kHz planar transformer PCB?

At 150–300 kHz, 2 oz (70 µm) to 3 oz (105 µm) per layer interleaved in a P-S-P-S stack delivers lower total AC+DC loss than a non-interleaved 4 oz winding—while allowing tighter 6–8 mil turn-to-turn spacing that fits more turns inside the EILP core window.

### Can WholePCB / CHIZHEN PCB fabricate both standalone planar winding boards and integrated main power PCBs with core cutouts?

Yes. We fabricate both standalone multi-layer planar winding sub-boards (6–12 layers, 2–4 oz copper) and integrated main power PCBs with precision CNC ferrite core cutouts, blind/buried layer-transition vias, and turnkey SMT power-stage assembly under ISO 9001, IATF 16949, and UL certification.

---
Request a direct engineering quote or free Gerber DFM review at https://wholepcb.com/#rfq or https://pcbrebuild.com/ (Email: sales@wholepcb.com).