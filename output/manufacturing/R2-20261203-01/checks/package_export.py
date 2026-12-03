"""Package MCP exports; split simple Excellon drills by explicit KiCad plating metadata.

No KiCad design files are modified. Reject slots, repeats, unknown commands,
or missing plating metadata rather than guessing. Run using gerbonara 1.6.3.
"""
from collections import Counter
from pathlib import Path
import hashlib
import json
import re
import shutil
import zipfile
from gerbonara import ExcellonFile

root = Path(__file__).resolve().parents[1]
source = root / 'gerbers'
dest = root / 'upload'
dest.mkdir(exist_ok=False)
native = next(source.glob('*.drl'))
header, body = native.read_text().split('%\n', 1)
tools = {}
plating = None
for line in header.splitlines():
    if line.startswith('; #@! TA.AperFunction,'):
        plating = line.split(',')[1]
        assert plating in ('Plated', 'NonPlated')
    elif re.fullmatch(r'T\d+C[0-9.]+', line):
        assert plating is not None
        tools[line.split('C')[0]] = (plating, line)
        plating = None
hits = {t: [] for t in tools}
active = None
for line in body.splitlines():
    if line in ('G90', 'G05', 'M30', ''):
        continue
    if re.fullmatch(r'T\d+', line):
        assert line in tools
        active = line
    else:
        assert active is not None and re.fullmatch(r'X-?\d+(?:\.\d+)?Y-?\d+(?:\.\d+)?', line), line
        hits[active].append(line)

for plated, suffix in [('Plated', 'PTH'), ('NonPlated', 'NPTH')]:
    selected = [t for t, (p, _) in tools.items() if p == plated]
    lines = ['M48', '; Derived losslessly from KiCad MCP native export; see checks/package_export.py',
             '; FORMAT={-:-/ absolute / metric / decimal}',
             f'; #@! TF.FileFunction,{plated},1,2,{suffix}', 'FMAT,2', 'METRIC']
    lines += [tools[t][1] for t in selected]
    lines += ['%', 'G90', 'G05']
    for t in selected:
        lines += [t, *hits[t]]
    lines += ['M30']
    (dest / f'hammond_m3_R2-{suffix}.drl').write_text('\n'.join(lines) + '\n')

def geometry(path):
    f = ExcellonFile.open(path)
    return Counter((round(o.x, 6), round(o.y, 6), round(o.aperture.diameter, 6)) for o in f.objects)

original = geometry(native)
split = geometry(dest / 'hammond_m3_R2-PTH.drl') + geometry(dest / 'hammond_m3_R2-NPTH.drl')
assert original == split
assert sum(original.values()) == 194
assert sum(len(hits[t]) for t in tools if tools[t][0] == 'NonPlated') == 4
assert all(tools[t][1].endswith('C3.200') for t in tools if tools[t][0] == 'NonPlated')
extensions = {'.gtl', '.gbl', '.gts', '.gbs', '.gto', '.gbo', '.gm1'}
gerbers = [p for p in source.iterdir() if p.suffix in extensions]
assert {p.suffix for p in gerbers} == extensions
for p in gerbers:
    assert p.stat().st_size > 0
    shutil.copy2(p, dest / p.name)
manifest = {
    'status': 'EXPORTED; release review incomplete',
    'native_drill_sha256': hashlib.sha256(native.read_bytes()).hexdigest(),
    'drill_geometry_preserved': True,
    'total_drill_hits': sum(original.values()),
    'plated_hits': sum(len(hits[t]) for t in tools if tools[t][0] == 'Plated'),
    'nonplated_hits': 4,
    'files': [{'name': p.name, 'bytes': p.stat().st_size,
               'sha256': hashlib.sha256(p.read_bytes()).hexdigest()} for p in sorted(dest.iterdir())]
}
(root / 'checks' / 'artifact-manifest.json').write_text(json.dumps(manifest, indent=2) + '\n')
archive = root / 'hammond_m3_key_switch_R2_JLCPCB.zip'
with zipfile.ZipFile(archive, 'x', zipfile.ZIP_DEFLATED) as z:
    for p in sorted(dest.iterdir()):
        z.write(p, p.name)
with zipfile.ZipFile(archive) as z:
    assert z.testzip() is None and len(z.namelist()) == 9
print(json.dumps(manifest, indent=2))
print(archive)
