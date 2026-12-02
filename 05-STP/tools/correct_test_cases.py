import openpyxl, json, re
tcs = json.load(open('05-STP/tools/tcs_extracted.json', encoding='utf-8'))
# canonical mapping rules: ordered list of (regex, canonical ids). Applied to sheet+title+steps text. All matches accumulate.
RULES = [
  (r'register|registration', ['FR-AC-01']),
  (r'forgot|reset|recover', ['FR-AC-02']),
  (r'2fa|otp|verification code|one-time|verify code', ['NFR-SEC-04']),
  (r'lockout|cooldown|failed attempt|attempt count', ['TEAM-ADD (3-attempt cooldown, no FR)']),
  (r'log failed attempt|failed.attempt logging', ['NFR-AUDIT-01']),
  (r'login|log in|credentials|sign in', ['FR-AC-01']),
  (r'role|permission|owner only|access restricted|staff account', ['FR-AC-03']),
  (r'privacy|authorized people|contact details|payment records visible|guest information', ['FR-AC-04']),
  (r'catalog|browse|view service|service details|images', ['FR-SC-01']),
  (r'filter|budget|age suitab', ['FR-SC-02']),
  (r'progress|guided', ['FR-SC-03']),
  (r'badge|slot availab|remaining slot|fully booked|slot status', ['FR-SC-04']),
  (r'slot lookup|pax warning|group size', ['FR-SC-05']),
  (r'toggle|manually full|capacity status', ['FR-SC-06']),
  (r'derived|adjust.*slot|release.*slot|slot count|recompute', ['FR-SC-07']),
  (r'booking form|collect.*details|guest name, email', ['FR-BK-01']),
  (r'price breakdown|total price|payment method|itemized', ['FR-BK-02', 'FR-PY-01']),
  (r'dashboard tab|standby|days.*waiting|oldest', ['FR-BK-07']),
  (r'pending request|single booking record|booking record|update booking|edit schedule|mark booking|set booking status|booking dashboard|incomplete field', ['FR-BK-03']),
  (r'search|sort by', ['FR-BK-04']),
  (r'required field|missing field|incomplete', ['FR-BK-05', 'FR-BK-06']),
  (r'24.hour|24h|updated in the previous', ['FR-BK-08']),
  (r'on behalf|behalf of', ['FR-BK-09']),
  (r'checkbox|multiple bookings|batch', ['FR-UP-01']),
  (r'batch.*(email|notif)|every (guest|affected)|all affected guests', ['FR-UP-02']),
  (r'payment instructions', ['FR-PY-03']),
  (r'cancelled date|weather', ['FR-UP-03']),
  (r'coast guard|advisory', ['FR-UP-04', 'FR-CX-01']),
  (r'supplier follow|follow up with', ['FR-UP-05']),
  (r'reservation acknowledgment|under review|estimated|acknowledgment email', ['FR-UP-06', 'FR-UP-08']),
  (r'staff.{0,3}bookings? table|automatically update|update staff book', ['FR-UP-07']),
  (r'approve|reject', ['FR-UP-09']),
  (r'refund status|refund', ['FR-CX-02']),
  (r'package', ['FR-CX-03']),
  (r'proof|deposit', ['FR-PY-02', 'FR-PY-04', 'FR-PY-05']),
  (r'faq', ['FR-IQ-02']),
  (r'mobile|responsive|360|small screen', ['FR-IQ-04', 'NFR-USA-05']),
  (r'rating|photo|post.trip|review section|submit a review', ['FR-IQ-03']),
  (r'inquir', ['FR-IQ-01']),
  (r'dashboard counts|grouped', ['FR-DB-03']),
  (r'confirmation status.*dashboard|follow.up.*dashboard|owner dashboard', ['FR-DB-01']),
  (r'color.coded|pending supplier badge|pending duration', ['FR-DB-02']),
  (r'plaintext|hash|tls|https|encrypt', ['NFR-SEC-01', 'NFR-SEC-02']),
  (r'server.side|server side', ['NFR-SEC-03']),
  (r'expire|single.use|replay', ['NFR-SEC-04']),
  (r'ra 10173|data privacy', ['NFR-PRIV-01']),
  (r'card|cvv', ['NFR-PRIV-02']),
  (r'backup|restore', ['NFR-REL-02']),
  (r'hosted|availability 99|cloud', ['NFR-AVAIL-01']),
  (r'2 minutes|under 1 minute', ['NFR-USA-01', 'NFR-USA-02']),
  (r'360', ['NFR-USA-05']),
  (r'browser|device', ['NFR-PORT-01']),
  (r'module|maintain', ['NFR-MAINT-01']),
]
NO_FR_SHEETS = {'Manage Logs (Owner)': True}
for t in tcs:
    text = (t['title'] + ' ' + t['desc'] + ' ' + ' '.join(s_['step'] + ' ' + s_['expected'] for s_ in t['steps'])).lower()
    canon = []
    for pat, ids in RULES:
        if re.search(pat, text):
            for i in ids:
                if i not in canon: canon.append(i)
    if t['sheet'] == 'Manage Logs (Owner)': canon = ['TEAM-ADD (Manage Logs, no FR yet)']
    if t['sheet'] == 'Manage Inquiries (Staff-Owner)': canon = [c for c in canon if not c.startswith('FR-IQ')] or ['TEAM-ADD (staff inquiry handling, no FR yet)']
    t['canonical'] = canon
# rewrite the workbook Req cells per TC block
wb = openpyxl.load_workbook('05-STP/Boracay_Jade_Test_Cases.xlsx', data_only=False)
byid = {t['id']: t for t in tcs}
rewritten = 0
for ws in wb.worksheets:
    cur = None
    for row in ws.iter_rows(max_col=18):
        a = ''
        for c in row:
            if c.value is not None and str(c.value).startswith('Test Case ID:'): cur = str(c.value).split(':',1)[1].strip()
        if cur and cur in byid:
            t = byid[cur]
            for c in row:
                v = str(c.value) if c.value is not None else ''
                if v.startswith('Req:'):
                    refs = ' | '.join(t['refs']) if t['refs'] else 'See sheet'
                    c.value = 'Req: ' + ', '.join(t['canonical']) + '\nRef: ' + refs
                    rewritten += 1
cov = {}
print('rewrote', rewritten, 'Req cells')
for t in tcs:
    for c_ in t['canonical']:
        if c_.startswith(('FR-','NFR-')): cov.setdefault(c_, []).append(t['id'])
allfr = ['FR-AC-01','FR-AC-02','FR-AC-03','FR-AC-04'] + ['FR-SC-0%d' % i for i in range(1,8)] + ['FR-BK-0%d' % i for i in range(1,10)] + ['FR-UP-0%d' % i for i in range(1,10)] + ['FR-CX-0%d' % i for i in range(1,5)] + ['FR-PY-0%d' % i for i in range(1,6)] + ['FR-IQ-0%d' % i for i in range(1,5)] + ['FR-DB-0%d' % i for i in range(1,4)]
uncovered = [f for f in allfr if f not in cov]
print('covered FRs:', len([f for f in allfr if f in cov]), 'of', len(allfr))
print('UNCOVERED FRs:', uncovered)
json.dump(cov, open('05-STP/tools/coverage_matrix.json','w', encoding='utf-8'), indent=1)
json.dump(tcs, open('05-STP/tools/tcs_mapped.json','w', encoding='utf-8'), indent=1)
wb.save('05-STP/Boracay_Jade_Test_Cases_VERIFIED.xlsx')
print('saved workbook as Boracay_Jade_Test_Cases_VERIFIED.xlsx, coverage matrix and mapped TCs written')