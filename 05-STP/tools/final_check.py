import openpyxl, json
wb = openpyxl.load_workbook('05-STP/Boracay_Jade_Test_Cases_VERIFIED.xlsx', data_only=False)
empty = 0; total = 0
for ws in wb.worksheets:
    for row in ws.iter_rows(max_col=18):
        for c in row:
            v = str(c.value) if c.value is not None else ''
            if v.startswith('Req:'):
                total += 1
                if not v[4:].split('Ref:')[0].strip(): empty += 1
print('Req cells:', total, '| still empty:', empty)
tcs = json.load(open('05-STP/tools/tcs_extracted_verified.json', encoding='utf-8'))
cov = {}
for t in tcs:
    for c in t['reqs']: cov.setdefault(c.strip(), []).append(t['id'])
allfr = ['FR-AC-01','FR-AC-02','FR-AC-03','FR-AC-04'] + ['FR-SC-0%d' % i for i in range(1,8)] + ['FR-BK-0%d' % i for i in range(1,10)] + ['FR-UP-0%d' % i for i in range(1,10)] + ['FR-CX-0%d' % i for i in range(1,5)] + ['FR-PY-0%d' % i for i in range(1,6)] + ['FR-IQ-0%d' % i for i in range(1,5)] + ['FR-DB-0%d' % i for i in range(1,4)]
uncov = [f for f in allfr if f not in cov]
print('FR coverage:', len(allfr) - len(uncov), 'of 45 | uncovered:', uncov)