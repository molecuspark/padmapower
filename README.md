# 🌊 PADMA-POWER

### River-Based Helical Hydrokinetic Renewable Energy Project

```{=html}
<p align="center">
```
`<strong>`{=html}Harnessing the River. Powering the
Future.`</strong>`{=html}
```{=html}
</p>
```
```{=html}
<p align="center">
```
`<img src="05_Images/PADMA_POWER_Concept_Poster.png" alt="PADMA-POWER project concept poster" width="850">`{=html}
```{=html}
</p>
```
```{=html}
<p align="center">
```
`<img src="https://img.shields.io/badge/Project-Renewable%20Energy-16A085?style=for-the-badge" alt="Renewable Energy">`{=html}
`<img src="https://img.shields.io/badge/Technology-Hydrokinetic-2471A3?style=for-the-badge" alt="Hydrokinetic">`{=html}
`<img src="https://img.shields.io/badge/CAD-3D%20Modeling-8E44AD?style=for-the-badge" alt="3D Modeling">`{=html}
`<img src="https://img.shields.io/badge/Status-Research%20%26%20Development-E67E22?style=for-the-badge" alt="Research and Development">`{=html}
`<img src="https://img.shields.io/badge/License-MIT-green?style=for-the-badge" alt="MIT License">`{=html}
```{=html}
</p>
```

------------------------------------------------------------------------

## 1. Overview

**PADMA-POWER** is a renewable-energy engineering research project
exploring river-based hydrokinetic electricity generation using helical
vertical-axis turbines.

Inspired by the water-flow resources of Bangladesh---particularly the
Padma River---the project investigates how the kinetic energy of
naturally flowing water could be converted into electrical energy.

Unlike conventional hydropower systems, which commonly rely on a dam or
a significant water-level difference, hydrokinetic systems aim to
extract energy directly from moving water.

The proposed concept brings together:

-   Helical vertical-axis hydrokinetic turbines.
-   A floating, twin-pontoon platform concept.
-   Mechanical power transmission and electrical generation.
-   Solar photovoltaic (PV) integration as a supplementary energy
    source.
-   Proposed monitoring and performance analysis.
-   Three-dimensional mechanical modeling and preliminary simulation.

The aim is to investigate the technical feasibility, performance
characteristics, and potential applications of small-scale river-current
energy systems in Bangladesh.

## 2. Project Vision and Objectives

**Vision:** To explore a locally relevant renewable-energy concept that
makes use of Bangladesh's river resources.

The project's objectives are to:

-   Study helical hydrokinetic turbine technology.
-   Develop a conceptual floating turbine platform.
-   Analyze the relationship between water velocity and available
    kinetic power.
-   Create and document three-dimensional mechanical models.
-   Explore a hybrid solar-hydro energy architecture.
-   Identify the technical and environmental challenges of river-based
    generation.
-   Establish a foundation for future prototype development and
    experimental validation.

## 3. Proposed System Architecture

PADMA-POWER is organized around the following proposed subsystems:

  -----------------------------------------------------------------------
  Subsystem                           Description
  ----------------------------------- -----------------------------------
  Hydrokinetic turbines               Helical vertical-axis turbine
                                      assemblies

  Floating platform                   Conceptual twin-pontoon platform

  Mechanical assembly                 Rotor, shaft, bearings, and
                                      supporting structures

  Electrical generation               Generator-based energy conversion

  Solar PV                            Supplementary renewable electricity
                                      generation

  Monitoring                          Proposed operational and
                                      performance monitoring

  Power conditioning                  Electrical conversion and
                                      regulation
  -----------------------------------------------------------------------

**Current design direction:** An earlier concept explored three helical
turbine assemblies mounted on a floating platform. The design remains
conceptual and is subject to further engineering evaluation.

A battery storage system is outside the scope of the current project.

## 4. Working Principle

The proposed energy-conversion sequence is:

``` text
Natural River Current
        |
        v
Hydrokinetic Energy
        |
        v
Helical Turbine Rotation
        |
        v
Mechanical Shaft Power
        |
        v
Electrical Generator
        |
        v
Power Conditioning
        |
        v
Usable Electrical Output
```

The flowing water transfers part of its kinetic energy to the turbine,
causing the rotor and connected shaft to rotate. A generator converts
the resulting mechanical energy into electrical energy.
Power-conditioning equipment is then used to regulate the electrical
output for the intended application.

## 5. Mathematical Foundation

The theoretical kinetic power available in a moving water stream can be
expressed as:

\[ P\_{`\text{available}`{=tex}} = `\frac{1}{2}`{=tex}`\rho `{=tex}A
v\^3 \]

The mechanical power extracted by a turbine can be approximated by:

\[ P\_{`\text{mechanical}`{=tex}} = `\frac{1}{2}`{=tex}`\rho `{=tex}A
v\^3 C_p \]

