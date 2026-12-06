# ADR 0029 — Optional front fascia air-intake modules

Status: Proposed
Date: 2026-12-05
Extends: ADRs 0027 and 0028.

## Context
The three-piece lozenge front projects beyond F0, providing service volume for functional air intakes reminiscent of HitBit-style recessed openings. Dense colonies can obstruct top and side ventilation, so a front-to-rear path is desirable.

## Decision candidate
Reserve a functional fascia plenum ahead of F0 and investigate removable intake grilles, printed duct/shroud and replaceable off-the-shelf fan carriers. H1: first candidate 30 x 30 x 10 mm axial fan, alternate 25 x 25 x 10 mm; H2: larger 40 mm or 60 mm fan or separate intakes for two caddy levels. Prefer mounting the fan upright behind the inclined inlet if that keeps it within the nose cavity and directs flow rearward. Keep the colored cassette's three planar fields and separate endcaps. Preserve lower I/O, release, side power and front LEDs; no change to structural bearing, rails or F0.

Consider a fan carrier attached to the retained front structure so the cosmetic cassette can be exchanged without disconnecting the fan; a fan-equipped fascia with a manually detachable low-voltage connector is an alternative. Provide guards, anti-vibration seating and removable duct/filter options. Passive fascias must have an appropriate airflow path for their specified hardware. Never rely on an optional fascia as the sole safety-critical cooling provision without system qualification.

## Consequences
The projected cavity is not rectangular: fan frame, thickness, inlet clearance, outlet transition, wiring and latch compete for space. Keep hardware and fan body outside the reserved electronics volume; ducts may couple to the F0 opening without blocking caddy extraction. Do not promise fit or increase core height based on nominal fan dimensions alone. Avoid top-only or side-only intake as the default for dense stacks. Rear outlet area and caddy-specific ducting are needed to prevent bypass and recirculation. Retain OEM heatsinks/fans and assess airflow interaction. Use appropriately rated low-voltage power and PWM/tach circuitry; never connect a 5 V fan to a 12 V header. No hot swap.

## Validation
See [fan survey and initial packaging hypothesis](../../research/hardware/fascia-cooling/README.md). Model exact fan envelopes, screwless carriers, keep-outs, full cassette removal and independent rear caddy motion. Test installed flow/pressure, heat, acoustics, fan failure, cable/guard access and stacked single/dual-caddy operation. No new CAD or physical thermal tests performed.

## Optional power source
[ADR 0030](0030-usb-powered-fascia-accessories.md) investigates donor USB-powered 5 V fans and managed hub/controller variants. No blanket passive splitter or USB power compatibility claim.
