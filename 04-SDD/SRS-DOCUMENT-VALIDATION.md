# SRS Document Validation

**What was validated.** `SRS Document.md` at the repo root, the team's working SRS (823 lines, 18 embedded figures, professor format). Validated December 2, 2026 against the twelve activity diagrams, the test-case workbook, the repo's older `03-SRS/SRS.md`, and the BA chat messages.

## The verdict

**The document is consistent, complete for the SE1 scope, and matches the project's current state.** Structure, functions, requirements, business rules, and the appendix all check out. Three project-level inconsistencies were found and are listed in section 3.

## 1. What checks out

- **Structure.** The professor's format throughout: Introduction, Overall Description, External Interface Requirements, System Features, Business Rules, Appendices with the interview transcript. Mostly prose with 18 captioned figures
- **The six main functions** (Authenticate Access, Manage Services, Manage Booking, Manage Inquiries, Manage Account, Manage Logs) match the approved model and the twelve activity diagrams section for section
- **The requirements are sequential and complete.** 24 FRs (FR-01 to FR-24) and 10 NFRs (NFR-01 to NFR-10), no gaps, no duplicates
- **The payment policy matches the client facts.** The 50 percent hotel deposit is paid directly to the partner hotel, the system records but never processes payments, no card or CVV fields anywhere, only the Owner verifies deposit proof. This incorporates the BA chat messages correctly
- **The cancellation, inquiry, notification, account deletion, and staff log policies** all match the activity diagrams and the interview findings
- **The interview transcript is embedded** as Appendix 6.1, so the primary evidence travels with the document

## 2. What was built from it

- `../02-Diagrams/SDD/mermaid/Table3-DataDictionary.md`, 12 entities with every attribute, type, and description
- `../02-Diagrams/SDD/mermaid/D3-ERD-Diagram.md`, the Crow's foot ERD with 12 entities and 11 relationships
- `../02-Diagrams/SDD/mermaid/D4-ClassDiagram.md`, the class diagram with stored attributes and module operations
- All three supersede the earlier blueprint draft for these figures, because the blueprint modeled a different requirement set

## 3. Inconsistencies found in the project

| # | Inconsistency | Detail | Status |
|---|---|---|---|
| 1 | **The Manage Logs test cases cited FR-25, which does not exist** | The working SRS ends at FR-24. Manage Logs is FR-24, Staff Activity Logging and Owner Review | **Fixed.** Eleven cells in the workbook now cite FR-24 |
| 2 | **Two requirement numbering schemes exist in the project** | The repo's older `03-SRS/SRS.md` uses 45 FRs with module prefixes (FR-AC-01 style). The working SRS uses 24 sequential FRs. The test-case workbook cites the working SRS correctly | **Recorded.** The working SRS is the team's submission document. The older hub remains the repository's navigation layer until the team decides otherwise. The earlier workbook remap to the older scheme was reverted |
| 3 | **One test case exercises a feature the working SRS does not list** | TC-INQ-C-008 tests the post-trip review (rating, photo, date). The working SRS's Manage Inquiries covers FAQ and inquiries only | **Recorded.** The test case is marked as a team addition. The team either adds a review requirement or removes the test case |
| 4 | **The repository artifacts built on the older 45-FR scheme** | The requirements evidence audit, the feature checklist, and the traceability map cite FR-AC-01 style ids | **Recorded.** They remain valid against the older hub. If the working SRS becomes the only SRS, those artifacts need one alignment pass |

## 4. Minor notes

- The document carries the real client and member names. That is correct for the submission copy. The repository's anonymization rule applies to everything else
- The client's first name is spelled Daniel in the SRS and Danile in the transcript appendix. Confirm the spelling before submission
- Eighteen figures are embedded. Verify each renders in the final PDF export