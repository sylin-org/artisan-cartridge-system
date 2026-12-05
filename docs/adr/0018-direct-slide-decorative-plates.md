# ADR 0018 — Direct-slide decorative plates with replicated docking rails

Status: Accepted design intent; engineering realization unvalidated
Date: 2026-12-05
Supersedes: ADR 0017 (inward ribbon attachment interpretation). Extends proposed ADR 0016.

## Context
The structural side plate has an exterior longitudinal sliding interface. The creator clarifies that decorative plates slide directly onto the structural side plates, with complementary captive profiles; no separate joining ribbon is required between a decorative plate and its host. The decorative plate adds width to the assembly. Its outward face reproduces the external docking rail pattern of the underlying structural side plate.

## Decision
- Attach each decorative side plate directly by longitudinal sliding engagement of complementary positive/negative profiles. No ribbon at this interface. Determine the exact complementary cross-section and axial retention in CAD.
- Reproduce the host's external docking groove geometry, longitudinal direction and vertical positions on the outward face of the decorative plate. The outer mating plane is translated laterally by the overlay thickness; it is not the same absolute spatial plane.
- With two vertically stacked, equally decorated and aligned nodes, their outward rails align across the horizontal seam. A standard double-hook ribbon can join the two decorative plates from the rear, just as it joins two bare structural side plates. One ribbon per corresponding seam/interface as required by the qualified assembly; do not assume a second concealed ribbon is required or physically possible.
- The same principle may be applied on other faces only after modeling orientation, clearances and load paths. Mixed bare/decorated assemblies or unequal overlay thicknesses may require an offset adapter or matched overlay class; universal cross-offset compatibility is not implied.
- Retain the structural four-plate joinery, caddy guides, rear assembly concept and approved fascia intent of ADR 0016.

## Alternatives considered
Ribbon attachment between host and decorative plate (superseded ADR 0017); proprietary cosmetic fasteners; flush inset cosmetic plates. Direct-slide attachment removes redundant hardware while retaining the external connector vocabulary.

## Consequences and validation
The direct slide must positively retain the decorative plate in transverse directions and have a suitable axial stop/release. Define host and outward mating datums, compatible added-width classes, rail engagement, manufacturing clearances, insertion corridors and corner/vent keep-outs. An outward ribbon may transmit inter-node shear or separation forces through the decorative plates and their direct-slide joints; those components must be qualified for that duty or an independent structural tie must be provided. Broad structural bearing faces should carry compression where possible. Do not assume a cosmetic plate is load-rated. Removing a plate that participates in an inter-node connection requires safe release and support/unloading as appropriate. The five-minute transformation remains a target for validated configurations.

Model bare stacked nodes, direct-slide overlay attachment, two equally decorated stacked nodes with the identical ribbon, and mixed-width cases. Check nominal capture, axial retention, ligament thickness, alignment, insertion/removal and grid effects, then physical load/creep/fatigue testing. No CAD, numerical or physical validation has yet been performed for this decision. Public normative specifications remain unchanged while the structural-panel architecture is being evaluated.

## Clarification of vertical bearing
[ADR 0019](0019-structural-bearing-and-stack-registration.md) establishes direct structural side-plate bearing and complementary stack registration as the intended primary compression path. Decorative plates must clear that interface; their outward ribbons may still transmit retention forces. This clarifies the earlier conditional bearing language without changing the direct-slide interface.
