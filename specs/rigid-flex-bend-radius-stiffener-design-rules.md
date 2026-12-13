# Rigid-Flex PCB Bend Radius, Coverlay & Stiffener Design Rules to Prevent Trace Cracking

- **Canonical URL**: https://wholepcb.com/rigid-flex-bend-radius-stiffener-design-rules/
- **Category**: Flex & Rigid-Flex
- **Direct Answer (AEO Summary)**: To prevent copper trace cracking in flexible PCBs, maintain a minimum bend radius of 6× total flex thickness for static bend-to-install assemblies and 10–12× for dynamic flexing, use rolled-annealed (RA) copper on a single neutral-axis layer in dynamic zones, and overlap stiffeners at least 1.0 mm past the coverlay opening edge.
- **Manufacturing Partner**: CHIZHEN PCB Manufacturing Partner (https://pcbrebuild.com/) · Certifications: ISO 9001, IATF 16949, ISO 13485, ISO 14001, UL Certified, IPC-A-610 Class 2/3

## Key Technical Specifications
- **Static Min Bend Radius**: >= 6 × total flex thickness (e.g., 0.12 mm flex -> >= 0.75 mm radius)
- **Dynamic Min Bend Radius**: >= 10–12 × total flex thickness (100,000+ flex cycles)
- **ZIF Contact Thickness**: 0.30 mm ±0.03 mm total (Flex + PI stiffener + adhesive)
- **Stiffener Overlap Rule**: Extend stiffener >= 1.0 mm beyond SMT pads & coverlay transitions

## FPC Stiffener Selection Guide

| Stiffener Material | Standard Thickness | Best Application | Cost Level |
| --- | --- | --- | --- |
| Polyimide (PI) | 0.05 – 0.25 mm | ZIF / FPC connector insertion fingers (0.30 mm total) | Low |
| FR-4 Epoxy Glass | 0.20 – 1.60 mm | Rigid support behind SMT connectors & passive arrays | Low |
| 304 Stainless Steel | 0.10 – 0.50 mm | Ultra-thin flatness under BGA, cameras, or high-stress mounts | Medium |
| Aluminum | 0.30 – 1.00 mm | Local heat dissipation behind high-power LED/sensor flex | Medium |

## Shop-Floor Engineering Note

Avoid terminating a rigid FR-4 stiffener right along the exact same line as the edge of a coverlay opening—that creates a razor-sharp stress riser that shears copper traces during assembly handling. Offset the stiffener edge by at least 1.0–1.5 mm and add an epoxy strain-relief bead if the flex bends sharply at exit.

## DFM Checkpoints
1. Add teardrop fillets to every pad transitioning into a flex trace.
2. Use hatched copper pours (45° cross-hatch, ~40%–50% fill) instead of solid copper ground planes inside bend zones.
3. Keep plated vias at least 1.5 mm away from both rigid-to-flex boundaries and stiffener edges.

## Frequently Asked Questions

### Can a 2-layer flex circuit be used for continuous dynamic flexing?

Only if bend radius is generous (>=12×) and traces are staggered cleanly; for extreme 500,000+ cycle dynamic hinges, use a 1-layer RA copper flex placed right on the neutral bend axis.

---
Request a direct engineering quote or free Gerber DFM review at https://wholepcb.com/#rfq or https://pcbrebuild.com/ (Email: sales@wholepcb.com).