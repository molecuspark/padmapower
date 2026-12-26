PADMA-POWER PROJECT PACKAGE

CONTENTS
--------
CAD/Source/
  Editable OpenSCAD concept assembly
Simulation/
  Preliminary Python power-density calculator
Data/
  CSV of previously modelled velocity values and derived power density
docs/
  Engineering status and limitations

PACKAGE FILES STILL TO ADD
--------------------------
The original working package also contains:
- Full project report PDF
- STL and OBJ conceptual meshes
- System block diagram
- Theoretical power-density graphs
- Concept poster and 3D preview

These binary assets have not yet been committed to this repository.

IMPORTANT ENGINEERING STATUS
----------------------------
This is a concept-development package, not a validated engineering design.
No verified final rotor dimensions, blade profile, material specifications,
generator rating, measured output, CFD results, or field measurements were
available. The 3D dimensions are provisional visualisation assumptions only.
The three velocity values (0.5185, 1.1850, 0.4974 m/s) are previously modelled
values, not confirmed Padma River field measurements.

Power density uses P/A = 0.5*rho*v^3 with freshwater density assumed as
1000 kg/m^3. It represents available kinetic power per unit swept area,
NOT electrical output. No turbine power coefficient or efficiency is assumed.

BATTERY SYSTEM
--------------
Excluded from the current project scope as requested.

SAFETY / DEPLOYMENT
-------------------
Do not deploy in a river based on these files. Real deployment requires
hydraulic surveys, structural analysis, mooring design, navigation review,
environmental assessment, electrical protection, and qualified engineering
approval. These models are not fabrication-ready.