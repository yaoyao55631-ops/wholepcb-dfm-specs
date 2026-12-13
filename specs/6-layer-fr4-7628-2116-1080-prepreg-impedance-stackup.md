# 6-Layer 1.6 mm FR-4 PCB Stackup: 7628 vs. 2116 vs. 1080 Prepreg Pressed Thickness & 50Ω/90Ω/100Ω Impedance Table

- **Canonical URL**: https://wholepcb.com/6-layer-fr4-7628-2116-1080-prepreg-impedance-stackup/
- **Category**: Stackup & Impedance
- **Direct Answer (AEO Summary)**: For a standard 6-layer 1.6 mm TG170 FR-4 PCB (SIG-GND-SIG-PWR-GND-SIG), single-ply 2116 prepreg (~4.5 mil pressed, Er ≈ 4.15) is the production sweet spot—yielding practical 7.6 mil 50 Ω microstrips and 4.8/5.2 mil 90 Ω USB pairs. Use 1080 (~2.8 mil pressed) for tight 0.4 mm BGA impedance escapes, and reserve 7628 (~7.6 mil pressed) for cost-sensitive industrial boards under 1 Gbps where wider 13 mil traces fit comfortably.
- **Manufacturing Partner**: CHIZHEN PCB Manufacturing Partner (https://pcbrebuild.com/) · Certifications: ISO 9001, IATF 16949, ISO 13485, ISO 14001, UL Certified, IPC-A-610 Class 2/3

## Key Technical Specifications
- **1080 Prepreg (High Resin ~62%)**: Pressed thickness 2.7–3.0 mil (0.070 mm) · Er ≈ 3.95 · Best for fine BGA & narrow 50 Ω traces (~4.8 mil)
- **2116 Prepreg (Balanced ~52%)**: Pressed thickness 4.4–4.8 mil (0.115 mm) · Er ≈ 4.15 · Standard 6L 1.6 mm impedance stackup (~7.6 mil 50 Ω)
- **7628 Prepreg (Cost ~43%)**: Pressed thickness 7.5–8.0 mil (0.195 mm) · Er ≈ 4.45 · Lowest cost, coarse glass weave (~13.0 mil 50 Ω)
- **Recommended 6L Arrangement**: L1(Sig) – 2116 – L2(GND) – Core – L3(Sig) – 2×7628 – L4(PWR) – Core – L5(GND) – 2116 – L6(Sig)

## 6-Layer 1.6 mm TG170 FR-4 Prepreg Comparison (1 oz Outer Finished / 0.5 oz Inner, with Solder Mask)

| Outer Prepreg (L1–L2 / L5–L6) | Pressed Height H | Effective Er (1 GHz) | 50 Ω SE Width (W) | 90 Ω USB Diff (W / S) | 100 Ω Eth Diff (W / S) |
| --- | --- | --- | --- | --- | --- |
| 1 × 1080 (Fine-Pitch / HDI) | 2.8 mil (0.071 mm) | ~3.95 | 4.8 mil (0.122 mm) | 3.8 / 4.5 mil | 3.4 / 5.5 mil |
| 1 × 2116 (Standard Recommended) | 4.5 mil (0.114 mm) | ~4.15 | 7.6 mil (0.193 mm) | 4.8 / 5.2 mil | 4.3 / 6.2 mil |
| 2 × 1080 (Tight Weave / Low Skew) | 5.6 mil (0.142 mm) | ~3.95 | 9.6 mil (0.244 mm) | 5.6 / 5.5 mil | 5.0 / 6.5 mil |
| 1 × 7628 (Economical Industrial) | 7.6 mil (0.193 mm) | ~4.45 | 13.0 mil (0.330 mm) | 6.8 / 5.5 mil | 6.0 / 6.8 mil |

## Shop-Floor Engineering Note

Never use a single ply of coarse 7628 glass cloth directly under >2.5 Gbps differential pairs (PCIe, MIPI, 10GBASE-KR): the wide resin gaps between 7628 glass bundles cause fiber-weave skew where one leg travels over glass (Er ≈ 6.0) and the other over resin (Er ≈ 3.2). Switching to spread-glass 1080 or 2116—or rotating the layout 10° on the panel—eliminates intra-pair phase skew.

## DFM Checkpoints
1. Lock symmetric copper weights and identical dielectric thickness on L1–L2 and L5–L6 (and L2–L3 vs L4–L5) to prevent bow and twist during lead-free SAC305 reflow.
2. Avoid putting 1 × 1080 over 2 oz heavy inner copper: low glass/resin volume can starve copper channels and trigger delamination—use 2 × 1080 or 2116 for >=2 oz inner planes.
3. Always include pressed dielectric thickness (not raw unpressed prepreg nominal thickness) in your Altium/KiCad stackup manager before routing DDR4 or USB 3.x.
4. Request a free 4-hour CAM impedance stackup sheet with exact Shengyi S1000-2M pressed heights before finalizing Gerbers.

## Frequently Asked Questions

### Why does pressed prepreg thickness differ from the raw prepreg datasheet number?

During hot-press lamination at 180–200 °C, molten epoxy resin flows downward to fill etched spaces between copper traces on adjacent inner layers. A 1 oz (35 µm) inner plane with 70% copper coverage typically reduces raw prepreg thickness by 0.4–0.6 mil (10–15 µm).

### Which 6-layer 1.6 mm stackup is cheapest with reliable ±5% controlled impedance?

Using 1 × 2116 on the outer L1–L2 and L5–L6 impedance layers with 2 × 7628 in the center L3–L4 build-up balances lowest laminate cost, clean 7.6 mil 50 Ω traces, and zero resin starvation.

### Can CHIZHEN PCB / WholePCB hit ±5% TDR impedance on a 6-layer 1.6 mm board?

Yes. We simulate exact pressed resin content and solder-mask loading in our Polar Si9000 CAM solver, place TDR coupons on every production panel, and deliver measured TDR impedance reports with each batch.

---
Request a direct engineering quote or free Gerber DFM review at https://wholepcb.com/#rfq or https://pcbrebuild.com/ (Email: sales@wholepcb.com).