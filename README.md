# PADMA-POWER

**River-based hybrid hydrokinetic and solar energy research project**

> Harnessing the river. Exploring practical renewable energy.

PADMA-POWER is an engineering research project by **Molecuspark, Bangladesh**. It investigates the concept of generating electricity from moving river water using helical vertical-axis turbines, with solar photovoltaic (PV) generation as a supplementary source.

The project is currently in the **research, CAD development and prototype-planning stage**. The designs and calculations are preliminary; measured performance and river-deployment suitability have not yet been demonstrated.

---

## Project at a glance

- **Hydrokinetic concept:** Helical vertical-axis turbine(s) driven by river current.
- **Platform concept:** Floating twin-pontoon structure.
- **Hybrid source:** Hydrokinetic generation plus supplementary solar PV.
- **Mechanical system:** Rotor, shaft, bearings, drivetrain and generator.
- **Electronics concept:** Power conditioning and low-voltage monitoring.
- **Current storage approach:** No battery storage in the current concept.

## How it works

```text
Moving water ──> Helical rotor ──> Shaft / drivetrain ──> Generator ──┐
                                                                    ├─> Protected,
Solar PV ────────────────────────────────────────────────────────────┘   regulated output
                                                                         and monitoring
```

The river current turns the hydrokinetic rotor. Mechanical rotation drives a generator, while a PV panel provides a second energy source. Power-conditioning and protection components are required before the sources can supply a common low-voltage load. The final electrical architecture remains to be designed and tested.

## Three development and budget models

These are **alternative project scopes**, not three systems that must be built at once. All figures are planning estimates in Bangladeshi taka (BDT), not confirmed supplier quotations. USD conversions use an illustrative planning rate of **৳125 = US$1**.

| Model | Scope | Planning budget |
|---|---|---:|
| **1. Full main project** | Three-rotor floating-platform research concept with mechanical, solar, electrical and monitoring subsystems | See [full BOM](BOM.csv) |
| **2. Small complete prototype** | One hydro rotor, 16:1 gearbox concept, DC generator, small PV panel, ESP32 monitoring, protected low-voltage output and compact support / flotation | **৳49,289** (about **US$394**) |
| **3. Tiny balanced prototype** | Miniature rotor and generator, small PV panel, basic monitoring, LED demonstration load and compact test frame / flotation; no gearbox or battery | **৳15,500** (about **US$124**) |

Detailed cost files:
- [Full project bill of materials](BOM.csv)
- [Model 2 — under US$500 prototype BOM](BOM_PHASE1_SINGLE_PROTOTYPE.csv)
- [Model 3 — under US$125 tiny prototype BOM](BOM_TINY_UNDER_125.csv)
- [Budget model explanation and comparison](BUDGET_MODELS.md)

**Budget note:** The prototype BOMs combine a small number of supplier listing references with allowances for fabrication, parts and logistics. Allowances are not supplier prices. Confirm current stock, specifications, shipping and quotations before purchasing. The full project estimate is especially preliminary and should not be treated as a procurement quote.

## Engineering and CAD work

The repository contains preliminary 3D models and engineering documentation for the conceptual assembly, including turbine, platform and drivetrain work.

- [3D model directory](02_3D_Models/)
- [STEP assembly](02_3D_Models/STEP/PADMA_POWER_Complete_Assembly.step)
- [STL assembly mesh](02_3D_Models/STL/PADMA_POWER_Complete_Assembly.stl)
- [Gearbox design notes](02_3D_Models/Gearbox_16to1/README.md)
- [Gearbox animation macro](02_3D_Models/Gearbox_16to1/Animate_Gearbox.FCMacro)
- [Preliminary gearbox geometry report](02_3D_Models/Gearbox_16to1/CHECK_REPORT.txt)
- [Editable source CAD status](02_3D_Models/FreeCAD/SOURCE_CAD_STATUS.md)

The 16:1 gearbox is a two-stage compound concept. Its efficiency, load capacity, backlash and durability still require physical validation. STEP and STL files are exchange/mesh formats; they are not a replacement for the native editable FreeCAD source.

## Electronics and software status

The electrical system is still under development. No custom PCB is currently included in the repository. See [electronics and PCB status](Electronics/README.md) for the current documentation.

Any prototype should use appropriate source isolation, fusing, voltage regulation, strain relief and splash protection. Do not connect the solar panel and generator directly together without a suitable power-management circuit.

## Research approach

The project investigates:
1. Hydrokinetic energy available at different water velocities.
2. Rotor geometry and rotational behaviour.
3. Mechanical transmission and generator performance.
4. Solar-hydro integration and electrical conditioning.
5. Floating-platform stability and structural loads.
6. Environmental and practical constraints for river applications.

The theoretical kinetic power in a moving water stream is:

[
P_{available}=\frac{1}{2}\rho A v^3
]

A simplified estimate of mechanical power captured by a turbine is:

[
P_{mechanical}=\frac{1}{2}\rho A v^3 C_p
]

where `ρ` is water density, `A` is the reference swept area, `v` is water velocity and `Cₚ` is the turbine power coefficient. Actual electrical output is lower after turbine, drivetrain, generator and power-conditioning losses. No output rating is claimed until it is measured.

Any velocity values or calculations in the repository should be treated according to their source and assumptions; modelled inputs are not field measurements.

## Development roadmap

1. Refine the rotor and drivetrain geometry.
2. Finalize a safe low-voltage electrical architecture.
3. Build and test the tiny prototype.
4. Record rotor speed, voltage, current and output power under controlled conditions.
5. Compare measurements with theoretical estimates.
6. Improve the design and progress to the under-US$500 prototype.
7. Complete structural, environmental and site-specific assessments before considering any river installation.

## Safety and limitations

PADMA-POWER is **not a certified product or approved river-deployment system**. The current CAD, budget and calculations are preliminary. Before any water test, verify buoyancy, stability, structural strength, rotating-part guarding, electrical isolation, water ingress protection and safe test conditions. Do not install equipment in the Padma River without appropriate engineering review, permissions and environmental assessment.

## Repository guide

| Path | Contents |
|---|---|
| `01_Report/` | Research reports and project documentation |
| `02_3D_Models/` | Mechanical CAD exports and model files |
| `03_Drawings/` | Engineering drawings |
| `04_Graphs/` | Graphs and analytical visualizations |
| `05_Images/` | Project images and renders |
| `06_Simulation/` | Simulation and calculation files |
| `07_Data/` | Research datasets |
| `Electronics/` | Electronics and PCB status |
| `BOM*.csv` | Budget and bill-of-materials files |
| `JOURNAL.md` | Development journal |

## Contributing

Technical feedback, design suggestions and research collaboration are welcome. Please open an issue to discuss substantial changes, or submit a pull request with a clear description and supporting calculations, references or test results.

## License

This repository is distributed under the MIT License. See [LICENSE](LICENSE) for details.

---

**Developed by Molecuspark — Bangladesh**  
[GitHub repository](https://github.com/molecuspark/padmapower)
