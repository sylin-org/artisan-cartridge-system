# ACS r0.5-A — independent surface-track experiment

Experimental geometry, not an integrated chassis or manufacturing approval. Inherits the r0.4 recessed docking and caddy pocket cross-sections. All units mm. Four sliding cosmetic surfaces remain inside nominal 220 x 55 core section; the side skin is a 24 mm tall central strip and the top/bottom cover a 180 mm central width, leaving the structural corner bands exposed. Cosmetic full coverage is not resolved. Nominal 0.25 mm pocket offset is a test hypothesis, not a print tolerance recommendation.

## Reproduce
Python with CadQuery, Shapely, matplotlib. Run `python probe.py` for section checks and STEP/STL outputs. To repeat baseline front exit probes run `python probe.py /path/to/zen_garden_r04/parts` with the original r0.4 exports. The front corridor covers y=-220..0; it tests fixed front structures only, not continuous full-frame extraction. The r04 cradle lip and right status spine/power/LED proxies obstruct bottom and right withdrawal. Top and left clear this front corridor only. No front retainers, spring design, rear stops, vents, cables, real electronics, thermal/strength or human usability checks. The 2x2 result is a cross-section study, not full assembly validation.

## Physical experiment
`parts/top_corner_frame.stl` and `parts/top_corner_skin.stl` are matching 40 mm long coupon sections, with other baseline pockets retained. Print in appropriate trial material and orientation; measure fit and inspect lip deformation. These are small unloaded test pieces, not functional computer components. Test clearance variants before deciding on the interface. Full section panel exports are also 40 mm axial length.

## Next
Design front-open routes for bottom skin and right skin without compromising the F0 nose, caddy latch, power/indicator access, or load path. Independently retain each panel axially; keep all actuation reachable after fascia removal with neighbors in place. Prove continuous 3D clearance in assembled 2x2 geometry, then implement multipart printable panels and validate cooling and mechanical loads. No changes to the r0.4 baseline files were made.

The complete ACS_r05A_surface_interface.zip artifact, including CAD exports and Python source, is available from the originating chat and is not yet imported into Git.
