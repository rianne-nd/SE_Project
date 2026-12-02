import openpyxl
wb = openpyxl.load_workbook('05-STP/Boracay_Jade_Test_Cases_VERIFIED.xlsx', data_only=False)
ws = wb['Manage Booking (Staff-Owner)']
ADDED = {'TC-BOOK-A-023': 'Req: FR-UP-02, NFR-REL-03', 'TC-BOOK-A-024': 'Req: FR-UP-02, NFR-REL-03'}
for row in ws.iter_rows(max_col=18):
    for c in row:
        v = str(c.value) if c.value is not None else ''
        for tid, req in ADDED.items():
            if tid in v:
                r = c.row
                found = False
                for rr in range(r, min(r + 30, ws.max_row + 1)):
                    for cc in range(1, 19):
                        v2 = str(ws.cell(row=rr, column=cc).value) if ws.cell(row=rr, column=cc).value is not None else ''
                        if v2.startswith('Req:'): found = True; break
                    if found: break
                if not found:
                    target = ws.cell(row=r + 2, column=16)
                    if not str(target.value or '').startswith('Req:'): target.value = req + chr(10) + 'Ref: Manage Booking for Staff/Owner'
                    print('added Req for', tid, 'at row', r + 2)
wb.save('05-STP/Boracay_Jade_Test_Cases_VERIFIED.xlsx')
print('done')