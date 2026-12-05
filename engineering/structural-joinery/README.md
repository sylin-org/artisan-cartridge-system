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
