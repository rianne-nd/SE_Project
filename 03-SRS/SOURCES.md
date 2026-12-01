# SRS Sources

**What this file is:** the source map for `03-SRS`. It says which files fed the SRS, what each one contributes, which are authoritative, and which are superseded.

**Why it exists:** every requirement must trace to evidence. This file lets an agent move from a requirement in `SRS.md` back to the raw interview, board, experiment, survey, or lesson that supports it.

**Rule:** if the chain in `SRS.md` section 7.1 cannot be walked, the requirement is not ready. Do not invent a missing link.

---

## 1. Source precedence

When two sources disagree, use this order and report the conflict.

1. `SRS.md` is canonical for requirement text, priority, scope, and models.
2. `Validation-Board/ValidationBoard_Final_LeftSide.md` is authoritative for problem, assumption, and solution IDs and their original wording.
3. The delivered Validation Board deck and the final right-side images are authoritative for experiment results. The deck presents the twelve working experiments. The submitted board slides display Experiments 1 to 5.
4. `01-Interview/InterviewTranscript.md` and `01-Interview/FollowUpQuestions_AndAnswers.md` are the primary client evidence.
5. `03-SRS/R5-Steps-For-Aurora.md` is authoritative for activity flows.
6. Course lessons, the manual, and weekly notes govern format and method, not client facts.
7. `PROJECT-*` files describe project state, not requirements.
8. Drafts, old boards, and working scripts are historical. Do not cite them as current evidence.

---

## 2. Client and field evidence

These files contain what the client said or what the experiments measured.

| Source | What it is | Use in the SRS | Status |
|---|---|---|---|
| [`ValidationBoard_Final_LeftSide.md`](../Validation-Board/ValidationBoard_Final_LeftSide.md) | The final board. Thirteen problems P1 to P13, their assumptions, solutions, and riskiest assumptions, split by Owner, Staff, and Customer | Source column in section 3, the P to A to S chain in section 7.1, exclusions in section 7.2 | **Primary** |
| [`Validation Board Presentation - Group 4.pptx`](../Validation-Board/Validation%20Board%20Presentation%20-%20Group%204.pptx) | The delivered deck. Slide 15 records four pivots, five perseveres, and three pending experiments | Experiment results in sections 7.1, 7.2, and 7.3 | **Primary** for results |
| [`ValidationBoard_Final_RightSide_1.png`](../Validation-Board/ValidationBoard_Final_RightSide_1.png) | Final right side, experiments and results, image 1 | Visual check of the experiment record | **Primary** |
| [`ValidationBoard_Final_RightSide_2.png`](../Validation-Board/ValidationBoard_Final_RightSide_2.png) | Final right side, experiments and results, image 2 | Visual check of the experiment record | **Primary** |
| [`validation_board_current_state.md`](../Validation-Board/validation_board_current_state.md) | The submitted board, transcribed from the four final board slides. Left side by role, Experiments 1 to 5 with results and learning | Board content as submitted. Cross-check for sections 2.1, 7.1, 7.2 | **Primary** |
| [`ValidationBoard_Final_Slide1.png`](../Validation-Board/ValidationBoard_Final_Slide1.png) to `_Slide4.png` | The four submitted board slides, board-named copies of the recovered figures `figure-2.png` to `figure-5.png` in `BA-Working/figures/` | Visual check of the submitted board | **Primary** |
| [`InterviewTranscript.md`](../01-Interview/InterviewTranscript.md) | The initial client interview in the client's own words. Process, volume, payment rules, tools, and pain points | Sections 1.2, 2.1, 2.5, 3, and 6 | **Primary** |
| [`FollowUpQuestions_AndAnswers.md`](../01-Interview/FollowUpQuestions_AndAnswers.md) | Written follow-up answers, including consent and privacy conditions | Sections 2.4, 2.5, 4.4, and requirement source notes | **Primary** |
| [`Experiment_Booking Verification and Schedule Updates_Response.md`](../Validation-Board/Experiment_Booking%20Verification%20and%20Schedule%20Updates_Response.md) | Six owner and staff survey responses on verification time, schedule changes, and tools | FR-BK, FR-UP, FR-SC, and the performance NFRs | **Primary** |
| [`Experiment_Travel Booking Inquiry Experience Survey_Response.md`](../Validation-Board/Experiment_Travel%20Booking%20Inquiry%20Experience%20Survey_Response.md) | Seven customer survey responses on inquiry, catalog, booking, and payment experience | FR-SC, FR-BK, FR-PY, FR-IQ, and the usability NFRs | **Primary** |
| [`Interview_Guide.md`](../01-Interview/Interview_Guide.md) | The interview instrument and question plan | Helps interpret the transcript. Not evidence by itself | Secondary |
| [`Interview_Synthesis_KeyFindings.md`](../01-Interview/Interview_Synthesis_KeyFindings.md) | Analyst synthesis of the first interview | Locating a topic in the transcript. Not a substitute for the client's words | Secondary |
| [`CLIENT-FACT-REGISTER.md`](../01-Interview/CLIENT-FACT-REGISTER.md) | Every established client and business fact, each linked to the exact primary line. Also lists the claims that could not be traced | Fact lookup and auditing. Primary sources only | Navigation |
| [`BA-Chat-Client-Messages.md`](../01-Interview/BA-Chat-Client-Messages.md) | Client statements on the hotel payment flow, relayed by the Business Analyst. Names the hotel-direct payment channel and the confirmation handoff | Pending team use in section 7.1 and the FR-PY rows | **Primary for the statements**, relayed |
| [`ActualValidationBoard.md`](../Validation-Board/archive/ValidationBoard-Canvas-WorkInProgress.md) | A transcribed mirror of the board by role | Reading the Owner, Staff, and Customer columns together | Secondary |
| [`VB_ProfFeedback.md`](../Validation-Board/VB_ProfFeedback.md) | Professor feedback on the board | Explains why the board is shaped this way | Secondary |

