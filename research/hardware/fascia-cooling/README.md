# Fascia cooling — candidate component survey

Date: 2026-12-05. Manufacturer/distributor ratings at stated test conditions; maxima are free-air flow and shutoff pressure, not simultaneous operating points. No shopping or stock guarantee.

| Candidate | Nominal envelope mm | Supply | Max airflow CFM | Max static pressure | Rated noise dBA | Source |
|---|---|---:|---:|---:|---:|---|
| Sunon MF25100V1-1000U-S99 | 25 x 25 x 10 | 5 V | 3.5 | 62.3 Pa | 23 | https://www.digikey.com/en/products/detail/sunon-fans/MF25100V1-1000U-S99/25574887 |
| Sunon MF30100V2-1000U-S99 | 30 x 30 x 10 | 5 V | 4.7 | 42.3 Pa | 21 | https://www.digikey.com/en/products/detail/sunon-fans/MF30100V2-1000U-S99/25574854 |
| Sunon MF30100V2-1000U-A99 (2 wire) | 30 x 30 x 10 | 5 V | 4.7 | 42.3 Pa | 21 | https://www.digikey.com/en/products/detail/sunon-fans/MF30100V2-1000U-A99/10441404 |
| Noctua NF-A4x10 5V PWM | 40 x 40 x 10 nominal; 11/12 actual with/without pads per spec (11 without, 12 with) | 5 V | 5.24 | 1.95 mm H2O | 19.6 | https://www.noctua.at/en/products/nf-a4x10-5v-pwm/specifications |
| Noctua NF-A6x25 PWM | 60 x 60 x 25 nominal | 12 V | 17.19 | 2.18 mm H2O | 19.3 | https://www.noctua.at/en/products/nf-a6x25-pwm/specifications |

The Sunon S99 variants have PWM and tachometer leads; check availability, signal levels and mounting drawings before selecting a BOM. Noctua 5 V models are not for standard 12 V PC headers.

## S01-F01 packaging
Read the actual source at engineering/s01-f01/build.py (baseline a093341c3c66dc7e7cfc83a621088a44e30cd1f2). Coordinates in mm: F0 y=0, rear y=220; H1 H=40, floor nose N=18; H2 H=80, N=36. The central cassette spans x=-91..91; its inclined front outer segment runs from (y,z)=(-28,H-3) to (-N-28,7). H1 lower I/O partition spans approximately x=-84..-1; upper release proxy near x=61..73. The cavity extends farther forward than the floor nose. First H1 upright fan-envelope hypothesis x=10..40, y=-22..-12, z=5..35; outside F0, nominal 30 x 10 x 30. This is a coordinate proposal only, not a CAD interference or duct test. Need keep-outs for guards, gasket, wiring, mounting, actuator, floor and slanted inlet. A second candidate may use x=48..78 but must avoid the eventual release mechanism. Do not freeze placement. H2 60 mm fan or two separate smaller intakes, depending on internal caddy arrangement. Do not assume full H2 face is unobstructed.

## Airflow budget
At room-air density ~1.2 kg/m3 and specific heat ~1005 J/(kg K), Qheat ≈ 0.569 × installed CFM × air temperature rise in kelvin (watts). At 10 K rise, 2.5 installed CFM transports ~14 W; 4.7 CFM ~27 W; 9.4 CFM ~53 W. These are ideal bulk-air energy balances, not chip temperatures, fan operating points or cooling ratings. Actual flow drops with grille/filter/duct resistance and depends on fan curves and system impedance. Parallel fan free-air flows only add as a theoretical upper bound; measure installed performance. Compare passive, single and dual fan configurations, donor cooling and blocked-neighbor cases.

## Next
Measure donor thermal stack and power draw. Model duct and carrier in actual H1/H2 geometry; verify clearance and service. Test intake/exhaust path, pressure losses, temperature, noise and fan failure with OEM heatsink and fan retained. No new CAD or thermal test in this note.
