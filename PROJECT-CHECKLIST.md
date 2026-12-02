# PROJECT CHECKLIST, what is done, what is next, and what SE2 will bring

**What this file is.** The one page to check the project's status. `PROJECT-TIMELINE.md` says what happened and in what order. This file says what is done, what is in progress, and what still needs to be done, phase by phase, until the final sign-off.

**How to use it.** Tick the boxes as items complete. Update the "Last checked" date whenever the status changes.

**Sources.** The SE Manual VER3_2026 (timetables and appendices), the Module 7 class notes of November 13, 2026, and the project's own files.

**Last checked:** November 17, 2026.

---

## 1. The big picture, the whole waterfall

Transcribed from the class whiteboard. Chapter markers are course coverage, not the calendar.

| Phase | Course | Deliverables | Status |
|---|---|---|---|
| Requirements gathering | SE1 | Interviews, follow-up questions, surveys, synthesis | **Done** |
| Planning | SE1 | SPMP | Held by the PM. Confirm location and status |
| Analysis | SE1 | SRS, Validation Board, Fishbone | SRS written. Board and fishbone done |
| Design | SE1 | SDD, STP | **In progress. This is where the project stands** |
| Coding | SE2 | Working system | Not started |
| Testing | SE2 | Alpha, then beta | Not started |
| Deployment | SE2 | Installation, training, live use, UAT | Not started |
| Maintenance | SE2 | Fixes, system test, sign-off | Not started |

**The testing flow, as taught.** Alpha is first. It happens before deployment, it is run by the QAs, and it covers unit testing and integration testing. Beta comes second. It happens after deployment, it is run by the end users, and it is about their experience. Deployment runs a minimum of two weeks so users have time to use the system before answering the questionnaire. System test is last. On success, the client accepts the system and signs off.

**Where SE1 sits in the manual's plan (Table 2).** Week 12 is system design and test plan creation. Week 13 is finalizing the SDD and the STP. Weeks 14 to 15 are the proposal defense. Week 16 is revisions. Dates are set by the adviser.

---

## 2. SE1, what is done and what is left

### 2.0 Scope change, November 15, 2026

Actors are now **Customer, Owner, and Staff**, and `Admin` is retired. The **six main functions** are Login, Manage Services, Manage Booking, Manage Inquiries, Manage Account, and Manage Logs. Manage Payments leaves the use case model and Register Account is added for the Customer. **`03-SRS/SRS.md` is deliberately unchanged** and waits on approval of the detailed use case D2.1.

**The strict diagram order.** Each diagram depends on the one before it.

1. Use case diagram.
2. Detailed use case.
3. Activity diagrams, two deadlines.
4. Swimlane diagrams, after the activity diagrams.

**New items from the approval.**

- [ ] Re-export the Customer detailed PNG, which still reads Reset Password against the Forgot Password standard
- [ ] Cascade Update Booking, renamed from Edit Booking, into the **Use Case Diagram** and its legends
- [ ] Anonymize the logs so a row reads User #123 and not a real name, for Data Privacy
- [ ] Fill the SRS document figure placeholders with the real figures, R-1 to R-7
- [ ] Export the SRS document to DOCX and PDF once the figures are in
- [x] Regenerate the R-3 use case diagram for the six-function model, replacing the stale generated file
- [x] Rebuild the eleven R-5 activity canvases for the six-function model
- [x] Revise the SRS to Owner and Staff, retiring Admin
- [x] Export the SRS document to DOCX and PDF
- [ ] Send the BA the corrections note and the assembled document for her review

**New items from the Manage Login replacement, November 17, 2026.**

- [x] Approve the two group-drawn Manage Login activity diagrams as R-5.1a and R-5.1b, replacing the generated R-5.1 canvas
- [x] Record the 2FA at login and the three-attempt cooldown in UC-01 and the R-5 blueprint
- [x] Generate the two Authenticate Access swimlanes for the SDD
- [ ] Relabel Enter Email to Enter Email or Username on the next re-export of both PNGs. The redrawn Mermaid of November 19, 2026 still reads Enter Email
- [x] Add the resend branch after a wrong or expired 2FA code, required by UC-01 extension 1d. Both redrawn Authenticate Access canvases carry the resend loop with its own cooldown, November 19, 2026. PNG re-export pending
- [x] Add the password-rules check to the registration and recovery paths. Both paths carry it in the redrawn Mermaid, November 19, 2026. PNG re-export pending
- [ ] Align the R-5.1b end node wording with the postcondition, respective dashboards. The redrawn Mermaid ends Display Staff Homepage. Confirm the Owner wording on the PNG export
- [ ] Rename the two PNG titles from Manage Login to Authenticate Access on the next re-export. The Mermaid transcriptions are filed in 02-Diagrams/SRS/mermaid under the Authenticate Access names, November 19, 2026