### Experiment working files

These support specific experiments. Cite one only when the experiment itself is the subject.

| Source | What it is | Status |
|---|---|---|
| [`Experiment-3-Intake-Format.md`](../Validation-Board/Experiment-3-Intake-Format.md) | Experiment 3 intake and format notes for the mass cancellation test | Working evidence |
| [`Experiment-B-Cancellation-Audit.gs`](../Validation-Board/Experiment-B-Cancellation-Audit.gs) | Script for the cancellation audit experiment | Working evidence |
| [`Experiment-C-Storage-Audit.gs`](../Validation-Board/Experiment-C-Storage-Audit.gs) | Script for the storage audit experiment | Working evidence |
| [`Form-1-Corrected-AppsScript.gs`](../Validation-Board/Form-1-Corrected-AppsScript.gs) | Corrected form script used in data collection | Working evidence |
| [`Flow of Script.md`](../Validation-Board/Flow%20of%20Script.md) | Script flow for the experiment forms | Working evidence |
| [`ValidationBoard_Script.md`](../Validation-Board/ValidationBoard_Script.md) | Working script for the board report | Working evidence |
| [`README-Forms.md`](../Validation-Board/README-Forms.md) | How the experiment forms were set up | Working evidence |
| [`Fishbone-Methods-Branch.md`](../Validation-Board/Fishbone-Methods-Branch.md) | Working notes for the Methods branch of the fishbone | Diagram input |
| [`DEV1-Script-Brief.md`](../Validation-Board/DEV1-Script-Brief.md) | Developer brief for the experiment script | Not SRS evidence |

### Duplicate, draft, and superseded evidence

| Source | Status | Rule |
|---|---|---|
| `Group4-3ITE.pptx/` deck copies | Byte-identical duplicates of the final left side and the two right-side renders. The folder was removed on November 18, 2026 | Use `ValidationBoard_Final_LeftSide.md` and `ValidationBoard_Final_RightSide_1.png` / `_2.png` |
| [`ValidationBoard.md`](../Validation-Board/ValidationBoard.md) | Earlier board | Historical. Do not cite |
| [`ValidationBoard_Draft (Left Side).md`](../Validation-Board/archive/ValidationBoard-Draft-LeftSide.md) | Draft left side | Historical. Do not cite |
| [`ValidationBoard_Draft (Right Side).md`](../Validation-Board/archive/ValidationBoard-Draft-RightSide.md) | Draft right side | Historical. Do not cite |
| [`ValidationBoard_Template.md`](../Validation-Board/ValidationBoard_Template.md) | Empty template | Not evidence |
| [`JavilinValidationBoard.md`](../_old-superseded/JavilinValidationBoard.md) | Superseded board | Historical. Do not cite |

---

## 3. Course and method inputs

These files govern how the document is written. They do not prove a client fact.

