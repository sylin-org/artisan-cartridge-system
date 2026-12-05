# ADR 0023 — Prefer a 70 mm reference cartridge height

Status: Superseded by [ADR 0024](0024-modular-40mm-height-pitch.md) (40 mm grid pitch; 80 mm double height). Preserved for decision history.
Date: 2026-12-05
Refines: ADR 0022.

## Context
The creator prefers physical presence, tactile proportions and room for expressive detailing over maximizing stack density. The modern mini-PC survey supports investigating a taller enclosure. The primary historical industrial-design reference remains the Sony HitBit HB-F1XD, particularly its substantial red floppy-drive housing against the charcoal body.

## Decision
Use 70 mm as the preferred nominal external core height for the next structural CAD study. Retain the provisional 220 × 220 mm footprint as the starting hypothesis; this ADR does not freeze width, depth, grid pitch or mating dimensions. Treat decorative side plate thickness as an explicit added width, consistent with ADR 0018. Retain the direct structural side-plate compression and registration path of ADR 0019.

Use the additional height for donor cooling assemblies, caddy clearance, purposeful vent geometry, instrument bays, tactile controls and interchangeable panel detailing. Do not simply scale the previous 55 mm model vertically. Preserve the approved double-chamfered front fascia and status/control identity as the ACS interpretation of the historical reference, rather than copying its floppy drive or branding.

## Alternatives
55 mm thin profile; 65 mm intermediate; 70 mm preferred development target. Optimize for useful internal volume and physical presence, not density alone.

## Consequences
The next CAD experiment must regenerate rail, registration, fascia and caddy geometry from the new height parameter. Confirm the usable envelope with actual donor measurements; validate airflow, mating pitch, printability, stacking loads, stability and release access. A tall stack is not automatically safe because each unit is small. Decorative details must not encroach on structural bearing lands or mating/service keep-outs. No CAD, thermal or physical validation performed for this decision. ACS interoperability remains styling-neutral.
