import json
old = json.load(open('05-STP/tools/tcs_extracted.json', encoding='utf-8'))
mapped = {t['id']: t for t in json.load(open('05-STP/tools/tcs_mapped.json', encoding='utf-8'))}
m = {}
for t in old:
    canon = mapped.get(t['id'], {}).get('canonical', []) if t['id'] in mapped else []
    if not canon: canon = mapped.get(t['id'], {}).get('reqs', []) if t['id'] in mapped else []
    for r in t['reqs']:
        m.setdefault(r, set()).update(canon)
rows = []
for k in sorted(m.keys()):
    rows.append(k + ' => ' + ', '.join(sorted(m[k])))
print(chr(10).join(rows))