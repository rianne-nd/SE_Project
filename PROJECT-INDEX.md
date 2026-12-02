# PROJECT INDEX

**What this file is:** the map of this folder. Start here. It says what every file is, which one is authoritative, and what is still open.

**Last updated:** November 18, 2026, after the diagram and board assets were reorganized into one home each and the authoritative transcriptions were placed. Every path below is current.

**New in this pass, latest first.** All twelve activity canvases were redrawn by the group and re-transcribed on November 29, 2026, with the PNG exports replaced under the house names. Manage Account is now three canvases, R-5.5a Customer, R-5.5b Owner, and R-5.5c Staff, and the batch and advisory canvas R-5.3c is retired pending the team's decision on its nine requirements, recorded in SRS section 8.1. The drawio re-exports are pending. Earlier, the redrawn activity diagrams for R-5.1a, R-5.1b, R-5.3a, R-5.3b, and R-5.5a were transcribed into `02-Diagrams/SRS/mermaid/` on November 19, 2026, replacing the generated versions, now archived. The blueprint sections were updated to the approved flows, and the drawio and PNG re-exports are pending. The remaining seven canvases are still in the approval process. The diagram set was split into `02-Diagrams/SRS/` and `02-Diagrams/SDD/`, each with `mermaid/`, `svg/`, and `drawio/` subfolders, and the SDD figures moved out of `04-SDD`. The three authoritative transcriptions of the submitted board, fishbone, and use case images were moved beside their subjects, the four submitted board slides were copied into `Validation-Board/` as `ValidationBoard_Final_Slide1.png` to `_Slide4.png`, the duplicate `Group4-3ITE.pptx/` folder and the duplicate root question, workbook, and script files were removed, and SRS section 8.1 now records that the submitted board slides display Experiments 1 to 5 while the delivered deck presents the twelve. The group-drawn Manage Login activity diagrams were approved and replaced the generated R-5.1 canvas as R-5.1a and R-5.1b, twelve canvases now. Two Authenticate Access swimlanes were generated for the SDD. The SRS is revised to **Owner and Staff**, the twelve R-5 activity canvases are regenerated as drawio, svg, and **png**, and `03-SRS/SRS-Document.docx` is exported. `03-SRS/SRS-Document.md` is the submittable SRS. `03-SRS/BA-Working/` holds the BA's draft, the professor's template, the corrections note, and the recovered figures. `03-SRS/archive/` holds the original PDFs. `Validation-Board/ValidationBoard-Transcription.md` is the board as searchable markdown. `Validation-Board/archive/` holds the superseded board material.

> **Scope change, November 15, 2026, pending SRS revision.** Actors are Customer, Owner, and Staff. The six main functions are Login, Manage Services, Manage Booking, Manage Inquiries, Manage Account, and Manage Logs. `03-SRS/SRS.md` and its generated indexes are unchanged until the detailed use case is approved.

---

## 1. Project snapshot

| Item | Detail |
|---|---|
| Course | Software Engineering 1 (SE 1), continuing into SE 2 |
| School | University of Santo Tomas |
| Group | Group 4, eight members |
| Roles | Project Manager, one Systems Analyst, one Business Analyst, three Developers, two QA |
| Client | Client A, a family-run travel and tours business in Boracay. Anonymized in all deliverables. |
| Areas in scope | Operations and Process (two areas, maximum is three) |
| Nature of the work | Mini capstone. A full Waterfall. Planning, analysis, and design in SE1, then coding, testing, deployment, and maintenance in SE2 |
| Timeline | Spans SE 1 and SE 2, through next year |
| Current phase | Design. The SRS is written, version 1.0, with its figures in progress. The SDD is partly drawn. The STP was taught in Module 7 and is the next document |
| Next milestone | Finish the SRS and SDD figures, write the STP per SE Manual Appendix D, then the proposal defense. `PROJECT-CHECKLIST.md` tracks the remaining work |

**Business overview.** Client A acts as a booking intermediary between guests and accredited service providers. They sell airport transfers, water sports, land activities, and hotel accommodations. Two payment models coexist: no down payment for services and water sports, and a fifty percent deposit required for hotels.

---

## 2. Quick reference: where things are

### Root

| File | What it is |
|---|---|
| `README.md` | **The front door.** Project summary, folder map, status snapshot, standing rules |
| `PROJECT-INDEX.md` | This file. The map of the folder |
| `PROJECT-CHECKLIST.md` | **What is done and what is next,** phase by phase, through the SE2 sign-off |
| `PROJECT-MEMORY.md` | Portable project context, written to be pasted into any AI tool |
| `CHANGELOG.md` | **Document-level history, newest first.** Pairs with the git log |
| `GIT-SETUP.md` | **One-time GitHub push steps.** No credential helper on this machine yet |
| `.gitignore` | Excludes `_old-superseded/`, `__pycache__`, and OS files |
| `PROJECT-TIMELINE.md` | **What happened at each stage, in order.** For anyone who lost track after the Validation Board recording |
| `HANDOFF-TO-NEXT-HARNESS.md` | **Harness transfer.** Paste-ready prompt, current state, remaining work, known gaps, silent-failure rules, and validation commands |
| `DECISIONS-NEEDED.md` | **Decision brief for the group.** Four design-blocking decisions, with current SRS wording, options, impact, and a recommendation |

