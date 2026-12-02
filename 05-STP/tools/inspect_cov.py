import json
cov = json.load(open('05-STP/tools/coverage_matrix.json', encoding='utf-8'))
tcs = json.load(open('05-STP/tools/tcs_mapped.json', encoding='utf-8'))
byid = {t['id']: t for t in tcs}
for fr in ['FR-UP-01', 'FR-UP-02', 'FR-DB-01', 'FR-SC-03', 'FR-BK-07']:
    print('==', fr, '==')
    for tid in cov.get(fr, []):
        t = byid[tid]
        print('  ', tid, '|', t['sheet'], '|', t['title'][:70])