# Artisan Cartridge System — project bible

## Mission
Make computing a tactile, creative, repairable hobby. Give discarded and modern small computers a shared physical language, equally at home under the stairs or on a desk. Owners can print compatible parts, buy finished kits, or design their own.

ACS standardizes cartridge interfaces, not motherboards, operating systems, visual styles or computing roles. The enclosure should outlive its electronics.

## Architecture
- A retained structural cradle carries load paths, docking interfaces and internal caddy guides.
- Independent sliding left, right, top and bottom surfaces enclose the cradle; cosmetic panels do not carry inter-node loads.
- An interchangeable fascia defines the front interface independently of depth and can provide connectivity, displays or controls.
- A hardware-specific sliding caddy holds electronics and a rear I/O panel. It may carry multiple boards when validated.
- A generic universal caddy provides an entry point for unsupported hardware, including single-board computers, using configurable restraints and optional compliant positioning pads without a bespoke rear I/O plate.
- A persistent status spine and power control remain independent of the cosmetic theme.
- Common captive undercut rail principles guide caddy, fascia and external locking strips. Positive latches retain components along their sliding axes.
- Neighboring cradles connect with independent rear-inserted locking strips. Vertical and horizontal assemblies are intended use cases.
- Compatible dimensional classes enable larger enclosures, networking blades and expansion cartridges. Future electrical and power interfaces are separate specifications.

## Service and customization
Ordinary enclosure service is tool-free. Release the fascia, slide it forward, then operate the exposed caddy latch. The latch retracts below the travel plane. Mechanical loads must not be transferred through fragile PCB components or connectors. Retain necessary OEM cooling and grounding hardware.

A passive cosmetic transformation targets under five minutes without removing electronics or altering the cradle. Dense-colony transformation is a separate acceptance configuration. Powered fascia accessories may require safe manual disconnection. No hot swapping.

## Industrial design
The reference enclosure uses bold Japanese consumer-electronics-inspired styling: double-chamfered projecting fascia, asymmetric cutback, recessed I/O, separate status spine, purposeful ventilation, and opaque or translucent finishes. It is one interpretation, not a condition of interoperability. The [reference industrial design contract](specifications/REFERENCE_DESIGN.md) governs the reference enclosure: visual review of actual CAD and mechanical regression are separate acceptance gates.

Commercial model-style kits, themed surfaces, handmade panels and printable community designs should coexist. Color can express role or personal taste, not compatibility.

## Engineering
Prioritize hobbyist printing, replaceable wear parts, positive retention, independent load paths, safe ventilation, and reproducible parametric models. The first hardware-specific reference is the standard Dell Wyse 5070; actual board dimensions remain to be measured.

See [module specification](specifications/MODULES.md), [compatibility](specifications/COMPATIBILITY.md), [ADRs](adr/README.md) and [engineering evidence](../engineering/README.md).
