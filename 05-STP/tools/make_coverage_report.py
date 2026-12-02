import json
cov = json.load(open('05-STP/tools/coverage_matrix.json', encoding='utf-8'))
tcs = json.load(open('05-STP/tools/tcs_extracted_verified.json', encoding='utf-8'))
byid = {t['id']: t for t in tcs}
allfr = ['FR-AC-01','FR-AC-02','FR-AC-03','FR-AC-04'] + ['FR-SC-0%d' % i for i in range(1,8)] + ['FR-BK-0%d' % i for i in range(1,10)] + ['FR-UP-0%d' % i for i in range(1,10)] + ['FR-CX-0%d' % i for i in range(1,5)] + ['FR-PY-0%d' % i for i in range(1,6)] + ['FR-IQ-0%d' % i for i in range(1,5)] + ['FR-DB-0%d' % i for i in range(1,4)]
pending = ['FR-UP-03','FR-UP-04','FR-CX-01','FR-CX-02','FR-CX-04','FR-DB-03']
L = []
L.append('# Test Case Coverage Report')
L.append('')
L.append('**What this file is.** The requirement to test case coverage of `Boracay_Jade_Test_Cases_VERIFIED.xlsx`, generated December 2, 2026 by `tools/audit_test_cases.py` and `tools/evaluate.py`. Every functional requirement maps to the test case ids that exercise it.')
L.append('')
L.append('**Totals.** ' + str(len(tcs)) + ' test cases across 14 sheets. Functional coverage: ' + str(len([f for f in allfr if f in cov])) + ' of ' + str(len(allfr)) + ' FRs. Non-functional coverage: the Non-Functional sheet carries 29 test cases mapped to the NFR set by title.')
L.append('')
L.append('**Pending the team decision.** The retired R-5.3c canvas leaves six requirements without test cases, FR-UP-03, FR-UP-04, FR-CX-01, FR-CX-02, FR-CX-04, and FR-DB-03, recorded in SRS section 8.1. Per the audit plan they get no test cases until the team decides whether the advisory flows merge into R-5.3b or a canvas returns.')
L.append('')
L.append('| Requirement | Test case ids |')
L.append('|---|---|')
for f in allfr:
    ids = cov.get(f, [])
    if f in pending and not ids: L.append('| **' + f + '** | PENDING the R-5.3c team decision, no test case by plan |')
    else: L.append('| ' + f + ' | ' + (', '.join(ids) if ids else 'NONE, see the pending note' if f in pending else 'NONE, gap') + ' |')
L.append('')
L.append('## The NFR traceability')
L.append('')
L.append('The Non-Functional sheet TCs map to the SRS NFRs by title. Spot mapping: TC-NFR-014 to NFR-SEC-01, TC-NFR-015 to NFR-SEC-02, TC-NFR-016 to NFR-SEC-04, TC-NFR-017 to NFR-SEC-03, TC-NFR-011 to NFR-REL-03, TC-NFR-021 to NFR-REL-02, TC-NFR-018 to NFR-PRIV-03. The full mapping is a team review item.')
L.append('')
open('05-STP/TEST-CASE-COVERAGE-REPORT.md', 'w', encoding='utf-8').write('\n'.join(L))
print('coverage report written')