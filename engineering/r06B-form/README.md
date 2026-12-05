# ACS Form & Function revision B

Experimental r04 enclosure branch following the reference design contract. All dimensions in mm; not approved for manufacture.

- Each horizontal loft section has equal cutback width and depth (45 degrees in XY). Six sections use widths 10,18,23,23,16,10 mm from bottom to top; corresponding front y values -24,-32,-35,-29,-26,-20. Trim rearward additions to the original interface envelope.
- Added narrow fixed spine baffle above the caddy rail plane and upper fascia release-pocket shield. Control positions remain unchanged. Cosmetic gaps and actuator appearance remain unresolved; do not treat this as final visual acceptance.
- 16 valid components; fascia/cradle/spine single solids; affected pair checks clear; six actuator, eleven released fascia, eight standard caddy sample positions clear; three locked withdrawal samples blocked; eight external key corridors clear. These are sampled rigid geometry results, not strength or fatigue tests.
- Independently reimported r05B universal caddy STEP component files against the exported revised enclosure: both protected-device proxy layouts had no locked-envelope overlaps and eight sampled withdrawal positions each clear with the latch depressed. Cable routing, band tension, fixture detents and physical fit remain unqualified.
- r05A independent cosmetic skin tracks are not integrated. Remaining bottom-nose and right-spine exit problems, side control access, airflow, actual PCB fit, latch return/retention and material testing remain open.

## Reproduce
Python with CadQuery, Shapely, NumPy, VTK. Run `python build.py`, `python render.py`, `python check_universal.py /path/to/r05B/parts`. Exact r04 input STEP files included in inputs/. r05B STEP component inputs are in the separate universal caddy archive. Renders derive from exported STL; colored finish partition is for visualization, not a separate manufactured joint.