**New items from the November 29, 2026 activity diagram replacement.**

- [x] Replace all twelve canvas transcriptions and PNG exports under the house names, archiving the previous versions
- [x] Split Manage Account into three canvases, R-5.5a Customer, R-5.5b Owner, and R-5.5c Staff
- [ ] Team decides the batch and advisory canvas question. The redrawn set retires R-5.3c, and nine requirements traced to it, FR-UP-01 to FR-UP-04, FR-CX-01 to FR-CX-04, and FR-DB-03, have no canvas, recorded in SRS.md section 8.1
- [ ] Rewrite the twelve blueprint flow sections in R5-Steps-For-Aurora.md to the new flows. They carry dated banners pointing at the transcriptions for now
- [ ] Refresh the svg previews, which still show the previous flows

**New items from the November 19, 2026 activity diagram redraw.**

- [x] Transcribe the redrawn R-5.1a, R-5.1b, R-5.3a, R-5.3b, and R-5.5a diagrams into 02-Diagrams/SRS/mermaid under the same names, archiving the generated versions
- [x] Update the five blueprint sections in R5-Steps-For-Aurora.md to the approved flows, with the diagrams' own preconditions and postconditions
- [ ] Re-export the five canvases to drawio and PNG from the new Mermaid
- [ ] Receive and transcribe the remaining seven canvases, still in the approval process

**New items from the November 18, 2026 structure and transcription sync.**

- [x] Move the three authoritative transcriptions beside their subjects, board to Validation-Board, fishbone and use case to 02-Diagrams
- [x] Copy the four submitted board slides into Validation-Board as ValidationBoard_Final_Slide1 to Slide4
- [x] Remove the duplicate Group4-3ITE.pptx folder, the root question files, the root scoring workbook, the root build scripts, and the duplicate SDD course PDF
- [x] Record the board versus deck experiment count in SRS.md section 8.1 and the board documents
- [x] Update every reference to the removed UseCase_Activity.png and the moved files
- [ ] Team confirms the SRS header Basis row, the submitted board displays five experiments, the deck carries the twelve

### 2.1 By deliverable

| # | Deliverable | State | Notes |
|---|---|---|---|
| 1 | SPMP | Not in this folder | The manual's SE1 document 1. Confirm with the PM |
| 2 | Requirements evidence | **Done** | Transcript, follow-up, synthesis, 6 owner and staff responses, 7 customer responses |
| 3 | Validation Board | **Done, delivered** | 13 problems. The submitted board slides display 5 experiments. The working chain records 12, 4 pivots, 5 perseveres, 3 pending, presented in the deck |
| 4 | Fishbone diagram | **Done** | Two fixes pending, see 2.5 |
| 5 | SRS | **Text complete. Figures generated.** | 45 FR across 8 modules, 30 NFR, 10 use cases, 17 entities. Figure R-3 and all twelve R-5 canvases exist as `.drawio`, `.svg`, and `.png`. Seven open decisions |
| 6 | SDD | **In progress** | Two figures exist. The rest are listed in 2.3 |
| 7 | STP | **Not started** | Taught in Module 7. The manual template is Appendix D. The fourth and last SE1 document |

### 2.2 SRS figures

| Figure | What | Owner | State |
|---|---|---|---|
| R-1 | Fishbone diagram | Team | Done. Fix the real business name in the image first, see 2.5 |
| R-2 | Validation Board | Team | Done. Use the final left side and the rendered right side |
| R-3 | Main use case diagram | Nae and Rick | **Generated.** `02-Diagrams/SRS/drawio/R-3-UseCaseDiagram.drawio` and `.svg`. Needs the PNG export |
| R-4 | Not yet defined in any file | Confirm with the PM | Confirm whether it is required |
| R-5 | Activity diagrams, six functions and twelve canvases | Ed and Aurora | **Generated, and the Authenticate Access pair is drawn and approved, November 17, 2026.** Ten `.drawio`, ten `.svg`, and the Mermaid in `MERMAID-DIAGRAMS.md`. Needs the PNG exports |

