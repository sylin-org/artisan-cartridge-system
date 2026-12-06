# ADR 0031 — Screwless modular fascia accessory rails

Status: Accepted design intent; engineering realization unvalidated
Date: 2026-12-05
Extends: ADRs 0028, 0029 and 0030.

## Context
The projecting fascia volume can host fans, USB extenders, displays and controllers. Designing bespoke fasteners into each fascia would undermine ACS composability. The creator proposes a construction-kit approach: independently positioned components slide onto common guides and are held by tool-free clamps.

## Decision
- Provide a common miniature captive longitudinal rail or mounting-track interface within the fascia service volume, with repositionable component carriers and finger-operated positive locks.
- Use complementary sliding profiles, replaceable clips and captive pressure/cam clamps rather than mandatory screws or adhesive. A clamp positions a carrier; a positive stop or capture feature prevents accidental withdrawal in all qualified orientations. Do not rely solely on friction for connector insertion loads or fan vibration.
- Adapt off-the-shelf hardware through individual carriers; standard fan mounting holes may be engaged by removable locating pins or resilient clips. Preserve the original component housing and necessary cooling. No drilling or PCB modification required for the reference accessory concept.
- Investigate a common carrier for 25/30 mm axial fans, USB panel extensions, small controller boards, light pipes, displays, sensors, air ducts and blanking inserts. Actual carrier geometry can differ while the rail interface remains common.
- Prefer a retained internal accessory rail attached to the front structure/floor or a removable independent carrier frame, so a passive cosmetic cassette can be exchanged without disturbing functional modules. A self-contained active fascia with manually disconnectable harness is an allowed alternative. Determine attachment direction, rail pitch, offsets and exact dimensions in CAD.
- Preserve the approved three-plane colored cassette and distinct endcaps, right lateral power control and forward status LEDs. Mechanical guides must stay ahead of F0 except for explicitly allocated wiring/duct interfaces; no unapproved intrusion into the motherboard/caddy envelope.
- Use removable guarded fan/shroud assemblies, strain-relieved and polarized wiring as appropriate, safe electrical clearances and ventilation keep-outs. Retain necessary OEM cooling. Accessories are optional; no hot swap or universal USB power claim.

## Alternatives considered
Individual screwed brackets; permanent adhesive mounts; bespoke snap fits per fascia; common miniature rail and replaceable adapters. The common interface is preferred for serviceability and community-made parts.

## Validation
Model a short rail coupon, fan carrier and USB carrier with independently operable captive clamps. Check insertion/removal, axial retention, tolerance, accidental release, repeated cycles, fan vibration, connector insertion loads, wire bend radius, airflow area and endcap/cassette/caddy clearances in H1 and H2. Ensure rails do not obstruct the recessed intake, structural joinery or safe service. Compare material creep and printability. No CAD, load, electrical or thermal tests were performed in recording this decision; no dimensions are frozen.

## Rail-end clarification
[ADR 0032](0032-fascia-endcap-rail-stops.md) defines transverse carrier loading and the lozenge endcaps as secondary axial escape stops, with individual clamps retaining carrier positions.
