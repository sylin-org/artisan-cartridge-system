# ADR 0021 — Optional addressable telemetry lighting

Status: Proposed
Date: 2026-12-05
Extends: ADR 0020.

## Context
The creator proposes an ESP32-controlled addressable LED accessory that visualizes actual computing load through illuminated inter-node seams. It should work with reclaimed hardware without motherboard-specific lighting support.

## Decision candidate
Separate the qualified mechanical joining ribbon from the optional optical/electronic kit. Use a removable, diffused addressable LED insert or companion light guide, with a shared ESP32 controller serving several independently mapped segments. A single end-lit light pipe cannot independently display spatial pixels without additional optical isolation or distributed emitters. Keep electronics, wiring and optical components outside structural bearing surfaces, rail capture geometry and extraction corridors.

Consume normalized read-only telemetry from a host adapter or optional Moss integration; do not require Moss, a specific OS, or network access for mechanical operation. No particular existing Moss API is assumed. Map physical LED segments explicitly to node IDs or logical links; a mechanical seam is not necessarily a network link. Render animation and enforce brightness/current limits locally. Provide dark, ambient, utilization and optional workload-transfer modes. Stale or missing data must fade to a distinct unknown/offline state rather than falsely report idle or healthy. Provide user-configurable brightness, color-independent encodings, and a complete off mode. Avoid rapid flashing.

## Proposed telemetry contract
Versioned messages include source identity, node identity, sequence or timestamp, validity interval, optional normalized CPU/GPU utilization and temperature values, and optional observed workload-transfer events with source and destination IDs. Missing metrics are unknown, not zero. Configure normalization per metric and hardware; do not aggregate heterogeneous utilization into a misleading single percentage without a declared policy. Use authenticated local transport and read-only authorization; no orchestration control or remote execution is exposed to the lighting controller. Never display workload content or secrets.

## Prototype
One independently powered ESP32, two short addressable LED segments and a removable diffuser. Use a simulator first, then a read-only telemetry adapter for two nodes. Candidate 5 V LED supply, data-level compatibility/translation, common signal reference, overcurrent protection, thermal and voltage-drop budget, and enclosed connectors must be designed to the actual selected components. No live mechanical/electrical docking or shared-power assumptions.

## Validation
Test segment mapping, stale data, controller/network failure, brightness limiting, thermal behavior, optical isolation, power interruption, accessibility and powered-off removal. Confirm mechanical retention and bearing paths remain unchanged; do not weaken a structural ribbon to fit LEDs. No firmware, CAD, electrical prototype or tested Moss integration is claimed.
