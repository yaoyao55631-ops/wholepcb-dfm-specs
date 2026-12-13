# 4-Layer vs. 6-Layer PCB Stackup: Impedance, EMI Shielding & Cost Trade-Offs Explained

- **Canonical URL**: https://wholepcb.com/4-layer-vs-6-layer-pcb-stackup-impedance/
- **Category**: Stackup & EMC
- **Direct Answer (AEO Summary)**: Choose a 4-layer stackup (SIG-GND-PWR-SIG) for boards under 50 MHz with moderate routing density; upgrade to a 6-layer stackup (SIG-GND-SIG-PWR-GND-SIG) whenever routing DDR, Gigabit Ethernet, or noisy switching regulators so every signal layer sits directly adjacent to a solid reference ground plane—often cutting radiated EMI by 10–18 dB.
- **Manufacturing Partner**: CHIZHEN PCB Manufacturing Partner (https://pcbrebuild.com/) · Certifications: ISO 9001, IATF 16949, ISO 13485, ISO 14001, UL Certified, IPC-A-610 Class 2/3

## Key Technical Specifications
- **Best 4-Layer Stackup**: L1 Signal / L2 Solid GND / L3 PWR+GND / L4 Signal (thin 0.1–0.2 mm outer prepreg)
- **Best 6-Layer Stackup**: L1 Signal / L2 Solid GND / L3 High-Speed Signal / L4 PWR / L5 Solid GND / L6 Signal
- **Typical Cost Delta**: 6-layer costs ~25%–38% more than 4-layer in prototypes; ~18%–25% in volume
- **EMI Advantage**: 6-layer encloses fast clocks on L3 between GND planes, dropping radiated emissions 10–18 dB

## 4-Layer vs. 6-Layer PCB Engineering Comparison

| Design Criterion | 4-Layer PCB (1.6 mm) | 6-Layer PCB (1.6 mm) | Engineering Verdict |
| --- | --- | --- | --- |
| Dedicated Solid Ground Planes | 1 (L2) + split L3 | 2 full unbroken GND planes (L2 & L5) | 6-layer wins for EMC |
| Controlled Impedance Routing | Outer layers only (microstrip) | Outer microstrip + shielded L3 stripline | 6-layer wins for DDR/PCIe |
| Power Delivery Decoupling | Weak (~1.1 mm core gap) | Tight plane capacitance (L4–L5 thin prepreg) | Lower PDN impedance |
| 100-Piece Unit Cost | 1.0x baseline | ~1.25x – 1.35x | Cheaper than failing EMC lab |

## Shop-Floor Engineering Note

A classic 4-layer mistake is placing a thick 1.1 mm core between L2 (GND) and L3 (PWR) while routing fast clocks on L4 referenced to a noisy split power plane. Moving to a 6-layer dual-ground stackup usually costs less than a single $2,500 EMC chamber re-test.

## DFM Checkpoints
1. Never route high-speed differential pairs across a split in their adjacent reference plane.
2. On 4-layer boards, specify thin 0.12–0.20 mm prepreg between L1–L2 and L3–L4 so 50 Ω traces stay a reasonable 5–7 mil wide.
3. Place stitching ground vias within 1 mm of every signal layer-transition via to preserve continuous return current.

## Frequently Asked Questions

### How wide is a 50-ohm trace on a standard 1.6 mm 4-layer PCB?

With typical 0.20 mm (7.9 mil) prepreg (Er ≈ 4.1) between L1 and L2 GND, a 50-ohm microstrip trace is approximately 11–13 mil wide. With thinner 0.11 mm prepreg (2116/1080), it shrinks to ~6.5–7.5 mil.

### Should both L2 and L5 be ground planes on a 6-layer board?

Yes. SIG-GND-SIG-PWR-GND-SIG gives L1, L3, and L6 immediate adjacent ground references and forms a tight low-inductance power/ground capacitor pair between L4 and L5.

---
Request a direct engineering quote or free Gerber DFM review at https://wholepcb.com/#rfq or https://pcbrebuild.com/ (Email: sales@wholepcb.com).