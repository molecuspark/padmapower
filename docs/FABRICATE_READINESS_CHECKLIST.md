# Fabricate readiness checklist — PADMA-POWER

This file is an internal task tracker, not a substitute for the project's own README or journal. Update each item only when the work has actually been completed and checked.

## Current repository contents

The repository currently includes:
- Original project report in `01_Report/`
- Conceptual STL and OBJ models in `02_3D_Models/`
- Original supplied OpenSCAD source in `02_3D_Models/SCAD/`
- System block diagram in `03_Drawings/`
- Theoretical graphs in `04_Graphs/`
- Concept images in `05_Images/`
- A preliminary calculation script in `06_Simulation/`
- Modelled velocity data in `07_Data/`

These files describe a concept and preliminary modelling, not a validated, fabrication-ready machine.

## Required before design shipping

- [ ] Write the root `README.md` yourself. Fabricate prohibits AI-written README content.
- [ ] Include a short description and your own explanation of why you are making this project.
- [ ] Add genuine photos/screenshots of your own work, including a full-assembly CAD screenshot.
- [ ] Add PCB screenshots/schematic if a PCB is used, or an accurate wiring diagram if wiring is used.
- [ ] Add a root-level `BOM.csv` with actual parts, quantities, prices, links to exact product pages, and a total including shipping. Do not invent prices or supplier links.
- [ ] Create and check a complete CAD assembly including all mechanical parts and electronics.
- [ ] Export a complete `.STEP` assembly and include the editable source file (accepted formats include native CAD source or a public Onshape link).
- [ ] Add firmware if the final design requires a controller. It must be a genuine, good-faith implementation; do not submit placeholder firmware.
- [ ] Ask another person to sanity-check the design and record what they reviewed and what changed.
- [ ] Verify that all project graphics are original and not AI-generated. Fabricate prohibits AI-generated graphics.
- [ ] Confirm that this project was originally made for Fabricate and is your own work. Do not submit a project previously made for school, a job, or another program as a Fabricate project.

## Journal requirements

- [ ] Keep the Fabricate dashboard tracking method set to Journal.
- [ ] Write every journal entry yourself based on real work completed.
- [ ] Add at least one genuine progress image to every entry.
- [ ] Keep each entry under five hours and record actual time only.
- [ ] Include failures, design decisions, changes, and lessons learned. Never backdate or invent progress.

## AI-use disclosure

AI assistance has been used in this repository workflow for preliminary calculation/documentation assistance. Fabricate requires AI use to be disclosed in the README. Write this disclosure in your own words and describe exactly which parts were assisted. Do not claim that AI-generated work is your original design. Do not use AI-generated README text, journal entries, graphics, CAD design, or fully AI-generated firmware.

## Engineering issues to resolve

The project report itself identifies the following as unconfirmed:
- Final turbine family (helical Darrieus vs. helical Savonius)
- Final rotor count and dimensions
- Blade profile, material, shaft, bearings, and tolerances
- Generator rating, operating RPM, and torque curve
- Platform buoyancy, stability, freeboard, mooring, and debris loads
- Solar panel capacity and power-conditioning details
- Controller, sensors, monitoring, and wiring
- Site-specific Padma River measurements
- Actual prototype cost and supplier quotations

The supplied velocity values are modelled values, not Padma River field measurements. Available kinetic power density is not electrical output. No river deployment should be attempted from the current concept models.

## Final review

Do not submit until every mandatory item in the official Fabricate submission checklist is genuinely complete. See:
- https://fabricate.hackclub.com/docs/submitting
- https://fabricate.hackclub.com/docs/faq-ai-fraud
- https://fabricate.hackclub.com/docs/journaling
- https://fabricate.hackclub.com/docs/faq-repo-bom/
