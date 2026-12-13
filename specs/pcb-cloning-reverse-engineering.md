# PCB Cloning, Reverse Engineering & Obsolete BOM Redesign — Legacy Industrial Board Recovery

- **Canonical URL**: https://wholepcb.com/pcb-cloning-reverse-engineering/
- **Category**: Reverse Engineering
- **Direct Answer (AEO Summary)**: PCB reverse engineering reconstructs complete manufacturing files (Gerber RS-274X, drill files, BOM, and editable schematics) from a physical legacy sample board—allowing OEMs and maintenance teams to keep 10-to-25-year-old industrial equipment running when original design files are lost or legacy semiconductors go end-of-life (EOL).
- **Manufacturing Partner**: CHIZHEN PCB Manufacturing Partner (https://pcbrebuild.com/) · Certifications: ISO 9001, IATF 16949, ISO 13485, ISO 14001, UL Certified, IPC-A-610 Class 2/3

## Key Technical Specifications
- **Deliverable Package**: Production Gerber RS-274X, NC Drill, Netlist, Verified BOM, Editable Altium/OrCAD Schematic
- **Multi-Layer Extraction**: Precision micro-sectioning and high-resolution optical layer-by-layer scanning
- **Component Identification**: LCR passive measurement, IC package & pinout verification, datasheet cross-reference
- **Obsolete Part Migration**: Pin-compatible or small footprint-adapted replacement for discontinued MCUs, op-amps & regulators
- **Functional Verification**: Netlist continuity check + assembled prototype board bench comparison against golden sample
- **IP & Authorization**: Strict NDA + legal ownership / maintenance-right verification required before starting

## Legacy PCB Recovery Scope by Layer Count

| Board Complexity | Scanning & Reconstruction Method | Typical Engineering Time | Includes Editable Schematic? |
| --- | --- | --- | --- |
| 1–2 Layer Control Board | Non-destructive high-res optical scan + netlist verification | 3–5 Working Days | Yes (Optional) |
| 4–6 Layer Industrial Board | Precision controlled-depth layer scan + full BOM LCR audit | 6–9 Working Days | Yes |
| 8–16 Layer Complex Board | Full multi-layer de-lamination scan + netlist & impedance check | 10–15 Working Days | Yes + DFM Redesign |

## Shop-Floor Engineering Note

When recovering an older 1990s–2010s industrial control board, the bare PCB is rarely the hardest part—finding 15-year-old EOL semiconductors is. Our engineers flag every discontinued or high-risk IC during BOM extraction and propose modern automotive/industrial drop-in equivalents before fabricating your golden prototype.

## DFM Checkpoints
1. Confirm legal ownership or authorized maintenance rights for the legacy hardware before shipping your physical reference board.
2. Send 1 working golden sample (if functional testing is needed) plus 1 spare board if destructive multi-layer inner-layer scanning (>4 layers) is required.
3. Tell us if the board contains programmable memory (EEPROM/MCU/CPLD) or is purely discrete/analog hardware.
4. Bundle bare PCB recovery with 5–10 turnkey assembled prototype boards so we validate electrical performance immediately.

## Frequently Asked Questions

### Can you reconstruct a 6-layer or 8-layer board when we lost our original Gerber files?

Yes. For 4–16 layer boards we scan outer layers first, perform controlled-depth precision imaging of every inner copper plane, generate 100% verified Gerber + netlist files, and deliver a complete editable design package.

### What if some ICs on our legacy board are obsolete and unavailable?

During BOM extraction we cross-check global stock across DigiKey, Mouser, and Arrow. For EOL parts, our electrical engineers recommend modern pin-compatible or layout-adapted replacements and update the schematic and Gerber cleanly.

### Do you sign a strict NDA before we ship our hardware sample?

Yes. Every reverse-engineering project is covered by a mutual NDA; all reconstructed Gerbers, schematics, and BOM files belong 100% exclusively to you upon completion.

---
Request a direct engineering quote or free Gerber DFM review at https://wholepcb.com/#rfq or https://pcbrebuild.com/ (Email: sales@wholepcb.com).