### Questions

| File | What it is |
|---|---|
| `Interview_Questions_Scoring_Matrix.xlsx` | The 15-sheet scoring workbook. Master Bank, eight member scoring sheets, Consensus, Shortlist, Settings, Rating Guide |
| `Operations_Question_Bank.md` | Option bank for the Operations area, ten sub-areas with multiple main and probe choices |
| `Question_Critique_v1.md` | Hard review of the original six questions. Identifies structural flaws and coverage gaps |

### 01-Interview

| File | What it is |
|---|---|
| `InterviewTranscript.md` | The cleaned, speaker-labeled transcript of the initial interview. Authoritative record of what was said. **Note the filename is InterviewTranscript, not Transcript** |
| `FollowUpQuestions_AndAnswers.md` | Follow-up questions sent after the initial interview with the client's written answers. Covers AI consent, general, manpower, provider coordination, and bookings. **This is the most recent client input** |
| `Interview_Synthesis_KeyFindings.md` | The synthesis. Business profile, end-to-end process, sixteen ranked findings, business rules, data artifacts, gaps |
| `Interview_Guide.md` | Preparation guide for the initial interviewer. Opening script, question-by-question expectations, follow-up questions, scope test. Historical now, useful as a template for round two |
| `CLIENT-FACT-REGISTER.md` | **Every established client and business fact, each linked to the exact primary line.** The auditing file. Also lists the claims that could not be traced to a primary source |
| `BA-Chat-Client-Messages.md` | Client statements on the hotel payment flow, relayed by the Business Analyst. Secondary evidence, pending the team's SRS decision |

### Validation-Board

**The board is finalized.** The two draft files carry the final left and right content. The rendered export is preserved as images, and the canvas transcription is an earlier work in progress that lags behind.

| File | What it is |
|---|---|
| `TRACEABILITY-CHECKLIST.md` | **The manual checklist for walking a board problem to its feature.** Per-problem walk with tick boxes, counters, and open label conflicts. Written November 18, 2026 |
| `validation_board_current_state.md` | **THE SUBMITTED BOARD, TRANSCRIBED.** Authoritative transcription of the four final board slides. Experiments 1 to 5 with results and learning |
| `ValidationBoard_Final_Slide1.png` to `_Slide4.png` | **The four submitted board slides**, board-named copies of the recovered figures `figure-2.png` to `figure-5.png` |
| `ValidationBoard_Final_LeftSide.md` | **FINAL LEFT SIDE, as submitted.** Thirteen problems, the solutions, and the assumptions, plus the riskiest assumptions table |
| `ValidationBoard-Transcription.md` | **The whole board as searchable markdown.** Corrected November 18, 2026 to mirror the final left side. The file to read instead of the images |
| `ValidationBoard.md` | Consolidated status, the professor feedback compliance check, and the remaining draft issues. Its Staff solutions summary overstates the left side, see the checklist. The artefact note distinguishes the five experiments displayed on the submitted slides from the twelve-experiment working record |
| `ValidationBoard-Final-Board.png` | The whole board, rendered |
| `ValidationBoard_Final_RightSide_1.png` | **FINAL RIGHT SIDE, rendered.** Experiments 1 to 5 in the Javelin board layout |
| `ValidationBoard_Final_RightSide_2.png` | **FINAL RIGHT SIDE, rendered, detail view.** Shows the Learning column for Experiments 2 and 5. **A partial screenshot, not the whole board** |
| `Validation Board Presentation - Group 4.pptx` | **THE PRESENTATION THAT WAS DELIVERED.** 19 slides. Slide 15 settles the experiment count |
| `Flow of Script.md` | **AUTHORITATIVE SCRIPT.** The 45-minute recording flow, with part assignments across the team |
| `ValidationBoard_Script.md` and `DEV1-Script-Brief.md` | The recording script notes and the DEV1 brief covering P13 and P3 |
| `VB_ProfFeedback.md` | The professor's feedback on the **previous** submission. A checklist, since the drafts already address most of it |
| `Experiment_Booking Verification and Schedule Updates_Response.md` and `Experiment_Travel Booking Inquiry Experience Survey_Response.md` | The two experiment response exports |
| `Experiment-3-Intake-Format.md` and `Fishbone-Methods-Branch.md` | Experiment 3 notes and the fishbone methods branch source |
| `ValidationBoard_Template.md` and `README-Forms.md` | The blank Javelin template and the live Google Forms index |
| `Form-1-Corrected-AppsScript.gs`, `Experiment-B-Cancellation-Audit.gs`, `Experiment-C-Storage-Audit.gs` | Apps Script for the three forms |
| `archive/` | The draft left and right sides and the mid-assembly canvas transcription. Superseded by the final files |
| `Experiment-3-Intake-Format.md` | The intake-format experiment and the booking-button findings |
| `Experiment_Booking Verification and Schedule Updates_Response.md` | Full survey responses for the owner and staff booking verification form |
| `Experiment_Travel Booking Inquiry Experience Survey_Response.md` | Full survey responses for the customer inquiry form |
| `Fishbone-Methods-Branch.md` | **SUPERSEDED.** The earlier Methods branch draft, with evidence labelling and 5 Whys chains. The final diagram is `../02-Diagrams/SRS/Fishbone-Final.md` |

