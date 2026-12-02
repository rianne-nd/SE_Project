import openpyxl, json
wb = openpyxl.load_workbook('05-STP/Boracay_Jade_Test_Cases_VERIFIED.xlsx', data_only=False)
for tid, sheet in [('TC-SVC-C-006', 'Manage Services (Customer)'), ('TC-ACC-001', 'Manage Account (Customer)'), ('TC-NFR-001', 'Non-Functional'), ('TC-BOOK-A-031', 'Manage Booking (Staff-Owner)')]:
    ws = wb[sheet]
    for row in ws.iter_rows(max_col=18):
        for c in row:
            v = str(c.value) if c.value is not None else ''
            if v.startswith('Req:') and tid in v or (tid == 'TC-NFR-001' and v.startswith('Req:')):
                print(tid, '->', v.replace(chr(10), ' / ')[:90]); break
cov = json.load(open('05-STP/tools/coverage_matrix.json', encoding='utf-8'))
allfr = ['FR-AC-01','FR-AC-02','FR-AC-03','FR-AC-04'] + ['FR-SC-0%d' % i for i in range(1,8)] + ['FR-BK-0%d' % i for i in range(1,10)] + ['FR-UP-0%d' % i for i in range(1,10)] + ['FR-CX-0%d' % i for i in range(1,5)] + ['FR-PY-0%d' % i for i in range(1,6)] + ['FR-IQ-0%d' % i for i in range(1,5)] + ['FR-DB-0%d' % i for i in range(1,4)]
uncov = [f for f in allfr if f not in cov]
print('FR coverage:', len(allfr) - len(uncov), 'of 45 | uncovered:', uncov)