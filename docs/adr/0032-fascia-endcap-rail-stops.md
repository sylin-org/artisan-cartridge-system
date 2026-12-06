# ADR 0032 — Fascia endcaps as accessory-rail stops

Status: Accepted design intent; engineering realization unvalidated
Date: 2026-12-05
Refines: ADRs 0028 and 0031.

## Context
The creator clarifies that the dark lozenge endcaps ("hubcaps") should close the ends of the fascia accessory rails. Accessory carriers slide in from an open end, are positioned by screwless clamps, and cannot leave the track when the endcaps are secured.

## Decision
- Investigate continuous miniature rails across the fascia width (transverse to the rear-loading caddy guides), with common captive carrier profiles.
- Use finger-operated clamps or positive indexed locks to establish each carrier's working position. Endcaps provide secondary axial escape prevention; they do not replace individual positional retention.
- Provide rail-end capture features on both endcaps and positive, tool-free endcap retention against the relevant rail-axis loads. The right endcap retains its lateral power control and forward status indicators.
- Prefer loading accessory carriers through the left end when this avoids disturbing the wired right endcap. Permit access to either end when safely disconnected and accessible. Preserve the established three-piece exterior and independent core/caddy interface.
- Keep fan, connector, sensor, display and controller adapters independent of the rail geometry; ensure no bare electronics, loose hardware or wires are trapped in the guide path. Power down and disconnect relevant cables before service.

## Validation
Model rail entry, carrier placement, local clamp engagement, endcap stops and endcap latches as separate features. Test insertion and removal, clamp slip and failure, positive end-stop capture, connector loads, vibration, all intended orientations, wiring, optical/control access and thermal/airflow keep-outs. Verify side access for standalone and dense-colony configurations; do not promise accessory replacement in a blocked row. The endcaps are not part of the primary stack weight path. No CAD or physical tests performed; exact geometry remains open.
