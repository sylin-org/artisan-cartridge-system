# ADR 0028 — Three-piece lozenge front assembly

Status: Accepted design intent; engineering realization unvalidated
Date: 2026-12-05
Refines: ADR 0012 and ADR 0027.

## Context
The creator identifies the reference fascia as a restrained colored cassette framed by dark lozenge-shaped endcaps, rather than a sculpted full-width wedge. Two supplied AI NODE industrial-design reference v1.1 images show the exploded front assembly and the right endcap exterior/interior. See [reference record](../../reference/ideation/FRONT_ASSEMBLY_V11.md).

## Decision
- The base W1/D1 shell has a square upper plate terminating at F0, a longer lower plate projecting toward the front, and side plates with a sloping front edge matching the front assembly. Rear datum remains common. Do not reduce this to a symmetric rectangular box with a thick external faceplate.
- The front composition has a central removable colored cassette, a left endcap and a right endcap. The cassette reads as three restrained, approximately rectangular color fields: upper return, principal sloping face and narrow lower return. Small edge radii and necessary functional cutouts are allowed. The endcaps provide the dark lozenge silhouette and alignment features; do not assign their volume to the colored cassette.
- Place the recessed dark I/O band in the lower region of the central cassette. Provide appropriate cable access and safe disconnection for active variants.
- Place the power button on the outward lateral face of the right endcap and the four status LEDs on its forward-facing strip, as illustrated. The left endcap balances the visual composition. Endcaps remain independently serviceable; routine color-cassette exchange should not require their removal or moving their controls if the attachment geometry permits.
- The upper/lower horizontal chamfers and earlier plan-view cutback intent must be reconciled with this decomposition; do not introduce an extra decorative wedge or distort the rectangular color fields merely to meet an assumed 45-degree dimension. Exact cutback, endcap outline, radii and dimensions require CAD review.
- Retain tool-free sliding assembly, positive retention, replaceable latch parts, structural bearing lands and independent rear caddy service. The pictured screws, material labels (metal and PC-ABS) and fictional product branding are illustrative and are not normative ACS choices.

## Consequences and validation
Create H1/H2 front and side orthographics before committing detailed geometry. Then model central cassette and endcaps as separate solids, check nose cavity, front closure, removal sequence, latch and connector paths, independent control mounting, stacked access and airflow. Review assembled and exploded CAD-derived views against the supplied v1.1 reference. The color cassette should not carry stack loads. Lateral power button access in dense rows remains an open issue; investigate access without casually relocating the button. No new CAD, mechanical or material validation was performed in this decision.