### 02-Diagrams

| File | What it is |
|---|---|
| `Fishbone-Final.md` | **FINAL FISHBONE, transcribed.** The effect, four branches, and every sub-cause, plus the gap analysis and the anonymization issue |
| `Fishbone-Diagram-Final-Full.png` | The finalized full diagram |
| `Fishbone-Branch-Methods.png` | Methods branch crop |
| `Fishbone-Branch-Machines.png` | Machines branch crop |
| `Fishbone-Branch-Man.png` | Man branch crop |
| `Fishbone-Branch-Measurements.png` | Measurements branch crop |
| `Activitydiagram_Grp4 - 3ITE-Booking.drawio.png` | Booking activity flow |
| `Activitydiagram_Grp4 - 3ITE-Login.drawio.png` | Login activity flow |
| `Grp4_UseCase-[UPDATED] Use-Case.drawio.png` | **The revised use case diagram, uploaded November 15, 2026.** Three actors, Customer, Owner, and Staff, and six main functions. The new authoritative model, not yet reflected in Figure R-3 |
| `D2.1-DetailedUseCaseDiagram.md` | **Transcription of D2.1.** Four pages. Every bubble, every connector, the nesting rule, the team decisions, and Mermaid |
| `Detailed Use Case Diagram-Customer Detailed Use Case.drawio.png` | **The approved Customer detailed use case diagram, November 16, 2026** |
| `Detailed Use Case Diagram-Owner Detailed Use Case.drawio.png` | **The approved Owner detailed use case diagram, November 16, 2026** |
| `Detailed Use Case Diagram-Staff Detailed Use Case.drawio.png` | **The approved Staff detailed use case diagram, November 16, 2026** |
| `Grp4_UseCase-[UPDATED] 2.0 Use-Case.drawio.png` | **The revised use case diagram, November 16, 2026.** Six main functions led by Authenticate Access. The current R-3 model |
| `Grp4_UseCase-Notes _ Detailed Use-Case.drawio.png` | Class reference. The detailed use case example from the lesson |
| `Grp4_UseCase_[Example] DetailedUseCaseDiagram.drawio.xml` | Class reference. The example drawio source, used for the shape styles |
| `Blueprint-SRS-Diagrams.md` | **Blueprint for Figure R-3, the use case diagram.** Five main functions, the drawing convention, and the map of the ten activity canvases. The activity flows live in `03-SRS/R5-Steps-For-Aurora.md` |
| `Blueprint-SDD-Diagrams.md` | **Blueprint for the SDD diagrams.** Six swimlanes and the one combined detailed use case, revised to Customer, Owner, and Staff, as Mermaid code plus written specifications |
| `README.md` | What belongs here and the rules for diagrams |

### 02-Diagrams generated output

