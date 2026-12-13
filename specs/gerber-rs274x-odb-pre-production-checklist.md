# 10-Point Gerber RS-274X, ODB++ & BOM Release Checklist to Eliminate Factory CAM Holds

- **Canonical URL**: https://wholepcb.com/gerber-rs274x-odb-pre-production-checklist/
- **Category**: CAM & Gerber Prep
- **Direct Answer (AEO Summary)**: Over 70% of PCB and PCBA engineering holds happen because of five preventable export mistakes: missing board-outline cutouts, mismatched Excellon drill zeros/units, unlabelled impedance layers, missing Pin-1 markers on assembly drawings, or vague BOM part numbers without exact Manufacturer Part Numbers (MPNs).
- **Manufacturing Partner**: CHIZHEN PCB Manufacturing Partner (https://pcbrebuild.com/) · Certifications: ISO 9001, IATF 16949, ISO 13485, ISO 14001, UL Certified, IPC-A-610 Class 2/3

## Key Technical Specifications
- **Preferred Bare PCB Formats**: ODB++ (best), Gerber X2, or Gerber RS-274X + Excellon 2:4/2:5 Drill
- **Preferred PCBA Files**: Excel/CSV BOM (MPN + RefDes + Qty), Pick-and-Place CSV, Assembly PDF
- **Slot & Cutout Rule**: Draw plated/non-plated slots on dedicated mechanical layer with clear callout
- **Min Silkscreen Stroke**: Width >= 5 mil (0.125 mm), Height >= 32 mil (0.8 mm) for crisp readability

## Most Frequent Factory CAM Hold Causes & 2-Minute Fixes

| Hold Cause | Symptom in CAM Review | 2-Minute Fix Before Export |
| --- | --- | --- |
| Drill / Copper Offset | Drill holes scaled 10× or shifted off pads | Export Excellon in exact same units (mm/inch) & 2:4 format as Gerbers |
| Missing Board Outline | No closed contour on GKO / Edge.Cuts | Draw a single closed zero-overlap outline on Edge.Cuts / Mechanical 1 |
| Ambiguous Slots | Oval slots drawn only as silkscreen lines | Place milled slots on mechanical layer and mark Plated vs Non-Plated |
| Incomplete BOM | Generic '10uF 0805' with no voltage/dielectric | Add full MPN (e.g. Murata GRM21BR61E106KA73L) + DNP flags |

## Shop-Floor Engineering Note

Exporting ODB++ (or IPC-2581) from Altium Designer, KiCad 8+, or Cadence Allegro eliminates almost all Excellon drill-format mismatches because copper layers, drills, netlist, stackup, and component centroids are bundled into a single unambiguous package.

## DFM Checkpoints
1. Always open your exported Gerber zip in an independent viewer (like Gerbv or KiCad Gerber Viewer) before uploading.
2. Include an IPC-D-356 netlist file so our flying-probe testers verify electrical connectivity against your schematic netlist, not just the copper artwork.
3. Clearly mark any edge-plated castellations, gold fingers (with 30°/45° bevel), or countersunk mounting holes on a fab drawing PDF.

## Frequently Asked Questions

### Should I zip Gerber and drill files into one archive?

Yes. Put all Gerber copper/mask/silkscreen layers, Excellon drill files, and your fabrication drawing PDF into a single .zip archive; attach your BOM (.xlsx/.csv) and Pick-and-Place file alongside it for PCBA.

---
Request a direct engineering quote or free Gerber DFM review at https://wholepcb.com/#rfq or https://pcbrebuild.com/ (Email: sales@wholepcb.com).