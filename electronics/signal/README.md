# ACS Signal — telemetry lighting accessory

Proposed optional accessory; not a released kit. See [ADR 0021](../../docs/adr/0021-addressable-telemetry-lighting.md).

Architecture: node telemetry adapters → optional Moss/telemetry gateway → read-only local feed → ESP32 → mapped addressable LED segments and removable diffusers.

## Candidate visualization modes
- Utilization: bar length indicates CPU or GPU utilization selected by the operator; unknown readings are distinct from zero.
- Thermal: calibrated temperature display using hardware-specific warning thresholds.
- Activity: brief directional pulses for observed workload transfers, only when source/destination mapping is known.
- Ambient: static user-selected color.
- Dark: LEDs off.

A physical seam can represent one node, two separately assigned halves, or a configured logical link. No implicit network topology. Local animation smooths incoming measurements; stale values fade to unknown. User brightness limits and electrical current limits apply in all modes.

Prototype with simulated telemetry, two short segments, an external protected low-voltage supply, and suitable signal-level circuitry. Keep all parts removable and outside load-bearing surfaces. Exact parts, pinout, transport, firmware, power budget and mechanical carrier are pending. No production qualification.
