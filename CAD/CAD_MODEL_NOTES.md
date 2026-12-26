# PADMA-POWER CAD model — revision 1

New parametric concept assembly derived from the user's revised IEEE/LaTeX paper and supplied project illustrations. It is not fabrication-certified.

## Paper-derived geometry represented
- Three helical vertical-axis cross-flow rotors in one cross-stream row.
- Three separate blades per rotor: **nine blades total**.
- NACA 0018 section, 50 mm chord, 120° helical wrap per blade.
- Rotor envelope: Ø300 × 600 mm; centres 600 mm apart.
- Rotor tops 250 mm below waterline (Z=0).
- AISI 316 shafts, Ø20 mm.
- Outer rotors shown with opposite handedness to the centre rotor, reflecting the paper's proposed counter-rotation layout. This hypothesis requires testing.
- Twin HDPE pontoons: Ø400 × 3000 mm, 2000 mm centre-to-centre.
- Elevated PV array: 1.6 m², nominally 320 Wp.
- Three above-water PMSG / 3:1 gearbox envelopes.
- Lower bearing bracket connecting the three lower shaft supports.
- Electrical enclosure representing an 8S LiFePO4 pack (25.6 V, 120 Ah, 3.072 kWh), BMS, ESP32 and 24 V DC distribution.
- Schematic rectifiers, hydro charge controller, PV MPPT, dump load, load disconnect, optional inverter, debris deflector and mooring bridles.

## Important assumptions and unresolved issues
1. Generator, gearbox, bearings, enclosure, electrical boards, pontoon, deck, mooring and debris-deflector shapes are simplified concept envelopes, not selected manufacturer parts or fabrication drawings.
2. Blade-root/tip attachments, fasteners, fatigue, hydrodynamic loading, cavitation, debris impact and manufacturing method still require engineering design.
3. The paper has a PV-area inconsistency: abstract/system block diagram specify 1.6 m², while Fig. 3 labels 1.9 × 1.04 m (1.976 m²). This model follows the repeated 1.6 m² value using a 1600 × 1000 mm envelope. Resolve before procurement.
4. Rotor bottom is 850 mm below waterline. The paper states minimum operating depth of about 1.5 m; bed clearance is site-specific.
5. The counter-rotation arrangement is proposed, not validated.
6. Battery cell layout, fuse ratings, conductor sizing, electrical isolation, charge-control coordination, dump-load thermal design, grounding and enclosure IP rating are not finalized.
7. Buoyancy, stability, freeboard, centre of gravity, mooring loads, current drag, flood debris, scour, corrosion, fatigue, environmental impact and navigation safety have not been validated.
8. All performance values in the paper are theoretical estimates; this CAD does not establish measured output or field performance.

## Validation before prototype or river use
- Resolve the PV-area discrepancy and confirm all source dimensions.
- Select actual PMSGs, gearboxes, bearings, cells, controllers and enclosure.
- Complete structural, shaft, buoyancy, stability, mooring and electrical protection calculations.
- Conduct CFD and controlled flume tests with measured velocity, RPM, torque, voltage and current.
- Obtain qualified engineering and environmental/navigation review before any field deployment.

The generated STEP assembly was re-imported and checked: 80 valid solids, including nine separate blade solids. This geometric check is not an engineering safety certification.
