# PADMA-POWER Revision 2 — FreeCAD handoff

This branch is a planning and validation handoff only. It does not contain a generated replacement CAD design. The existing Revision 1 files on main remain untouched.

## Fabricate integrity
The repository's own `docs/FABRICATE_READINESS_CHECKLIST.md` records that Hack Club Fabricate prohibits AI-generated CAD design, AI-generated README/journal content and AI-generated graphics. Use AI for general explanations or troubleshooting only; author the actual CAD geometry, design decisions, README, journal entries and project graphics yourself. Disclose AI assistance in your own words. Review the current official policy before submission:
- https://fabricate.hackclub.com/docs/faq-ai-fraud
- https://fabricate.hackclub.com/docs/submitting
- https://fabricate.hackclub.com/docs/journaling
- https://fabricate.hackclub.com/docs/faq-repo-bom

## Authoritative design source
Use `01_Report/PADMA-POWER_IEEE_Paper_NANOTICS_revised.pdf` as the latest engineering baseline, not the older Full Report. The older report says battery excluded; the newer IEEE paper includes 8S LiFePO4 storage, BMS and ESP32, matching the user's latest design decision.

## Paper-specified baseline
- 3 helical vertical-axis cross-flow rotors.
- 3 separate blades per rotor; 9 blades total.
- Rotor envelope Ø300 × 600 mm; swept area 0.18 m² each, 0.54 m² total.
- NACA 0018 profile, 50 mm chord; 120° wrap per blade; approximately 62° helix angle.
- AISI 316 shaft, Ø20 mm.
- Rotor centre spacing 600 mm (2D).
- Rotor tops 250 mm below waterline.
- Two HDPE pontoons Ø400 × 3000 mm, 2000 mm centre-to-centre.
- 3:1 step-up, three-phase low-speed PMSG, three rectifiers.
- 1.6 m² PV active area, approximately 320 Wp.
- 24 V DC bus; 8S LiFePO4, 25.6 V, 120 Ah, integrated BMS.
- Hydro controller 20 A, PV MPPT 20 A, dump load ≥400 W, optional 500 W inverter.
- ESP32 monitoring with INA226, Hall RPM sensors, DS18B20, SHT31, MPU6050, load cell/HX711 and removable current meter.

## Known discrepancy
IEEE Fig. 3 labels PV outline 1.9 × 1.04 m (1.976 m²), while the abstract and system design repeatedly specify 1.6 m² and approximately 320 Wp. Resolve using the actual selected PV module datasheet before finalizing the frame.

## Dimensions that are not specified
Do not invent or label as paper-confirmed: pontoon wall thickness and internal bulkheads, deck dimensions/thickness, bearing model and fits, blade material and root/tip fasteners, generator make/model/dimensions, gearbox internal geometry, brake dimensions, battery cell form factor, enclosure dimensions/IP rating, PCB dimensions, conductor sizes, fuse ratings, cable glands, mooring line/anchor ratings, manufacturing tolerances and final materials for structural members. Select actual parts and calculate these values; until then mark them TBD.

## FreeCAD workflow
1. Install FreeCAD locally; record exact version.
2. Create a new native `.FCStd` project and author the geometry yourself.
3. Keep nine distinct blade bodies and separate rotor, shaft, bearing, pontoon, frame, generator-envelope and electrical-package components.
4. Use the paper's datum: waterline Z=0; rotors submerged; generators/electronics above water.
5. Use manufacturer STEP models for selected commercial components wherever possible.
6. Check component count, interference, clearances, valid solids, mass properties and assembly tree.
7. Create TechDraw drawings with units, scale, dimensions, materials, revision and only justified tolerances.
8. Reopen the saved FCStd and exported STEP in a fresh FreeCAD session.
9. Generate individual STL files only after geometry review; STL is a mesh and is not a substitute for native parametric CAD or STEP.
10. Complete structural, buoyancy/stability, shaft/bearing, mooring, hydrodynamic, electrical protection and environmental review before any fabrication or river deployment.

## Expected release package
- `PADMA_POWER_MASTER_R2.FCStd` — editable FreeCAD master.
- `PADMA_POWER_MASTER_R2.step` — complete STEP assembly.
- Individual component STEP/STL files.
- TechDraw PDF and DXF manufacturing drawings.
- Exploded assembly drawings.
- BOM with real selected part numbers, quantities, vendor URLs, current prices, shipping and total.
- Source notes, assumptions, review record and genuine screenshots of your own FreeCAD work.

## Legacy handling
Do not delete or overwrite Revision 1. After your own Revision 2 model is complete and reviewed, move old conceptual meshes to `LEGACY_ARCHIVE/` in a separate commit. Only then promote the new FCStd and STEP assembly to the repository's primary model links.

## Verification status
No Revision 2 geometry has been authored or verified by this planning file. A successful CAD export alone is not proof of structural, hydraulic, electrical or fabrication readiness.
