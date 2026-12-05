# ADR 0024 — Modular 40 mm height pitch and multi-caddy cartridges

Status: Accepted development direction; dimensions not qualified or frozen
Date: 2026-12-05
Supersedes: ADR 0023 (70 mm preferred development height). Refines ADRs 0004 and 0022.

## Context
The creator proposes a 40 mm base height and an 80 mm double-height cartridge rather than a single 70 mm reference height. The 35.6 mm OEM Wyse 5070 case is a useful thin-donor reference, not a measured bare electronics envelope. A double-height shell may accommodate taller modern mini-PC hardware or two independently removable thin-client caddies.

## Decision
- Investigate a nominal H1 = 40 mm vertical grid pitch, H2 = 80 mm, and integer multiples. F1 and FH2 retain the existing face-class nomenclature. Preserve the provisional width/depth and independent fascia depth; neither is frozen.
- Define pitch from structural bearing datums. Registration protrusions nest in mating recesses; clearances, seam allowance and nominal body height must be reconciled so two seated H1 nodes equal one H2 in grid height. Do not count protrusions as added pitch.
- H1 targets thin extracted donor electronics, subject to measured vertical stack-up. H2 targets taller donors and optional intermediate captive caddy runners for two independent caddies. Removable intermediate rails must not intrude into the tall single-caddy configuration. Evaluate two independent rear closures or a compatible split rear interface and independent retention, cabling, power, cooling, and status mapping.
- Use the same caddy interface where feasible; keep structural side-plate bearing, registration and ribbon retention independent of the electronics. Internal rails do not carry external stack weight.
- Define external rail coordinates relative to the height grid, including a mixed-height case: one H2 next to two H1 nodes. Investigate repeated rail locations and clearance for multiple ribbons without requiring an artificial structural seam within H2. Preserve outward rail replication on decorative plates.
- Develop the HitBit-inspired reference family in both heights; H2 is an opportunity for a generous instrument fascia while H1 is a compact sibling. Do not merely stretch the earlier model.

## Alternatives
Single 70 mm base; 40 mm modular pitch with 80 mm double height (preferred); larger minimum pitch if actual donor stack-ups invalidate H1.

## Validation and consequences
A 35.6 mm intact device leaves just 4.4 mm in a nominal 40 mm envelope before structure, supports, connector clearance and airflow. Two intact devices leave 8.8 mm in 80 mm before those allowances. Neither implies compatibility. Measure actual PCB/cooling assemblies, bottom and top wall thickness, caddy/rail stack-up, underside clearance, fan inlet/exhaust and cable bend envelopes. Test tall single-caddy and dual-caddy H2 configurations with independent rear extraction and positive retention. Evaluate grid alignment, loads, creep, tolerances, airflow and safe service. No CAD, fit or physical tests are claimed by this ADR.

## Internal rail clarification
[ADR 0025](0025-repeatable-internal-caddy-levels.md) defines the intended reuse of the exact same H1 caddy at each level, using side-plate mid-level guides at the common height pitch. Integral and removable/recessed implementations remain candidates.
