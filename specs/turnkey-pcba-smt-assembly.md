# Turnkey PCBA & SMT Assembly — 0201, 0.4mm BGA, X-Ray Inspection & Authorized BOM Sourcing

- **Canonical URL**: https://wholepcb.com/turnkey-pcba-smt-assembly/
- **Category**: PCBA Assembly
- **Direct Answer (AEO Summary)**: Turnkey PCBA combines bare PCB fabrication, authorized component procurement (DigiKey, Mouser, Arrow, and verified factory-direct equivalents), automated SMT/THT soldering, 3D solder paste inspection (SPI), AOI, and BGA X-ray verification under one roof—cutting prototype-to-delivery cycles to 7–12 working days with single-point accountability.
- **Manufacturing Partner**: CHIZHEN PCB Manufacturing Partner (https://pcbrebuild.com/) · Certifications: ISO 9001, IATF 16949, ISO 13485, ISO 14001, UL Certified, IPC-A-610 Class 2/3

## Key Technical Specifications
- **Assembly Modes**: Full Turnkey, Partial Turnkey (kitted + sourced), Consigned Assembly
- **SMT Placement**: 0201 / 0402 passives, QFN, QFP, LGA, 0.4 mm pitch BGA, double-sided reflow
- **Through-Hole & Selective**: Wave soldering, selective soldering, press-fit connectors, conformal coating
- **BOM Procurement**: 100% traceable parts via DigiKey, Mouser, Arrow, Avnet + approved cost-down alternates
- **Testing & Verification**: 3D SPI, 100% AOI, 2D/3D X-Ray for BGA/QFN voids, Firmware Flashing, Functional Test (FCT)
- **Quality Standards**: IPC-A-610 Class 2 & Class 3 · ISO 13485 (Medical) · IATF 16949 (Automotive)

## Turnkey vs. Partial-Turnkey vs. Consigned PCBA Comparison

| Assembly Model | Who Sources Components | Best For | Typical Lead Time |
| --- | --- | --- | --- |
| Full Turnkey PCBA | Factory procures 100% BOM + bare PCB | Fastest engineering iteration, zero kitting overhead | 7–12 Working Days |
| Partial Turnkey | You supply custom ICs/sensors; we source passives & connectors | Proprietary ASICs, rare MCUs, custom magnetics | 6–10 Working Days |
| Consigned Assembly | You ship full kitted reel/tray components | Strict internal inventory or aerospace AVL rules | 4–6 Working Days after kit arrival |

## Shop-Floor Engineering Note

Missing or mismatched centroid (Pick-and-Place) rotations are the #1 cause of first-article PCBA rework. Upload your BOM (Excel/CSV with Manufacturer Part Numbers), Gerber files, and Pick-and-Place file together—we verify Pin-1 polarity against the silkscreen and send high-resolution First Article Inspection (FAI) photos before running batch reflow.

## DFM Checkpoints
1. Include exact Manufacturer Part Numbers (MPNs) and clearly mark DNP (Do Not Populate) lines in your BOM.
2. Specify whether pin-compatible alternates are allowed for generic 0402/0603 MLCCs and thick-film resistors to cut BOM lead time.
3. For 0.4 mm BGA or thermal-pad QFNs, specify ENIG surface finish and tented/plugged via-in-pad (POFV) to prevent solder wicking.
4. Provide a simple 5-step power-on functional test checklist (voltage rails, LED check, UART ping) so every shipped board is verified.

## Frequently Asked Questions

### How do you prevent counterfeit ICs during turnkey BOM sourcing?

All critical semiconductors (MCUs, FPGAs, power ICs, MOSFETs) are purchased strictly from authorized global distributors (DigiKey, Mouser, Arrow, Future) or direct franchised agents with batch traceability lot codes.

### Do you inspect every BGA and QFN joint with X-ray?

Yes. Every assembled board containing BGA, LGA, or bottom-terminated QFN power packages undergoes X-ray inspection to verify ball alignment, zero bridging, and thermal-pad solder voiding below IPC-A-610 thresholds (<25%).

### Can you flash firmware and run functional tests before shipment?

Yes. Send us your .hex/.bin firmware, programming adapter (ST-Link, J-Link, or custom pogo fixture), and pass/fail test steps—we program, test, and label serialized pass stickers prior to ESD vacuum packaging.

---
Request a direct engineering quote or free Gerber DFM review at https://wholepcb.com/#rfq or https://pcbrebuild.com/ (Email: sales@wholepcb.com).