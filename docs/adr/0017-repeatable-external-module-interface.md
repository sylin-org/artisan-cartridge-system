# ADR 0017 — Repeatable external module interface

Status: Superseded by [ADR 0018](0018-direct-slide-decorative-plates.md) — the inward ribbon attachment was a misinterpretation of the creator's proposal. Preserved for decision history.
Date: 2026-12-05

## Context
The structural sliding-panel enclosure proposed in ADR 0016 need not sacrifice personalization. The creator proposes that an external decorative plate attach to a structural enclosure through the same longitudinal double-hook joining ribbons used between complete ACS nodes, and expose its own compatible outward-facing rail grooves. Cosmetic panels therefore become thin attachable modules rather than a separate attachment ecosystem.

## Decision candidate
- Retain the structural top/bottom positive and side negative longitudinal joinery of ADR 0016; keep the raised caddy guides separate.
- Structural exterior plates expose the common external rail interface.
- A decorative module provides an inward mating interface and an outward interface with the same mating cross-section, rail orientation and connector family. Use the same independently replaceable double-hook joining ribbon, with compatible length and positive axial retention.
- Treat decorative modules, full nodes, and future passive or functional accessories as participants in one mechanical interface family. No dedicated cosmetic attachment profile is required by this candidate.
- The approved reference fascia, front appearance, rear caddy assembly concept and hardware-independent standard remain design intent.

## Interface constraints
Define interface planes, rail pair spacing, orientation, insertion corridor, closure, bearing shoulders, protrusion limits and layer thickness. Repeating a rail cross-section is not sufficient to guarantee full compatibility. An overlay may shift effective node dimensions and the outward mating datum; investigate recessed/flush overlays and explicit offset or pitch classes. Do not silently break F1/D1 compatibility or dense 2x2 key access.

## Load and service distinction
A decorative plate is not automatically load-bearing merely because it accepts the standard ribbon. For standalone trim, retain the qualified structural load path independently. If another node connects through the decorative module, its joints, shoulders, material and axial retention must qualify for the declared stacking, shear and handling loads, or a separate structural bypass must carry those loads. Limit repeated layers to validated configurations. A loaded intermediate panel cannot be withdrawn safely without unloading or independent support; do not imply that the five-minute transformation target automatically holds for every colony arrangement. Front/rear ribbon access and shared interlock occupancy require explicit service sequencing. Maintain vent, cable and control keep-outs.

## Alternatives considered
- Separate cosmetic-only guides and latches.
- Common rail geometry with non-load-bearing overlay and independent structural docking path.
- Common rail geometry with load-rated pass-through overlay.
- Recessed or indexed-thickness overlay to retain grid compatibility.

## Consequences and validation
This proposal extends ADR 0016 without finalizing it or superseding accepted ADRs 0003/0005. Model a bare-to-bare joint, shell-to-overlay joint, shell-overlay-node chain, and two overlays between nodes, using the same ribbon section. Compare rail spacing, corner ligament, insertion paths, stacked grid pitch, axial stops, compression shoulders, shear and torsional load paths; include independent skin removal and failure cases. Test physical coupons before claiming structural performance. No new CAD or physical tests have been run for this decision.
