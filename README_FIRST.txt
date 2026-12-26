PADMA-POWER PROJECT PACKAGE
===========================

CONTENTS
--------
01_Report/
  PADMA_POWER_Full_Report.pdf
02_3D_Models/
  STL/  Conceptual rotor, platform, pontoons, panel and assembly meshes
  OBJ/  Editable mesh interchange models
  SCAD/ Parameterized OpenSCAD assembly source
03_Drawings/
  System block diagram
04_Graphs/
  Theoretical power-density charts
05_Images/
  Generated concept poster and 3D preview
06_Simulation/
  Preliminary Python calculator
07_Data/
  CSV of previously modelled velocity values and derived power density

IMPORTANT ENGINEERING STATUS
----------------------------
This is a concept-development package, not a validated engineering design.
No verified final rotor dimensions, blade profile, material specifications,
generator rating, measured output, CFD results, or field measurements were
available. The 3D dimensions are provisional visualisation assumptions only.
The three velocity values (0.5185, 1.1850, 0.4974 m/s) are previously modelled
values, not confirmed Padma River field measurements.

Power-density graph uses P/A = 0.5*rho*v^3 with freshwater density assumed
as 1000 kg/m^3. It represents available kinetic power per unit swept area,
NOT electrical output. No turbine power coefficient or efficiency is assumed.

BATTERY SYSTEM
--------------
Excluded from the current project scope as requested.

MODEL FILES
-----------
STL: suitable for viewing/printing workflows, but meshes are conceptual.
OBJ: mesh interchange files.
SCAD: editable parametric OpenSCAD source. Dimensions are in millimetres.
The SCAD file can be opened in OpenSCAD and exported to STL.

SAFETY / DEPLOYMENT
-------------------
Do not deploy in a river based on these files. Real deployment requires
hydraulic surveys, structural analysis, mooring design, navigation review,
environmental assessment, electrical protection, and qualified engineering
approval. These models are not fabrication-ready.
