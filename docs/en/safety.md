# Safety and verification
[中文](../zh/safety.md) · [Home](../../README.md)

**This is not a safe finished product.** No production approval or certification; not for children, safety-critical/medical use, or trapping another person's phone. Never conceal or disable independent emergency retrieval. Make use voluntary. Do not use an unverified powered lock on a real phone.

## Project-specific disclaimer
This project is published as a record of experimental ideas and engineering reference information. It is supplied as-is, without a representation of fitness for purpose, safety, reliability, successful phone compatibility, completeness or compliance. The licence-specific warranty disclaimers and limitations of liability are in [LICENSE.md](../../LICENSE.md) and the respective unmodified standard texts.

Smallsoft Pty Ltd is the credited original design source only. It has not manufactured, supplied, tested, certified or endorsed third-party implementations and does not provide them with warranty, maintenance, customer support, or approval. An independent fabricator, modifier, distributor or seller is responsible for evaluating the actual implementation, hazards, safety and applicable legal obligations before manufacture, supply or use. This statement neither creates additional restrictions on the granted open-source rights nor purports to exclude obligations that applicable law does not allow to be excluded.

In particular, a jammed latch can prevent emergency access, poor retention or sharp edges can damage a device or injure someone, and batteries or charging circuits can overheat or fail. The supplied CAD is for **inert fit studies**, not a completed powered locking mechanism. Never use an unreviewed powered prototype to constrain access to an actual phone. Keep emergency release independent, tool-free and always available. Before powered testing or commercial implementation obtain appropriate engineering and jurisdiction-specific compliance review.

| Check | v0.2 status / proposed acceptance |
|---|---|
| Geometric interference | 11 configurations × seven opening angles (77 discrete checks); recorded zero overlap within model tolerance. Does not prove continuous motion. |
| Physical fit / contact | Not tested; use dummy blocks first; verify soft contact, retention without pressure, no obstruction, clearances including camera/side buttons. |
| Incoming calls | Not tested; record locked/unlocked, full-screen/banner, ordinary call, answer/hang up, audio pathway; never test by calling emergency services. Verify one active window cannot create unacceptable distraction. |
| Release | Not implemented/tested; fail-open and separate tool-free unlimited mechanical release must work despite missing power, processor fault, latch jam or low battery; verify before real-phone use. |
| Timing | Not tested; 30 trials per duration, release starts within ±2s target. |
| Electrical | No final circuit; qualified engineer reviews charging, ESD, isolation, over-current/temperature, depletion and reset; fault tests with appropriate supervised fixtures. |
| Thermal | Not tested; initial target touchable exterior absolute surface temperature ≤40°C at 25°C ambient, not 40°C temperature rise. Qualified engineer selects actual safety limits and standards. |
| Mechanical durability | EVT 200 open/close cycles, DVT 5,000 target; assess wear, pinches, edges, small parts, retention, drop and material ageing. |
| Compliance | Not assessed. Applicable electrical/EMC, battery safety, transport, labelling and consumer product duties depend on actual design and jurisdiction. |

Check [recorded geometry](../../validation/CAD-validation.json) and [fit matrix](../../validation/fit-range.csv). No physical tests, production samples, manufacturing releases or certifications are claimed. For proposed safety evaluation refer to [ACCC product safety](https://www.productsafety.gov.au/business/know-how-to-sell-safe-products/how-to-source-and-test-products), [ACMA supplier steps](https://www.acma.gov.au/5-steps-suppliers), applicable battery standards and transport requirements; authoritative specialist review is required before powered prototypes or commercialization. Documentation and license do not remove statutory responsibilities.
