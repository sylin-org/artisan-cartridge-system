# ADR 0016 — Structural sliding-panel enclosure

Status: Proposed
Date: 2026-12-05

## Context
The creator proposes a lighter, directly interlocking enclosure in which the top and bottom plates provide continuous positive rail profiles and each side plate provides matching negative captive grooves. Separate raised caddy guides are integrated into the bottom plate. This is a structural alternative to the retained cradle and non-load-bearing surfaces in ADR 0005, the front-extraction service architecture of ADR 0003, and the panel-track and retainer experiments in ADRs 0011, 0014 and 0015. Do not silently supersede those decisions while the new concept is under investigation.

[Creator's original cross-section](../../reference/ideation/structural-panel-joinery.webp).

## Candidate assembly
1. Place the bottom plate on a stable surface.
2. Mount electronics on a compatible caddy and insert it from the rear into the bottom plate's raised captive guides. The rear I/O plate seats with the caddy.
3. Slide the left and right plates longitudinally onto the bottom plate from the front.
4. Slide the top plate in from the front, simultaneously engaging the upper grooves of the side plates and the proposed rear closure catch.
5. Slide and positively retain the fascia. Preserve the approved double-chamfered fascia, cutback, and independent power/status-control intent.

Continuous positive bearing shoulders should transfer compression; undercut hooks resist opening, and axial stops/catches resist longitudinal movement. Do not assume equal loading along the entire rail. Use generous root radii and avoid interference fits; material, tolerance and strength are unqualified.

## Proposed refinements
- Add structural rear closure or rear perimeter shoulders that tie the shell together without transferring stacking, racking or extraction forces to the motherboard, I/O connectors or caddy hardware. The model-specific rear I/O plate may travel with the caddy inside a standardized structural rear interface. A universal blank tray still needs a safe closure as appropriate.
- Design a front closure/bridge or corner stop to prevent longitudinal slip and racking without loading the decorative fascia or its ports. Both front and rear retainers need intentional tool-free release and positive engagement. A closed rectangular section provides potential torsional benefits only if the joints transfer shear with sufficiently low slip.
- Keep the rail bearing shoulders distinct from the small retaining tips; external docking-key grooves need a safe ligament to the panel-joint pockets. Preserve existing docking interface envelope if feasible, but do not claim compatibility before testing.
- Use long lead-ins, controlled clearance, accommodation for thermal expansion and home-printable segmented interfaces where necessary. Avoid forcing two long tight rails at once.
- Investigate independent rear caddy release without fully removing the top; otherwise explicitly define the top/rear service dependency. Power off and disconnect relevant cables before rear service; rear clearance is required. No hot swapping.

## Alternatives considered
1. Current retained load-bearing cradle with independent nonstructural skins (existing baseline).
2. Fully structural interlocking plates (creator's proposal).
3. Hybrid structural edge/corner members with interchangeable decorative surface inserts or sleeves, retaining a safe load path during cosmetic service.

## Consequences
The new design may reduce material and parts, increase closed-section stiffness and make assembly more intuitive. However, if a plate carries colony loads or external interlocks, removing it can interrupt the load path. Full five-minute reskinning of a loaded interior node without moving neighbors must not be claimed for the structural-panel variant. Unload and mechanically support the node before removing structural panels unless a separately validated retained load path exists. A hybrid or removable nonstructural inserts may preserve the dense-colony transformation requirement.

Rear insertion changes the previously accepted front-service sequence. The rear clip must not unintentionally trap the caddy or transmit loads through its PCB or I/O. F0, exact section, rear/front closure, control mounts, airflow, printability and release sequencing are open.

## Validation gate
Compare prototypes of structural plate and retained cradle/hybrid using the same outer envelope and explicitly defined loads. Test positive rail engagement, tolerance sensitivity, joint slip, axial stops, bending/shear, torsional racking, sustained compression/creep, print orientation and root fatigue. Model external docking groove conflicts and safe partial assembly/disassembly; physically test inert coupons before powered builds. No FEA, CAD fit, physical strength or thermal tests are claimed for this proposal.

See [candidate engineering plan](../../engineering/structural-joinery/README.md).