| Source | What it provides | Used in |
|---|---|---|
| [`SE Manual_VER3_2026.pdf`](../SE%20Manual_VER3_2026.pdf) | The course manual. Places the SRS in Appendix B and the STP in Appendix D | Document structure, submission rules, downstream STP work |
| [`Weekly Notes.pdf`](../Weekly%20Notes.pdf) | Weekly class notes, including the diagram rules | Activity diagram conventions, validation checklist |
| [`Diagram-Rules-From-Weekly-Notes.md`](../00-Lessons/Diagram-Rules-From-Weekly-Notes.md) | Extracted diagram rules from the weekly notes | R-5 section 3 and SRS section 5.3 |
| [`Writing the SRS_UML Diagrams.pdf`](../00-Lessons/SRS-Lessons/Writing%20the%20SRS_UML%20Diagrams.pdf) | Requirements analysis, use cases, activity diagrams, and validation questions | Section 8 checklist, UML conventions |
| [`UseCases.ppt`](../00-Lessons/SRS-Lessons/UseCases.ppt) | Use case theory, actors, main flow, extensions, include and extend | Section 5.2 format |
| [`SSE.ppt`](../00-Lessons/SRS-Lessons/SSE.ppt) | Activity diagram lecture in practice, despite the file name | Section 5.3 and the R-5 rules |
| [`ActivityDiagrams1.ppt`](../00-Lessons/SRS-Lessons/ActivityDiagrams1.ppt) | Activity diagram basics, action states and initial and final states | Section 5.3 wording |
| [`ActivityDiagrams2.ppt`](../00-Lessons/SRS-Lessons/ActivityDiagrams2.ppt) | Advanced activity diagrams, forks, joins, and partitions | Section 5.3 and R-5 section 3 |
| [`Lesson_ValidationBoard.md`](../00-Lessons/Lesson_ValidationBoard.md) | The Validation Board method | How problems, assumptions, solutions, and experiments connect |
| [`ValidationBoard_Rubric.md`](../00-Lessons/ValidationBoard_Rubric.md) | The board rubric | Quality checks on P, A, S, and experiment rows |
| [`Lesson_STP.md`](../00-Lessons/Lesson_STP.md) | Software Test Plan lesson | Downstream STP inputs |
| [`Activity_SRS_Writing interview Questions.md`](../00-Lessons/Activity_SRS_Writing%20interview%20Questions.md) | How to write requirements interview questions | Interview guide and evidence quality. The file contains replacement characters, read with care |
| [`01 Teaching Responsible AI Use Across the SE1 and SE2.md`](../00-Lessons/01%20Teaching%20Responsible%20AI%20Use%20Across%20the%20SE1%20and%20SE2.md) | Responsible AI rules for the course | Process rules, not requirement evidence |
| [`02 Responsible Use of AI in SE Documents.md`](../00-Lessons/02%20Responsible%20Use%20of%20AI%20in%20SE%20Documents.md) | Rules for AI use in documents | Process rules, not requirement evidence |
| [`03 Responsible Use of GitHub Copilot for Debugging Code.md`](../00-Lessons/03%20Responsible%20Use%20of%20GitHub%20Copilot%20for%20Debugging%20Code.md) | Rules for AI-assisted debugging | Process rules, not requirement evidence |

---

## 4. Diagram and model inputs

