# Custom Multi-Layer PCB Fabrication (4–24 Layers) — High-Tg FR-4 & ±5% Impedance Control

- **Canonical URL**: https://wholepcb.com/multi-layer-pcb-fabrication/
- **Category**: PCB Fabrication
- **Direct Answer (AEO Summary)**: Custom 4–24 layer PCB fabrication combines high-Tg FR-4 laminates (TG170–TG180), precision inner-layer copper etching down to 3/3 mil, and TDR-verified ±5% controlled impedance. Standard 4–6 layer prototypes ship in 48–72 hours with 100% flying-probe electrical testing and zero tooling surcharge on standard stackups.
- **Manufacturing Partner**: CHIZHEN PCB Manufacturing Partner (https://pcbrebuild.com/) · Certifications: ISO 9001, IATF 16949, ISO 13485, ISO 14001, UL Certified, IPC-A-610 Class 2/3

## Key Technical Specifications
- **Base Materials**: Shengyi S1000-2M (TG170), KB-6167F, Isola 370HR / FR408HR, Rogers RO4350B Hybrid
- **Board Thickness**: 0.4 mm – 3.2 mm (standard 1.6 mm ±10%)
- **Finished Copper Weight**: 0.5 oz – 3 oz inner / 1 oz – 6 oz outer
- **Min Mechanical Drill**: 0.15 mm (6 mil) finished hole · Laser microvia 0.10 mm
- **Surface Finishes**: ENIG (2–3 µ" Au), Lead-Free HASL, OSP, Immersion Silver, Hard Gold Fingers
- **Quality & Testing**: 100% Flying Probe / E-Test, Automated Optical Inspection (AOI), IPC-6012 Class 2 & Class 3

## Standard 4-Layer, 6-Layer & 8-Layer Stackup Comparison

| Stackup | Recommended Use Case | Typical Impedance Accuracy | Prototype Turnaround |
| --- | --- | --- | --- |
| 4-Layer (1.6 mm, 1 oz) | Industrial controllers, SMPS control boards, IoT gateways | ±10% standard / ±5% TDR | 48 Hours |
| 6-Layer (1.6 mm, 1 oz) | DDR3/DDR4, Ethernet 1G, STM32/i.MX8 embedded boards | ±5% differential (90Ω/100Ω) | 72 Hours |
| 8–12 Layer (1.6–2.0 mm) | FPGA, 10G Ethernet, medical imaging, EV BMS master boards | ±5% multi-plane TDR coupon | 4–5 Working Days |
| 14–24 Layer (2.0–3.2 mm) | High-speed backplanes, telecom switches, ATE test fixtures | ±5% strict low-loss FR408HR | 7–10 Working Days |

## Shop-Floor Engineering Note

Over 60% of multi-layer prototype delays come from ambiguous dielectric stackups or unverified drill-to-copper clearances. Sending your Gerber RS-274X / ODB++ archive with a single-line target impedance note (e.g., 50 Ω single-ended on L1/L6, 90 Ω USB differential on L1) lets our CAM engineers return a verified stackup table and prepreg pairing within 4 hours—eliminating costly board respins.

## DFM Checkpoints
1. Specify IPC-6012 Class 2 (industrial/commercial) or Class 3 (medical/automotive) directly in your fabrication notes.
2. Keep annular ring >= 4 mil (Class 2) or >= 5 mil (Class 3) on mechanically drilled vias to maximize yield.
3. Request TDR impedance coupons on the production panel border whenever running USB 3.0, PCIe, DDR, or Gigabit Ethernet.
4. Match resin Tg to assembly reflow profile: specify TG170 minimum for lead-free SAC305 multi-pass SMT reflow.

## Frequently Asked Questions

### What is the minimum order quantity (MOQ) for custom 4–12 layer PCBs?

Prototype orders start at 5 pieces with zero minimum spend, scaling seamlessly from 50–500 piece pilot runs to 50,000+ monthly mass production on the same UL-certified stackup.

### Do you provide free DFM checks before fabrication starts?

Yes. Every Gerber or ODB++ upload receives a manual CAM engineer DFM review covering trace/space, annular rings, solder mask bridges, and impedance stackup within 4–12 hours prior to production.

### Can you build hybrid Rogers + FR-4 multi-layer boards?

Yes. We routinely press hybrid Rogers RO4350B / RO4003C outer RF layers bonded with high-Tg FR-4 core layers to cut RF board cost by 35%–50% while preserving low dielectric loss at 2.4–24 GHz.

---
Request a direct engineering quote or free Gerber DFM review at https://wholepcb.com/#rfq or https://pcbrebuild.com/ (Email: sales@wholepcb.com).