# ACS engineering roadmap

## r0.5 — The Art of the Click
- [ ] Implement replaceable spring-return latch cassettes and captive actuators, with hard stops.
- [ ] Model automatic engagement ramps; ensure the caddy hook and actuator retract below the caddy travel plane.
- [ ] Keep fascia release front-accessible in both dense docking orientations. Preserve sequential service and F0.
- [ ] Add rear-accessible positive axial detents for external double-hook strips.
- [ ] Establish tolerance ranges, material assumptions, preliminary force estimates and failure cases.
- [ ] Generate rail, latch and front-service-section coupons; add regression tests and document results.

## Parallel work: modular surfaces and kit interfaces
- [ ] Define face/depth pitches, tolerances, skin guides and printable compatibility gauges.
- [ ] Engineer exchange of all four surfaces without removing caddy or structural keys.
  - [x] Nominal four-surface 2×2 cross-section candidate and obstruction probe (r05A).
  - [ ] Resolve bottom nose and right status spine extraction interference.
  - [ ] Design individual axial panel retainers and stops; preserve F0, controls and load paths.
  - [ ] Validate full surface coverage, independent front withdrawal, airflow and physical fit.
- [ ] Test standalone and dense-colony extraction, including trapped bottom/side panels.
- [ ] Build front-section and panel coupons.
- [ ] Specify F1/D1 and F1/D2 kits and investigate dual-5070 fit.
- [ ] Prototype universal tray: adjustable supports, soft pads, tension straps, positive stops and generic rear guard.
- [ ] Validate universal tray with SBC and inert surrogates, band failure, preload, aging, clearance and cable strain.
- [ ] Physically time the five-minute transformation in supported configurations.
- [ ] Validate multipart FDM strategy and materials.

## Parallel work: Wyse 5070
- [ ] Measure actual PCB outline, mounting holes, component envelope, connector positions, OEM cooling and grounding.
- [ ] Design board-specific retention and rear I/O plate. Do not load the PCB via the caddy latch.
- [ ] Validate cable routing and safe powered-off extraction. No hot swapping.

## Subsequent gates
| Revision | Gate |
|---|---|
| r0.6 | First Contact — physical coupon fit, actuation, repeat cycling and load testing |
| r0.7 | First Machine — actual Wyse 5070 adaptation and thermal/grounding validation |
| r0.8 | Industrial Renaissance — refine approved silhouette, colors, materials, CAD-derived Blender imagery |
| r0.9 | The Colony — eight-node configurations and sustained thermal/mechanical testing |
| r1.0 | Open hardware release — validated interfaces, evidence, manufacturing docs and explicit license |

Do not order a complete glossy shell before physical fit, retention, ventilation and electrical safety gates. Preserve the original exterior-lock strip sketch alongside the recessed candidate; do not silently freeze an experimental variant.

## Reference enclosure: form and function
- [x] Establish reference industrial design contract (ADR 0012).
- [x] Reconcile initial fascia profile and diagonal grille with r04 geometry; record nominal regression (r06-form).
- [ ] Refine 45-degree plan cutback, status spine, recessed release, port details and surface transitions; review against reference.
- [ ] Integrate independent sliding surfaces and universal caddy with the revised exterior; resolve blocked skin exits and preserve mechanical load paths.
- [ ] Validate thermal, structural, printability and physical service gates; produce CAD-derived Blender renders.

## Form & Function revision B
- [x] Establish equal-width/depth 45-degree fascia sections and regress affected nominal geometry.
- [x] Test existing universal-caddy layouts against the revised exported STEP enclosure.
- [ ] Resolve visible transition gaps, refine release and I/O detailing and achieve aesthetic acceptance.
- [ ] Integrate all four independent cosmetic surfaces and validate extraction corridors.
- [ ] Import exact binary dependencies and generated CAD/render assets.

## Integrated transformation candidate (r07)
- [x] Integrate four longitudinal skin guides with revised fascia and cradle; resolve bottom and right exits.
- [x] Record four own-node sweeps and sixteen neighbor/key sweeps, plus fascia, caddy and docking regressions.
- [x] Resolve initial universal tray anchor interference; verify conservative added volumes against r06B samples.
- [x] Preserve exact r07 engineering archive, sources, checks and render gallery in Git.
- [ ] Engineer front axial skin retainers, captive spring mechanisms and tool-free release ergonomics.
- [ ] Review proposed forward-facing lower spine power control and final cosmetic coverage.
- [ ] Verify real cabling, actual board fit, material strength, cooling, FDM tolerances and physical transformation time.

## Top-panel retention pilot (r08)
- [x] Compare edge and under-panel spring-return catches; record geometry and rejected attempts.
- [x] Regress central catch motion, local tolerance, fascia/caddy paths and docking corridors; reimport STEP and check both universal caddy layouts against added solids.
- [x] Archive all retained generated r08 artifacts and CAD renders in Git.
- [ ] Engineer captive slider guide/cap, fixed replaceable spring anchor, positive travel stops and insertion/removal access; rerun negative captivity probes.
- [ ] Validate spring force, notch/crossbar strength, FDM fit and wear using inert coupons before printing full chassis.
- [ ] Adapt to bottom and both side panels, then integrate fascia/caddy spring-return and docking-strip retention.
- [ ] Validate actual hardware, thermal behavior, safe service and five-minute transformation physically.

