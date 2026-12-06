# ACS active engineering roadmap

Development candidate S01; no dimensional freeze or physical qualification. Historical roadmap is preserved in [engineering records](engineering/reassessment/HISTORICAL_ROADMAP.md). See [architecture reassessment](engineering/reassessment/README.md).

## Gate A — Structural section
- [ ] Model short side/corner coupons: direct structural panel joints, independent bearing lands, registration, caddy rails, direct decorative slide and replicated ribbon grooves.
- [ ] Evaluate profile clearance, root ligaments, axial restraint, bare/decorated stack seating, two-axis registration and same-ribbon insertion.
- [ ] Compare structural and retained-cradle candidates at declared loads/mass; print inert coupons.

## Gate B — Donor and fabrication
- [ ] Measure actual Wyse 5070 PCB/cooling assembly, mounting and connectors; establish H1 height budget.
- [ ] Investigate H2 and alternative H1 donors if 5070 does not fit safely.
- [ ] Define print process allowances, materials, bed constraints and compatibility gauges.

## Gate C — Integrated H1/H2 geometry
- [ ] Model square W1/D1 top stopping at F0 and extended non-square bottom nose; preserve fascia cavity and common rear datum.
- [ ] Model full shell, rear structural closure, front closure and independent tool-free rear caddy retention.
- [ ] Reuse exact H1 caddy at two H2 levels; removable/recessed guides for tall donor.
- [ ] Check full assembly, extraction, independent rear I/O and blanking, cabling, bare/decorated and mixed-height docking.
- [ ] Model H1/H2 three-piece lozenge front with separate endcaps, restrained three-plane color cassette, recessed I/O, lateral power button and forward LEDs; check front/side orthographics, cassette removal, control access and structural closure against ADR 0028.
- [ ] Refine H1/H2 industrial design alongside engineering; CAD-derived review, not ImageGen evidence.

## Gate D — Physical mechanical qualification
- [ ] Test insertion, load/retention, torsion, shear, uplift, creep, fatigue, print orientation and supported service.
- [ ] Define safe node mass, stack height, base stability and handling limits.
- [ ] Develop captive latches and ribbon detents for final interface; compare r08 spring insights.

## Gate E — Powered reference implementation
- [ ] Preserve OEM cooling and protected power, verify shielding/grounding, measure sustained temperatures in single and dual caddy configurations.
- [ ] Validate fascia controls, actual I/O, optical indicators and safe service.
- [ ] Physically time cosmetic transformations by configuration.

## Gate F — Ecosystem release
- [ ] Publish qualified mechanical spec, printable gauges, parametric source, contributor caddy kit and explicit licensing.
- [ ] Complete reference archive/provenance import and reconcile reference directories.
- [ ] Optional ACS Signal, shared power, network and accelerator accessories independently qualified after mechanical baseline.

## S01-F01 form pilot
- [x] Model H1/H2 square roof, projecting floor, sloping structural side plates and independent cassette/endcaps; record nominal fit and sampled forward fascia extraction.
- [x] Preserve exact CAD source, STEP/STL, checks, all seven original renders and creator-provided v1.1 front references.
- [ ] Reconcile provisional 228 mm outer width with final footprint and rail datums; integrate structural joint, registration, docking and decorative slides.
- [ ] Engineer endcap cavities, captive cassette release, recessed connector hardware and accessible side controls; refine edge radii and front silhouette.
- [ ] Verify actual donor fit and independent rear caddy rails, retention and airflow. No structural or physical qualification yet.

## Fascia intake and internal airflow (ADR 0029)
- [x] Survey standard 25/30/40/60 mm fans and identify first H1 packaging hypothesis against S01-F01 source.
- [ ] Model screwless 3010 carrier, recessed front intake, guarded duct/plenum and rear exhaust; preserve F0, cassette service and structural joinery.
- [ ] Compare single/dual H1 fans, H2 larger or per-level intakes, passive fascia and OEM cooling; check actual fit and pressure/thermal/acoustic behavior in stacked configurations.
- [ ] Prototype optional protected USB-powered fan harness and managed hub/controller variant; validate enumeration or source power policy, inrush, suspend and failure behavior (ADR 0030).

## Fascia accessory joinery (ADR 0031)
- [x] Establish common slide-on accessory carriers and captive tool-free clamps as design intent.
- [ ] Model miniature rail coupon and repositionable positive-lock carrier; compare direct-slide and indexed clamp candidates.
- [ ] Model 3010 fan and USB extension carriers against S01 H1/H2 geometry; verify cassette removal, controls, ducts, wiring and F0 keep-outs.
- [ ] Test inert coupons for vibration, connector insertion loads, wear, creep, accidental release and print fit before electrical and thermal qualification.
- [x] Define fascia endcaps as secondary accessory-rail stops (ADR 0032).
- [ ] Model transverse rail loading, local clamps, endcap capture and positive endcap release; verify left-end service without disturbing right-end wiring and evaluate blocked-side access.

## Manufacturing service reconnaissance
- [x] Research industrial printing services, finishes, preliminary H1 budgets and quote strategy ([research](research/manufacturing/printing-services/README.md)).
- [ ] Generate a process-specific quote/coupon pack with rail clearance variants, straightness witness and cosmetic sample; compare delivered quotes before purchase.
- [ ] Qualify coupon fit and finish, then quote complete revised inert H1 assembly.

## S02-A — First Contact coupon pilot
- [x] Generate six coupon families, original/A2 clearance comparison and full-length witness; preserve CAD, checks and RFQ.
- [x] Record nominal registration, bare/decorated ribbon and repeated caddy-edge probes, isolated fascia fit and hollowed endcap.
- [ ] Resolve A2 root radii, lead-ins, compound escape and axial retention; review 12 mm wall and provisional width without changing approved footprint.
- [ ] Add functional fascia clamps and positively retained hubcap stops; integrate full H1/H2 caddy and fascia fit.
- [ ] Obtain comparable supplier quotes, select inert test lot, measure physical fit and finish; no orders yet.
