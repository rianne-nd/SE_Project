# 05-STP

Software Test Plan. The **fourth and last SE1 document**, after the SPMP, the SRS, and the SDD.

**Test cases, December 2, 2026.** `Boracay_Jade_Test_Cases.xlsx` (working copy) and `Boracay_Jade_Test_Cases_VERIFIED.xlsx` (verified and corrected) hold 217 test cases across 14 sheets in the professor's ACTUAL FORMAT, one sheet per activity canvas. The traceability was remapped to the canonical SRS requirement ids, nine missing test cases were added, and the coverage report is `TEST-CASE-COVERAGE-REPORT.md`. The audit scripts live in `tools/`.

## What this folder is for

The STP is a **plan**. It says what will be tested, how, by whom, and what counts as passing. The actual testing, execution, and results happen in SE2, in the Software Test Document (STD).

Per the class, the STP defines what will be checked during the **testing, deployment, and maintenance** phases. It is the document that makes "done and correct" measurable.

## The template

**SE Manual VER3_2026, Appendix D.** The class note said "Appendix B", but the manual places the STP in Appendix D and the SRS in Appendix B. Confirm with the professor before the first draft.

The structure, from the manual.

| Section | Content | Source of our content |
|---|---|---|
| 1. Introduction | Purpose and scope of the testing effort | The class notes, `../00-Lessons/Lesson_STP.md` |
| 1.1 Test items | The things to test, technical view. High level down to units and modules | SRS requirements, then the SDD |
| 1.2 Test approach | Master Test Plan: strategy, manual testing, levels, environment, pre- and post-conditions, test cases | The class notes and our Waterfall methodology |
| 1.2 Acceptance Test Plan | UAT scope, sign-off basis, RTM mapping, regression procedures | The SRS and the client |
| 2.1 Features to be tested | The same items as 1.1, from the user's point of view | The use cases and the mockups |
| 2.2 Item pass or fail criteria | Alpha, expected versus actual. Beta, Likert scale. System test, DRE and SMI | The manual |
| 2.3 Test deliverables | All tables of test cases, plus the SE2 additions | This folder |
| RTM | Mentioned here, **built in SE2** | Seeded from SRS section 7 |

> **November 15, 2026 model change, pending SRS revision.** The new use case model uses six main functions, Login, Manage Services, Manage Booking, Manage Inquiries, Manage Account, and Manage Logs, with the actors Customer, Owner, and Staff. `03-SRS/SRS.md` still lists five functions with Manage Payments. Test items follow the SDD and the SRS once the revision lands.

## What already exists that feeds this document

| Input | Detail | Where |
|---|---|---|
| The main functions | New model: Authenticate Access, Manage Services, Manage Booking, Manage Inquiries, Manage Account, Manage Logs. Login is a subfunction. The SRS still lists five, with Manage Payments | `../03-SRS/SRS.md` section 5.1 and `../02-Diagrams/SDD/mermaid/D2.1-DetailedUseCaseDiagram.md` |
| Functional requirements | 45, across 8 modules: AC, SC, BK, UP, CX, PY, IQ, DB | SRS section 3 |
| Non-functional requirements | 30, each with a stated reason | SRS section 4 |
| Use cases | 10, with main flows and extensions | SRS section 5.2 |
| Traceability seed | Problem, to assumption, to experiment, to requirement | SRS section 7 |
| Excluded or deferred | S5.1, S4.2, and S13.2 are excluded. S9.5 is deferred. None become test cases until resolved | SRS section 7.2 |
| SDD models | Use case, swimlane, sequence, ERD, class, mockups as they are drawn | `../04-SDD/` |
| The board | 13 problems. The submitted board slides display five experiments, and the working chain records twelve, for the criteria history | `../Validation-Board/` |

## How we will fill it, in order

1. **Test items.** List the main functions first, then the subfunctions, then the units and modules worth testing individually, such as password encryption and file type handling.
2. **Test approach.** Describe the strategy in prose. Manual testing, Waterfall shape: alpha, then beta, then system test. Name the environment: locally hosted during alpha, live for beta and system test.
3. **Test cases.** One table per case, scenarios inside. Start with one per main function, as required for SE1, then extend toward all requirements. Fields: test steps, test data, expected result, actual result, status, post-condition, dependencies.
4. **Features to be tested.** Restate the items from the user's point of view, mirroring the technical list.
5. **Pass or fail criteria.** Alpha, expected versus actual. Beta, Likert scale. System test, the two formulas.
6. **Acceptance Test Plan.** The sign-off basis, plus one sentence stating the RTM will be created in SE2.
7. **Test deliverables.** List what the final SE2 document will contain.

## Current state

| Item | Status |
|---|---|
| Lesson received | **Done.** Module 7, November 13, 2026, in `../00-Lessons/Lesson_STP.md` |
| Document | **Not started** |
| Test cases | None written |
| RTM | Mention only, per the class |

## Open questions before drafting

1. **The appendix reference.** Class note says Appendix B, the manual says Appendix D. Ask the professor.
2. **Which items get individual unit tests.** Decide with the QA team once the SDD figures name the modules.
3. **The notification channel** is still open in the SRS. Every notification test case waits on it.
4. **Experiments 5, 6, and 7** are still pending. FR-BK-04, FR-PY-02, and the catalog requirements have no experimental backing yet.

## Rules

- Anonymize the client as **Client A**.
- No test case without a requirement behind it, and no requirement without a test case once the plan is complete.
- A pivoted solution never becomes a test case.
- Document failures and errors too, with dates and times. That record becomes the system test computations.
- The STP says what will be tested. Results belong to the SE2 Software Test Document.
