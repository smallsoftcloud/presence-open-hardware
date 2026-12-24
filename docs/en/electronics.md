# Electronics and control — specification only
[中文](../zh/electronics.md) · [Home](../../README.md)

Proposed blocks: USB-C 5 V charging input → compliant protected single-cell rechargeable battery/charger (candidate 200–400 mAh, 3.7 V) → local timer/control with independent watchdog and hardware release gate → normally released latch. Buttons select ordinary mode or 5/10 minutes, confirm closure and start; small low-power display; closure, battery and temperature monitoring. No radio or phone data. A real charging circuit, component selections, schematic, PCB, firmware and actuator are **not delivered**. A phone that supports reverse power could charge the folio, but this is optional and unverified.

| State/event | Required behaviour |
|---|---|
| Presence/default | Non-powered mechanical closure; freely open |
| Timed preparation | Set 5 or 10 min while open; confirm closed, power/temperature safe; deliberate start |
| Timing | Monotonic independent timer; repeat presses cannot extend/restart; timeout releases |
| Emergency | Accessible, independent, unlimited, tool-free mechanical release even without power |
| Fault/low power/reset/watchdog | Release; reboot to Presence, no re-lock |
| Charging | Reject timed lock while charging |

Initial energy-budget hypothesis only: 0.30 W continuous, 1 W brief peak; 300 mAh × 3.7 V ≈ 1.11 Wh, 60% usable assumption gives approximately thirteen 10-minute cycles at 0.05 Wh each. Actual actuator current, battery capacity, thermal behaviour and runtime must be measured. Avoid storing a charging phone in an enclosed space; no simultaneous phone charging arrangement is part of this design. Do not assemble or connect an unreviewed battery/actuator design.
