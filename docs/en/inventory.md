# Repository inventory and release readiness
[中文](../zh/inventory.md) · [Home](../../README.md)

| Path | Contents / status |
|---|---|
| README.md / README.zh-CN.md | Purpose, philosophy, modes, status, entry points |
| LICENSE.md, LICENSES/ | Licensing scope and two full standard texts |
| CHANGELOG.md | Version history |
| CONTRIBUTING.md / CONTRIBUTING.zh-CN.md | Read-only repository and independent-fork policy |
| docs/en/ and docs/zh/ | Six corresponding guides: design, prototype, electronics, safety, materials, inventory |
| build_cad.py | Parametric CadQuery source and geometry checks |
| drawings.py | Dimensioned A3 PDF generator |
| requirements.txt | CAD/document build dependencies |
| validate_repository.py | Read-only document links, inventory and recorded geometry validation |
| cad/ | 13 STEP: base, two rails, four jaws, guard, blank, pin, three assemblies. Nine STL: same nine printable geometry parts (no pin or assemblies). One 1:1 DXF layout. |
| drawings/Presence-v0.2-Mechanical-Drawings.pdf | Six common English dimensioned A3 sheets; Chinese index in prototype guide |
| hardware/bom.csv | A1–A10 bilingual preliminary bill of materials |
| validation/CAD-validation.json, fit-range.csv | Original mathematical results, 11 configurations, 77 discrete angles |
| .gitignore | Excludes local unshared runtime files |

## Missing work / contribution opportunities
- Inert cardboard and printed dummy-fit samples; user ergonomics, physical size, real-phone call window tests, fit matrix by model and case.
- Detailed hinge, retention, fasteners, cover closing, compliant contact pads, leather pattern and manufacturable rounding.
- Final safe emergency release, latch, mechanical load/thermal analysis.
- Circuit, PCB, enclosure, battery protection, parts selection, timer firmware. No software App required or planned.
- Bench and physical safety test reports; DFM, compliance assessment and any production drawings. No tested product or official price.
- Before public release: creator approves attribution and license mapping, reviews all repository content for rights/private information, confirms no unsafe or misleading claims, and explicitly authorises making repository public. Do not imply Smallsoft sells or supports this product.

Internal pricing/market scenarios, reseller contracts, vendor contacts and anti-circumvention planning from the earlier commercial version remain outside this repository. Source CAD, drawings and technical rationale retained. The shared technical PDFs and geometry are language-independent except English drawing labels, with bilingual Markdown guides. No private commercial report is part of the open-release tree.
