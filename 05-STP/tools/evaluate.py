import json
tcs = json.load(open('05-STP/tools/tcs_extracted_verified.json', encoding='utf-8'))
byid = {t['id']: t for t in tcs}
print('total TCs:', len(tcs))
for tid in ['TC-BOOK-C-002', 'TC-BOOK-C-022', 'TC-BOOK-C-023', 'TC-BOOK-A-025', 'TC-BOOK-A-030', 'TC-ACC-034']:
    t = byid.get(tid)
    print(tid, '|', (t['title'][:60] if t else 'MISSING'), '| steps:', len(t['steps']) if t else '-', '| req:', (','.join(t['reqs'])[:60] if t else '-'))
cov = {}
for t in tcs:
    for c in t['reqs']:
        if c.startswith(('FR-', 'NFR-', 'UC-', 'TEAM')): cov.setdefault(c, []).append(t['id'])
allfr = ['FR-AC-01','FR-AC-02','FR-AC-03','FR-AC-04'] + ['FR-SC-0%d' % i for i in range(1,8)] + ['FR-BK-0%d' % i for i in range(1,10)] + ['FR-UP-0%d' % i for i in range(1,10)] + ['FR-CX-0%d' % i for i in range(1,5)] + ['FR-PY-0%d' % i for i in range(1,6)] + ['FR-IQ-0%d' % i for i in range(1,5)] + ['FR-DB-0%d' % i for i in range(1,4)]
uncov = [f for f in allfr if f not in cov]
print('FR coverage:', len(allfr) - len(uncov), 'of', len(allfr), '| uncovered:', uncov)