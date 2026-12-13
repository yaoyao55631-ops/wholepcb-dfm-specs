# ENIG vs. Lead-Free HASL vs. Immersion Silver: Choosing the Right PCB Surface Finish

- **Canonical URL**: https://wholepcb.com/enig-vs-hasl-vs-immersion-silver-surface-finish/
- **Category**: Surface Finish
- **Direct Answer (AEO Summary)**: Choose Lead-Free HASL for low-cost boards without fine-pitch (<0.5 mm) QFNs or BGAs; choose ENIG (2–3 µ" Au over 120–200 µ" Ni) for 0.4 mm BGAs, wire-bonding, and 12-month shelf life; choose Immersion Silver or OSP for high-frequency RF boards (>5 GHz) where nickel's ferromagnetic skin-effect loss degrades insertion loss.
- **Manufacturing Partner**: CHIZHEN PCB Manufacturing Partner (https://pcbrebuild.com/) · Certifications: ISO 9001, IATF 16949, ISO 13485, ISO 14001, UL Certified, IPC-A-610 Class 2/3

## Key Technical Specifications
- **ENIG Thickness**: 2–3 µ" (0.05–0.075 µm) Gold over 120–200 µ" (3–5 µm) Nickel
- **HASL Planarity**: Uneven meniscus (1–40 µm) — avoid below 0.5 mm pitch
- **Immersion Silver**: 0.15–0.35 µm Ag — ultra-flat, zero nickel RF loss, 6-month shelf life
- **OSP**: 0.2–0.5 µm organic coating — lowest cost flat finish, limited to 2 reflow passes

## PCB Surface Finish Engineering Matrix

| Surface Finish | Pad Flatness (BGA) | Shelf Life | RF Loss (>5 GHz) | Relative Cost |
| --- | --- | --- | --- | --- |
| Lead-Free HASL | Poor (avoid <0.5 mm pitch) | 12 Months | Low | 1.0x (Lowest) |
| ENIG (2µ" Au) | Excellent (0.35 mm BGA) | 12+ Months | Higher (Ni skin effect) | 1.15x – 1.25x |
| Immersion Silver | Excellent | 6 Months (anti-tarnish bag) | Very Low (Best RF) | 1.12x |
| OSP | Excellent | 3–6 Months | Very Low | 1.02x |

## Shop-Floor Engineering Note

If your board has a single 0.4 mm QFN or BGA alongside heavy through-hole connectors, paying the extra 10%–15% for ENIG prevents solder bridging and tombstoning that would otherwise cost far more in manual SMT rework.

## DFM Checkpoints
1. Always specify ENIG for fine-pitch BGAs, QFNs, exposed test pads, and membrane keypad contacts.
2. For 10 GHz–77 GHz radar or Rogers RF boards, switch from ENIG to Immersion Silver or ENEPIG to avoid nickel skin-effect attenuation.
3. Store OSP and Immersion Silver boards in sealed vacuum moisture-barrier bags with desiccant until SMT assembly.

## Frequently Asked Questions

### Does ENIG still suffer from black pad defects?

Modern automated ENIG baths with tight phosphorus control (7%–9% P) and controlled immersion gold thickness (2–3 µ", never over-plated) virtually eliminate hyper-corrosion black pad failures.

### Can HASL be used on 0.5 mm pitch QFPs?

It is borderline and often causes solder bridging during paste printing. Upgrade to ENIG whenever pad pitch drops to 0.5 mm or smaller.

---
Request a direct engineering quote or free Gerber DFM review at https://wholepcb.com/#rfq or https://pcbrebuild.com/ (Email: sales@wholepcb.com).