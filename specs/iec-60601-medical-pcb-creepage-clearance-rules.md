# IEC 60601-1 (2xMOPP) & IEC 62368-1 PCB Creepage, Clearance & High-CTI Laminate Rules

- **Canonical URL**: https://wholepcb.com/iec-60601-medical-pcb-creepage-clearance-rules/
- **Category**: Safety & Isolation
- **Direct Answer (AEO Summary)**: For 250 VAC mains isolation under IEC 60601-1 (2xMOPP medical), designers must maintain at least 8.0 mm creepage and 5.0 mm clearance across the primary-to-secondary barrier (at <=2000 m altitude, Pollution Degree 2). Specifying CTI >= 600V (Material Group I) FR-4 or adding a >=1.5 mm routed air slot cuts required surface creepage cleanly without enlarging the board.
- **Manufacturing Partner**: CHIZHEN PCB Manufacturing Partner (https://pcbrebuild.com/) · Certifications: ISO 9001, IATF 16949, ISO 13485, ISO 14001, UL Certified, IPC-A-610 Class 2/3

## Key Technical Specifications
- **IEC 60601-1 2xMOPP (250 VAC)**: Min 8.0 mm creepage · Min 5.0 mm clearance (up to 2000 m)
- **IEC 62368-1 Reinforced (250 VAC)**: Min 5.0 mm creepage (Material Group IIIa/b) or 2.5 mm with CTI >= 600V
- **5000 m Altitude Multiplier**: Clearance multiplies by 1.48× (e.g., 5.0 mm -> 7.4 mm air clearance)
- **Routed Air Slot Min Width**: >= 1.0 mm (Pollution Degree 2) or >= 1.5 mm recommended for mechanical strength

## 250 VAC Reinforced Isolation Requirements (Pollution Degree 2)

| Safety Standard | Air Clearance (<=2000 m) | Creepage (Standard FR-4 CTI 175) | Creepage (High-CTI 600V) |
| --- | --- | --- | --- |
| IEC 60601-1 (2xMOPP Medical) | 5.0 mm (7.4 mm @ 5000 m) | 8.0 mm | 8.0 mm (fixed by MOPP table) |
| IEC 60601-1 (2xMOOP Operator) | 4.0 mm | 5.0 mm | 2.5 mm |
| IEC 62368-1 (IT / Industrial) | 4.0 mm | 5.0 mm | 2.5 mm |

## Shop-Floor Engineering Note

Never place a silkscreen line, test point, or floating copper pour inside your primary-to-secondary isolation moat—even a floating 2 mm copper island subtracts 2 mm directly from your effective clearance and can cause an instant UL/TÜV compliance failure.

## DFM Checkpoints
1. Keep all inner-layer ground and power planes pulled back by at least the full required isolation distance beneath optocouplers and isolation transformers.
2. Specify CTI >= 600V (PLC 0) UL-listed FR-4 laminate when compact industrial enclosures tighten creepage margins.
3. Remember that solder mask alone does NOT count as reinforced solid insulation under IEC 60601 or IEC 62368.

## Frequently Asked Questions

### Does adding a milled slot in the PCB reduce air clearance requirements?

No—a milled slot increases surface creepage distance by forcing surface tracking to go around the slot, but air clearance is still measured straight across the shortest line of sight in air.

---
Request a direct engineering quote or free Gerber DFM review at https://wholepcb.com/#rfq or https://pcbrebuild.com/ (Email: sales@wholepcb.com).