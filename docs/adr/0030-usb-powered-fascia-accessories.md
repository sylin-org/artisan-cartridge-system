# ADR 0030 — Optional USB-powered fascia accessories

Status: Proposed
Date: 2026-12-05
Extends: ADR 0029.

## Context
A user may dedicate an existing donor USB port to a low-power 5 V intake fan, or retain USB connectivity using a properly designed hub accessory. This avoids requiring donor-specific fan headers or PCB modification.

## Candidate
Use a short, removable USB power harness with strain relief, protected fan output and an accessible polarized low-voltage disconnect. First prototype: one 5 V 3010 fan (Sunon MF30100V2-1000U-S99, nominal 80 mA, 0.4 W). A two-wire 5 V variant may simplify fixed-speed operation. Verify startup, locked-rotor and maximum current and applicable USB power-state behavior; do not assume nominal current is worst case. A passive cable is only suitable on a source explicitly supporting the intended non-enumerating power load. For a general host-port accessory, use an appropriate enumerating USB function with load gating and suspend handling, or an appropriately implemented USB-C power sink on a supported source. No USB PD voltage increase needed.

A second option is a real USB hub with a managed power budget, downstream port and accessory branch; not an unqualified passive VBUS splitter or parallel data wiring. A hub's own consumption and downstream load must be included. Do not combine power from multiple host ports or backfeed the host. Use source-appropriate current limiting, inrush control, insulation and connector retention. USB-C requires correct CC termination and current advertisement handling; no assumption that every port offers 1.5 or 3 A.

## Power and service
One/two/four example fans consume nominal 80/160/320 mA (0.4/0.8/1.6 W) excluding controller and losses. Configured USB 2.0 peripheral limit is 500 mA; configured USB 3.0 SuperSpeed peripheral limit is 900 mA; USB 2.0 peripherals remain limited to 500 mA on standard USB 3.0 ports. Before configuration, applicable limits are lower (100 mA USB 2.0, 150 mA USB 3.0). These are not blanket power-only cable allowances. Validate host power during boot, sleep, shutdown, fault and restart, cable drop and fan stall. Preserve OEM cooling; if the intake is necessary for safe operation, qualify failure detection/thermal response or supply independently. Disconnect power before mechanical service.

Optionally investigate a small USB-connected fan controller with temperature sensing, PWM and tachometer, host telemetry and autonomous safe fallback, not mandatory for basic ACS compatibility. Do not assume 12 V fan header or PWM signal compatibility.

## Sources and validation
- Fan nominal ratings: https://www.digikey.com/en/products/detail/sunon-fans/MF30100V2-1000U-S99/25574854
- USB-IF peripheral power policy: https://compliance.usb.org/index.asp?Format=Standard&UpdateFile=Policies
- USB unit load and configuration summary: https://www.mouser.com/pdfdocs/EZ-USB_FX3_TR.pdf
- USB Type-C source advertisement and sink behavior: USB Type-C Cable and Connector Specification R2.0, sections 2.3.4 and 4.5.2.3.

Prototype on protected bench supply first. Validate donor port behavior, fan current, harness and controller, host/hub compatibility and thermal operation. No electrical prototype, CAD or physical tests performed.
