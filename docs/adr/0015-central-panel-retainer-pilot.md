# ADR 0015 — Central under-panel retainer pilot

Status: Proposed
Date: 2026-12-05

## Context
Independent front-sliding skins require positive axial retention, accessible without releasing the motherboard or neighboring nodes. A transverse catch at the top guide clears nominal motion but leaves only 0.56 mm between the new pocket and structural docking channel.

## Candidate
Investigate an under-panel spring-return catch in the central front crossbar, with a blind notch and ramped entry face, square retaining face, and 1.8 mm downward release. Preserve the approved exterior, existing guide paths and F0. The selected pilot puts the pocket 56.36 mm from the nearest external docking pocket.

## Alternatives
Edge-mounted catch (not preferred); front gate; integrated leaf flexure; replaceable captive slider cassette. No architecture freeze yet.

## Consequences
Nominal local tests and STEP reimport support the geometry, not strength, fatigue, ergonomics, or production. The slider currently escapes in several directions when the panel is absent; fixed spring anchoring, positive stops and a screwless captive guide are required. The crossbar pocket weakens material locally and the hook rides the panel underside during insertion; strength and wear remain open. Extend to the other three panels only after engineering captivity and suitable access. See [r08 evidence](../../engineering/r08-click/README.md).
