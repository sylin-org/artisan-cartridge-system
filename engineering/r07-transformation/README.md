# ACS r07 — Transformation geometry

Experimental F1/D1 integration, based on exact r06B solids. Not a production enclosure or a validated five-minute transformation.

## Geometry
- Four central-band skins with longitudinal captive rails and 0.25 mm nominal profile clearance; panel length 218 mm, retained rear stop region. Each panel exits toward the front after fascia removal. Structural corner bands remain visible. No axial front skin retainers yet.
- Bottom cradle nose locally reinforced above skin pocket. Fascia relieved internally. Final reinforcement upper surface z=-22.75 mm, below the universal tray quarter-turn feet at z=-22.45 mm (0.30 mm nominal vertical separation). The upper bound is a clearance decision, not a structural strength rating.
- Right skin guide passes through the status spine. Power button proxy relocated from the exterior side plane to the fixed spine's forward-facing lower pad to clear that passage and improve access in a dense colony. This is a proposed design adjustment, not approved final styling; actual switch, wiring and finger access remain open.
- Side skin diagonal openings register with fixed cradle slots when seated. Dense stacks can obstruct side vents: no airflow/thermal qualification. The top is intentionally not qualified as a ventilation system.

## Verification
`checks.json`: 18 valid one-solid components; no positive-volume seated overlaps; four conservative full-length panel sweeps against own stationary solids after fascia removal; sixteen corresponding sweeps against neighbors and eight installed key solids in a nominal 2×2 colony; no interference. Six fascia actuation, seven fascia extraction, six caddy press and eight standard caddy extraction positions clear; three locked fascia pull probes blocked; eight key swept corridors clear. Four rear-stop probes blocked at 2 mm; front axial stops/latches are not implemented. Section capture tests resist sampled transverse displacements; not structural/load tests. No continuous fascia/caddy sweep proof.

The earlier higher nose reinforcement failed sampled universal mini-PC tray extraction (14 mm³ interference per affected foot; see rejected log). Final lower nose passes `universal_delta_checks.json` for both universal configurations at the eight previously verified r06B sample positions, using conservative bounding additions and exact new skin/button exports. This is an incremental proof relying on r06B recorded checks, not a fresh full-export independent run. `check_universal.py` provides a more expensive full check; its earlier run timed out after the mini-PC results, before the final clearance fix. Exact r05B STEP test inputs are supplied.

## Reproduce
Install CadQuery, Shapely, NumPy, VTK, Pillow. Run `python build.py --export`, `python check_universal_delta.py universal_inputs`, `python render.py`. `python check_universal.py universal_inputs` optionally checks all imported solids. Historical rejected source must run only in an isolated copy. `assembled.step` and `skins_withdrawn.step` are exact CAD poses; generated PNG and WebP render views are VTK, no ImageGen. The colony is a positioning view (keys not drawn); keys were modeled in regression and supplied separately. Colorways are finish studies, not different geometries.

## Open gates
Independent skin front retainers and release ergonomics; real power switch, light pipes and connectors; finish seams, corner coverage and aesthetic acceptance; measured board fit, thermal, structural, print, fatigue and human timing tests. No hot swap. Power off before service. No manufacturing approval.
