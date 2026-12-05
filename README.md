# Artisan Cartridge System (ACS)

A modular, repairable, screwless desktop computing construction system. Born from Project Zen Garden Case, ACS gives reclaimed thin clients and contemporary miniature computers a shared physical language.

**The enclosure should outlive the electronics.** Inspired by the bold industrial design of 1980s Japanese home computers, the collectibility of MiniDisc, and the mechanical clarity of Japanese joinery.

## Architecture

- Universal rectangular structural cradle, with interchangeable skins and grilles.
- Protruding, double-chamfered, replaceable fascia with recessed connectivity and optional instrumentation.
- Independent status spine and power control.
- Board-specific caddy and rear I/O plate; Dell Wyse 5070 standard is the first target.
- Captive undercut rails for external docking, internal caddy and fascia.
- Two-stage tool-free service: release fascia, slide forward, press hidden caddy latch below its travel plane, slide caddy forward.
- Rear-inserted double-hook strips join nodes vertically or horizontally; recessed grid-key candidate supports nominal 2 × 2 geometry.
- Future compatible extended-depth, wide and taller modules; optional ESP32 instrumentation, protected power distribution and expansion modules.

## Current baseline

ZG-01 r0.4 — Unified Joinery. **Concept engineering only.** No manufacturing approval, physical strength or fatigue tests, thermal qualification, measured PCB fit or hot-swap capability. Dimensions are provisional. Retain OEM cooling and power hardware for initial experiments.

See [project bible](docs/PROJECT_BIBLE.md), [roadmap](ROADMAP.md) and [r0.4 recorded checks](engineering/r04/checks.json).

The initial repository bootstrap preserves the documentation and recorded numerical evidence. The complete r0.4 CAD archive (including required baseline STEP inputs and source scripts) must be imported before builds or tests can be reproduced from this repository. See [import instructions](engineering/r04/IMPORT.md).

## Development principles

Parametric source and required input solids are authoritative; renders and generated exports are derivative. Preserve design decisions and test evidence. Distinguish requirements, hypotheses, simulated checks and physical results. Keep load-bearing geometry independent of decorative panels. Never make a broken latch a reason to discard an enclosure.

## Project status

Experimental. Not an official Sony or Dell product. License selection and public release criteria remain open; do not assume that public visibility grants a hardware or software license.