| Source | What it provides | Used in |
|---|---|---|
| [`R5-Steps-For-Aurora.md`](R5-Steps-For-Aurora.md) | Ten reviewed activity canvases, Mermaid source, pre and post conditions, requirement traces | SRS section 5.3, `TRACEABILITY-MAP.md` section 5 |
| [`Ed-R5-Activity-Diagram-Brief.md`](Ed-R5-Activity-Diagram-Brief.md) | Original R-5 brief. Narrative format and symbol rules | Symbol rules only. The flows are superseded |
| [`Blueprint-SRS-Diagrams.md`](../02-Diagrams/Blueprint-SRS-Diagrams.md) | Figure R-3 blueprint, drawing conventions, and the ten-canvas map | SRS sections 5.1 and 5.3 |
| [`Fishbone-Final.md`](../02-Diagrams/SRS/Fishbone-Final.md) | Final cause and effect analysis | SRS sections 2.1 and 7.1 |
| [`fishbone_diagram_root_cause_analysis.md`](../02-Diagrams/SRS/fishbone_diagram_root_cause_analysis.md) | The submitted fishbone transcribed from `figure-1.png`, with three grouping corrections against `Fishbone-Final.md` and the anonymization alerts | SRS sections 2.1 and 7.1. Authoritative over `Fishbone-Final.md` where they disagree |
| [`Fishbone-Diagram-Final-Full.png`](../02-Diagrams/SRS/Fishbone-Diagram-Final-Full.png) | Final fishbone image | Presentation reference. The real business name may still appear |
| [`Activitydiagram_Grp4 - 3ITE-Login.drawio.png`](../02-Diagrams/SRS/svg/Activitydiagram_Grp4%20-%203ITE-Login.drawio.png) | Existing Login activity diagram | R-5.1 baseline. Needs the additions in R-5 section 11 |
| [`Activitydiagram_Grp4 - 3ITE-Booking.drawio.png`](../02-Diagrams/SRS/svg/Activitydiagram_Grp4%20-%203ITE-Booking.drawio.png) | Existing Booking activity diagram | R-5.3a baseline. Needs the additions in R-5 section 11 |
| [`Grp4_UseCase-[UPDATED] 2.0 Use-Case.drawio.png`](../02-Diagrams/SRS/svg/Grp4_UseCase-%5BUPDATED%5D%202.0%20Use-Case.drawio.png) | The revised use case diagram, three actors and six main functions. The older `UseCase_Activity.png` reference was removed on November 18, 2026 | R-3 model reference. Not authoritative |
| [`use_case_diagram_system_functional_overview.md`](../02-Diagrams/SRS/use_case_diagram_system_functional_overview.md) | The submitted use case diagram as an actor matrix, per-actor sub-use-case lists, and an RBAC comparison | SRS section 5.1. Authoritative for the submitted model |
| [`Blueprint-SDD-Diagrams.md`](../02-Diagrams/Blueprint-SDD-Diagrams.md) | SDD diagram blueprint | Downstream. Aligned to the five SRS functions, with five swimlanes and one combined detailed use case |

---

## 5. Downstream consumers

These files read the SRS. They are not sources for it.

| Source | What it takes from the SRS |
|---|---|
| [`AppendixC_Software design document.pdf`](../04-SDD/reference/AppendixC_Software%20design%20document.pdf) | The required SDD figures D2.1 to D5.2. SRS section 5.4 lists the gaps the SDD must fill |
| [`04-SDD/README.md`](../04-SDD/README.md) | Figure status and handover from SRS section 5.4 |
| [`05-STP/README.md`](../05-STP/README.md) | Test items, use cases, traceability seed, excluded solutions, and open decisions |
| [`SRS-MAP.md`](SRS-MAP.md), [`REQUIREMENTS-INDEX.md`](REQUIREMENTS-INDEX.md), [`TRACEABILITY-MAP.md`](TRACEABILITY-MAP.md), [`GLOSSARY.md`](GLOSSARY.md) | Generated views of `SRS.md`. Rebuild them after any SRS change |
| [`tools/build_srs_index.py`](tools/build_srs_index.py) | The generator. It reads `SRS.md` and writes the four views above |
| [`PROJECT-INDEX.md`](../PROJECT-INDEX.md) | The project-wide file map |
| [`PROJECT-MEMORY.md`](../PROJECT-MEMORY.md) | Portable project context |
| [`PROJECT-CHECKLIST.md`](../PROJECT-CHECKLIST.md) | Master task status |
| [`PROJECT-TIMELINE.md`](../PROJECT-TIMELINE.md) | Stage history |

---

## 6. Section to source map