Where:

  ----------------------------------------------------------------------------------
  Symbol                             Meaning                 Unit
  ---------------------------------- ----------------------- -----------------------
  (P\_{`\text{available}`{=tex}})    Kinetic power available W
                                     in the water stream     

  (P\_{`\text{mechanical}`{=tex}})   Mechanical power        W
                                     extracted by the        
                                     turbine                 

  (`\rho`{=tex})                     Water density           kg/m³

  \(A\)                              Reference or swept area m²
                                     used in the model       

  \(v\)                              Water velocity          m/s

  (C_p)                              Turbine power           Dimensionless
                                     coefficient             
  ----------------------------------------------------------------------------------

Electrical output also depends on the efficiencies of the mechanical
transmission, generator, and power-conditioning stages.

> **Important:** Available kinetic power is not the same as actual
> turbine output. Real output depends on turbine performance, operating
> conditions, and conversion losses. Experimental measurements and
> validated performance coefficients are required to establish actual
> performance.

## 6. Preliminary Research Data

The preliminary dataset includes three modelled river-velocity values:

  Parameter               Modelled velocity
  --------------------- -------------------
  Modelled Velocity 1            0.5185 m/s
  Modelled Velocity 2            1.1850 m/s
  Modelled Velocity 3            0.4974 m/s

**Data note:** These values are modelled inputs. They are not presented
as verified field measurements from the Padma River.

The repository includes graphs and supporting data for preliminary
theoretical analysis. Current and planned areas of investigation
include:

-   Water velocity and available kinetic power.
-   Turbine rotational behaviour.
-   Mechanical and electrical conversion efficiency.
-   Performance under different flow conditions.
-   The influence of rotor geometry on performance.

## 7. 3D Design and Engineering Models

Three-dimensional mechanical modeling supports the project's concept
development and engineering documentation.

The modeling scope includes:

-   Helical turbine rotor.
-   Floating pontoon structures.
-   Platform deck.
-   Solar-panel mounting concept.
-   Generator assembly concept.
-   Integrated floating-platform arrangement.

The models are intended for visualization, design development, and
future engineering refinement.

> **Design status:** The current models are conceptual. They are not
> certified manufacturing drawings or approved river-deployment designs.

## 8. Repository Structure

``` text
padmapower/
│
├── 01_Report/
│   └── Research reports and project documentation
│
├── 02_3D_Models/
│   ├── STL/
│   ├── OBJ/
│   └── SCAD/
│
├── 03_Drawings/
│   └── Engineering diagrams and drawings
│
├── 04_Graphs/
│   └── Performance graphs and analytical visualizations
│
├── 05_Images/
│   └── Project images and 3D renders
│
├── 06_Simulation/
│   └── Preliminary simulation and calculation files
│
├── 07_Data/
│   └── Research datasets and numerical records
│
├── docs/
│   └── Additional documentation
│
├── LICENSE
└── README.md
```

## 9. Development Roadmap

  ------------------------------------------------------------------------
                         Phase Development area      Objective
  ---------------------------- --------------------- ---------------------
                            01 Research and          Establish the
                               literature review     scientific foundation

                            02 Mathematical modeling Analyze hydrokinetic
                                                     energy potential

                            03 CAD development       Develop mechanical
                                                     design concepts

                            04 Simulation            Investigate design
                                                     behaviour and
                                                     performance

                            05 Prototype development Build a controlled
                                                     experimental
                                                     prototype

                            06 Experimental testing  Compare measured
                                                     results with
                                                     theoretical
                                                     predictions

                            07 Optimization          Identify
                                                     opportunities to
                                                     improve turbine
                                                     performance

                            08 Feasibility           Evaluate potential
                               assessment            applications and
                                                     deployment
                                                     constraints
  ------------------------------------------------------------------------

## 10. Environmental and Sustainability Considerations

PADMA-POWER explores a renewable-energy approach based on the kinetic
energy of naturally flowing water.

The project has conceptual links to the following United Nations
Sustainable Development Goals:

-   **SDG 7 -- Affordable and Clean Energy**
-   **SDG 9 -- Industry, Innovation and Infrastructure**
-   **SDG 13 -- Climate Action**

Any future river installation would need careful assessment of potential
interactions with aquatic ecosystems, sediment transport, floating
debris, river navigation, and river structures. Environmental
performance and benefits must be established through appropriate
research and testing rather than assumed.

## 11. Current Research Limitations

PADMA-POWER remains a research and development concept. Important
parameters still require investigation and validation, including:

-   Final turbine geometry and blade profile.
-   Rotor dimensions and material selection.
-   Reliable site-specific river-current measurements.
-   Generator specifications and measured performance.
-   Floating-platform stability.
-   Mooring and structural requirements.
-   Experimentally measured electrical power output.
-   Long-term environmental compatibility.

No theoretical or preliminary model result should be interpreted as
experimentally demonstrated performance.

