# PADMA-POWER

**A floating hybrid renewable-energy research concept combining river-current hydrokinetic generation with solar photovoltaic power.**

> Harnessing the River. Powering the Future.

[![Project](https://img.shields.io/badge/Project-Renewable%20Energy-16A085)](https://github.com/molecuspark/padmapower)
[![CAD](https://img.shields.io/badge/CAD-3D%20Design-6C5CE7)](02_3D_Models)
[![Status](https://img.shields.io/badge/Status-Research%20%26%20Development-orange)](#project-status)

## Overview

PADMA-POWER investigates a small floating system that converts part of the kinetic energy in flowing water into mechanical rotation and then electricity. A solar PV source is proposed as a supplementary source. The work currently focuses on research, CAD development, preliminary engineering checks, and planning a controlled prototype.

The project is inspired by river conditions in Bangladesh, including the Padma River. It is not a completed or approved river installation.

## How it works

```text
Moving water -> Helical hydrokinetic rotor -> Shaft / drivetrain
                                              |
                                              v
Solar PV --------------------------------> Power conditioning
                                              |
                                              v
                                  Low-voltage electrical load
                                              |
                                              v
                                  Monitoring / measurements
```

The hydrokinetic rotor extracts a portion of the kinetic energy in the water. A generator converts mechanical power to electrical power. The solar panel provides a separate supplementary electrical input. The sources require suitable isolation and power conditioning; they must not simply be wired together.

## Project status

**Current status: conceptual design and prototype preparation.**

- Helical vertical-axis turbine and floating platform concepts have been modelled.
- The full assembly STEP and STL exports are stored under `02_3D_Models/STEP/` and `02_3D_Models/STL/`.
- The editable FreeCAD master source is available in the project archive as `PADMA_POWER_MASTER_R2.FCStd`; it still needs to be uploaded as a standalone repository file.
- A two-mesh compound 16:1 gearbox concept has been modelled separately; its performance has not been validated.
- Generator output, turbine efficiency, structural durability, flotation and electrical behaviour still require physical testing.
- No custom PCB has been designed.
- The native FreeCAD source project (.FCStd) is not yet in the main branch.

## Onshape CAD models

The following live Onshape documents are provided as browser-viewable CAD references for the current model work:

- **Assembly — Turbine Mode:** [Open the Onshape turbine-mode assembly](https://cad.onshape.com/documents/467b94a8369637a89d8fdf1c/w/7bf6034e2beb11711a355ee7/e/56e67f134a28d5a157e3ff1e)
- **Additional Onshape CAD document:** [Open the second Onshape CAD document](https://cad.onshape.com/documents/e4d543009df1291a6383d308/w/6e7701ecebe61a193ec2eeeb/e/b0a354779b14cde793a4db44)

These links open the documents in Onshape. They are reference links and do not replace the native editable FreeCAD source files or the repository's downloadable STEP/STL exports.

## Budget models

The repository documents three alternative build scopes. Values are planning estimates, not supplier quotations. USD conversions use an illustrative planning rate of BDT 125 per USD.

| Model | Planning budget | Scope |
|---|---:|---|
| Full main project | See [full BOM](BOM.csv) | Three-rotor floating concept, PV and supporting systems |
| Small complete prototype | BDT 49,289 (about $394) | One rotor, gearbox concept, generator, PV and monitoring |
| Tiny demonstration prototype | BDT 15,500 (about $124) | Miniature rotor, generator, small PV, basic monitoring and LED load |

Details: [BUDGET_MODELS.md](BUDGET_MODELS.md), [under-$500 BOM](BOM_PHASE1_SINGLE_PROTOTYPE.csv), and [under-$125 BOM](BOM_TINY_UNDER_125.csv).

## Repository map

| Folder / file | Contents |
|---|---|
| [01_Report](01_Report/) | Research and project reports |
| [02_3D_Models](02_3D_Models/) | STEP, STL and mechanical model files |
| [03_Drawings](03_Drawings/) | Drawings and engineering diagrams |
| [04_Graphs](04_Graphs/) | Graphs and analytical visualizations |
| [05_Images](05_Images/) | Project images and renders |
| [06_Simulation](06_Simulation/) | Preliminary simulations and calculations |
| [07_Data](07_Data/) | Research data |
| [CAD](CAD/) | CAD source and revision material |
| [Electronics](Electronics/) | Electronics and PCB source status |
| [BOM.csv](BOM.csv) | Main bill of materials |
| [JOURNAL.md](JOURNAL.md) | Development journal |
| [LICENSE](LICENSE) | MIT License |

## Fabrication review checklist

- [x] Root-level [BOM.csv](BOM.csv) with component register and Bangladesh supplier-search references.
- [x] Complete assembly [STEP](02_3D_Models/STEP/PADMA_POWER_Complete_Assembly.step) and [STL](02_3D_Models/STL/PADMA_POWER_Complete_Assembly.stl) exports are in the model folders.
- [ ] Native editable FreeCAD source: upload [`PADMA_POWER_MASTER_R2.FCStd`](02_3D_Models/FreeCAD/PADMA_POWER_MASTER_R2.FCStd) from the supplied `PADMA_POWER_MASTER_R2.zip`; see [CAD source upload instructions](02_3D_Models/FreeCAD/SOURCE_CAD_STATUS.md).
- [ ] Custom PCB schematic, layout and Gerbers: no custom PCB has been designed; see [PCB source status](Electronics/README.md).
- [x] Full assembly STEP and STL exports are organized in dedicated folders.
- [x] Root-level [JOURNAL.md](JOURNAL.md) with a project-image reference.

## Engineering limitations and safety

All CAD, calculations and budget figures are preliminary. They do not establish measured electrical output, certified structural strength, hydrodynamic performance, or deployment readiness. River current, debris, sediment, navigation, mooring, ecosystem effects and local permissions must be assessed before any field deployment.

Prototype testing should begin at low voltage in a controlled, supervised environment. Check flotation and stability, water ingress protection, electrical isolation, fusing and mechanical loads before any water test. Do not deploy this prototype in the Padma River based only on the current design package.

## Development priorities

1. Upload the actual editable FreeCAD source and dependencies.
2. Finalize the small prototype mechanical and electrical design.
3. Build and test a controlled prototype.
4. Record rotor speed, voltage, current and output power under repeatable conditions.
5. Compare measurements with calculations and refine the design.
6. Investigate CFD, structural durability and environmental constraints.

## Contributing

Technical feedback, documented design improvements and research collaboration are welcome. Open an issue before substantial changes, and include calculations, references or test results where relevant.

## License

Distributed under the [MIT License](LICENSE).

---

**Developed by Molecuspark — Bangladesh.**