| SRS section | Primary inputs | Note |
|---|---|---|
| 1.1 Purpose | Course manual, project brief | Why the document exists |
| 1.2 Scope | Interview transcript, Validation Board, exclusions from section 7.2 | In scope and out of scope |
| 1.3 Definitions | Interview transcript, board vocabulary, SRS usage | Business terms only |
| 1.4 References | This file | The short list in the SRS, the full map here |
| 1.5 Document overview | SRS structure | Navigation only |
| 2.1 Product perspective | Interview transcript, interview synthesis, fishbone | Current manual process |
| 2.2 User classes | Interview, survey responses, team permission decisions | Customer and Admin, the permission matrix, and the account level owner and staff flags |
| 2.3 Operating environment | Interview, assumptions | Mobile use in Boracay, browsers, connectivity |
| 2.4 Constraints | Client statements on payment, privacy, and card data | No down payment, no card processing, RA 10173 |
| 2.5 Assumptions and dependencies | Board assumptions and open decisions | AS items and their risk |
| 3.1 Identification scheme | Course lessons and team convention | ID format and priority rules |
| 3.2 to 3.9 Functional requirements | Validation Board P, A, and S rows, experiments, interview, surveys | One requirement per surviving solution, with documented breaks |
| 3.10 Requirement counts | Computed from sections 3.2 to 3.9 | Must match the rows |
| 4.1 to 4.7 Non-functional requirements | Survey timings, client privacy constraints, lesson quality attributes, audit needs | Each NFR names why it matters |
| 5.1 Use case diagram | SRS section 3 module groups and the course limit of five main functions | Eight modules mapped onto five functions |
| 5.2 Use case descriptions | `UseCases.ppt` format, board flows, interview process | Ten use cases |
| 5.3 Activity diagrams | `R5-Steps-For-Aurora.md`, diagram rules, existing PNGs | Ten canvases for five functions |
| 5.4 Model gaps | SDD Appendix C and `04-SDD/README.md` | Handover to the SDD |
| 6.1 to 6.3 Data requirements | Interview process, requirements, data rules | Seventeen entities and a first-cut dictionary |
| 7.1 Problem to requirement | Validation Board and experiment results | The full evidence chain |
| 7.2 Excluded solutions | Experiment pivots in the deck | S5.1, S4.2, and S13.2 excluded. S9.5 deferred |
| 7.3 Pending experiments | Experiments 5, 6, and 7 | What fails if each experiment fails |
| 7.4 Requirement to use case | SRS sections 5.2 and 3 | UC to FR mapping |
| 8.1 Known conflicts | Review findings and source disagreements | Four contradictions |
| 8.2 Test method | Lesson validation checklist and requirement classes | Acceptance approach |
| 9 Open decisions | Team decisions and unresolved evidence | Seven decisions that block work |

---

## 7. Unresolved source conflicts

| Conflict | Detail | Current handling |
|---|---|---|
| STP appendix | Class notes say Appendix B. `SE Manual_VER3_2026.pdf` says Appendix D for the STP and Appendix B for the SRS | Recorded in `05-STP/README.md`. Confirm with the professor |
| Real business name | The name still appears in the fishbone image and the delivered deck | SRS open decision 7. Anonymize in every new deliverable |
| S4.1 meaning | The final left side defines S4.1 as a red-dot indicator. The delivered deck slide 9 defines it as a structured-field booking entry | FR-BK-08 follows the left side. Confirm the intended feature |
| A13.1 wording | The assumption says refund tracking is difficult. The riskiest-assumptions table says it is possible | FR-CX-02 follows the difficult version, which is the one that justifies a requirement |
| S9.5 direction | Experiment 12 pivoted on a negatively phrased assumption | Deferred until A9.5 is restated positively |
| FR-SC-06 and section 2.2 | FR-SC-06 gives the capacity toggle to Staff and Owner. Section 2.2 and UC-10 give catalog control to Owner only | Recorded in `TRACEABILITY-MAP.md` section 8. Team decision needed |
| FR-SC-05 and UC-10 actors | FR-SC-05 gives Staff a slot lookup, but UC-10 names only the Owner. The R-5.2b canvas shows Staff performing the lookup | Recorded in `SRS.md` section 8.1 and `TRACEABILITY-MAP.md` section 8. Team decision needed |
| Catalog maintenance | No FR states the Owner add, edit, and remove actions | UC-10 and section 2.2 carry it. Team decision needed |
| Staff inquiry reply | No FR states the staff reply in UC-09 step 5 | UC-09 carries it. Team decision needed |
| Old NFR count | Several project files say 26 NFR. `SRS.md` section 4 contains 30 | The derived indexes now report 30. Correct older files when touched |

---

## 8. How to check a claim

1. Find the requirement ID in `REQUIREMENTS-INDEX.md`.
2. Open the linked line in `SRS.md`.
3. Read the matching row in `TRACEABILITY-MAP.md` section 1.
4. If the experiment is pending, read section 7.3.
5. If the solution is excluded, read section 7.2.
6. If the claim is about a diagram, read `TRACEABILITY-MAP.md` section 5 and the matching canvas in `R5-Steps-For-Aurora.md`.
7. If the claim is about a client fact, read the transcript or the survey response. Do not rely on the synthesis when the transcript is available.
8. If no row exists, the claim is not yet in the SRS.

---

## 9. What not to use as evidence

1. Draft Validation Board files and the old Javelin board.
2. Project status files, memory files, and timelines.
3. The interview synthesis when the transcript is available.
4. A generated index when `SRS.md` says something different.
5. Any file that contains the real business name, without anonymizing it first.
6. A good idea with no problem, assumption, solution, and experiment or client statement.