## 12. Future Development

The next stages are intended to move the project from conceptual design
toward a scientifically evaluated engineering prototype.

Key priorities include:

1.  Refining the helical turbine geometry.
2.  Conducting detailed mechanical and structural analysis.
3.  Investigating fluid behaviour through computational fluid dynamics
    (CFD).
4.  Integrating a generator and characterizing its electrical output.
5.  Carrying out controlled experimental testing.
6.  Comparing experimental results with theoretical predictions.
7.  Evaluating performance, reliability, and environmental constraints.
8.  Preparing technical documentation and research publications.

## 13. Contributing

PADMA-POWER is maintained as a collaborative engineering research
project. Technical discussions, design suggestions, documentation
improvements, and research collaboration are welcome.

To contribute:

1.  Explore the repository and review the available documentation.
2.  Identify a specific technical or documentation improvement.
3.  Open an issue to discuss the proposed change.
4.  Submit a pull request with a clear description of the contribution.
5.  Include relevant calculations, references, or test results where
    appropriate.

Contributions should be clearly documented and supported by sound
technical reasoning.

## 14. License

This repository is distributed under the **MIT License**. See the
[`LICENSE`](LICENSE) file for the complete license text.

## 15. Acknowledgements

Developed by **Molecuspark**, an engineering and innovation team from
Bangladesh.

PADMA-POWER represents an ongoing exploration of renewable-energy
engineering, mechanical design, fluid mechanics, and sustainable
technological innovation.

------------------------------------------------------------------------

```{=html}
<p align="center">
```
`<strong>`{=html}PADMA-POWER`</strong>`{=html}`<br>`{=html} Harnessing
the River. Powering the Future.`<br>`{=html}`<br>`{=html}
`<a href="https://github.com/molecuspark/padmapower">`{=html}GitHub
Repository`</a>`{=html}
```{=html}
</p>
```


---

## Fabrication review files

- **Bill of Materials:** [BOM.csv](BOM.csv) — root-level 73-line component register with Bangladesh supplier-search links. Prices are marked **QUOTE REQUIRED** because final part selections and verified local quotations are not available; no fabricated prices or project total are presented.
- **Development journal:** [JOURNAL.md](JOURNAL.md) — dated development entry with a repository-hosted project image.
- **Complete assembly:** [STEP model](02_3D_Models/STEP/PADMA_POWER_Complete_Assembly.step) and [STL mesh](02_3D_Models/STL/PADMA_POWER_Complete_Assembly.stl).
- **Native editable CAD:** [Source CAD status](02_3D_Models/FreeCAD/SOURCE_CAD_STATUS.md). The actual .FCStd source file is still missing and must be uploaded; STEP is not a substitute.
- **PCB sources:** [Electronics/PCB status](Electronics/README.md). No custom PCB has been designed or supplied yet.

### Fabrication limitations

This repository is a research and prototype-development package, not a fabrication-approved or river-deployment package. Component prices, supplier selections, electrical ratings and several mechanical specifications remain unverified. The current BOM therefore distinguishes modelled quantities and candidate components from items that still require selection or quotation.


## Phase 1 — One Small Complete Hybrid Prototype (Budget Target: Under US$500)

The next build is a **single small, bench-/pond-testable hybrid prototype**, not the three-turbine river installation. It combines one helical hydrokinetic rotor and its drivetrain with one compact solar panel, a DC generation/power-conditioning path, ESP32-based monitoring, a low-power demonstration load, and a small flotation/support structure.

- Prototype planning ceiling: **BDT 60,000** (intended to stay below US$500; confirm the current exchange rate and final supplier quotes before purchase).
- Current itemized planning estimate: **BDT 49,289** including contingency.
- The 370 DC dynamo motor and 6W solar panel have RoboticsBD listing-price references; all other figures are clearly marked allowances, not verified quotations. Prices and stock can change.
- No battery is included in this phase. The sources are demonstrated through a protected, regulated low-voltage output and small load; do not connect the sources directly together.
- The existing 16:1 gearbox concept may be adapted, but its efficiency, torque capacity, speed range and durability are not yet validated.
- This prototype is for controlled low-voltage testing. It is **not** approved for deployment in the Padma River. Verify buoyancy, stability, waterproofing, electrical protection and mechanical safety before any water test.
- This phase does not claim a particular wattage or energy yield. Measure rotor RPM, voltage, current and power under repeatable test conditions.

See [BOM_PHASE1_SINGLE_PROTOTYPE.csv](BOM_PHASE1_SINGLE_PROTOTYPE.csv) for the itemized estimate. The full-project BOM remains unchanged.


## Budget Models

PADMA-POWER has three alternative build scopes: the full main project, one complete small prototype under USD 500, and a balanced tiny demonstration prototype under USD 125. See [BUDGET_MODELS.md](BUDGET_MODELS.md) for the comparison and the three itemized BOM files.
