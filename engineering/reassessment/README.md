# ACS architecture reassessment — 2026-12-05

Reviewed repository main at 8a84f4f823cbd5b920e41e3c6bb75bb264691763. Document/evidence audit, not a new CAD build or physical qualification. Local r07/r08 ZIP integrity was checked; remote segmented archives were not independently reconstructed during this review.

## Recommendation
Adopt S01 as the next structural engineering candidate, not as a released or frozen standard. Preserve the retained-cradle r07/r08 geometry and evidence as a comparison/fallback. The structural side-plate architecture, 40/80 mm pitch and rear-loading reusable caddies require a new parametric assembly and fresh regression. Do not finish the old top-skin latch before the new joint and service topology is established.

## Disposition

| Area | Evidence | Action |
|---|---|---|
| Open form factor, kit taxonomy, hobby printing, greenfield docs | ADRs 0001/0004/0006/0007/0009/0012/0013 | Retain |
| Captive rail profiles and double-hook ribbons | r01–r04, recessed 2×2 candidate | Reuse profile/test methodology; no inherited fit claim |
| Retained cradle and front extraction | r07: 18 solids, four own-node and sixteen neighbor/key panel sweeps, eight key sweeps | Historical comparison; new rear service and structural plate joints require fresh modeling |
| Universal caddy | r05B, r06B sampled regression, r07 conservative delta regression | Reuse restraint/bed concept; adapt runners and rear interface |
| Exterior design | r06/r06B chamfers and 45° plan cutback | Reuse reference intent, not old dimensions |
| Spring latch | r08: 19 release samples, 0.8 mm hook clearance, eight valid reimported components; slider escapes with panel removed | Retain spring/ramp/negative-test insights; defer exact cassette |
| Direct structural bearing, registration, decoration | ADRs 0016/0018/0019 | No integrated CAD; first S01 experiment |
| 40/80 mm internal/external grid | ADRs 0024/0025 | Verify datums and identical caddy fit |
| Signal, power, expansion | ADRs 0020/0021 and earlier concepts | Optional; defer until mechanical core |

## New geometry constraint
The upper structural plate is square in the W1/D1 reference. Its front terminates at F0. The lower plate is not square: it projects forward of F0 to support the removable projecting fascia and enclose a service/connector cavity beneath the sloping front. The previous side-section sketch establishes this relationship; the exact new attachment has not been modeled. Keep the rear datum common and distinguish core pitch from the nose and fascia protrusion. Preserve the direct top/bottom positive rail and side negative groove concept. The old r04 20 mm nose and 35 mm fascia are historical hypotheses, not new mandatory dimensions. The earlier concealed front caddy latch is not automatically applicable to rear-loading caddies. Preserve independent positive rear retention and define new fascia retention. No symmetric square-box simplification.

## Critical gates
- H1 feasibility: measure actual 5070 PCB, cooling assembly, component heights on both sides, mounting and I/O. 35.6 mm is OEM enclosure height, leaving 4.4 mm nominal in 40 mm before new structure and clearance; two intact units leave 8.8 mm in 80 mm. Neither establishes fit. If H1 fails, assign this donor to H2 rather than compromise safety. H1 remains useful for lower-profile hardware.
- Side-plate section: top/bottom joining grooves, internal guides, exterior slide/docking grooves, registration and bearing lands must coexist. Compression uses structural lands; hooks/ribbons resist movement, not primary gravity loads. Evaluate ligaments, layer direction, contact, creep, shear, uplift, and torsion. Registration must constrain both horizontal axes; a continuous longitudinal groove alone does not.
- Grid: bearing-plane pitch 2×H1 = H2. Validate bare/decorated equal and unequal offsets, horizontal docking, mixed H2/2×H1 and dense junction access. Different decoration thicknesses may need adapters. No promise of compatibility based on cross-section alone.
- Service: rear perimeter and front closure resist axial slip/racking without electronics or decorative fascia bearing structural loads. Rear I/O closures and per-caddy release must not be trapped by top closure. Cosmetics may carry ribbon retention loads even though structural plates carry gravity; support/unload before releasing linked parts when needed. Five-minute transformation remains a configuration-specific target.
- Cooling/electrical: candidate front-to-rear ducting; preserve OEM thermal/grounding functions, use external OEM DC power initially, no exposed mains or hot swap. Validate both H2 levels under sustained load.
- Printing: 220 mm footprint is not automatically printable on a 220 mm bed including clearance/brim. Compare multipart solutions; no unqualified splits in primary load paths.
- Visual: separate H1/H2 reference designs, double-chamfered projecting fascia, 45° plan cutback, recessed ports, angled status spine, accessible controls and purposeful ribs. No fake engineering renders.

## Next sequence
1. S01-A short side/corner coupons, positive/negative panel rails, decorative direct slide and replicated docking grooves; compare candidate clearances, bearing lands and root ligaments; register two bare and decorated nodes with same ribbon.
2. Parallel measured donor stack-up and printability gauges.
3. Full H1 and H2 shells, square top and projecting bottom, rear closure, same exact H1 caddy translated one pitch; optional upper rail and tall single-caddy version. Regress continuous insertion, extraction, docking and partial assembly.
4. Inert physical qualification: fit, axial retention, compression, shear, creep, racking, uplift, cyclic operation and stable max stack load. Then working donor prototype with electrical and thermal tests.
5. CAD-derived H1/H2 visual review, transformation timing, publish interface gauges and contributor kit after qualification. Optional Signal/power/eGPU separately.

## Repository audit
The tree contains r06B/r07/r08 source and checks, all eleven r07 and ten r08 archive segments, reconstruction scripts and galleries. Local original ZIPs passed integrity checks (r07 SHA-256 93c7549e40022424172640a6cd668977ca5a7636f4622429217b75f59cbefb24; r08 3ee16d7571cc71cd0f1a1a13af106bedb01070f61cc145ed6acdf6d9272fff87). Remote reconstruction and regression tests were not rerun. Earlier independent archives and original Sony photograph/several early concept references are not listed in the inspected tree; some dependencies are in later archives, completeness not established. The two reference directories need indexing/consolidation without broken links. Public documentation is being reconciled with the S01 candidate while preserving historical evidence. No new mechanical or physical validation is claimed.
