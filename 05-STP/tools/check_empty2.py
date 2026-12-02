import json
mapped = json.load(open('05-STP/tools/tcs_mapped.json', encoding='utf-8'))
empty = [t for t in mapped if not t.get('canonical')]
print(len(empty))
for t in empty: print(t['id'], '|', t['sheet'], '|', t['title'][:75])