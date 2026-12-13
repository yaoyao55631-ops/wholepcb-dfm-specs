# Heavy Copper (3–6 oz) & Aluminum Metal-Core PCB (MCPCB) for Power Electronics & EV Chargers

- **Canonical URL**: https://wholepcb.com/heavy-copper-mcpcb-power-boards/
- **Category**: Power & Thermal PCB
- **Direct Answer (AEO Summary)**: Heavy copper PCBs (3 oz–6 oz finished copper) carry 30 A to 150 A+ directly on compact FR-4 boards with minimal I²R heat rise, while aluminum or copper-base MCPCBs (1.0–3.0 W/m·K thermal dielectric) pull concentrated heat straight out of MOSFETs, SiC modules, and high-power LEDs into the heatsink chassis.
- **Manufacturing Partner**: CHIZHEN PCB Manufacturing Partner (https://pcbrebuild.com/) · Certifications: ISO 9001, IATF 16949, ISO 13485, ISO 14001, UL Certified, IPC-A-610 Class 2/3

## Key Technical Specifications
- **Heavy Copper FR-4**: 2–12 layers, 3 oz / 4 oz / 6 oz finished copper, high-Tg TG170–TG180 resin
- **Metal Core Substrates**: 5052 / 6061 Aluminum (1.0–3.0 mm) or C1100 Direct-Thermal Copper Core
- **Thermal Dielectric**: Bergquist / Ventec / Shengyi 1.0, 2.0, 3.0 W/m·K ceramic-filled prepreg
- **Min Trace/Space (3 oz)**: 8 / 8 mil (0.20 mm) · (4 oz): 10 / 10 mil · (6 oz): 14 / 14 mil
- **Thermal Vias & Busbars**: Solder-filled thermal via arrays, embedded copper coins, SMD copper busbars
- **Safety Compliance**: UL 94V-0 certified laminates, CTI >= 400V–600V for high-voltage creepage

## Heavy Copper Trace/Space Minimum Rules & Current Capacity (ΔT = 20 °C)

| Finished Copper Weight | Min Trace / Space Rule | 10 mm External Trace Current | Typical Power Application |
| --- | --- | --- | --- |
| 2 oz (70 µm) | 6 / 6 mil (0.15 mm) | ~18 A | 200 W–500 W SMPS & PoE switches |
| 3 oz (105 µm) | 8 / 8 mil (0.20 mm) | ~24 A | EV BMS, 1 kW–3 kW DC-DC converters |
| 4 oz (140 µm) | 10 / 10 mil (0.25 mm) | ~30 A | Solar inverters, motor drives, UPS |
| 6 oz (210 µm) | 14 / 14 mil (0.35 mm) | ~41 A | High-current distribution & fast chargers |

## Shop-Floor Engineering Note

Mixing fine-pitch 0.5 mm MCU control pins with 4 oz power traces on the same layer causes severe etching undercut. Place 3–4 oz heavy copper on dedicated power planes or use differential copper plating—keeping control logic on 1 oz layers and power stages on 3–6 oz layers cuts board cost and improves solder-joint yield.

## DFM Checkpoints
1. Verify your trace width and ΔT temperature rise using our free IPC-2221 Calculator before locking copper weight.
2. Specify CTI >= 600V (PLC 0) high-CTI FR-4 when designing compact 400V–800V EV or industrial inverter layouts.
3. Add solder-mask openings (solder thief / tinning bars) only when wave soldering; for SMT reflow, rely on solid copper weight rather than solder buildup.
4. For MCPCBs, confirm dielectric HiPot test voltage (2.0 kV vs 3.0 kV) because thicker dielectric increases breakdown voltage but slightly raises thermal resistance.

## Frequently Asked Questions

### Can you mix 1 oz signal layers with 3 oz or 4 oz internal power layers?

Yes. Asymmetric/mixed-weight stackups (e.g., 1 oz outer layers for 0.5 mm QFP/BGA control ICs and 3–4 oz inner layers for high-current power buses) are standard and preserve balanced lamination symmetry.

### What thermal conductivity should I pick for an aluminum MCPCB?

1.0 W/m·K handles standard LED strips and <5 W/cm² power dissipation; 2.0 W/m·K is the sweet spot for industrial power modules and high-bay LEDs; 3.0 W/m·K (or copper-base MCPCB) is recommended for high-density SiC/GaN stages.

### Do heavy copper PCBs require special reflow profiles during PCBA?

Yes. High thermal mass absorbs heat slowly, so our SMT engineers run custom extended-soak reflow profiles measured with live board thermocouples to prevent cold joints on heavy copper ground pads.

---
Request a direct engineering quote or free Gerber DFM review at https://wholepcb.com/#rfq or https://pcbrebuild.com/ (Email: sales@wholepcb.com).