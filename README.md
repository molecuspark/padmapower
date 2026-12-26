# PADMA-POWER

**A River-Based Helical Hydrokinetic Renewable Energy Concept**

PADMA-POWER explores a floating hydrokinetic energy platform intended to convert the kinetic energy of flowing river water into electricity without requiring a dam. The concept combines helical vertical-axis turbines, a floating pontoon platform, a generator subsystem, and a solar-assisted option.

> **Project status:** Concept development and preliminary modelling. This repository does not represent a validated, fabrication-ready design or a field-tested power system.

## Project goals

- Explore a helical vertical-axis hydrokinetic turbine for river-current conditions.
- Develop an editable conceptual CAD assembly.
- Estimate available kinetic power from modelled flow velocities.
- Plan safe, controlled prototype testing and later design validation.
- Investigate a solar-assisted configuration. A battery system is outside the current project scope.

## Repository contents

| Path | Contents |
|---|---|
| `01_Report/` | Full project report PDF |
| `02_3D_Models/STL/` | Conceptual STL meshes |
| `02_3D_Models/OBJ/` | OBJ mesh interchange models |
| `02_3D_Models/SCAD/` | Editable OpenSCAD assembly source |
| `03_Drawings/` | System block diagram |
| `04_Graphs/` | Theoretical power-density charts |
| `05_Images/` | Concept poster and 3D preview |
| `06_Simulation/` | Preliminary Python calculator |
| `07_Data/` | Modelled velocity values and derived power density |
| `docs/` | Engineering status and validation requirements |

## Preliminary model data

The current dataset contains three **modelled values**, not Padma River field measurements:

| Velocity (m/s) | Available kinetic power density (W/m²) |
|---:|---:|
| 0.4974 | 61.53 |
| 0.5185 | 69.70 |
| 1.1850 | 832.00 |

The calculation is `P/A = 0.5 × ρ × v³`, using assumed freshwater density `ρ = 1000 kg/m³`. This is the kinetic power passing through a swept area per unit area before turbine extraction losses. It is **not** measured or predicted electrical output.

## Open the CAD source

Open `02_3D_Models/SCAD/PADMA_POWER_Assembly.scad` with [OpenSCAD](https://openscad.org/). The dimensions are provisional visualisation assumptions, not approved fabrication dimensions.

## Important engineering limitations

- Rotor geometry is conceptual and has not been validated as a hydrodynamic blade profile.
- Dimensions and assembly geometry are illustrative.
- Generator rating, bearings, fasteners, electrical protection, material specifications, and manufacturing tolerances are not finalized.
- No validated CFD results, field measurements, measured electrical output, or experimental efficiency are claimed.
- The floating platform has not been validated for buoyancy, stability, mooring, debris impact, fatigue, or navigation safety.

Do not deploy this concept in a river based on these files. Real-world testing or deployment requires qualified engineering review, site-specific hydraulic measurements, structural and mooring analysis, environmental and navigation assessment, and electrical safety provisions. Begin with a controlled laboratory or flume test.

## Planned next steps

1. Confirm design requirements and site-specific flow data.
2. Finalize a dimensioned rotor and blade profile.
3. Complete mechanical and electrical integration in CAD.
4. Produce a verified bill of materials and wiring diagram.
5. Conduct controlled prototype tests and document measured RPM, torque, voltage, current, and flow velocity.
6. Compare measured results with the theoretical model and revise the design.

## Project journal

Document actual design changes, tests, failures, and decisions with dated photographs. Do not describe planned work as completed work, and clearly distinguish simulated, calculated, and experimentally measured results.

## License

The repository currently uses the MIT License. Review whether this license matches the intended licensing of hardware CAD and other project assets before public release. A dedicated open-hardware license may be more appropriate for hardware design files.
