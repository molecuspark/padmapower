# PADMA-POWER — 3D Models (Revision 2)

This directory is the canonical home for the PADMA-POWER Revision 2 CAD deliverables.

## Selected engineering deliverables

| Priority | Deliverable | Folder |
|---|---|---|
| 1 | Editable native FreeCAD master assembly (.FCStd) | `FreeCAD/` |
| 2 | Complete neutral CAD assembly (.STEP) | `STEP/` |
| 3 | Individual component STEP files | `STEP/Individual_Components/` |
| 4 | Complete and individual mesh exports (.STL) | `STL/` and `STL/Individual_Components/` |
| 5 | Dimensioned drawings, assembly drawings and exploded view | `Drawings/` |
| 6 | BOM, geometry inventory and audit report | `Documentation/` |

## Required model configuration

- Three independent vertical-axis helical turbine rotors.
- Three separate helical blades per rotor; nine blades total.
- Floating twin-pontoon platform.
- Three generator/drivetrain assemblies.
- Solar PV subsystem.
- Battery pack and BMS.
- ESP32 monitoring and sensors.
- Power electronics, protection, wiring and mooring provisions.

Use the project IEEE paper, LaTeX report and approved source drawings as the engineering references. Do not treat preliminary dimensions, placeholder purchased parts, estimated masses or preliminary audit results as manufacturing approval.

## Upload naming convention

Use descriptive, stable names:
- `PADMA_POWER_MASTER_R2.FCStd`
- `PADMA_POWER_MASTER_R2.STEP`
- `PADMA_POWER_COMPLETE_ASSEMBLY.STL`
- `TECHNICAL_DRAWINGS.pdf`
- `ASSEMBLY_DRAWINGS.pdf`
- `EXPLODED_VIEW.pdf`
- `ELECTRICAL_DIAGRAM.pdf`
- `BOM.csv`
- `GEOMETRY_INVENTORY.csv`
- `FREECAD_AUDIT.txt`

## Important

The supplied audit labels the model PRELIMINARY — NOT FOR FABRICATION. Purchased-part dimensions, battery/cell selection, generator and gearbox selection, bearing details, structural checks, mooring loads, buoyancy/stability and electrical protection still require verification.

Keep Revision 1 and legacy files until the Revision 2 native model and neutral exports have been independently reviewed. Follow Hack Club Fabricate's current rules for AI assistance and disclosure.
