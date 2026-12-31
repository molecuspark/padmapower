# PADMA-POWER — Generator Rectification and Low-Voltage Power Sheet

**Source:** user-provided `PADMA_Electronics_Sheet.pdf` (6 pages).  
**Status:** schematic concept / bench-test plan only. It has not been assembled, measured, or validated.

## 1. Intended energy path

The sheet describes an A2212 1400KV three-phase brushless motor used as a generator, followed by rectification and smoothing, a 5V conversion stage, a single-cell lithium-ion charging module, a protected 18650 cell, a fused output path, a second 5V converter, and an LED / small USB load.

The battery path is shown as:
- Generator AC → rectifier and smoothing → Buck #1 (0.9–5V input to 5V USB output, as labelled in the sheet).
- Buck #1 → TP4056 Type-C single-cell charger/protection board → one 3.7V 18650 cell.
- Battery OUT+ / OUT− → 1A fuse and switch → Buck #2 (3.7V to 5V) → low-voltage load.

The sheet explicitly warns not to connect a 25.6V (8S) battery to this circuit.

## 2. Three-phase rectifier option

Page 2 shows a six-diode, three-phase bridge:
- Generator phases A, B and C connect to the three AC bridge legs.
- D1, D3 and D5 form the positive side; D2, D4 and D6 form the negative side.
- The suggested diode candidates are 1N5817 or 1N5819.
- A 4700µF, 10V or 16V capacitor is shown across DC+ and DC−.
- A 5.1V, 1W 1N4733A zener is shown across the DC output.

**Before building:** confirm the actual generator phase wiring, diode polarity, maximum open-circuit voltage, current, capacitor voltage rating, zener dissipation and thermal limits. The selected diode must tolerate the measured current and reverse voltage with suitable margin. Do not assume the drawing's component values are safe for every rotor speed or load.

## 3. Low-voltage alternative

Page 3 shows a two-wire voltage-doubler alternative for a low generator voltage. The sheet says to use it only if the measured TP2 voltage is below 0.9V, and shows two 4700µF capacitors. The third generator wire is not used in this alternative.

This is a separate alternative to the six-diode three-phase bridge, not a stage to combine with it. Verify the generator topology and capacitor polarity before considering this option.

## 4. Charging and output stages

Page 4 shows a TP4056 Type-C charger/protection module for one 18650 cell, a 1A fuse and switch, and two 5V conversion stages. The sheet recommends reducing charge current if the TP4056 module's default setting is unsuitable.

Use only a reputable protected cell and a charger board confirmed compatible with that cell. Confirm the TP4056 board's actual charge-current setting and thermal capability from its markings/datasheet; do not change resistors based only on the drawing. Never charge an unattended or damaged cell. Keep the battery and electronics dry and protected against short circuit.

## 5. Bench test sequence from the sheet

1. Build and inspect the six-diode bridge on a breadboard; leave the smoothing capacitor and zener disconnected initially.
2. Rotate the generator by hand and measure the phase/output voltage with a multimeter.
3. If the measured TP2 output is at least 0.9V, proceed with the bridge option; if lower, review the separate voltage-doubler option.
4. Connect the first buck converter and confirm its output is approximately 5V before connecting the charger.
5. Test the TP4056 module separately with a suitable 5V supply and verify charge polarity/current.
6. Connect the single 18650 cell only after confirming B+/B− polarity.
7. Connect the protected output through the fuse and switch to Buck #2 and a small LED/USB test load.
8. Check output voltage, current, temperature and stability; disconnect power before changing wiring.
9. Keep the prototype away from water during electrical bench tests.

## 6. Test points

| Test point | Measurement described in source |
|---|---|
| TP1 | Any two generator wires, AC mode |
| TP2 | Across the smoothing capacitor, DC mode |
| TP3 | Buck #1 output, approximately 5V |
| TP4 | Battery voltage, approximately 3.0–4.2V |
| TP5 | Buck #2 output, approximately 5V |

## 7. Parts list transcribed from page 6

| Part | Quantity shown | Listed unit price (BDT) |
|---|---:|---:|
| 1N5817 / 1N5819 diode | 6 (+2 spare) | ৳3 |
| TP4056 Type-C with protection | 1 | ৳40 |
| 18650 holder, single-cell | 1 | ৳40 |
| 18650 Li-ion cell | 1 | ৳95 |
| 0.9–5V to 5V USB boost module | 2 | ৳50 |
| 400-point breadboard | 1 | ৳79 |
| LED pack | 1 | ৳5 |
| 10kΩ resistor pack | 1 | ৳5 |
| 4700µF 10V/16V capacitor | 1 (2 for doubler) | Not listed |
| 1N4733A 5.1V 1W zener | 1 | Not listed |
| Switch, fuse holder and 1A fuse | 1 set | Not listed |
| USB-A to Type-C cable and wires | 1 | Not listed |
| Multimeter / soldering set | As needed | Not listed |

The source sheet says the listed prices were checked on 31 December 2026 and may change. Several components have no price, so this table is not a complete project total or a supplier quotation.

## 8. Limitations

- The source PDF is a concept wiring sheet, not a verified schematic or PCB design.
- Generator voltage/current, diode temperatures, charging behaviour, battery protection, buck-converter stability and delivered load power have not been measured.
- The 5.1V zener and capacitor values must be checked against the actual maximum generator output and transient conditions.
- Do not connect the circuit to the river or expose it to water during initial testing.
- Do not connect the hydro generator and PV source directly in parallel.
- No claim of charging performance, runtime or useful power output is made.
