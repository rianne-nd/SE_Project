# SRS Document Review, working SRS at the repository root

**What was reviewed.** `SRS Document.md` (823 lines, 18 embedded figures, 24 FRs, 10 NFRs) and its PDF export (5 MB). Reviewed December 2, 2026 in seven passes: structure and numbering, terminology, cross-references, language and encoding, completeness against the course expectations, the PDF, and a final double-check of every finding against the exact source lines.

**The verdict.** The document is well built, consistent, and submission ready after the small fixes below. No missing sections, no broken cross-references, no old-model leftovers, clean encoding, and the test-case workbook already cites its requirement numbering.

---

## What checks out, verified

- Every section the Table of Contents promises exists in the body, in order (1 through 6.1, including 2.5.1, 2.5.2, and all of 4.1 to 4.6)
- All 18 figures are captioned and numbered sequentially (1.1.1, 1.2.1 to 1.2.4, 2.1.1, 2.3.1 to 2.3.12). Every figure and table mention in the prose resolves to a real caption. Zero dangling references
- The FR table (FR-01 to FR-24) and the NFR table (NFR-01 to NFR-10) are sequential, complete, and written as testable shall statements
- Terminology is clean. No Admin actor leftovers (every admin hit is the word administrative), no Refunded or Rescheduled status leftovers from the old model, the three actors are consistent throughout
- The payment policy matches the client facts and the BA chat messages: the 50 percent hotel deposit paid directly to the partner hotel, no payment collection, no card fields, Owner-only deposit verification
- The encoding is clean UTF-8 (proper apostrophes and the n in Munoz). Earlier mojibake reports were a display artifact of the review console, not the file
- Interview 1 (September 21, Google Meet) and Interview 2 (September 30, written email) are both embedded under Appendix 6.1 with the full transcripts
- The test-case workbook cites this SRS's numbering correctly for FR-01 to FR-24 after the fixes recorded on December 2

## Findings to fix, each verified against the exact line

| # | Priority | Finding | Evidence | Suggested fix |
|---|---|---|---|---|
| 1 | Fix before submission | Section 2.4 is titled **Operating Environment** but contains the functional and non-functional requirements tables. The first sentence of the section itself says it presents the requirements tables | Line 287 header, line 289 intro | Rename 2.4 to **Functional and Non-Functional Requirements** in both the body and the Table of Contents, or move the two tables into their own subsection |
| 2 | Fix before submission | The body header says **6. Suggested Appendices** but the Table of Contents says **6. Appendices** | Line 583 versus Table of Contents line 49 | Delete the word Suggested from the body header |
| 3 | Fix before submission | **6.1.Interview Transcripts** is missing the space after 6.1. | Line 585 | Change to **6.1. Interview Transcripts** |
| 4 | Fix before submission | A stray tab character sits before the **4.1 Authenticate Access** header, unlike every other 4.x header | Line 457 starts with a tab | Delete the tab so 4.1 matches 4.2 to 4.6 |
| 5 | Verify by hand | The PDF export could not be text verified here because it uses embedded fonts. Confirm all 18 figures render and the Table of Contents page numbers match the print layout | PDF is 5 MB | Open the PDF and page through it once against this list |
| 6 | Verify by hand | The client's first name is Daniel in the SRS body and Danile in the transcript appendix | Interview 1 header versus the body cover | Confirm the spelling with the team and unify |
| 7 | Team decision | TC-INQ-C-008 tests the post-trip review feature (rating, photo, date), but the working SRS lists no review requirement anywhere | SRS 4.4 covers FAQ and inquiries only | Either add a review requirement to the SRS or remove the test case. It is marked as a team addition in the workbook |

## Improvement opportunities, optional

1. **Add a Source or Trace column to the FR table.** Point each FR at its activity diagram figure number and business rule. The professor checks traceability, and the column makes it visible in one glance
2. **Quantify NFR-03.** Reasonable response times is vague. If the client gave no numbers, state a concrete target such as under three seconds for catalog loads, or justify the wording in one sentence
3. **Add Interview 2 to the appendix intro.** One line stating that Appendix 6.1 contains Interview 1 (September 21) and Interview 2 (September 30) helps the reader
4. **Consider a small revision history block** on the page after the cover (version, date, author, change). Some panels ask for it, and it costs four rows
5. The document uses 12 em dashes and 3 en dashes. Perfectly acceptable in the submission, noted only because the repository's own documents avoid them

## Double-check pass

Every finding above was re-verified against the exact source line after the list was compiled (lines 287, 289, 457, 583, 585, 480, 325, and the Table of Contents lines 24 to 50). Findings 1 to 4 quote the exact text. Finding 5 is stated as a limitation of the review tooling, not a document defect. Finding 6 quotes both spellings. Finding 7 cites the SRS section that does and does not contain the feature.
