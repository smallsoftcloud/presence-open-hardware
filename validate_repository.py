# Copyright (c) 2026 Smallsoft Pty Ltd
# Original concept and design: Smallsoft Pty Ltd
# SPDX-License-Identifier: CERN-OHL-P-2.0
"""Check committed technical inventory and geometry evidence, not physical safety."""
from pathlib import Path
import csv, json, re
R=Path(__file__).resolve().parent
files=list(R.glob('docs/en/*.md'))
assert {p.name for p in files}=={p.name for p in R.glob('docs/zh/*.md')}
for p in R.rglob('*.md'):
    if '.git' in p.parts: continue
    for link in re.findall(r'\]\(([^)]+)\)',p.read_text()):
        if '://' in link or link.startswith('#'): continue
        assert (p.parent / link.split('#')[0]).exists(),(p,link)
data=json.loads((R/'validation/CAD-validation.json').read_text())
assert len(data['fit_configurations'])==11
assert all(abs(a-b)<0.02 for a,b in zip(data['nominal_rigid_envelope_mm'],[124,208,27.7]))
assert sum(len(x['opening_angles_deg_intersection_mm3']) for x in data['fit_configurations'])==77
assert all(x['max_closed_interference_mm3']<1e-4 and x['phone_interference_mm3']<1e-4 and all(v<1e-4 for _,v in x['opening_angles_deg_intersection_mm3']) for x in data['fit_configurations'])
assert len(list(csv.DictReader((R/'validation/fit-range.csv').open())))==11
assert len(list(csv.DictReader((R/'hardware/bom.csv').open())))==10
assert len(list((R/'cad').glob('*.step')))==13
assert len(list((R/'cad').glob('*.stl')))==9
assert len(list((R/'cad').glob('*.dxf')))==1
assert (R/'drawings/Presence-v0.2-Mechanical-Drawings.pdf').read_bytes().startswith(b'%PDF')
print('PASS: bilingual document parity, local links, BOM, 11/77 recorded geometry checks, CAD formats, PDF header. Not a real-world validation.')