- [x] Activity diagram, Login. Existing PNG. Two additions needed, the passcode resend and the failed-attempt log
- [x] Activity diagram, Manage Services, customer side. Blueprinted, to draw
- [x] Activity diagram, Manage Services, owner and staff side. Blueprinted, to draw
- [x] Activity diagram, Manage Booking, customer side. Existing PNG. Four additions needed, pax, price and payment methods, required-field check, and the saved details with the confirmation time
- [x] Activity diagram, Manage Booking, staff and owner side. Blueprinted, to draw
- [x] Activity diagram, Manage Booking, batch and advisory. Blueprinted, to draw
- [x] Activity diagram, Manage Inquiries, customer side. Blueprinted, to draw
- [x] Activity diagram, Manage Inquiries, staff side. Blueprinted, to draw
- [x] Activity diagram, Manage Payments, customer side. Blueprinted, to draw
- [x] Activity diagram, Manage Payments, staff and owner side. Blueprinted, to draw
- [x] Export all twelve R-5 canvases to PNG. The group's new exports replaced the pictures under the house names, November 29, 2026
- [ ] Re-export the twelve canvases to draw.io from the new Mermaid, then refresh the svg previews

### 2.3 SDD figures

Source of truth is `03-SRS/SRS.md` section 5.4. The manual's Appendix C is the template.

| Figure | What | State |
|---|---|---|
| D2.1 | Detailed use case, all main functions plus subfunctions, one combined diagram | **Drafted, pending approval.** `02-Diagrams/SDD/drawio/D2.1-DetailedUseCaseDiagram.drawio` is **approved, November 16, 2026**. The three approved PNGs are in `02-Diagrams/SDD/svg/`. The generated source is four pages, Combined, Customer, Owner, and Staff. Six main functions led by Authenticate Access |
| D2.2 | Swimlane diagram, one per main function, six total | One exists, Manage Booking. It still uses Admin and needs the Owner, Staff, and Customer split. Blocked on the detailed use case |
| D2.3 | System sequence diagram, one, actor to system | **Started, November 17, 2026.** The Login SSD exists in `02-Diagrams/SDD/`, drawn from the approved R-5.1a and R-5.1b canvases and UC-01 |
| D2.4.x | Subsystem sequence diagrams | **SE2 only** per the manual |
| D3 | E-R diagram, crow's foot, primary key underlined | Missing |
| Table 3 | Data dictionary | Started, in SRS section 6.2 |
| D4 | Class diagram, one only | Missing |
| 5.2 | Screen mockups, Balsamiq, Figma, or Canva | Missing. Not interactive in SE1 |

### 2.4 STP sections

**Test cases, December 2, 2026.**

- [x] Draft and verify the test-case workbook in the professor's ACTUAL FORMAT. 217 test cases across 14 sheets, remapped to the canonical SRS requirement ids, with the coverage report in 05-STP/TEST-CASE-COVERAGE-REPORT.md
- [x] Add the nine missing test cases, FR-SC-03, FR-SC-07, FR-BK-07, FR-UP-05 to FR-UP-08, FR-PY-03, and FR-DB-02
- [ ] Team reviews the six R-5.3c pending requirements before their test cases are written, recorded in SRS section 8.1
- [ ] Fill the Test Design by and date fields per test case

### 2.4 STP sections

Full guidance is in `00-Lessons/Lesson_STP.md` and `05-STP/README.md`.

- [ ] Confirm the appendix reference. The class note said "Appendix B". The VER3_2026 manual places the STP in **Appendix D** and the SRS in Appendix B
- [ ] 1.1 Test items, from the SRS and the SDD. Top level, the main functions. Under the November 15 model there are six, pending the SRS revision. Lower level, units and modules such as password encryption
- [ ] 1.2 Test approach, Master Test Plan. Manual testing as the strategy, alpha and beta and system test as the levels, environment, pre- and post-conditions
- [ ] 1.2 Acceptance Test Plan. UAT scope, sign-off basis, mention the RTM to be built in SE2
- [ ] 2.1 Features to be tested, from the user's point of view
- [ ] 2.2 Item pass or fail criteria. Alpha, expected versus actual. Beta, Likert scale. System test, Defect Detection Rate and Software Maturity Index
- [ ] Test cases. One table per case, scenarios inside. Minimum one per main function for SE1
- [ ] 2.3 Test deliverables list
- [ ] Keep the SE1 STP mainly narrative. Execution, results, and the RTM belong to SE2

### 2.5 Cleanups still open

The full list is in `PROJECT-INDEX.md` section 5. Highest priority first.

- [ ] The real business name. Fix it in the fishbone image and the delivered deck (slide 1), then check the follow-up file
- [ ] The fishbone still contains one working note asking whether to remove a block
- [ ] The Customer riskiest assumption on the board is still blank
- [ ] Confirm or fix the A13.1 wording conflict in the final left side
- [ ] Experiment 2's learning. Name the two parallel records, as the professor asked
- [ ] Assemble the canvas from the final drafts

