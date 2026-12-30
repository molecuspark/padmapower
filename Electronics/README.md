# PADMA-POWER Electronics

**Status: prototype planning — not yet assembled or validated.**

This folder documents a proposed low-voltage measurement system using off-the-shelf modules. **No custom PCB schematic, routed layout or Gerber files exist yet.**

## 1. Electrical architecture

The hydro generator and PV panel are independent test sources. Characterize them separately first; never connect their positive outputs directly together.

```text
Hydro DC generator -> polarity check -> fuse -> INA219 -> DC test load
                                                | I2C
                                                v
Solar PV panel ----> polarity check -> fuse -> INA219 -> DC test load
                                                |      (alternative test path)
                                                v
                                           ESP32 logger -> USB serial CSV
```

The two source paths above are alternatives. With one INA219 module, test one source at a time with power disconnected before moving the wiring. A second sensor may be added for simultaneous measurements after checking I2C address compatibility.

## 2. ESP32 ↔ INA219 wiring

| INA219 | ESP32 |
|---|---|
| VCC | 3V3 |
| GND | GND |
| SDA | GPIO 21 |
| SCL | GPIO 22 |

High-side DC measurement path: source positive → fuse → INA219 VIN+; INA219 VIN− → load positive; load negative → source negative. Verify the exact breakout pin labels and ratings before use. Many common INA219 boards are rated up to 26 V bus voltage and about ±3.2 A with a 0.1 Ω shunt, but clones and shunts vary. Your actual board's datasheet takes priority. Never use this module for mains AC.

## 3. Prototype parts

| Part | Qty | Purpose | Status |
|---|---:|---|---|
| ESP32 development board | 1 | Data logger | Candidate |
| INA219 breakout | 1 | DC voltage/current/power | Candidate |
| Brushed DC generator | 1 | Hydro test source | Candidate; uncharacterized |
| Small PV module | 1 | Solar test source | Candidate |
| DC fuse and holder | 1 set | Branch protection | Select after measuring current |
| Low-voltage DC load | 1 | Controlled test load | Select to source rating |
| USB supply | 1 | ESP32 development power | Required for initial tests |

## 4. Firmware

Starter Arduino sketch: [ESP32 INA219 logger](firmware/esp32_ina219_logger/esp32_ina219_logger.ino).

- Install **Adafruit INA219** using Arduino Library Manager.
- Select the correct ESP32 board.
- Open Serial Monitor at **115200 baud**.
- CSV fields: elapsed time, bus voltage, shunt voltage, current and power.
- Default I2C pins: SDA GPIO21, SCL GPIO22.

## 5. Test procedure

1. Check the source datasheet and measure open-circuit voltage with a multimeter.
2. Confirm polarity and ensure the source voltage/current are within the sensor and load ratings.
3. Power the ESP32 from USB during initial bench tests.
4. Connect one source only through the fused INA219 high-side path.
5. Start the serial logger and verify readings against a multimeter.
6. Record source type, load, voltage, current, power and (for hydro tests) rotor RPM.
7. Disconnect all power before changing wiring.

Electrical output at the measurement point is (P=V\times I). It is not turbine shaft power or overall system efficiency.

## 6. Source integration — not finalized

The generator and PV panel need a reviewed power-conditioning stage before supplying a common load. Depending on the generator output, this may require rectification, reverse-current blocking, DC-DC conversion, fusing and thermal management. A brushed DC motor used as a generator produces polarity-dependent DC, but voltage varies with speed and load.

**Do not parallel the PV and generator directly.** The current concept excludes battery storage. Never connect an unregulated source directly to ESP32 3V3/5V pins.

## 7. PCB status

No custom PCB has been designed. The prototype concept uses separate modules and point-to-point wiring. This is the truthful status for project review. If a board is designed later, add its native schematic, board file and Gerber outputs.

## 8. Validation and safety

- This is a proposed architecture and starter firmware, not a tested electronics assembly.
- No generator output curve, PV operating point, combined-source behaviour or system efficiency is claimed.
- Keep tests low-voltage, supervised and away from water.
- Verify all component ratings; use appropriate fusing and dry enclosures.
- Never change wiring while energized.

## References

- [ESP32 + INA219 example](https://github.com/fluidwire/esp32-ina219-power-meter)
- [SolarLab Mini monitoring example](https://github.com/asaadzx/SolarLab_Mini)
- [Texas Instruments INA219 datasheet](https://www.ti.com/lit/ds/symlink/ina219.pdf)
