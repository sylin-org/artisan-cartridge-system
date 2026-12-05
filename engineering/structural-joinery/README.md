# Structural panel joinery — investigation plan

Status: concept proposal; no new CAD solids or measured results.

Reference: [creator's exact sketch](../../reference/ideation/structural-panel-joinery.webp), [ADR 0016](../../docs/adr/0016-structural-sliding-panel-enclosure.md).

## Experiments
1. Parametric short corner coupons: positive plate rail, negative side groove, separate bearing shoulders, root fillets, insertion lead-ins and clearance variants. Test nominal cross-section fit, transverse capture and axial insertion. Compare against available FDM process tolerances.
2. Paired corners and four-plate short box: test assembly sequence, alignment, axial locks and torsional racking. Compare structural versus retained-cage/hybrid candidates at equivalent envelope and declared mass.
3. Rear closure and caddy: include rear I/O plate and generic rear guard alternatives; demonstrate independent structural load path, rear caddy stop/release and front fascia engagement. Verify actual board and cable envelopes when measured.
4. Integrate external docking grooves: compare ligament thickness and corner interference with previous docking-key geometry. Test single node, vertical stack, side-by-side and 2×2 configurations; preserve load-bearing joints during service.
5. Physical qualification on inert assemblies: controlled compression, side shear, pull-out, torsion, repeated cycles, elevated-temperature creep and failure mode. Select material, print orientation, wall thickness, load case and safety factor from evidence; no load rating before validation.
6. Confirm safe service with structurally unloaded nodes; only claim in-colony surface changes if a retained or independently supported load path is validated. Test cooling and electrical safety before powering hardware.

## Scope
This investigation does not change the current public normative specifications. Historical r07/r08 tests remain applicable only to the tested geometry. No numerical strength claims are derived from the sketch.

## Direct-slide exterior interface experiment (ADR 0018)
The decorative plate attaches directly to the host side plate using complementary longitudinal captive rails; it does not use an inward ribbon. Its outward docking rail pair replicates the host profile and vertical positions at an increased lateral offset. Model bare-to-bare stacked nodes with a ribbon, host-to-overlay direct slide, two equally decorated stacked nodes with the same ribbon across their external seam, and mixed or unequal-width overlays. Test direct-slide capture, positive axial retention, outward ribbon insertion, root ligaments, alignment, added-width classes, vent/connector clearance, safe removal and loads transmitted through the overlay. Do not require a hidden structural ribbon unless a separate, nonconflicting load path is engineered. Physical tests are pending.

## Structural bearing and stack registration (ADR 0019)
Treat direct upper/lower structural side-plate contact as the primary gravity load path, regardless of cosmetic finish. Add complementary vertical-seating registration features and broad bearing lands; reserve clearance for the decorative seam. Test boss/recess seating without tip bottoming, two-axis slip (including the free axis of continuous grooves), ribbon retention, tolerance variation, cumulative and eccentric compression, creep, uplift and failure cases. Compare bare and decorated configurations under the same loads. No dimensional or material freeze and no new validation evidence.

## Optional illuminated ribbons (ADR 0020)
Investigate a clear/tinted/diffusing key or independent optical insert, with removable low-voltage LED end illumination. Preserve structural bearing, insertion and detent clearances; qualify retention material independently from optical appearance. No change to the core interface or qualification status.
