# HDI Microvia (1+N+1 / 2+N+2) & Controlled-Impedance High-Speed PCB Manufacturing

- **Canonical URL**: https://wholepcb.com/hdi-impedance-controlled-pcb/
- **Category**: HDI & High-Speed
- **Direct Answer (AEO Summary)**: HDI (High-Density Interconnect) PCBs use 0.10 mm laser-drilled blind and buried microvias plus copper-filled via-in-pad plated over (VIPPO) to route 0.4 mm and 0.35 mm pitch BGAs cleanly while preserving unbroken ground planes and ±5% differential impedance for high-speed DDR4, PCIe, and MIPI buses.
- **Manufacturing Partner**: CHIZHEN PCB Manufacturing Partner (https://pcbrebuild.com/) · Certifications: ISO 9001, IATF 16949, ISO 13485, ISO 14001, UL Certified, IPC-A-610 Class 2/3

## Key Technical Specifications
- **HDI Lamination Cycles**: 1+N+1 (single laser), 2+N+2 (stacked/staggered microvias), 3+N+3, ELIC Any-Layer
- **Via-in-Pad (VIPPO)**: IPC-4761 Type VII resin-plugged & copper-capped planarized pads
- **High-Speed Materials**: Isola FR408HR, Megtron 6 (R-5775), Shengyi S1000-2M, TU-872SLK
- **Trace / Space Capability**: 2.5 / 2.5 mil (0.065 mm) on laser outer layers
- **Impedance Verification**: Polar Si9000 field-solver stackup + Polar CITS880s TDR test report
- **Lead Time**: 6 – 10 Working Days (prototype)

## HDI Structure Selection Matrix by BGA Pitch & Layer Count

| BGA Pitch | Recommended HDI Structure | Via-in-Pad Required? | Relative Cost Factor |
| --- | --- | --- | --- |
| 0.80 mm – 1.00 mm | Standard Through-Hole (No HDI needed) | No (dog-bone fanout) | 1.0x Baseline |
| 0.50 mm – 0.65 mm | Through-Hole + VIPPO OR 1+N+1 HDI | Recommended for dense rows | 1.3x – 1.6x |
| 0.40 mm | 1+N+1 Laser Microvia + Copper-Filled VIPPO | Mandatory | 1.7x – 2.1x |
| 0.35 mm / PoP SoC | 2+N+2 Staggered/Stacked HDI | Mandatory (IPC-4761 Type VII) | 2.4x – 3.0x |

## Shop-Floor Engineering Note

Whenever possible, choose staggered 2+N+2 microvias over directly stacked microvias. Staggering laser vias by just 0.25 mm eliminates sequential copper-fill dimple stress during lead-free reflow, boosting thermal-cycle reliability by >2x and reducing fabrication cost by 15%–20%.

## DFM Checkpoints
1. Keep laser microvia aspect ratio <= 0.8:1 (e.g., 0.10 mm drill in <= 0.08 mm / 3 mil RCC/prepreg dielectric).
2. Explicitly specify IPC-4761 Type VII (filled & capped) for every via placed inside a BGA or QFN solder pad.
3. Avoid fiberglass weave skew on 10 Gbps+ differential pairs by specifying spread-glass styles (1067 / 1078 / 2116).
4. Request our Polar Si9000 impedance stackup file BEFORE routing your high-speed differential pairs.

## Frequently Asked Questions

### When do I actually need HDI instead of a standard 6-layer or 8-layer board?

Once your BGA pitch drops to 0.40 mm (or 0.50 mm with >250 pins), mechanical 0.20 mm drills and pads can no longer fit dog-bone routing between balls—making 0.10 mm laser microvias and VIPPO essential.

### Does via-in-pad cause solder voiding if not planarized properly?

Yes—unplugged vias in BGA pads wick solder away and cause open joints. We use IPC-4761 Type VII epoxy-filled, planarized, and copper-plated caps so every BGA pad is completely flat.

### Do you supply TDR impedance reports with every HDI batch?

Yes. Every impedance-controlled lot ships with measured Polar TDR coupon waveforms showing exact single-ended and differential ohms against your target tolerance.

---
Request a direct engineering quote or free Gerber DFM review at https://wholepcb.com/#rfq or https://pcbrebuild.com/ (Email: sales@wholepcb.com).