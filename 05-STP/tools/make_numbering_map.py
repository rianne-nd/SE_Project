import json
old = json.load(open('05-STP/tools/tcs_extracted.json', encoding='utf-8'))
mapped = {t['id']: t for t in json.load(open('05-STP/tools/tcs_mapped.json', encoding='utf-8'))}
m = {}
for t in old:
    c = mapped.get(t['id'], {}).get('canonical', [])
    c = [x for x in c if x and len(x) > 3]
    if not c: c = t['reqs']
    for r in t['reqs']: m.setdefault(r.strip(), set()).update(c)
L = []
L.append('# Requirement Numbering Map')
L.append('')
L.append("**What this file is.** The mapping from the test-case workbook's original requirement numbering (FR-01 to FR-25, NFR-01 to NFR-12, written by the drafting tool) to the canonical SRS requirement ids (FR-AC-01 style). Use it to update any personal copy that still carries the old numbering.")
L.append('')
L.append('| Workbook number | Canonical SRS requirement ids |')
L.append('|---|---|')
for k in sorted(m.keys()):
    vals = sorted(x for x in m[k] if x and len(x) > 2)
    L.append('| ' + k + ' | ' + ', '.join(vals) + ' |')
L.append('')
open('05-STP/REQUIREMENT-NUMBERING-MAP.md', 'w', encoding='utf-8').write(chr(10).join(L))
print('map written:', len(m), 'entries')