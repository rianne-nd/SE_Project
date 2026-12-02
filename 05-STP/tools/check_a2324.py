import openpyxl
wb = openpyxl.load_workbook('05-STP/Boracay_Jade_Test_Cases_VERIFIED.xlsx', data_only=False)
ws = wb['Manage Booking (Staff-Owner)']
for row in ws.iter_rows(max_col=18):
    for c in row:
        v = str(c.value) if c.value is not None else ''
        if 'TC-BOOK-A-023' in v or 'TC-BOOK-A-024' in v:
            tcid = v.split(':',1)[1].strip()
            print('==', tcid, '==')
            r = c.row
            for rr in range(r, min(r + 30, ws.max_row + 1)):
                for cc in range(1, 19):
                    v2 = str(ws.cell(row=rr, column=cc).value) if ws.cell(row=rr, column=cc).value is not None else ''
                    if v2.startswith('Req:'): print('  R%d C%d:' % (rr, cc), v2.replace(chr(10), ' / ')[:100])
            break