import openpyxl, json
FIX = {
  'TC-SVC-C-006': 'FR-SC-04, FR-SC-07',
  'TC-SVC-C-008': 'FR-SC-04',
  'TC-SVC-C-009': 'FR-SC-04, FR-BK-01',
  'TC-SVC-A-009': 'FR-SC-06, FR-SC-07',
  'TC-SVC-A-010': 'FR-AC-03',
  'TC-SVC-A-017': 'FR-SC-01',
  'TC-SVC-A-018': 'FR-SC-01',
  'TC-BOOK-C-006': 'FR-BK-03',
  'TC-BOOK-C-007': 'FR-BK-03',
  'TC-BOOK-C-008': 'FR-BK-03',
  'TC-BOOK-C-009': 'FR-BK-03',
  'TC-BOOK-C-010': 'FR-BK-01',
  'TC-BOOK-C-013': 'FR-BK-01, FR-SC-04',
  'TC-BOOK-C-014': 'FR-BK-01, FR-PY-05',
  'TC-BOOK-C-015': 'FR-BK-01, FR-SC-04',
  'TC-BOOK-C-016': 'FR-BK-01',
  'TC-BOOK-A-015': 'FR-BK-09, FR-SC-07',
  'TC-BOOK-A-016': 'FR-BK-03, FR-UP-09',
  'TC-BOOK-A-018': 'FR-BK-03',
  'TC-BOOK-A-019': 'FR-BK-03',
  'TC-BOOK-A-020': 'FR-BK-03',
  'TC-BOOK-A-021': 'FR-BK-03',
  'TC-ACC-001': 'FR-AC-03, FR-AC-04',
  'TC-ACC-002': 'FR-AC-03',
  'TC-ACC-007': 'FR-AC-03',
  'TC-ACC-008': 'FR-AC-03',
  'TC-ACC-010': 'FR-AC-04, NFR-PRIV-01',
  'TC-ACC-011': 'FR-AC-04, NFR-PRIV-01',
  'TC-ACC-012': 'FR-AC-04',
  'TC-ACC-013': 'FR-AC-03',
  'TC-ACC-019': 'FR-AC-03',
  'TC-ACC-021': 'FR-AC-03',
  'TC-ACC-022': 'FR-AC-03',
  'TC-ACC-023': 'FR-AC-03',
  'TC-ACC-025': 'FR-AC-03',
}
RESTORE = {'TC-NFR-001', 'TC-NFR-011', 'TC-NFR-025', 'TC-NFR-026'}
old = {t['id']: t for t in json.load(open('05-STP/tools/tcs_extracted.json', encoding='utf-8'))}
wb = openpyxl.load_workbook('05-STP/Boracay_Jade_Test_Cases_VERIFIED.xlsx', data_only=False)
fixed = 0
for ws in wb.worksheets:
    cur = None
    for row in ws.iter_rows(max_col=18):
        a = ''
        for c in row:
            if c.value is not None and str(c.value).startswith('Test Case ID:'): cur = str(c.value).split(':',1)[1].strip()
        if cur is None: continue
        for c in row:
            v = str(c.value) if c.value is not None else ''
            body = v[4:].split('Ref:')[0].strip() if v.startswith('Req:') else None
            if v.startswith('Req:') and body == '':
                if cur in FIX: newv = 'Req: ' + FIX[cur]
                elif cur in RESTORE: newv = 'Req: ' + ', '.join(old.get(cur, {}).get('reqs', ['NFR, see the Non-Functional trace']))
                else: newv = 'Req: FR (unmapped, see the audit)'
                c.value = newv
                fixed += 1
wb.save('05-STP/Boracay_Jade_Test_Cases_VERIFIED.xlsx')
print('repaired', fixed, 'Req cells')
mapped = json.load(open('05-STP/tools/tcs_mapped.json', encoding='utf-8'))
for t in mapped:
    if not t.get('canonical'): t['canonical'] = FIX.get(t['id'], t['reqs'])
json.dump(mapped, open('05-STP/tools/tcs_mapped.json', 'w', encoding='utf-8'), indent=1)
print('mapped canonical repaired')