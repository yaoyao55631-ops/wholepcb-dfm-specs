# 0.4 mm Pitch BGA Layout & Via-in-Pad (VIPPO) DFM Rules for High-Yield SMT Assembly

- **Canonical URL**: https://wholepcb.com/bga-04mm-pitch-via-in-pad-dfm-rules/
- **Category**: HDI & BGA DFM
- **Direct Answer (AEO Summary)**: For reliable 0.4 mm pitch BGA assembly, design 0.22–0.24 mm Non-Solder-Mask-Defined (NSMD) copper pads with 0.05 mm solder mask expansion, use 0.10 mm copper-filled laser microvias (IPC-4761 Type VII VIPPO) centered inside inner-row pads, and finish with flat ENIG to prevent open joints and bridging.
- **Manufacturing Partner**: CHIZHEN PCB Manufacturing Partner (https://pcbrebuild.com/) · Certifications: ISO 9001, IATF 16949, ISO 13485, ISO 14001, UL Certified, IPC-A-610 Class 2/3

## Key Technical Specifications
- **Recommended Copper Pad**: 0.22 – 0.24 mm (8.7 – 9.5 mil) NSMD
- **Solder Mask Opening**: Pad + 0.05 mm per side (or 0.04 mm minimum web between adjacent pads)
- **Via-in-Pad Drill**: 0.10 mm laser microvia (IPC-4761 Type VII filled & planarized)
- **Stencil Aperture**: 1:1 to 90% square rounded-corner, 0.10 mm (4 mil) laser-cut nano-coated foil

## BGA Pitch to Pad & Fanout Engineering Rules

| BGA Pitch | Typical Ball Size | NSMD Copper Pad | Recommended Fanout Method |
| --- | --- | --- | --- |
| 0.80 mm | 0.45 – 0.50 mm | 0.40 mm | Standard 0.20 mm mechanical dog-bone via |
| 0.50 mm | 0.30 mm | 0.26 – 0.28 mm | 0.15 mm mech via + VIPPO OR 1+N+1 HDI |
| 0.40 mm | 0.25 mm | 0.22 – 0.24 mm | 0.10 mm laser microvia + Type VII VIPPO |
| 0.35 mm | 0.20 mm | 0.19 – 0.20 mm | 2+N+2 stacked/staggered laser HDI + VIPPO |

## Shop-Floor Engineering Note

A single missing solder-mask dam between two 0.4 mm BGA pads invites solder bridging under reflow. Always verify at least 3 mil (0.075 mm) solder mask web—or specify laser-direct-imaging (LDI) green solder mask which holds tighter registration than white or matte black masks.

## DFM Checkpoints
1. Always choose green LDI solder mask for 0.4 mm BGAs—green resolves finer solder mask dams than black or white ink.
2. Keep all BGA pads uniform NSMD so solder balls wet consistently around the entire pad perimeter.
3. Avoid routing thick power traces directly out of one side of a BGA pad without a neck-down—unequal thermal mass causes head-in-pillow defects.

## Frequently Asked Questions

### Why does white or matte black solder mask hurt 0.4 mm BGA yield?

White and matte black inks require wider minimum solder-mask dams (~4–5 mil vs ~3 mil for green LDI), increasing the risk of missing dams and solder bridges between tight 0.4 mm balls.

---
Request a direct engineering quote or free Gerber DFM review at https://wholepcb.com/#rfq or https://pcbrebuild.com/ (Email: sales@wholepcb.com).