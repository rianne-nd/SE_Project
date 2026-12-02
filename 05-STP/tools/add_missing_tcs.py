import openpyxl, json
from copy import copy
from openpyxl.cell.cell import MergedCell
NEWS = json.load(open('05-STP/tools/new_test_cases.json', encoding='utf-8'))
wb = openpyxl.load_workbook('05-STP/Boracay_Jade_Test_Cases_VERIFIED.xlsx', data_only=False)

def block_span(ws, start):
    r = start
    while r <= ws.max_row:
        v = ws.cell(row=r, column=1).value
        if v is not None and str(v).startswith('Post-conditions:'): return (start, r)
        r += 1
    return (start, ws.max_row)

def step_rows(ws, start, end):
    rows = []
    for r in range(start, end + 1):
        v = ws.cell(row=r, column=1).value
        if v is not None and str(v).strip().isdigit(): rows.append(r)
    return rows

existing_ids = set()
for wsx in wb.worksheets:
    for rowx in wsx.iter_rows(min_col=1, max_col=1):
        v = rowx[0].value
        if v and str(v).startswith('Test Case ID:'): existing_ids.add(str(v).split(':',1)[1].strip())
for spec in NEWS:
    if spec['tcid'] in existing_ids: print('skip duplicate', spec['tcid']); continue
    ws = wb[spec['sheet']]
    ids = [row[0].row for row in ws.iter_rows(min_col=1, max_col=1) if row[0].value and str(row[0].value).startswith('Test Case ID:')]
    need = len(spec['steps'])
    tpl_start = None; tpl_end = None; tpl_steps = []
    for i, srow in enumerate(ids):
        s2, e2 = block_span(ws, srow)
        srows = step_rows(ws, s2, e2)
        if len(srows) >= need: tpl_start, tpl_end, tpl_steps = s2, e2, srows; break
    if tpl_start is None:
        srow = ids[-1]; tpl_start, tpl_end = block_span(ws, srow); tpl_steps = step_rows(ws, tpl_start, tpl_end)
    start = ws.max_row + 2
    span = tpl_end - tpl_start
    import copy as copymod
    for mr in list(ws.merged_cells.ranges):
        if mr.min_row >= tpl_start and mr.max_row <= tpl_end:
            ws.merge_cells(start_row=start + mr.min_row - tpl_start, start_column=mr.min_col, end_row=start + mr.max_row - tpl_start, end_column=mr.max_col)
    for rel in range(span + 1):
        for col in range(1, 19):
            tcell = ws.cell(row=tpl_start + rel, column=col)
            ncell = ws.cell(row=start + rel, column=col)
            if isinstance(ncell, MergedCell): continue
            ncell._style = copymod.copy(tcell._style)
            ncell.value = None
    tmap = {}
    for rel in range(span + 1):
        v = ws.cell(row=tpl_start + rel, column=1).value
        if v is not None: tmap[str(v).split(':')[0].strip()] = rel
    srows = step_rows(ws, tpl_start, tpl_end)
    def setv(key, value):
        if key in tmap:
            c = ws.cell(row=start + tmap[key], column=1)
            if isinstance(c, MergedCell): return
            c.value = value
    setv('Test Case ID', 'Test Case ID: ' + spec['tcid'])
    setv('Test Priority', 'Test Priority: ' + spec['prio'])
    setv('Module Name', 'Module Name: ' + spec['module'])
    setv('Test Title', 'Test Title: ' + spec['title'])
    setv('Description', 'Description: ' + spec['desc'])
    setv('Pre-conditions', 'Pre-conditions: ' + spec['pre'])
    setv('Dependencies', 'Dependencies: ' + spec['deps'])
    setv('Post-conditions', 'Post-conditions: ' + spec['post'])
    def safe(row, col, value):
        c = ws.cell(row=row, column=col)
        if isinstance(c, MergedCell): return
        c.value = value
    for i, st in enumerate(spec['steps']):
        if i >= len(srows): break
        rr2 = start + (srows[i] - tpl_start)
        safe(rr2, 1, st['n'])
        safe(rr2, 2, st['step'])
        safe(rr2, 3, st['data'])
        safe(rr2, 4, st['expected'])
        safe(rr2, 16, 'Req: ' + spec['req'] + chr(10) + 'Ref: ' + spec['ref'])
    print('added', spec['tcid'], 'at row', start, 'in', spec['sheet'])
wb.save('05-STP/Boracay_Jade_Test_Cases_VERIFIED.xlsx')
print('saved with', len(NEWS), 'new test cases')