| Path | What it is |
|---|---|
| `02-Diagrams/MERMAID-DIAGRAMS.md` | **All twelve diagrams in one file, as Mermaid.** Open in Obsidian and each block renders. The fastest way to read or check a diagram without draw.io |
| `02-Diagrams/SRS/` | **The SRS figure set**, split out on November 18, 2026. Fishbone, R-3, and the R-5 canvases, with `mermaid/`, `svg/`, and `drawio/` subfolders plus `archive/` |
| `02-Diagrams/SRS/mermaid/mmd/` | Raw `.mmd` source per SRS canvas. Paste into mermaid.live |
| `02-Diagrams/SRS/drawio/` | **Eleven editable diagrams.** Figure R-3 and the ten R-5 canvases. Open in draw.io, adjust, export PNG |
| `02-Diagrams/SRS/svg/` | SVG and PNG previews of the SRS diagrams. Open in a browser |
| `02-Diagrams/SDD/` | **The SDD figure set**, moved from `04-SDD` on November 18, 2026. `mermaid/`, `svg/`, and `drawio/` subfolders, plus `reference/` and `archive/` |
| `02-Diagrams/SDD/drawio/D2.1-DetailedUseCaseDiagram.drawio` | **The detailed use case diagram, D2.1.** Four pages, Combined, Customer, Owner, and Staff. Six main functions led by Authenticate Access. Approved model |
| `02-Diagrams/SDD/svg/D2.1-DetailedUseCaseDiagram-Combined.svg` | SVG preview, combined page |
| `02-Diagrams/SDD/svg/D2.1-DetailedUseCaseDiagram-Customer.svg` | SVG preview, Customer page |
| `02-Diagrams/SDD/svg/D2.1-DetailedUseCaseDiagram-Owner.svg` | SVG preview, Owner page |
| `02-Diagrams/SDD/svg/D2.1-DetailedUseCaseDiagram-Staff.svg` | SVG preview, Staff page |
| `02-Diagrams/tools/build_r5.py` | Generates the ten R-5 canvases from the Mermaid in `03-SRS/R5-Steps-For-Aurora.md` |
| `02-Diagrams/tools/build_r3.py` | Generates Figure R-3, the use case diagram |
| `02-Diagrams/tools/build_d21.py` | Generates the D2.1 detailed use case diagram, its SVG preview, and its transcription. Self-checks overlaps and counts |
| `02-Diagrams/tools/build_diagrams.py` | Shared drawing code |
| `02-Diagrams/tools/mermaid_flow.py` | Mermaid flowchart parser |

**Regenerate.**

```powershell
python 02-Diagrams/tools/build_r5.py
python 02-Diagrams/tools/build_r3.py
python 02-Diagrams/tools/build_d21.py
```

**Not generated.** The PNG exports. Export each `.drawio` by hand.

### 03-SRS

| File | What it is |
|---|---|
| `SRS.md` | **THE REQUIREMENTS SPECIFICATION.** 9 sections, 45 functional requirements across 8 modules, 30 non-functional requirements, 10 use case descriptions, 17 data entities, and full traceability |
| `AGENTS.md` | **AI entry point.** Read order, canonical-source rule, hard invariants, known gaps, and the change protocol |
| `SRS-MAP.md` | **Generated section map.** Sections, use cases, entities, exclusions, open decisions, and line links into `SRS.md` |
| `REQUIREMENTS-INDEX.md` | **Generated requirement lookup.** Every FR and NFR with priority, source, use case, and line link |
| `TRACEABILITY-MAP.md` | **Generated trace map.** Evidence chain, exclusions, pending experiments, requirement to canvas map, conflicts, and trace gaps |
| `SOURCES.md` | **Source map.** Which files fed the SRS, what each contributes, what is superseded, and the unresolved source conflicts |
| `GLOSSARY.md` | **Generated glossary.** Terms, actors, requirement ID scheme, data enum values, diagram IDs, and terms to avoid |
| `CHANGELOG.md` | Dated changes to the SRS and the AI navigation layer |
| `SRS-Reasoning-and-Guide.md` | **How the SRS was built and why.** The lesson review, the derivation rule, every judgement call, the seven open decisions, and the defence questions |
| `Ed-R5-Activity-Diagram-Brief.md` | **The original Figure R-5 brief.** Narrative format, symbol rules, and drawing steps. Superseded for the flows by `R5-Steps-For-Aurora.md` |
| `R5-Steps-For-Aurora.md` | **The reviewed R-5 blueprint.** Six functions and twelve canvases, with Mermaid source, pre and post conditions, requirement traces, and the fixes to the two existing PNGs. Ready to send to Aurora |
| `R5-FEATURE-CHECKLIST.md` | **The per-canvas content checklist.** Every functional requirement each canvas must show, with tick boxes, the four requirements with no canvas by design, and the guard rails |
| `REQUIREMENTS-EVIDENCE-AUDIT.md` | **The provenance audit of all 45 requirements.** Each requirement classified as board-tested, board-derived, client statement, model-derived, or context-inferred, with primary line anchors |
| `tools/build_srs_index.py` | Generator for `SRS-MAP.md`, `REQUIREMENTS-INDEX.md`, `TRACEABILITY-MAP.md`, and `GLOSSARY.md` |
| `tools/validate_docs.py` | Validator for punctuation, local links, Mermaid blocks, and requirement counts |
| `README.md` | Human and AI entry point, requirement scheme, current state, and the traceability rule |

### 04-SDD

