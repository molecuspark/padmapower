# PADMA-POWER Revision 2 — assembly naming

Use exact object labels so the audit macro can find parts. Labels do not replace engineering review.

## Required labels

| Label | Expected count |
|---|---:|
| PONTOON_LEFT | 1 |
| PONTOON_RIGHT | 1 |
| ROTOR_01_BLADE_01 … ROTOR_03_BLADE_03 | 9 distinct blade objects |
| ROTOR_01_SHAFT … ROTOR_03_SHAFT | 3 |
| LOWER_BEARING_BRACKET | 1 |
| GEARBOX_01 … GEARBOX_03 | 3 |
| PMSG_01 … PMSG_03 | 3 |
| PV_ARRAY | 1 |
| BATTERY_PACK | 1 |
| BMS | 1 |
| ESP32_CONTROLLER | 1 |

## Recommended additional labels

ROTOR_01_HUB_TOP / ROTOR_01_HUB_BOTTOM (repeat for each rotor); ROTOR_01_UPPER_BEARING / ROTOR_01_LOWER_BEARING (repeat); PLATFORM_DECK; PV_FRAME; RECTIFIER_01 … RECTIFIER_03; HYDRO_CHARGE_CONTROLLER; PV_MPPT_CONTROLLER; DUMP_LOAD; DC_BUS; LVD_FUSE_BLOCK; INVERTER_OPTIONAL; INA226_TURBINE_01 … INA226_TURBINE_03; INA226_PV; HALL_SENSOR_01 … HALL_SENSOR_03; DS18B20; SHT31; MPU6050; LOAD_CELL; HX711; DEBRIS_DEFLECTOR; MOORING_BRIDLE; WATERLINE_REFERENCE.

## Suggested hierarchy

PADMA_POWER_MASTER → FLOATING_PLATFORM; TURBINE_ARRAY → ROTOR_01, ROTOR_02, ROTOR_03; LOWER_BEARING_BRACKET; DRIVE_TRAINS; PV_SYSTEM; BATTERY_AND_POWER; MONITORING_AND_SENSORS; MOORING_AND_DEBRIS.

Keep all nine blades separately identifiable and editable. Avoid fusing the full array into a single uneditable mesh.
