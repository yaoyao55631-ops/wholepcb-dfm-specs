# 50Ω, 90Ω & 100Ω PCB Impedance Control: Microstrip Formulas, Dielectric Er & Glass Weave Rules

- **Canonical URL**: https://wholepcb.com/pcb-trace-width-impedance-design-rules/
- **Category**: High-Speed & Calculator
- **Direct Answer (AEO Summary)**: Controlled impedance depends primarily on four physical variables: trace width (W), dielectric height to the reference plane (H), copper thickness (T), and effective resin dielectric constant (Er ≈ 3.8–4.3 for FR-4). Always lock the factory's actual pressed prepreg thickness before routing high-speed pairs.
- **Manufacturing Partner**: CHIZHEN PCB Manufacturing Partner (https://pcbrebuild.com/) · Certifications: ISO 9001, IATF 16949, ISO 13485, ISO 14001, UL Certified, IPC-A-610 Class 2/3

## Key Technical Specifications
- **50 Ω Single-Ended**: RF antennas, DDR clocks, SPI >25 MHz, general high-speed buses
- **90 Ω Differential**: USB 2.0 High-Speed (480 Mbps), USB 3.x SuperSpeed
- **100 Ω Differential**: 1000BASE-T Ethernet, LVDS, HDMI, MIPI CSI/DSI, SATA
- **85 Ω Differential**: PCIe Gen 3/4/5, high-speed SerDes server links

## Common High-Speed Interface Target Impedances

| Interface Standard | Target Impedance | Typical Tolerance | Length Matching Rule |
| --- | --- | --- | --- |
| USB 2.0 / USB 3.2 | 90 Ω Differential | ±10% (USB 2) / ±5% (USB 3) | < 0.15 mm intra-pair skew |
| Gigabit Ethernet (MDI) | 100 Ω Differential | ±10% | < 0.25 mm intra-pair skew |
| HDMI / LVDS / MIPI | 100 Ω Differential | ±5% – ±10% | < 0.12 mm intra-pair skew |
| PCIe Gen 3 / Gen 4 | 85 Ω Differential | ±5% (TDR Mandatory) | < 0.10 mm intra-pair skew |
| 50 Ω RF / Wi-Fi / 4G / GPS | 50 Ω Coplanar Waveguide | ±5% | Keep GND via fence λ/10 |

## Shop-Floor Engineering Note

Solder mask over an outer microstrip trace drops impedance by 2–4 ohms because green solder mask has an Er of ~3.3–3.5 replacing air (Er = 1.0). Our CAM stackup solver automatically models solder-mask thickness so your measured TDR matches target ohms right on the nose.

## DFM Checkpoints
1. Use our free IPC-2221 & Microstrip Impedance Calculator to estimate initial trace widths before starting layout.
2. Always include a dedicated Impedance Table on your fabrication drawing specifying Layer, Trace Width, Spacing, Reference Plane, and Target Ohms.
3. Allow the PCB fabricator ±10% trace-width adjustment freedom during CAM to hit your exact ±5% TDR target.

## Frequently Asked Questions

### Does copper roughness affect impedance above 5 GHz?

Yes. Standard RTF copper increases high-frequency insertion loss; specify VLP/HVLP low-profile copper foil with Megtron 6 or Rogers laminates above 5–10 GHz.

---
Request a direct engineering quote or free Gerber DFM review at https://wholepcb.com/#rfq or https://pcbrebuild.com/ (Email: sales@wholepcb.com).