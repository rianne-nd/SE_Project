import openpyxl, json
from copy import copy
from openpyxl.cell.cell import MergedCell
NEWS = json.load(open('05-STP/tools/new_test_cases.json', encoding='utf-8'))
wb = openpyxl.load_workbook('05-STP/Boracay_Jade_Test_Cases.xlsx', data_only=False)
# 1. fix the Manage Logs requirement number (FR-25 does not exist in the SRS; logging is FR-24)
logs = wb['Manage Logs (Owner)']
fixed = 0
for row in logs.iter_rows(max_col=18):
    for c in row:
        v = str(c.value) if c.value is not None else ''
        if 'FR-25' in v: c.value = v.replace('FR-25', 'FR-24'); fixed += 1
print('logs FR-25 fixed:', fixed)
# 2. add the twelve new test cases at the end of their sheets
def block_span(ws, start):
    r = start
    while r <= ws.max_row:
        v = ws.cell(row=r, column=1).value
        if v is not None and str(v).startswith('Post-conditions:'): return (start, r)
        r += 1
    return (start, ws.max_row)
def step_rows(ws, start, end):
    return [r for r in range(start, end + 1) if ws.cell(row=r, column=1).value is not None and str(ws.cell(row=r, column=1).value).strip().isdigit()]
def safe(row, col, value):
    c = ws.cell(row=row, column=col)
    if isinstance(c, MergedCell): return
    c.value = value
import copy as copymod
for spec in NEWS:
    ws = wb[spec['sheet']]
    existing = set()
    for rowx in ws.iter_rows(min_col=1, max_col=1):
        v = rowx[0].value
        if v and str(v).startswith('Test Case ID:'): existing.add(str(v).split(':',1)[1].strip())
    if spec['tcid'] in existing: print('skip', spec['tcid']); continue
    need = len(spec['steps'])
    ids = [row[0].row for row in ws.iter_rows(min_col=1, max_col=1) if row[0].value and str(row[0].value).startswith('Test Case ID:')]
    tpl_start = tpl_end = None; tpl_steps = []
    for srow in ids:
        s2, e2 = block_span(ws, srow)
        srows = step_rows(ws, s2, e2)
        if len(srows) >= need: tpl_start, tpl_end, tpl_steps = s2, e2, srows; break
    if tpl_start is None: print('NO TEMPLATE for', spec['tcid']); continue
    start = ws.max_row + 2
    span = tpl_end - tpl_start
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
    safe(start + tmap.get('Test Case ID', 0), 1, 'Test Case ID: ' + spec['tcid'])
    safe(start + tmap.get('Test Priority', 0), 1, 'Test Priority: ' + spec['prio'])
    safe(start + tmap.get('Module Name', 0), 1, 'Module Name: ' + spec['module'])
    safe(start + tmap.get('Test Title', 0), 1, 'Test Title: ' + spec['title'])
    safe(start + tmap.get('Description', 0), 1, 'Description: ' + spec['desc'])
    safe(start + tmap.get('Pre-conditions', 0), 1, 'Pre-conditions: ' + spec['pre'])
    safe(start + tmap.get('Dependencies', 0), 1, 'Dependencies: ' + spec['deps'])
    safe(start + tmap.get('Post-conditions', 0), 1, 'Post-conditions: ' + spec['post'])
    for i, st in enumerate(spec['steps']):
        if i >= len(srows): break
        rr2 = start + (srows[i] - tpl_start)
        safe(rr2, 1, st['n'])
        safe(rr2, 2, st['step'])
        safe(rr2, 3, st['data'])
        safe(rr2, 4, st['expected'])
        safe(rr2, 16, 'Req: ' + spec['req'] + chr(10) + 'Ref: ' + spec['ref'])
    print('added', spec['tcid'], 'at row', start)
# 3. save as the verified workbook
wb.save('05-STP/Boracay_Jade_Test_Cases_VERIFIED.xlsx')
print('VERIFIED saved')