# ADR 0025 — Repeatable internal caddy levels

Status: Accepted design intent; engineering realization unvalidated
Date: 2026-12-05
Refines: ADR 0024. Depends on the structural side-plate candidate in ADR 0016.

## Context
A double-height enclosure should accept two of the exact same H1 caddy plates rather than require a purpose-built dual-board carrier. Its structural side plates can expose an additional matched pair of longitudinal captive caddy rails at their horizontal mid-height.

## Decision
- For the structural-panel candidate, establish a common caddy runner cross-section and lateral spacing for a given width/depth class. A compatible H1 caddy can occupy either level in H2 without changing its bed or runners.
- Reference the lower caddy guide to a common bearing datum. The upper guide is one nominal height pitch (40 mm) above that guide, near the horizontal midpoint of H2. Do not assume the guide center is exactly 40 mm above the outer bottom surface: the lower guide offset must be included.
- Investigate integral mid-level side-plate rails as the simplest dual-caddy implementation. Compare recessed receiver profiles or independently removable intermediate guides when a tall single assembly needs the full internal cross-section. No intermediate full-width shelf is required.
- Preserve rear insertion and independently positive axial retention per caddy for the structural-panel candidate. Evaluate a split rear closure with compatible caddy-specific I/O faces and safe blanking for an empty level. The load-bearing rear perimeter and structural enclosure must remain independent of electronics and connectors.
- Treat the two levels as separate hardware positions: either may be occupied, independently serviced when safe, and assigned to different hardware roles. A caddy can carry computing or ancillary hardware if its envelope, attachment, thermal and electrical requirements are met.
- Generalize repeated internal levels to integer height multiples only after validating the H2 implementation. Preserve external structural bearing and docking interfaces; internal caddy rails support payloads, not the external colony's gravity load.

## Alternatives
A custom two-board tray; a full-width shelf; repeated integral side rails; removable/recessed intermediate guide system. Prefer common individual caddies and side-mounted guides, with the exact rail construction open.

## Consequences and validation
Model H1 and H2 using the same exact caddy CAD solid at two vertically translated poses. Check guide engagement, tolerance, simultaneous occupancy, underside and upper component clearances, cable bend and connector keep-outs, rear removal with the other caddy seated, independent latches and rear closures, and optional tall single-caddy configuration. Evaluate guide root ligaments against exterior docking and decorative slide profiles, caddy load and sag, printability, airflow and temperature with both payloads operating. No claim that two actual Wyse 5070 boards fit: donor PCB/cooling measurements are required. No CAD or physical tests were performed in recording this decision. This is not hot swap.
