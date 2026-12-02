import json
tcs = json.load(open('05-STP/tools/tcs_extracted_verified.json', encoding='utf-8'))
print('== INQ customer TCs ==')
for t in tcs:
    if t['sheet'] == 'Manage Inquiries (Customer)': print(' ', t['id'], '|', t['title'][:70])
print('== any TC matching rating/photo/review-section ==')
for t in tcs:
    text = (t['title'] + ' ' + t['desc'] + ' ' + ' '.join(s['step'] for s in t['steps'])).lower()
    if 'rating' in text or 'photo' in text: print(' ', t['id'], '|', t['sheet'], '|', t['title'][:60])
print('== any TC matching deposit verify/status ==')
for t in tcs:
    text = (t['title'] + ' ' + t['desc'] + ' ' + ' '.join(s['step'] + ' ' + s['expected'] for s in t['steps'])).lower()
    if ('deposit' in text and ('verif' in text or 'status' in text)): print(' ', t['id'], '|', t['sheet'], '|', t['title'][:60])