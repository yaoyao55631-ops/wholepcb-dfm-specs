# Designing 3 oz–6 oz Heavy Copper PCBs: Trace Width, Etch Compensation & Busbar Integration

- **Canonical URL**: https://wholepcb.com/heavy-copper-3oz-6oz-thermal-design-guide/
- **Category**: Power & Thermal PCB
- **Direct Answer (AEO Summary)**: Heavy copper PCBs (3 oz–6 oz) dramatically lower trace resistance and temperature rise in 30 A–150 A power stages, but thicker copper foil requires wider minimum clearances (8/8 mil for 3 oz, 10/10 mil for 4 oz, 14/14 mil for 6 oz) to account for trapezoidal chemical etching and prevent solder bridging.
- **Manufacturing Partner**: CHIZHEN PCB Manufacturing Partner (https://pcbrebuild.com/) · Certifications: ISO 9001, IATF 16949, ISO 13485, ISO 14001, UL Certified, IPC-A-610 Class 2/3

## Key Technical Specifications
- **3 oz Min Trace / Space**: 8 / 8 mil (0.20 mm) · Copper thickness 105 µm
- **4 oz Min Trace / Space**: 10 / 10 mil (0.25 mm) · Copper thickness 140 µm
- **6 oz Min Trace / Space**: 14 / 14 mil (0.35 mm) · Copper thickness 210 µm
- **Recommended Laminate**: High-Tg TG170–TG180 with high resin content (e.g., 1080/2116 prepreg fill)

## IPC-2221 Copper Weight Sizing (External Layer, 20 °C Temp Rise)

| Continuous Current | 1 oz Trace Width | 2 oz Trace Width | 3 oz Trace Width | 4 oz Trace Width |
| --- | --- | --- | --- | --- |
| 10 A | 7.0 mm (276 mil) | 3.5 mm (138 mil) | 2.3 mm (91 mil) | 1.8 mm (70 mil) |
| 20 A | 18.1 mm (713 mil) | 9.1 mm (357 mil) | 6.0 mm (238 mil) | 4.5 mm (178 mil) |
| 30 A | 31.7 mm (1248 mil) | 15.8 mm (624 mil) | 10.6 mm (416 mil) | 7.9 mm (312 mil) |
| 50 A | Impractical on 1 oz | 32.0 mm (1260 mil) | 21.3 mm (840 mil) | 16.0 mm (630 mil) |

## Shop-Floor Engineering Note

Don't forget through-hole thermal reliefs on 4 oz–6 oz ground planes. Direct solid connections to a 6 oz plane act as a giant heatsink that can cause cold solder joints during wave or hand soldering—use wide 4-spoke thermal reliefs sized to carry the required current.

## DFM Checkpoints
1. Use our online IPC-2221 Calculator to size both external and internal copper traces (internal traces need ~2x width for the same ΔT).
2. Specify extra resin-rich prepreg layers between 4 oz–6 oz inner layers so resin fills the deep copper channels with zero voids.
3. Above 60–80 A continuous, compare 6 oz PCB cost against a 2 oz PCB + surface-mounted copper busbar—often cheaper and cooler.

## Frequently Asked Questions

### Why do internal heavy copper traces run hotter than outer traces?

Internal layers are surrounded by thermally insulating FR-4 resin rather than convecting directly to air, so IPC-2221 requires roughly double the cross-sectional area for the same temperature rise.

---
Request a direct engineering quote or free Gerber DFM review at https://wholepcb.com/#rfq or https://pcbrebuild.com/ (Email: sales@wholepcb.com).