# ADR 0019 — Direct structural bearing and stack registration

Status: Accepted design intent; engineering realization unvalidated
Date: 2026-12-05
Extends: ADR 0016 and ADR 0018.

## Context
The creator clarifies the intended vertical load path. Structural side plates of adjacent stacked nodes touch one another and carry the weight, whether or not decorative exterior plates are installed. The side plates may be made sufficiently thick for the specified load. A complementary recess on the top edge of a side plate and protrusion on the bottom edge of the side plate above register the nodes and resist sliding before the joining ribbon is installed.

## Decision
- Provide direct structural bearing lands along the top and bottom edges of both side plates. Vertical stack compression must pass from structural side plate to structural side plate, not through the decorative plates, caddy, electronics, fascia, or joining ribbons.
- Dimension and qualify the side plate walls, bearing lands, and root ligaments for the declared weight and handling conditions. No material, wall thickness, or load rating is frozen by this ADR.
- Provide complementary stack-registration features: a recess on the upper bearing edge and a mating protrusion on the lower bearing edge. Nodes seat by vertical placement. The geometry should resist relative horizontal displacement through positive engagement rather than relying only on friction or a press fit.
- Preserve sufficiently broad bearing lands around the registration feature. The feature must not bottom out before the lands contact. Avoid making narrow hooks or registration tips the primary compression path.
- The external joining ribbon provides positive retention against relative movement and separation, subject to qualified direct or decorated attachment paths. It is not the intended primary static gravity support.
- Decorative plates slide directly onto their hosts and reproduce the outward docking rail positions according to ADR 0018. Their upper/lower geometry must not prevent structural bearing or registration engagement. Give decorative plates suitable seam clearance and keep them out of the primary vertical load path in every supported configuration.
- Retain the rear caddy insertion and four-plate structural joinery proposal in ADR 0016, and the approved fascia and independent controls as design intent.

## Candidate geometry
Evaluate shallow, chamfer-led registration bosses/recesses with positive shear faces and running clearance. A continuous longitudinal tongue-and-groove constrains transverse movement but may permit movement parallel to its axis; use discrete locating pockets, interrupted features or end stops if both horizontal axes require positive restraint. One locating feature and a relieved secondary feature are possible ways to avoid overconstraint from long printed parts. These are engineering candidates, not prescribed dimensions.

## Alternatives considered
Gravity compression through decorative panels or joining ribbons; friction-only planar stacking; continuous longitudinal registration without axial restraint; discrete positive registration with broad structural bearing lands (preferred investigation).

## Consequences and validation
The intended static load path remains unchanged when cosmetic panels are installed. Shear, uplift, overturning, shock, transport, eccentric loading and ribbon retention still require separate validation. A decorative plate engaged by a ribbon can transmit retention loads despite carrying no primary gravity load. Do not equate removal of compression load from decorations with qualification of their retention joints.

Model bare and equally decorated vertical pairs, with and without ribbons, and mixed decoration cases. Verify structural land contact, boss/recess fit, residual decorative seam clearance, transverse and longitudinal restraint, ribbon insertion and positive axial retention, dimensional tolerances and root ligament. Evaluate cumulative loads and eccentricity for intended stack heights. Test compression, creep, shear, racking, uplift and cyclic assembly on inert coupons; examine layer orientation and material/temperature dependence. Do not lift or transport a stack or remove connected components based on this unvalidated concept. No CAD, FEA or physical tests were run in recording this decision.
