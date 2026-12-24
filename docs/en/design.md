# Design specification — P02
[中文](../zh/design.md) · [Home](../../README.md)

## Concept and constraints
A reusable, adjustable folio that reduces easy access to the touch screen without taking away the owner's authority. Daily mode is a normal mechanical closure; timed mode is an optional, voluntary short commitment. Use calm materials, low-key controls, silent display, and a clear emergency release. No smartphone integration. The working name is not a claim of trademark registration.

## Mechanical geometry
All dimensions in mm. Coordinate convention: X centred on phone; lower phone end Y=8; nominal screen front Z=15, support surface Z=0.
| Parameter | Development target |
|---|---|
| Full measured phone envelope W × H × T | 64–86 × 135–175 × 6.5–14 |
| Rigid outside envelope | 124 × 208 × 27.70; excludes upholstery and final actuator |
| Width adjustment | Four jaws, 11 travel per jaw; manual open-lid setup |
| Height adjustment | Sliding upper bar, 40 travel |
| Depth adjustment | Rear shims 1–8.5 |
| Guard / tile inner surface | Z=18 / 17, screen nominal air gap 3 / 2 |
| Call windows | Five candidate positions starting Y=14,49,84,119,154; each 80 × 28; one exposed, others captive inside |
| Electronics envelope | Approx. 88 × 14 × 16 reserved, not selected parts |
| Latch interface | X53.5..62.5, Y78..112; keeper slot 3.4 × 6.5 |
| Hinge | Axis X=-58.5, Z=21.7; barrel Ø6, hole Ø2.8, pin Ø2.5 ×179 |
| Tolerances (draft) | Non-locating ±0.30; locating ±0.15; flatness 0.30/100; intended external edge R≥0.5, contact R≥0.8. Not released. |

A1 frame: side rails, rear support straps and bottom bay. A2 fixed bottom bar; A3 upper sliding bar (shared geometry in different position). A4 four jaw shoes with compliant contact pads. A5 rigid shield: 2.5 mm plate with selective openings. A6 blank inserts: 79.6 × 27.6, inner flange 90 × 30 × 1. A7 electrical module; A8 timed release interface only; A9 leather/lining; A10 pin, shims and pads.

Details: A1 rails X±50.50..54.50, Y−18..190; bar width 100.60, bottom Y2..7.20; top Y8+H+0.80; height slots X±48.70, centre Y145.90..185.90, radius 1.25. Jaws nominal side clearance 0.80. Latch holes Ø2.60 at X58.50, Y84/106. Guard and insert hole locations and layout are given by the shared dimensioned CAD and drawings. Hardware for clamp locking, tile retention, pin retention and rounded edges is not final.

## Compatibility
The model is adjustable rather than literally universal. Measure the complete phone including case, camera bump, buttons and protrusions, not catalogue dimensions alone. Foldables, bulky cases, unusual shapes, special UI and protruding cameras may not work. iPhone 15 Pro (70.6×146.6×8.25) and Galaxy S25 Ultra (77.6×162.8×8.2) are mathematical examples, not validated compatibility claims. [Apple](https://support.apple.com/en-au/111829) and [Samsung](https://news.samsung.com/au/samsung-galaxy-s25-series-sets-the-standard-of-ai-phone-as-a-true-ai-companion) specifications.

A passive opening cannot distinguish calls from other screen touches. Different devices and OS settings require different swipe/answer UI. Keep mic, speaker, earpiece, side buttons, camera, sensors and emergency retrieval usable. Improve layout and cover size based on real tests; no absolute blocking claim. Current rigid model is relatively large; reduce bulk after fit and safety studies.
