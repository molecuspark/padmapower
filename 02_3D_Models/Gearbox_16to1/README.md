# PADMA-POWER — 16:1 Gearbox Prototype

**Status:** CAD prototype; not mechanically or electrically validated.

## Transmission layout

The proposed compound train is:

`48T rotor gear → 12T intermediate pinion + coaxial 48T gear → 12T motor pinion`

The ideal speed increase is:

`(48 / 12) × (48 / 12) = 16:1`

The CAD package specifies herringbone gears, module 1.25, and an A2212 1400KV motor holder. The motor is a selected candidate; its suitability as a continuous generator remains unverified.

## Included design elements

- Top and bottom gearbox housing plates
- Four supporting pillars
- Compound 12T/48T intermediate gear
- 48T rotor gear and 12T motor pinion
- Rotor assembly with three helical blades
- A2212 motor holder
- Bearing holder and spacers

## Preliminary geometry check

The supplied `CHECK_REPORT.txt` reports watertight STL meshes for the listed parts, no gear-mesh overlap at six sampled angular positions, and no assembly overlaps above 1 mm³. These are geometry checks only; they do not establish tooth strength, correct backlash under load, bearing life, shaft strength, vibration performance, thermal performance, or safe operation.

## Files

- `Animate_Gearbox.FCMacro` — FreeCAD animation macro (open the matching assembly document first).
- Original source package: `PADMA_Gearbox_3D_Print.zip` (STL parts, native FreeCAD assembly, STEP assembly, source and reports).
- Standalone STEP: `Gearbox_16to1_assembly.STEP`.

The ZIP and STEP source files are retained in the conversation Library; they have not been committed as binary files in this repository yet.

## Next validation steps

1. Open the native assembly in FreeCAD and verify shaft centres, gear engagement and clearances.
2. Print a low-load prototype and check free rotation, backlash, alignment and wear.
3. Measure input/output RPM and torque under controlled load.
4. Measure the A2212 motor's rectified output under load; do not assume the nominal 16:1 ratio proves usable charging voltage or power.
5. Complete strength, bearing, shaft, enclosure and electrical-protection checks before any river deployment.

**Not for fabrication or deployment approval.**