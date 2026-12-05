# ADR 0022 — Reevaluate base cartridge height against modern mini-PCs

Status: Proposed
Date: 2026-12-05

## Context
ACS should support both legacy thin clients and contemporary small computers. A preliminary survey of 16 mini-PC models found a mean external height of 45.66 mm and range 37–58 mm. The current 55 mm core is provisional and leaves less internal space after accounting for structure, caddy and airflow.

## Decision candidate
Evaluate 55, 65 and 70 mm base external height using measured donor electronics and an explicit clearance budget. Prioritize 65–70 mm for investigation, without freezing the H1 pitch. Keep the structural side-plate bearing, registration and common docking ribbon requirements; changing height affects groove positions, fascia and height multiples. Do not silently mix height revisions.

## Alternatives
Retain 55 mm, choose a taller base, or introduce interoperable height multiples. Compare density, thermal space, printability, appearance and compatibility.

## Evidence and validation
[Survey and sources](../../research/hardware/mini-pc-envelope/README.md). External case dimensions are proxy evidence only; actual donor measurements, thermal testing and structural CAD checks are required before dimensional freeze. No new CAD or physical tests in this decision.

## Development direction
[ADR 0023](0023-preferred-70mm-reference-envelope.md) selects 70 mm as the preferred next CAD target, not a frozen standard. The donor measurements and clearance studies remain necessary.
