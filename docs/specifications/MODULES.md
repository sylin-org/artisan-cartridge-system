# ACS module and kit specification

Status: draft. Interface dimensions, tolerances and load ratings are not frozen.

## Dimensional grammar
Width W, height H and depth D are independent grid classes. The fascia is indexed by width and height only.

| Face | W | H |
|---|---:|---:|
| F1 | 1 | 1 |
| FW2 | 2 | 1 |
| FH2 | 1 | 2 |
| FWH2 | 2 | 2 |

D1 is standard depth; D1.5 and D2 are candidate intermediate and double-depth classes. F1D2 denotes a standard face with a double-depth body. Grid pitches must account for seams and mating datums. The reference development target is a 40 mm vertical grid pitch (H1 nominal 40 mm, H2 nominal 80 mm). Structural bearing datums define pitch; seated H1 pairs must match H2 height. The provisional footprint is 220 × 220 mm and the fascia projection 35 mm; these are not normative dimensions. H1 targets thin donor assemblies; H2 supports a taller single caddy or optional intermediate guides for multiple independently retained caddies, subject to validation. Mixed-height docking must be evaluated on the common height grid.

## Parts
| Identifier | Meaning |
|---|---|
| F1 | Standard fascia |
| S-F1-L / S-F1-R | Standard-depth left/right surfaces |
| S-F1-T / S-F1-B | Standard-depth top/bottom surfaces |
| S-F1-D2-L/R/T/B | Four distinct double-depth surface parts |
| K-F1-D1 / K-F1-D2 | Matched four-surface kits |
| T-F1-D1-5070 | Wyse 5070 caddy with rear I/O panel |
| T-F1-D2-2x5070 | Candidate dual-5070 caddy, in depth |
| T-FH2-D1-2x5070 | Candidate H2 configuration using two compatible T-F1-D1-5070 caddies, not a distinct mandatory tray design |
| T-F1-D1-UNI | Universal mounting tray, no model-specific backplate |
| J-CORE-01 | Candidate common joinery kit |

D1 may be omitted in short surface identifiers only. Trays and kits use explicit depth. Each part declares interface revision, class, material, orientation, clearances and applicable constraints. Color/theme is an independent attribute.

## Kits
A starter kit contains fascia, four matched surfaces, structural cradle, compatible joinery, caddy and any required rear closure. Electronics and PSU are separate unless listed. A cosmetic kit contains a fascia and four surfaces; the cradle and caddy are reused.

A D2 build uses the same F1 fascia, D2 surfaces, frame/rails and caddy. Multiple boards are permitted in principle, not guaranteed to fit. Validate cooling, independent power, retention, network, I/O routing and extraction.

## Repeated internal caddy levels
For the structural-panel enclosure candidate, caddy runner geometry and lateral spacing are common for a given width/depth class. H2 supports two H1 caddy positions: lower guide datum and a second matched side-plate guide pair one nominal 40 mm pitch higher. Individual H1 caddies are reusable unchanged at either level, subject to dimensional and payload validation. The upper guide is near the side-plate midpoint; exact placement includes the lower guide offset. A tall single-caddy configuration requires suitable clearance or removable/recessed intermediate guides. No mandatory full-width dividing shelf.

Each occupied level has independent retention and an appropriate rear I/O closure; unused openings require suitable blanking. The structural rear perimeter, bearing lands and docking system remain independent of caddy loads and electrical connections. Mixed payloads require independent fit, safe rear extraction, cable and thermal validation. No hot swap or verified dual-5070 fit is claimed.

## Universal mounting tray
T-F1-D1-UNI is a generic printable bed with standard captive runners and caddy latch engagement, without a bespoke rear I/O plate. It accepts unsupported boards, SBCs such as Raspberry Pi, or intact small devices within the validated envelope.

Candidate retention system: a perforated or slotted bed with repositionable insulating support blocks, soft removable adhesive pads for positioning, captive edge stops and replaceable elastomer tension straps/bands anchored to selectable points. A strap may secure an intact device or bear on a suitable rigid adapter or safe mounting zone, not directly on fragile components, heatsinks, connectors or solder joints. Limit preload to prevent board flex. Preserve underside clearance and ventilation. Use temperature-appropriate, electrically insulating materials and evaluate tension loss, creep, aging and failure. Positive stops or other secondary restraint are required to prevent migration if a band fails; ordinary rubber bands or adhesive tack alone are not qualified retention for vertical, transported or unattended installations. Restraint must be appropriate to the actual hardware.

No model-specific backplate is required. Provide a generic vented rear guard or cable pass-through where necessary for touch protection, debris control, cable strain relief, airflow and shielding. External low-voltage OEM power initially; no exposed mains. Mechanical docking compatibility does not establish the safety of arbitrary electronics.

## Mechanical interface
The retained cradle owns structural corner members, exterior docking grooves and internal caddy guides. Four cosmetic surfaces slide along captive guides with positive finger-operated retention. Front-accessible release is preferred; exact geometry is open.

F0 is the front datum at the upper cradle termination; nominal board and caddy fronts align there in the reference layout. The lower nose houses the caddy latch, which retracts below the travel plane. The fascia conceals this release; changing cosmetics must not actuate it.

External double-hook keys capture raised retaining lips and insert from the rear. Positive axial retention is required. Distinct rail applications may use different dimensions and clearances.

## Themes
Themes are independent of compute function. Kits can include themed fascia and panels, decals and passive details. Third-party marks require appropriate authorization. Respect docking, airflow, control and service keep-outs.
