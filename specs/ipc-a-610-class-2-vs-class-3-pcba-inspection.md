# IPC-A-610 Class 2 vs. Class 3 PCBA Inspection: Fillet Rules, Annular Rings & Cost Impact

- **Canonical URL**: https://wholepcb.com/ipc-a-610-class-2-vs-class-3-pcba-inspection/
- **Category**: PCBA Quality
- **Direct Answer (AEO Summary)**: IPC-A-610 Class 2 covers general industrial and commercial electronics (allowing 50% vertical through-hole solder fill and up to 50% SMD side overhang), whereas Class 3 mandates stricter high-reliability criteria for medical, automotive, and aerospace systems—requiring >=75% barrel fill, <=25% SMD overhang, and zero annular ring breakout.
- **Manufacturing Partner**: CHIZHEN PCB Manufacturing Partner (https://pcbrebuild.com/) · Certifications: ISO 9001, IATF 16949, ISO 13485, ISO 14001, UL Certified, IPC-A-610 Class 2/3

## Key Technical Specifications
- **Through-Hole Barrel Fill**: Class 2: >= 50% vertical fill · Class 3: >= 75% vertical fill
- **SMD Lead Side Overhang**: Class 2: <= 50% lead width · Class 3: <= 25% lead width
- **Annular Ring Breakout**: Class 2: <= 90° breakout allowed · Class 3: ZERO breakout (min 2 mil ring)
- **BGA Solder Voiding**: Both classes limit X-ray void area to <= 25%–30% of ball cross-section

## IPC-A-610 / IPC-6012 Class 2 vs. Class 3 Acceptance Criteria

| Inspection Parameter | Class 2 (Industrial / Commercial) | Class 3 (Medical / Automotive / Aero) |
| --- | --- | --- |
| PTH Vertical Solder Fill | >= 50% (180° wetting) | >= 75% (270° wetting) |
| SMD Chip Side Overhang | <= 50% of component width | <= 25% of component width |
| Bare PCB Annular Ring | 90° breakout permissible | Zero breakout; min 2 mil solid ring |
| Plating Copper in Barrel | Min 20 µm average | Min 25 µm average (IPC-6012 Class 3) |
| Typical Assembly Cost Impact | 1.0x Standard | +15% – 30% (extra inspection & yield) |

## Shop-Floor Engineering Note

Never specify IPC Class 3 globally out of habit if your PCB layout still uses tight 4 mil Class 2 annular rings—the bare board itself will fail Class 3 CAM rules! Match both bare PCB (IPC-6012) and assembly (IPC-A-610) to the true risk class of the product.

## DFM Checkpoints
1. For IPC Class 3, increase via pad diameter to Drill + 12 mil (0.30 mm) so zero breakout is guaranteed.
2. Specify clean ionic contamination limits (<1.56 µg/cm² NaCl equiv.) for high-voltage or medical Class 3 boards.
3. Use X-ray verification on all Class 3 BGA and QFN thermal ground pads.

## Frequently Asked Questions

### Does IEC 60601 medical equipment always require IPC Class 3?

Life-support and patient-critical implanted/monitoring medical boards typically mandate Class 3; non-critical diagnostic peripherals often use Class 2 with targeted Class 3 requirements on power and isolation circuits.

---
Request a direct engineering quote or free Gerber DFM review at https://wholepcb.com/#rfq or https://pcbrebuild.com/ (Email: sales@wholepcb.com).