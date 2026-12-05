# ADR 0027 — Square roof and forward-projecting structural floor

Status: Accepted design intent; engineering realization unvalidated
Date: 2026-12-05
Refines: ADR 0016, ADR 0024 and reference design contract.

## Context
The creator reiterates an earlier geometry requirement: the top plate is square in the base W1/D1 form, while the bottom plate is deliberately not square. The earlier side-section showed the lower structure extending forward beneath the removable fascia, with the motherboard/caddy front aligned with the termination of the upper surface (F0).

## Decision
- Use the square top plate as the base core plan reference for W1/D1; its front terminates at F0. For other width/depth classes the top follows the appropriate rectangular core.
- Extend the bottom plate forward beyond F0, retaining a common rear datum. The projecting structural floor creates a support and service volume for the sloping, double-chamfered detachable fascia, cable extensions and optional instrumentation. Preserve the distinction between the core grid and added front envelope.
- Match positive top/bottom structural edge rails to the negative side-plate grooves, with safe end geometry and a clear insertion path. Define the forward extension and its 3D outline independently; the old 20 mm nose is historical, not a frozen dimension.
- Preserve direct structural side-plate stack bearing; the floor projection and fascia must not become accidental inter-node weight supports.
- Rear-insert caddies retain independent positive axial retention. Do not automatically transplant the old hidden front tray latch just because the original nose geometry survives.

## Validation
Model side/front/top views and actual swept assembly paths. Check fascia cavity, nose stiffness, connectors, front closure, side rail termination, stack registration, projection clearances and H1/H2 styling. No current CAD or physical tests validate this update. Latest clarification establishes shape intent; exact dimensions and new release topology remain open.