## Structural panel joinery investigation
- [x] Record creator's positive/negative rail concept, rear-caddy assembly sequence and architecture tradeoffs (ADR 0016).
- [ ] Create parametric corner coupons with distinct load-bearing shoulders and captive hooks.
- [ ] Model four-plate box, rear closure and independently retained rear caddy; preserve approved fascia.
- [ ] Compare structural, retained-cradle and hybrid load paths, mass, service access and printability.
- [ ] Regress external interlock clearances, rail insertion, axial locks and supported disassembly.
- [ ] Physically validate strength, joint slip, creep and fatigue before declaring a load rating.
- [ ] Decide whether ADR 0016 supersedes or complements ADRs 0003/0005; maintain greenfield specifications after decision.

## Direct-slide decorative plates (ADR 0018)
- [x] Correct the attachment model: direct complementary host/overlay slides, no inward joining ribbon; replicated outward docking rails.
- [ ] Model bare and equally decorated vertical stacks, demonstrating the same ribbon at either outward rail plane.
- [ ] Test positive capture, axial retention, clear insertion corridors, rail alignment and corner ligament.
- [ ] Evaluate added width, mixed bare/decorated and unequal thickness cases, and 2x2 grid compatibility.
- [ ] Validate compression bearing paths and inter-node shear/separation transfer through directly engaged decorative plates or independent structural bypasses.
- [ ] Verify safe supported removal and physical load, creep, wear and print tolerances.

## Direct structural bearing and registration (ADR 0019)
- [x] Record primary gravity load path through contacting structural side plates, independent of cosmetic finish and ribbons.
- [ ] Model broad bearing lands and complementary top recess/bottom protrusion; compare discrete and interrupted registration geometries.
- [ ] Verify seating, two-axis restraint, decorative seam clearance and ribbon engagement in bare and decorated vertical pairs.
- [ ] Compare wall thickness, bearing area, pocket roots and print tolerances; calculate declared stack load cases and eccentricity.
- [ ] Test inert coupons and stacked assemblies for compression, shear, uplift, racking, elevated-temperature creep and cycle life before rating.

## Optional ACS Signal telemetry lighting (ADR 0021)
- [x] Record ESP32-controlled addressable lighting concept and read-only telemetry boundary.
- [ ] Design removable optical carrier independent of qualified mechanical ribbon and bearing surfaces.
- [ ] Define versioned telemetry and segment mapping; implement simulator and optional Moss adapter against verified interfaces.
- [ ] Select components and validate protected low-voltage power, brightness/current limits, stale behavior, thermal performance and safe service.

## Modern donor hardware envelope study (ADR 0022)
- [x] Sample 16 mini-PC external envelopes and preserve sources.
- [ ] Measure extracted PCB/cooling assemblies; record mounting, ports, fan inlet/exhaust and OEM enclosure thermal dependencies.
- [ ] Compare 55/65/70 mm core heights and dimensional pitch before freezing H1; retain approved visual identity and direct structural bearing.
- [ ] Validate actual donor fit and thermal behavior, including intact-device universal caddy and multi-board layouts.
- [x] Select 70 mm as preferred external core height for the next structural prototype (ADR 0023); dimensional freeze remains pending.
- [ ] Regenerate structural joinery, registration, decorative direct-slide profiles, caddy and fascia at the preferred height; compare against the HB-F1XD-inspired design contract. Do not stretch the previous CAD indiscriminately.

## Modular height grid (ADR 0024)
- [x] Adopt 40 mm H1 / 80 mm H2 as preferred development direction; supersede single 70 mm target.
- [ ] Establish exact structural bearing datums and seam allowance so two H1 equal one H2.
- [ ] Measure Wyse 5070 electronics and cooling stack-up; validate H1 rather than relying on OEM shell thickness.
- [ ] Model H2 tall single-caddy and two-caddy variants with removable intermediate runners, independent rear release and I/O, power and airflow paths.
- [ ] Regress H1/H2 mixed-height docking, registration and outward decorative rail replication.
- [ ] Develop H1 and H2 reference fascias and validate physical fit, printability, structural loads and cooling before freezing dimensions.

## Reusable internal levels (ADR 0025)
- [x] Define identical H1 caddies at lower and mid-height H2 side-plate guides; nominal rail datum separation 40 mm.
- [ ] Compare integral mid-level profiles with recessed or removable guides for tall hardware.
- [ ] Model the exact same caddy solid at both H2 levels, independent rear closures, latches and empty-slot blanking.
- [ ] Test each extraction path with the other caddy seated; check rail ligaments, payload sag, cable paths and two-level cooling.