### 2.6 Defense and revisions

- [ ] Finalize the SRS, SDD, and STP
- [ ] Prepare the defense materials. The manual's SE1 format is presentation 20 minutes, Q&A 20, deliberation 10, verdict 10
- [ ] Post-defense revisions, 1 to 2 weeks, then the signed Project Development form

---

## 3. SE2, week by week

From SE Manual VER3_2026, Table 3.

| Week | Work | Done |
|---|---|---|
| 1 | Presentation of accepted project documents. Coding begins | [ ] |
| 2 to 5 | Coding and testing (alpha, unit and integration, by QA) | [ ] |
| 6 | Finalize the SDD and the Software Test Document (STD) | [ ] |
| 7 | **Project defense, which is the prelim exam.** Prototype locally hosted only | [ ] |
| 8 | Project revisions | [ ] |
| 9 | Deployment: installation and training | [ ] |
| 10 to 12 | Deployment: end user use begins | [ ] |
| 13 to 14 | Deployment continues. **User Acceptance Testing** | [ ] |
| 15 to 16 | Software maintenance | [ ] |
| 17 | Maintenance ends. Final deliverables submission | [ ] |

### SE2 major requirements, from the manual

- [ ] Revised SDD, prelim period
- [ ] Software Test Document, prelim period
- [ ] User acceptance test questionnaire, prelim period
- [ ] User manuals, where applicable, final period
- [ ] Final project deliverables, final period

---

## 4. SE2 detail

### 4.1 The testing phases, at a glance

| Level | Who runs it | When | What it checks |
|---|---|---|---|
| Alpha, unit testing | QA | After coding, pre-deployment, locally hosted | Each unit, module, submodule |
| Alpha, integration testing | QA | Same period | How modules and functions connect |
| Beta, UAT | End users | Post-deployment, live, minimum 2 weeks | The experience of non-technical users. Likert-scale questionnaires |
| System test | QA and team | After beta | Regression, then Defect Detection Rate and Software Maturity Index |
| Maintenance testing | Team | SE2 weeks 15 to 17 | That fixes and patches introduce no new defects |

**The regression loop.** Beta finds an error. QA hands it back to the developer. The developer recodes. QA retests the new code.

**The pass or fail rules.** Alpha, expected result equals actual means pass. Not equal means fail, and the Notes column links the error photo. Beta, Likert scale of 1 to 5, or yes or no. System test, the two formulas.

### 4.2 Deployment pipeline

Once the Project Deployment Form is signed by the panel and client, and verified by the adviser.

| Stage | Duration |
|---|---|
| System installation and end-user training | 3 to 4 days |
| Deployment and use | 2 to 3 weeks |
| User acceptance testing | 1 to 2 weeks |
| Maintenance | 1 to 2 weeks |

**Hard constraint.** At the project defense the prototype is locally hosted only. The system goes online only after the signed Project Deployment Form, and the interface stays on a local computer until then.

### 4.3 Final deliverables, Appendix F

- [ ] Signed Sign-Off sheet
- [ ] Accomplished UAT checklist, the ATP checklist
- [ ] Sample project output reports and screenshots
- [ ] Accomplished UAT survey results, from beta testing
- [ ] Photo proof of the client signing and answering the sign-off sheet and UAT checklist
- [ ] Computations: Function Point, Software Maturity Index, Defect Ratio Efficiency
- [ ] User's Manual, Installation Manual, and Instruction Manual, whichever apply
- [ ] Full document in one PDF: SPMP, SRS, SDD, STD, manuals
- [ ] Full system source code in a ZIP

---

## 5. Open decisions that block design and testing

From `03-SRS/SRS.md` section 9. Resolve these before the STP grows test cases out of them.

| # | Decision | Blocks |
|---|---|---|
| 1 | Notification channel: email, Messenger, or both | Every notification test case |
| 2 | S4.1, the red-dot indicator or the structured-field entry | FR-BK-08 and the screens |
| 3 | Whether S9.5 is built | The cancellation flow tests |
| 4 | Whether Experiments 5, 6, and 7 will run | FR-BK-04, FR-PY-02, the catalog tests |
| 5 | Peak-season booking volume | Performance and scale test targets |
| 6 | **Decided.** One role named Admin, for now | Closed. Test the account level owner and staff flags instead |
| 7 | The real business name in the fishbone and the deck | Every submitted artifact |

---

## 6. One-line status

**As of November 14, 2026:** SE1 is in Design. The SRS is written and its figures are in progress. The SDD is partly drawn. The STP lessons were received in Module 7 and the document is next. SE2 is coding through sign-off, mapped in section 3.