| File | What it is |
|---|---|
| `../02-Diagrams/SDD/` | **The SDD figures moved here on November 18, 2026.** The three SDD1 figures and D2.1, with the superseded Admin-era pair in `02-Diagrams/SDD/archive/` |
| `SDD-LESSONS-GUIDE.md` | The distilled rules from every SDD lesson PDF |
| `reference/` | Class samples and the manual template. The superseded Admin-era figures moved to `../02-Diagrams/SDD/archive/` |
| `SAMPLE_SDD SwimLane diagrams-Page-1.drawio.png` | Reference sample, not the group's work |
| `SDD Document.md` and `.pdf` | **The working SDD document**, completed December 2, 2026 against the professor's guidelines, with the DUCD, swimlanes, main SSD, ERD, data dictionary, class diagram, and mockups |
| `unified_erd_and_ssd_blueprint.md` | **The unified ERD and SSD blueprint.** The proposed data design with 19 entities and the aligned SSD plan, from the group, December 2026 |
| `ssd_group_blueprint_and_naming_guide.md` | The group-facing SSD naming guide for D2.3 |
| `BLUEPRINT-HOLES-AND-RECONCILIATION.md` | The audit of the blueprint against SRS section 6, with the decision list |
| `README.md` | What belongs here, the figure status per SRS section 5.4, and what the STP takes from the SDD |

### 05-STP

| File | What it is |
|---|---|
| `Boracay_Jade_Test_Cases.xlsx` and `_VERIFIED.xlsx` | **The test-case workbook, 217 test cases across 14 sheets** in the professor's ACTUAL FORMAT. The VERIFIED copy has the canonical requirement traceability and the nine added test cases |
| `TEST-CASE-COVERAGE-REPORT.md` | **The requirement to test case coverage report**, generated by `tools/` |
| `tools/` | The test-case audit and coverage scripts |
| `README.md` | **The Software Test Plan work area.** The manual's Appendix D structure mapped to our project, the inputs already available, the fill order, and the open questions. The document itself is not started |

### 00-Lessons

| File | What it is |
|---|---|
| `Activity_SRS_Writing interview Questions.md` | The professor's activity brief on writing interview questions |
| `Lesson_ValidationBoard.md` | Lesson material on the Validation Board method |
| `ValidationBoard_Rubric.md` | The grading rubric for the Validation Board |
| `Fishbone_Diagrams_Workshop.md` | Lesson on fishbone diagrams, the 5 Whys, and how fishbone connects to SWOT and the Validation Board |
| `fishbone diagram.md` | The continuous-improvement toolkit reference on fishbone diagrams and the 6 Ms |
| `Diagram-Rules-From-Weekly-Notes.md` | **The course rules for the SRS and SDD diagrams**, extracted from the PM's weekly notes. Highest-value reference before drawing anything |
| `Lesson_STP.md` | **The Module 7 lesson on the Software Test Plan**, November 13, 2026. Testing phases, STP sections, test case anatomy, the RTM. Cross-checked against SE Manual Appendix D |
| `01 Teaching Responsible AI Use Across the SE1 and SE2.md` | Lesson on responsible AI use |
| `02 Responsible Use of AI in SE Documents.md` | Lesson on AI use in documents. **Relevant to the AI disclosure form** |
| `03 Responsible Use of GitHub Copilot for Debugging Code.md` | Lesson on Copilot use for debugging |

### tools

| File | What it is |
|---|---|
| `build_matrix_v2.py` | Current generator script for the workbook. Rebuilds the file from scratch if the structure changes |
| `build_matrix.py` | Old generator script for version 1 of the workbook. Superseded, kept for reference |
| `acl-report/` | Diagnostic output from a Windows file permission check run on this folder. Safe to delete |

---

## 3. Where each kind of information lives

Use this when you need a fact and are not sure which file holds it.

