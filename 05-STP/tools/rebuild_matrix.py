import json
tcs = json.load(open('05-STP/tools/tcs_extracted_verified.json', encoding='utf-8'))
cov = {}
for t in tcs:
    for c in t['reqs']:
        c = c.strip()
        if c.startswith(('FR-', 'NFR-')): cov.setdefault(c, []).append(t['id'])
json.dump(cov, open('05-STP/tools/coverage_matrix.json', 'w', encoding='utf-8'), indent=1)
print('matrix rebuilt from', len(tcs), 'TCs:', len(cov), 'requirement ids covered')