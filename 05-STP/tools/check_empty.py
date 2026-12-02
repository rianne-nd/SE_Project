import json, openpyxl
mapped = json.load(open('05-STP/tools/tcs_mapped.json', encoding='utf-8'))
empty = [t for t in mapped if not t.get('canonical')]
print('TCs with EMPTY canonical:', len(empty))
for t in empty: print('  ', t['id'], '|', t['sheet'], '|', t['title'][:60], '| old reqs:', ','.join(t['reqs'])[:50])
wb = openpyxl.load_workbook('05-STP/Boracay_Jade_Test_Cases_VERIFIED.xlsx', data_only=False)
print('== their Req cells in the VERIFIED workbook ==')
for t in empty:
    ws = wb[t['sheet']]
    found = []
    for row in ws.iter_rows(min_row=max(t['row']-2, 1), max_row=min(t['row']+40, ws.max_row), max_col=18):
        for c in row:
            v = str(c.value) if c.value is not None else ''
            if v.startswith('Req:'): found.append(c.coordinate + ' [' + v.replace(chr(10),' / ')[:60] + ']')
    print('  ', t['id'], ':', ' ; '.join(found[:3]) if found else 'NO REQ CELL FOUND')