| You want | Go to |
|---|---|
| What the client said, verbatim | `01-Interview/InterviewTranscript.md` |
| Every known fact about the client, with the exact primary line for auditing | `01-Interview/CLIENT-FACT-REGISTER.md` |
| The proposed ERD for figure D3, with its audit | `02-Diagrams/SDD/mermaid/D3-ERD-Diagram.md` and `04-SDD/BLUEPRINT-HOLES-AND-RECONCILIATION.md` |
| The provenance of each of the 45 requirements, audited | `03-SRS/REQUIREMENTS-EVIDENCE-AUDIT.md` |
| What the client said in writing, after the interview | `01-Interview/FollowUpQuestions_AndAnswers.md` |
| The analysis of what it all means | `01-Interview/Interview_Synthesis_KeyFindings.md` |
| Business rules, stated formally | `01-Interview/Interview_Synthesis_KeyFindings.md`, section 5 |
| The problems the group is testing | `Validation-Board/ValidationBoard.md` |
| How the Validation Board is graded | `00-Lessons/ValidationBoard_Rubric.md` |
| What questions exist and how they scored | `Questions/Interview_Questions_Scoring_Matrix.xlsx` |
| Which questions made the shortlist | The `Consensus` and `Shortlist` tabs of the workbook |
| The activity requirements | `00-Lessons/Activity_SRS_Writing interview Questions.md` |
| The original six questions, and their flaws | `Questions/Question_Critique_v1.md` |
| Spare question options for Operations | `Questions/Operations_Question_Bank.md` |
| The team's definitions of fact and assumption | `PROJECT-MEMORY.md`, section 1b |
| What the survey responses showed | `PROJECT-MEMORY.md`, section 6b |
| **The current problems, solutions, and assumptions** | `Validation-Board/ValidationBoard_Final_LeftSide.md`, transcribed in `Validation-Board/validation_board_current_state.md` |
| **Which experiment tests what, and its result** | `Validation-Board/ValidationBoard-Transcription.md` section 3, the working record. The submitted slides display Experiments 1 to 5 |
| **Which requirement must appear in which activity canvas** | `03-SRS/R5-FEATURE-CHECKLIST.md` |
| **What to say in the recording, and in what order** | `Validation-Board/Flow of Script.md` |
| **What the board drafts still need fixed** | `Validation-Board/ValidationBoard.md`, "Remaining issues in the final drafts" |
| The Methods branch causes and their evidence | `Validation-Board/Fishbone-Methods-Branch.md` |
| Raw survey answers, owner and staff | `Validation-Board/Experiment_Booking Verification and Schedule Updates_Response.md` |
| Raw survey answers, customers | `Validation-Board/Experiment_Travel Booking Inquiry Experience Survey_Response.md` |
| **What is done and what is next** | `PROJECT-CHECKLIST.md` |
| **The lesson on testing and the Software Test Plan** | `00-Lessons/Lesson_STP.md` |
| **Where the STP will be written, and from what** | `05-STP/README.md` |
| The SE2 week-by-week plan and final deliverables | `PROJECT-CHECKLIST.md` section 3, and `PROJECT-MEMORY.md` section 12e |

---

## 4. Key facts pulled from the interviews

Compact reference so you do not have to reread the transcripts.

**Business model.** Booking intermediary or middleman. Three partner providers for water sports, two for land activities, one hotel partner. No formal contracts with most providers. Partnerships run on working relationships.

**Team.** Six people directly working with the business, including the owner. Two of them hold two roles each. Three manage online inquiries. Marketing content is handled by the owner and his father.

**Current tools.** Facebook, Messenger, TikTok including a daily live at 5 p.m., Excel, calendars, a physical booking board, group chats, phone calls, and physical visits to provider tables. There is no single system of record.

**Documentation.** A paper manifest is completed per tour. It records name, age, sex, origin, and hotel. Guest information is otherwise kept in messages and digital records.

**Payment.** No down payment for services and water sports. Cash is preferred, with GCash, bank transfer, and card accepted. Hotels require fifty percent upfront. Payment for services is collected on arrival or at the activity area before signing.

**Why no deposits.** Protection against scam risk. The client has seen agencies collect money and then become unreachable. They do not want to hold guest money they cannot guarantee.

**Availability.** No fixed schedule or capacity is given by providers. Availability must be checked by contacting them every time, because schedules and capacity change.

**Cancellations.** A Philippine Coast Guard memorandum suspends operations for a date range. Affected bookings are rescheduled or refunded. Because no prepayment was collected, this creates no refund obligation.

**Records after the tour.** Guest information is kept in messages and digital records for future reference. The client also keeps copies of board entries digitally as backup.

**Privacy requirement stated by the client.** Payment records, guest information, and contact details should only be accessible to authorized people.

---

## 5. Where the project stands

**Done:**
- Initial interview conducted and transcribed
- Synthesis and key findings produced
- Follow-up questions answered in writing by the client
- Survey sent and answered. **Six owner and staff responses, seven customer responses**
- **Validation Board finalized.** The left side and the rendered right side are both in the folder
- **Fishbone diagram finalized with four branches**, transcribed into `02-Diagrams/SRS/Fishbone-Final.md`
- **Recording script drafted with parts assigned across the team**, and the recording delivered
- **DEV1 brief written**, covering P13 and P3
- Three live Google Forms built with success criteria set before collection
- **SRS written, version 1.0.** 45 functional requirements across 8 modules, 30 non-functional requirements, 10 use cases, 17 data entities, full traceability
- **The Module 7 lesson on the Software Test Plan documented** in `00-Lessons/Lesson_STP.md`, with the STP work area created in `05-STP/`

**In progress:**
- **SRS figures.** Figure R-3, the use case diagram, by Nae and Rick. Figure R-5, six functions and twelve canvases, by Ed and Aurora. The blueprint is reviewed in `03-SRS/R5-Steps-For-Aurora.md`. Two canvases exist, eight are to draw
- **SDD figures.** Two exist: one detailed use case for Manage Services, one swimlane for Manage Booking. Both still use Admin. The SDD needs one combined five-function detailed use case and five swimlanes. The rest are listed in the checklist
- Anonymization fixes, including the real business name that appears in the fishbone
- The Customer riskiest assumption is still blank

