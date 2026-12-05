# Form reconciliation study

Experimental branch of the r0.4 integrated CAD enclosure; not a qualified release or integration of r05A/r05B. The approved concept is a visual target, not a dimensioned drawing.

Provisional core 220 × 220 × 55 mm, F0 and maximum 35 mm fascia projection retained. New ruled loft with sloping front, separate upper/lower bevels, nominal 23 mm right cutback width and up to 12 mm depth (reduced near top/bottom). Dark finish region moves with fascia; controls remain fixed. Recessed connectivity mouths are proxies. Front release location retained; pocket shield added, with residual openings. Side vertical vents replaced with diagonal slots in structural side walls; no thermal/strength qualification.

Initial 4485.010602 mm³ lower nose interference was corrected with internal relief. Pocket shield initially detached; joined to left wall. Recorded nominal checks: 16 valid components, single solid fascia and cradle, no positive-volume overlap in checked pairs involving the fascia, insert, actuator or cradle; six actuator positions, eleven released fascia positions and eight released caddy positions clear. Locked fascia blocked at three sampled withdrawal positions. Eight external key swept corridors clear. Finish partition discrepancy 0.114423 mm³; split is for rendering, not a validated trim joint. Full solid is authoritative.

The separate sliding skins and universal caddy, actual PCB fit, cables, latch hardware, finger access, full physical strength and thermal tests remain outstanding. No manufacturing approval. No hot swap.

## Artifact and reproduction
The complete ACS_form_reconciliation_r06.zip (SHA-256: 80a5b0c81376c2299b0ec394bf708dfd8589f11f97b91b45bfeeeb342a87f8a2) includes exact STEP inputs, Python sources, STEP/STL outputs, comparison board, five CAD-derived VTK renders and numerical checks. It is available in the originating chat; archive/source and new binary renders have not yet been imported here. Run build.py and render.py with CadQuery, Shapely, VTK and NumPy. Repository checks are a transcription of the generated JSON, not a new run.
