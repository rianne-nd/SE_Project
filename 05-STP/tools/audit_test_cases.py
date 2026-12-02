import openpyxl, json
wb = openpyxl.load_workbook('05-STP/Boracay_Jade_Test_Cases_VERIFIED.xlsx', data_only=False)
tcs = []
for ws in wb.worksheets:
    cur = None
    for row in ws.iter_rows(max_col=18):
        vals = {}
        for c in row:
            if c.value is not None: vals[c.column_letter] = str(c.value)
        a = vals.get('A', '')
        if a.startswith('Test Case ID:'):
            if cur: tcs.append(cur)
            cur = {'sheet': ws.title, 'id': a.split(':',1)[1].strip(), 'row': row[0].row, 'steps': [], 'reqs': set(), 'refs': set(), 'title': '', 'prio': '', 'module': '', 'pre': '', 'post': '', 'desc': '', 'deps': ''}
        if cur is None: continue
        if a.startswith('Test Title:'): cur['title'] = a.split(':',1)[1].strip()
        if a.startswith('Test Priority:'): cur['prio'] = a.split(':',1)[1].strip()
        if a.startswith('Module Name:'): cur['module'] = a.split(':',1)[1].strip()
        if a.startswith('Pre-conditions:'): cur['pre'] = a.split(':',1)[1].strip()[:200]
        if a.startswith('Post-conditions:'): cur['post'] = a.split(':',1)[1].strip()[:200]
        if a.startswith('Description:'): cur['desc'] = a.split(':',1)[1].strip()[:200]
        if a.startswith('Dependencies:'): cur['deps'] = a.split(':',1)[1].strip()[:150]
        for k, v in vals.items():
            if v.startswith('Req:'):
                body = v[4:].split('Ref:')[0]
                for part in body.replace('\n', ',').split(','):
                    p = part.strip()
                    if p: cur['reqs'].add(p)
            elif v.startswith('Ref:'):
                for part in v[4:].replace('\n', ',').split(','):
                    p = part.strip()
                    if p: cur['refs'].add(p)
        if vals.get('A', '').isdigit(): cur['steps'].append({'n': int(vals['A']), 'step': vals.get('B','')[:150], 'data': vals.get('C','')[:80], 'expected': vals.get('D','')[:150]})
    if cur: tcs.append(cur)
for t in tcs:
    t['reqs'] = sorted(t['reqs'])
    t['refs'] = sorted(t['refs'])
json.dump(tcs, open('05-STP/tools/tcs_extracted_verified.json','w', encoding='utf-8'), indent=1)
print('extracted', len(tcs), 'test cases')
reqvals = {}
for t in tcs:
    for r in t['reqs']: reqvals.setdefault(r, 0); reqvals[r] += 1
print('distinct Req values:', len(reqvals))
print(json.dumps(dict(sorted(reqvals.items())), indent=0))