**Next milestone:** the STP, the fourth and last SE1 document, alongside finishing the SRS and SDD figures. Everything is tracked item by item in `PROJECT-CHECKLIST.md`.

**Open items and gaps, highest priority first:**

1. **The real business name appears in three places.** The fishbone Methods branch says "between Boracay Jade and their partner service providers". **Slide 1 of the presentation deck says "Client: Boracay Jade"** in the title block. And `FollowUpQuestions_AndAnswers.md` still carries it. Every other document uses Client A. Fix the diagram source first, since the SRS and SDD will inherit it.
2. **S4.1 disagrees between the final left side and the presentation.** The left side defines S4.1 as a **visual indicator, a red dot and highlight for updates in the past 24 hours**. Slide 9 of the deck defines S4.1 as a **structured-field booking entry, written once**. These are different features. The left side version matches the revised A4.1 about overlooked updates, so the left side is probably right and the deck is stale.
3. **A13.1 still contradicts itself in the final left side.** The assumptions column says refund details make tracking "difficult", the riskiest table says "possible". Both in `ValidationBoard_Final_LeftSide.md`.
4. **Experiment 2's Success Criterion still says 50%** while the result reads 100%. The professor asked for 100%.
5. **Experiment 2's learning still does not name the two parallel records**, which was the professor's main point.
6. **Three experiments are still pending: 5, 6, and 7.** The deck presents those problems as standard flow instead. That is a fair choice, but the board and the deck should agree.
7. **The fishbone uses four of the six Ms.** Materials and Environment are omitted. Confirm that is deliberate.
8. **The fishbone Methods branch still contains a working note** asking whether to remove the "unclear if they have a written procedure" block.
9. **The Customer riskiest assumption** is blank while every other column has one.
10. **Revenue model.** Percentage, markup, or a mix. The client deferred this twice and gave an example of 500 with 200 for them. Billing, pricing, and reporting cannot be specified without it.
11. **Group size ranges.** The client gave overlapping numbers, five to seven and five to ten. Confirm the real ranges.
12. **Volume figures.** Bookings per week or month, and peak versus slow season.
13. **Guest confirmation and after-tour follow-up.** Not yet covered.

---

## 6. Naming and identifiers

**Current state:** identifiers are not yet unified. Three systems exist and do not map to each other cleanly.

| Where | Scheme | Example |
|---|---|---|
| Scoring workbook | Q-001 to Q-022 | `Q-013` |
| Interview document | Numbered mains with lettered sub-items | `3a` |
| Validation Board | P-prefix and A-prefix | `P1`, `A2.1` |

**Recommended going forward:** keep `Q-nnn` for questions as the master identifier, and always state the interview item number alongside it when a question is used in the interview. For requirements, start a fresh `FR-nnn` and `NFR-nnn` series so question IDs and requirement IDs never collide.

---

## 7. Anonymization status

The activity requires client information to be anonymized. Most files use Client A. **Three exceptions to fix before anything is submitted:**

- **`02-Diagrams/SRS/Fishbone-Branch-Methods.png` and the full fishbone diagram name the client's business directly.** The Methods branch reads "between Boracay Jade and their partner service providers". This is the most serious one, because it is an image that would go into the SRS or SDD.
- `FollowUpQuestions_AndAnswers.md` carries the real business name in its title and first section.
- The client's written answers in that file contain personal details, including a family reference and an owner identifier.

Fix all three before submission.

---

## 8. Folder structure

The reorganization has been applied. Every file now lives at the path shown below. The root also still holds the five duplicate files and the `_old-superseded` folder described in section 9.

