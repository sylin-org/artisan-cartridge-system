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
A starter kit for the structural-panel candidate contains fascia, two structural side plates, structural top and bottom plates, compatible joinery and closures, and a caddy. Electronics and PSU are separate unless listed. Optional cosmetic kits contain compatible direct-slide decorative surfaces and fascia; the structural shell and caddy are reused.

A D2 build uses the same F1 fascia, D2 structural plates/rails, matching decorative modules and a compatible caddy. Multiple boards are permitted in principle, not guaranteed to fit. Validate cooling, independent power, retention, network, I/O routing and extraction.

## Repeated internal caddy levels
For the structural-panel enclosure candidate, caddy runner geometry and lateral spacing are common for a given width/depth class. H2 supports two H1 caddy positions: lower guide datum and a second matched side-plate guide pair one nominal 40 mm pitch higher. Individual H1 caddies are reusable unchanged at either level, subject to dimensional and payload validation. The upper guide is near the side-plate midpoint; exact placement includes the lower guide offset. A tall single-caddy configuration requires suitable clearance or removable/recessed intermediate guides. No mandatory full-width dividing shelf.

Each occupied level has independent retention and an appropriate rear I/O closure; unused openings require suitable blanking. The structural rear perimeter, bearing lands and docking system remain independent of caddy loads and electrical connections. Mixed payloads require independent fit, safe rear extraction, cable and thermal validation. No hot swap or verified dual-5070 fit is claimed.

## Universal mounting tray
T-F1-D1-UNI is a generic printable bed with standard captive runners and caddy latch engagement, without a bespoke rear I/O plate. It accepts unsupported boards, SBCs such as Raspberry Pi, or intact small devices within the validated envelope.

Candidate retention system: a perforated or slotted bed with repositionable insulating support blocks, soft removable adhesive pads for positioning, captive edge stops and replaceable elastomer tension straps/bands anchored to selectable points. A strap may secure an intact device or bear on a suitable rigid adapter or safe mounting zone, not directly on fragile components, heatsinks, connectors or solder joints. Limit preload to prevent board flex. Preserve underside clearance and ventilation. Use temperature-appropriate, electrically insulating materials and evaluate tension loss, creep, aging and failure. Positive stops or other secondary restraint are required to prevent migration if a band fails; ordinary rubber bands or adhesive tack alone are not qualified retention for vertical, transported or unattended installations. Restraint must be appropriate to the actual hardware.

No model-specific backplate is required. Provide a generic vented rear guard or cable pass-through where necessary for touch protection, debris control, cable strain relief, airflow and shielding. External low-voltage OEM power initially; no exposed mains. Mechanical docking compatibility does not establish the safety of arbitrary electronics.

## Mechanical interface
The structural-panel candidate uses direct positive top/bottom edge rails engaging negative longitudinal grooves in the side plates. Structural side plates provide direct compression bearing lands, complementary registration features, caddy guide interfaces and exterior docking grooves. Decorative side plates slide directly onto their hosts and replicate the exterior docking profile at added width, without a host-to-decoration ribbon.

F0 is the upper plate front termination and nominal caddy/board front datum. The W1/D1 top is square; the bottom is non-square because it projects forward beneath the detachable fascia, forming a support/service cavity. Core grid depth excludes this projection. Exact nose outline, rail ends, front closure and fascia release remain open. Rear caddies require independent positive retention; the older front-latch topology is not assumed.

External double-hook keys capture raised retaining lips and insert from the rear. Positive axial retention is required. Distinct rail applications may use different dimensions and clearances.

## Fascia accessory interface
The reference development candidate provides a common miniature mounting-track interface in the projecting fascia service volume. Independently replaceable carriers slide onto transverse rails from an open fascia end and engage captive, finger-operated positional locks. The independently retained lozenge endcaps close the rail ends and provide secondary escape prevention. See [ADR 0032](../adr/0032-fascia-endcap-rail-stops.md). Candidate accessories include fans, air ducts, USB extensions, displays, controller boards, sensors and light guides. Prefer retained internal supports so passive colored cassette exchange does not disturb accessories; active cassette variants may use accessible detachable harnesses. Exact profile, pitch, retention and clearances are open. Preserve F0, front/endcap geometry, connector support, airflow and safe caddy service. No screwless accessory fit or load rating is yet qualified. See [ADR 0031](../adr/0031-modular-fascia-accessory-rails.md).

## Themes
Themes are independent of compute function. Select the left endcap, central cassette and right endcap finishes independently; color is not an interface class. Wired endcaps require safe powered-off service. Kits can include themed fascia and panels, decals and passive details. Third-party marks require appropriate authorization. Respect docking, airflow, control and service keep-outs.
