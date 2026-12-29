# PADMA-POWER — Three Budget Models

All three models are alternative build scopes, not three devices to build simultaneously. Costs are planning estimates in Bangladesh Taka (BDT), not confirmed supplier quotations. USD conversions below use a simple planning rate of **BDT 125 = USD 1**; exchange rates and shop prices change.

## Model 1 — Full Main Project

- **Scope:** The full PADMA-POWER concept represented by the root `BOM.csv`: three helical hydrokinetic rotors, floating twin-pontoon platform, mechanical/electrical systems, solar integration and monitoring concept.
- **Current numeric BOM total:** **BDT 2,156,652** (about **USD 17,253** at the planning rate above).
- **Reference:** [Full project BOM](BOM.csv).
- **Important:** This is a high-side planning estimate assembled from a mix of allowances and limited supplier references. It is not a quotation, validated procurement budget, or fabrication-ready cost. The legacy battery rows marked out-of-scope are not part of the current no-battery concept; review row statuses before procurement.

## Model 2 — One Complete Small Prototype (Under USD 500)

- **Scope:** One small helical hydro rotor, 16:1 gearbox concept, DC generator, compact solar panel, ESP32 monitoring, sensing, regulated low-voltage demonstration load, small support frame and flotation parts.
- **Current itemized estimate:** **BDT 49,289** (about **USD 394** at BDT 125/USD).
- **Reference:** [Under-$500 prototype BOM](BOM_PHASE1_SINGLE_PROTOTYPE.csv).
- **Important:** Some component costs are allowances, not verified store prices. The gearbox and rotor are experimental and require physical testing.

## Model 3 — Balanced Tiny Prototype (Under USD 125)

- **Scope:** One miniature rotor and generator, small solar panel, basic monitoring, protected low-voltage LED load, compact frame/base and small flotation pontoons for a controlled demonstration.
- **Budget allocation:** **BDT 15,500** (about **USD 124** at BDT 125/USD), including a contingency allocation.
- **Reference:** [Tiny prototype BOM](BOM_TINY_UNDER_125.csv).
- **Trade-offs:** No 16:1 gearbox, no large platform, no battery, no high-power output. It is a small demonstration rig, not a river-deployment unit.

## Selection guide

| Model | Budget target | Best use |
|---|---:|---|
| Full main project | BDT 2,156,652 | Long-term full research build |
| One small prototype | BDT 49,289 | More complete prototype with gearbox and monitoring |
| Balanced tiny prototype | BDT 15,500 | Lowest-cost proof-of-concept demonstration |

**Safety and validation:** Keep all tests low-voltage and supervised. Do not deploy either small prototype in the Padma River. Verify flotation, stability, water ingress protection, electrical isolation, mechanical loads and measured output before any water test. No wattage or energy yield is guaranteed by these estimates.