```
SE/
  README.md
  PROJECT-INDEX.md
  PROJECT-MEMORY.md
  PROJECT-CHECKLIST.md
  PROJECT-TIMELINE.md
  SE Manual_VER3_2026.pdf
  Weekly Notes.pdf
  00-Lessons/
    Activity_SRS_Writing interview Questions.md
    Lesson_ValidationBoard.md
    ValidationBoard_Rubric.md
    Fishbone_Diagrams_Workshop.md
    fishbone diagram.md
    Diagram-Rules-From-Weekly-Notes.md
    Lesson_STP.md
    01 Teaching Responsible AI Use Across the SE1 and SE2.md
    02 Responsible Use of AI in SE Documents.md
    03 Responsible Use of GitHub Copilot for Debugging Code.md
    SRS-Lessons/
      ActivityDiagrams1.ppt
      ActivityDiagrams2.ppt
      SSE.ppt
      UseCases.ppt
      Writing the SRS_UML Diagrams.pdf
  01-Interview/
    InterviewTranscript.md
    FollowUpQuestions_AndAnswers.md
    Interview_Synthesis_KeyFindings.md
    Interview_Guide.md
  Questions/
    Interview_Questions_Scoring_Matrix.xlsx
    Question_Critique_v1.md
    Operations_Question_Bank.md
  Validation-Board/
    validation_board_current_state.md
    ValidationBoard_Final_Slide1.png to Slide4.png
    VB_ProfFeedback.md
    Flow of Script.md
    ValidationBoard.md
    ValidationBoard_Final_LeftSide.md
    ValidationBoard_Final_RightSide_1.png
    ValidationBoard_Final_RightSide_2.png
    ValidationBoard-Transcription.md
    DEV1-Script-Brief.md
    ValidationBoard_Template.md
    README-Forms.md
    Form-1-Corrected-AppsScript.gs
    Experiment-B-Cancellation-Audit.gs
    Experiment-C-Storage-Audit.gs
    Experiment-3-Intake-Format.md
    Experiment_Booking Verification and Schedule Updates_Response.md
    Experiment_Travel Booking Inquiry Experience Survey_Response.md
    Fishbone-Methods-Branch.md
    archive/
      ValidationBoard-Draft-LeftSide.md
      ValidationBoard-Draft-RightSide.md
      ValidationBoard-Canvas-WorkInProgress.md
      ValidationBoard-Snapshot-1 to 3.png
  02-Diagrams/
    README.md
    MERMAID-DIAGRAMS.md
    Blueprint-SRS-Diagrams.md
    Blueprint-SDD-Diagrams.md
    SRS/
      Fishbone-Final.md
      fishbone_diagram_root_cause_analysis.md
      use_case_diagram_system_functional_overview.md
      Fishbone-Diagram-Final-Full.png with the four branch crops
      mermaid/ with mmd/
      svg/
      drawio/
      archive/
    SDD/
      mermaid/ with the D2.1 transcription
      svg/
      drawio/
      reference/
      archive/
    tools/
  03-SRS/
    README.md
    AGENTS.md
    SRS.md
    SRS-Reasoning-and-Guide.md
    SRS-MAP.md
    REQUIREMENTS-INDEX.md
    TRACEABILITY-MAP.md
    SOURCES.md
    GLOSSARY.md
    CHANGELOG.md
    Ed-R5-Activity-Diagram-Brief.md
    R5-Steps-For-Aurora.md
    tools/
      build_srs_index.py
  04-SDD/
    README.md
    SDD-LESSONS-GUIDE.md
    Readings for sequence diagram/
    Resources for creaating UML class diagrams and Entity relationship diagrams/
    reference/ with the AppendixC template and class samples
  05-STP/
    README.md
  tools/
    build_matrix_v2.py
    build_matrix.py
    acl-report/
```

**Changes applied:**

1. The misspelled `Requirements Gatehering` folder no longer exists. Its contents were distributed into the four new top-level folders.
2. `JavilinValidationBoard.md` became `Validation-Board/ValidationBoard.md`.
3. `ValidationBoard_Rubrix.md` became `00-Lessons/ValidationBoard_Rubric.md`.
4. `ActualInterview` became `01-Interview`.
5. The long folder name with spaces and commas is gone.
6. The two generator scripts moved into `tools/`.
7. `build_matrix.py` was kept rather than deleted, in case it is useful for comparison.

**Changes also applied to file contents:**

- `01-Interview/FollowUpQuestions_AndAnswers.md` was anonymized. The title now reads "Client A Follow-Up Questions and Answers", and both references to the real business name in the manpower section were replaced with Client A.

---

## 9. Loose ends to clean up by hand

**One manual step remains, and it needs you because the sandbox blocks it.**

A single file could not be moved or deleted by the tools: the original `Lesson_ValidationBoard.md` inside the folder now named `_old-superseded`.

**Why:** the file's Windows permissions are correct, and the current user already has full control over it. A diagnostic run confirmed no permission problem exists, so this is not something to repair. The file is readable but every write, rename, and delete attempt on it is refused.

**What to do:** the good copy is already in `00-Lessons`. Delete the entire `_old-superseded` folder yourself in File Explorer, and that resolves it.

`_old-superseded` contains only superseded originals:

- `ActualInterview/` (four files, all copied to `01-Interview`)
- `Requirements, instructions, and lesson/` (two files, both copied to `00-Lessons`)
- `JavilinValidationBoard.md` (copied to `Validation-Board/`)
- `Requirements, instructions, and lesson/Lesson_ValidationBoard.md` (the blocked file)

**Root duplicates, all removed.** `Operations_Question_Bank.md` and `Question_Critique_v1.md` were removed on November 18, 2026, then `Interview_Questions_Scoring_Matrix.xlsx`, `build_matrix.py`, and `build_matrix_v2.py` the same day, each byte-identical to the copy under `Questions/` or `tools/`. The root now matches the diagram above. `_old-superseded/` stays on disk by convention, excluded from git history.
