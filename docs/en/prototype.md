# Prototype and CAD guide
[中文](../zh/prototype.md) · [Home](../../README.md)

## First prototype: inert fit study only
1. Print drawing sheet 01 on A3 at actual size; check the scale with a ruler. Make a cardboard dummy folio 124 × 208 × 28 mm. Compare presence mode against simply placing the phone face down. Ask observers what the object communicates without prompting.
2. Measure inert dummy blocks at min 64×135×6.5, mid 75×155×10 and max 86×175×14; use other combinations if available. Never clamp a real phone into the hard-edged CAD parts.
3. Open the guard; set the upper bar, jaw spacing and depth shims. Check free insertion/removal with no pinch, compression, interference or sharp contact. There must be no mechanism that prevents emergency retrieval.
4. Separately test a loose, soft-edged, easily removable 80×28 paper mask on real unlocked/locked phones with ordinary calls only. Record placement and UI. Do not fasten or obstruct emergency use.
5. If promising, engineer fastener/retainer, padding and rounding, then create a safe independently reviewed mechanical sample. The supplied CAD omits final hardware; not a complete assembly instruction.

## Source and exports
The parametric [builder](../../build_cad.py) is the editable source; [STEP/STL/DXF](../../cad/) are exchange formats. STEP and DXF use mm; STL has no inherent units, import as mm. CAD assemblies are three poses of the same design, not distinct SKUs. [A3 drawings](../../drawings/Presence-v0.2-Mechanical-Drawings.pdf) use English dimension labels; the six-sheet Chinese/English guide here is shared:
1. Assembly front views, min and max envelope, overall size.
2. Adjustable carrier and horizontal/vertical motion.
3. Guard, five 80×28 openings and blank insert detail.
4. Cross section / datum, phone thickness and air gaps.
5. Slots, jaw and hinge datum, pin/barrel interfaces.
6. Reserved electronics and latch interfaces, not final wiring/parts.

## Rebuild
Use Python 3.12, CadQuery 2.7.0, ezdxf 1.4.5 and ReportLab 4.x. In a clean checkout:
```sh
python -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python build_cad.py
python drawings.py
python validate_repository.py
```
The builder regenerates CAD, dimensional JSON and fit CSV; drawings regenerate the dimensioned PDF. Do not assume exact binary reproducibility across kernel/library versions. Geometric checks are assertions, not physical validation. Report numerical differences, versions and test limitations. Do not commit venvs or private data.
