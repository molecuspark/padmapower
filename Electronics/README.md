# PADMA-POWER Electronics

**Status: design proposal — not assembled or electrically validated.**

This folder documents the electrical subsystem shown in the six-page `PADMA_Electronics_Sheet.pdf`. The scope here is the generator rectification, voltage conversion, single-cell charging, protected low-voltage output and measurement points. Mechanical components and their prices are not included or changed.

## 1. Electrical architecture from the design sheet

```text
A2212 1400KV three-phase generator
        |
        v
Six-diode three-phase bridge (D1–D6)
        |
        v
Smoothing capacitor + proposed 5.1V zener clamp
        |
        v
Boost converter #1 (target 5V USB)
        |
        v
TP4056 Type-C single-cell charger/protection
        |
        v
One 3.7V nominal 18650 cell
        |
        v
OUT+ / OUT- -> 1A fuse + switch
        |
        v
Boost converter #2 (3.7V to 5V)
        |
        v
LED / small USB demonstration load
```

The PDF also shows a **separate low-voltage voltage-doubler alternative** using two capacitors and two diodes. It is an alternative to the three-phase bridge, not an additional stage. Select an approach only after measuring the generator output. Do not connect both alternatives together.

## 2. Three-phase bridge

The drawing connects generator phases A, B and C to a six-diode bridge. D1, D3 and D5 form the positive rectifier group; D2, D4 and D6 form the negative group. The PDF lists 1N5817 or 1N5819 Schottky diodes and shows a 4700µF capacitor plus a 1N4733A 5.1V, 1W zener.

**Engineering checks required before construction:**
- Confirm the A2212's three phase leads and measure phase-to-phase AC voltage at several speeds.
- Check diode forward-current, surge-current and reverse-voltage ratings against measured output; the 1N5817/1N5819 parts are low-current devices and may be unsuitable for a higher-output generator.
- Select capacitor voltage rating with adequate margin above the maximum rectified voltage.
- A 5.1V, 1W zener is not a general-purpose high-power regulator. Calculate worst-case zener current and dissipation; use a suitable regulator/clamp if needed.
- Confirm polarity and thermal behaviour before attaching any converter.

## 3. Voltage-doubler alternative

Page 3 shows a two-diode / two-capacitor voltage-doubler concept for low measured generator voltage. The third generator lead is left unused in that drawing. Treat this as a separate experimental option. Verify capacitor polarity, diode orientation, output ripple and loaded voltage before connecting a converter.

## 4. Charging and protected output

The PDF shows a TP4056 Type-C module for one 3.7V nominal lithium-ion cell, with the load taken from the module's **OUT+ / OUT−** terminals through a 1A fuse and switch. Do not take the load from B+ / B− if relying on the module's protection circuit.

- Confirm the exact TP4056 board includes protection and identify its actual charge-current setting.
- The PDF's suggested resistor change is not universal; verify the board design and resistor marking before modifying it.
- Use a reputable cell with known specifications. Do not charge damaged cells or leave charging unattended.
- The two 5V converter modules are candidates; verify their input range, output regulation, current limit and heat dissipation under load.
- The PDF explicitly warns not to connect a 25.6V (8S) battery to this circuit.

## 5. Measurement points and test sequence

| Point | Measurement |
|---|---|
| TP1 | Any two generator phase wires, AC mode |
| TP2 | Rectifier smoothing-capacitor output, DC mode |
| TP3 | Boost converter #1 output; target approximately 5V |
| TP4 | Single-cell battery voltage; typically 3.0–4.2V depending on cell and operating state |
| TP5 | Boost converter #2 output; target approximately 5V |

1. Inspect the wiring and diode directions with all power disconnected.
2. Measure generator phase-to-phase voltage by hand rotation before fitting the capacitor, zener or converter.
3. Select the bridge or voltage-doubler option based on measured voltage and current, not the drawing alone.
4. Verify converter #1 output with a multimeter and a suitable test load.
5. Test the TP4056 module separately using a known, regulated 5V supply.
6. Check battery polarity and protection-board terminals before connecting a cell.
7. Test the OUT+/OUT− fuse, switch and converter #2 with a small load.
8. Record voltage, current, temperature and RPM; disconnect power before rewiring.
9. Keep all electrical tests on a dry bench, away from the river and water.

## 6. Electronics-only parts and listed prices

See [ELECTRONICS_BOM.csv](ELECTRONICS_BOM.csv). Prices are transcribed from the supplied six-page design sheet and are preserved as listed. The sheet provides no price for the capacitor, zener, fuse/switch set or cable/wires, so these are marked **TBD**. The known-price subtotal is not the complete electronics cost.

## 7. Monitoring and firmware

The existing ESP32 + INA219 logger is an **optional measurement add-on**, separate from the power path shown in the PDF. It is not included in the PDF's listed-price subtotal. See [ESP32 INA219 logger firmware](firmware/esp32_ina219_logger/esp32_ina219_logger.ino). Measure only the regulated DC side and remain within the actual sensor board's ratings.

## 8. PCB status and validation

No custom PCB schematic, routed board or Gerber files have been designed. This is a module-and-wiring prototype proposal. No generator output curve, charging performance, load runtime or system efficiency has been measured. Component ratings and protection must be checked before energizing the circuit.

