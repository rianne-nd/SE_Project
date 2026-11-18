# Project Timeline, what happened and where we are

For anyone who lost track. Read top to bottom.

---

## Stage 1. Interview and evidence

**What happened.** The team interviewed the client once, in person. Then sent written follow-up questions, which the client answered. Then sent two surveys, one to the owner and staff, one to customers.

**What came out of it.**

- Six owner and staff survey responses, seven customer survey responses
- The core finding: one booking's information lives in four places, a physical board, a paper booking list or notebook, a calendar, and chat messages. None is authoritative
- The client takes no deposit for services and collects cash on arrival. Hotels take 50 percent

**Where it is now.** `01-Interview/` holds the transcript and the follow-up. The survey answers are in `Validation-Board/`.

---

## Stage 2. Validation Board

**What happened.** The team built a Javelin Validation Board. For each problem, list the assumptions about why it happens, then pair each assumption with a solution. Then test the riskiest assumptions with experiments.

**What came out of it.**

- **13 problems**, Owner 4 (P1, P2, P7, P13), Staff 4 (P3, P4, P8, P9), Customer 5 (P5, P6, P10, P11, P12)
- **12 experiments** with results: **4 pivots, 5 perseveres, 3 pending**
- The four pivots saved the team from building things nobody needed

**Where it is now.** `Validation-Board/ValidationBoard_Final_LeftSide.md` and the two rendered right-side images.

---

## Stage 3. The recording, and what the professor said

**What happened.** The team recorded the 45 minute Validation Board presentation. The professor reviewed the board and gave feedback.

**The feedback, in plain terms.**

| What he said | What it meant |
|---|---|
| "50 percent yong records, pero 6 out of 6. So lagay niyo 100 percent" | The result label was wrong. Six of six opened both records, so the finding is 100 percent |
| "Bakit ganyan yung sagot nila?" and "Ano ba yung fragments?" | The **Learning** row was too vague. It has to explain **why** the answer came out that way, not just repeat the word "manual" |
| "It doesn't make sense to make a solution kasi walang affected" | If an experiment pivoted at **zero**, do not attach a solution. Nobody was affected |
| "Ano yung laman? Para alam nung front-end developer..." | Every solution must say **what is inside it**, screens and data fields, so the developers can build from it |
| "Hindi pwede yon... Ibahin niyo yung solution" | Two assumptions **cannot share one solution**. If they look alike, the assumption is too generic |
| "Basta dapat sunod-sunod: problem, assumption, solution" | The presentation order is fixed. Where an experiment exists, insert criterion, result, learning before the solution |

**Also settled.** Deadline was October 26, 11:59 PM. 45 minutes maximum. Business attire, cameras on, full names displayed, no 2x speed.

**Where it is now.** `Validation-Board/VB_ProfFeedback.md`. Most corrections were already applied in the final drafts.

---

## Stage 4. Board finalized

**What happened.** The left side was revised after the feedback, and the right side was rendered.

**What changed in the final left side.**

| Change | Detail |
|---|---|
| S4.1 replaced | It became a **red-dot indicator** for bookings updated in the past 24 hours, instead of a structured-field entry |
| A4.1 reworded | It became "staff overlook updates buried under other messages", instead of "staff use multiple methods to record dates" |
| S9.5 note removed | It is now a normal solution, no longer marked "do not include in the PPT" |
| A4.3 removed | "Staff are not proficient in digital methods" was deleted, because the survey says staff want faster digital tools |

**Where it is now.** `Validation-Board/` and the delivered deck, `Validation Board Presentation - Group 4.pptx`.

---

## Stage 5. Fishbone diagram

**What happened.** The team finished the cause and effect diagram.

**What came out of it.**

- **Head, the effect:** "Inefficiency in recording and referencing booking records"
- **Four branches**, not six: **Methods**, **Machines**, **Man**, **Measurements**. Materials and Environment were left out
- Each branch names causes and sub-causes, for example "no single written or defined procedure for handling a booking"

**Where it is now.** `02-Diagrams/Fishbone-Final.md`, with the images beside it.

**Two problems carried forward.**

1. The **real business name appears** in the Methods branch and on slide 1 of the deck. Everything else says Client A
2. A working note is still in the diagram, asking whether to remove one block

---

## Stage 6. SRS, which is now

**What happened.** The SRS lessons were released: use cases, activity diagrams, and a guide on writing the SRS. Then the group split the SRS figures.

**What exists.**

- `03-SRS/SRS.md`, the specification. 9 sections, **45 functional requirements**, 30 non-functional requirements, 10 use cases, 17 data entities, full traceability
- `03-SRS/SRS-Reasoning-and-Guide.md`, how and why it was built, plus the questions to expect
- `03-SRS/AGENTS.md` and the generated SRS indexes, the AI navigation layer for requirements, evidence, and diagrams

**The rule the SRS follows.**

> **Problem, then assumption, then experiment, then result, then requirement.**

A requirement whose experiment pivoted does not exist. That is why three solutions on the board are excluded from the SRS: S5.1, S4.2, and S13.2. A fourth, S9.5, is deferred until its assumption is restated.

**The rules that came out in class**, from the PM's weekly notes. These are constraints, not suggestions.

| Rule | Detail |
|---|---|
| SRS models | Only the **use case diagram** and the **activity diagram** |
| Use case diagram main functions | **Maximum 5, including Login. Minimum 3** |
| Function naming | Always **starts with a verb** |
| Where subfunctions go | In the **SDD**, not the SRS diagram |
| Activity diagrams | **One per function**, starting at the precondition and ending at the postcondition |
| UML restriction | Two processes may **not** meet at one point. Use a sync bar |
| FR versus NFR | FR is the feature. **NFR is what makes the feature work well**, and you choose which ones apply |

**What is left.**

| Item | State |
|---|---|
| SRS figures, assigned across the group | In progress |
| Use case diagram, Figure R-3 | Nae and Rick. **Must show 5 main functions including Login** |
| Activity diagram, Figure R-5 | **Ed and Aurora. Five functions, ten canvases.** Blueprint reviewed in `03-SRS/R5-Steps-For-Aurora.md` |
| Other figures R-1, R-2, R-4 | Confirm the outline with the PM |

---

## Stage 7. SDD, the current design work

**What it is.** The Software Design Document. The SRS says **what** the system must do. The SDD says **how** it is built.

**The template.** `04-SDD/reference/AppendixC_Software design document.pdf`. It requires eight figures.

**The class rules for those figures**, from the PM's weekly notes.

| Figure | Rule |
|---|---|
| Detailed use case | Main functions plus subfunctions. **Includes** means part of the function. **Extends** means an optional subsequence. The subfunction points to the main function |
| Swimlane | Process flow, **one per main function**, one lane per actor |
| System sequence diagram | Actor to system only. **Reference is the swimlane.** Broken lifelines, solid timelines. Use **alt**, **loop**, **opt** frames. One per main function. Include Actors, System, and API |
| ERD | **Crow's Foot** notation. Show attributes. **Underline the primary key** |
| Data dictionary | Item, parameter, type. For example `Username | String(20)` |
| Class diagram | One only. Three rows, name, attributes, methods. **No Crow's Foot, no filled arrow, no hollow arrow** for relationships |
| Mockups | Balsamiq, Figma, or Canva. **Not interactive** in SE1. In SE2 they become screenshots of working pages |

| Figure | What it is | Do we have it |
|---|---|---|
| D2.1 | Detailed use case diagram | Partly, one of five functions, Manage Services only |
| D2.2 | Swimlane diagram | One of five, Manage Booking. Admin is correct for now |
| D2.3 | System sequence diagram | **No** |
| D2.4.x | Subsystem sequence diagrams | **No** |
| D3 | E-R diagram | **No** |
| Table 3 | Data dictionary | Started, in SRS section 6.2 |
| D4 | Class diagram | **No** |
| Section 5.2 | Screen mockups | **No** |

---

## Stage 8. Module 7, the Software Test Plan

**What happened.** The professor taught Module 7, the Software Test Plan, in the Friday class of November 13, 2026. The STP is the fourth and last SE1 document, after the SPMP, SRS, and SDD, and it closes the design phase. The class notes are cleaned and recorded in `00-Lessons/Lesson_STP.md`. The manual template is **Appendix D** of the SE Manual VER3_2026.

**What the STP must define, in one screen.**

| Section | Content |
|---|---|
| 1.1 Test items | The things to test, from the SRS and the SDD. Our top level, the five main functions. Lower level, units and modules such as password encryption |
| 1.2 Test approach | The Master Test Plan. Overall strategy, manual testing, the testing levels, environment, resources, pre- and post-conditions |
| 1.2 Acceptance Test Plan | How the client accepts the system. UAT scope, Likert-scale questionnaires for beta, mapping through the RTM, regression procedures, sign-off basis |
| 2.1 Features to be tested | The same items as 1.1, from the user's point of view |
| 2.2 Item pass or fail criteria | Alpha, expected versus actual. Beta, Likert scale. System test, Defect Detection Rate and Software Maturity Index |
| Test cases | One table per case, scenarios inside. Steps, data, expected result, actual result, status, post-condition, dependencies. Minimum one per main function in SE1 |
| 2.3 Test deliverables | All tables of test cases, plus the SE2 additions |
| RTM | Mentioned in the SE1 STP. Built in SE2. Monitored by the PM and BA |

**The testing story, as taught.**

| Phase | Who | When | Object |
|---|---|---|---|
| Alpha, unit and integration | QAs | Pre-deployment, locally hosted | The code, per module and across modules |
| Beta | End users | Post-deployment, live, minimum two weeks | The experience, through Likert-scale questionnaires |
| System test | QA and team | Last | Regression, then the DRE and SMI formulas |
| Maintenance | Team | SE2 weeks 15 to 17 | That fixes introduce no new defects |

**The regression loop.** Beta finds an error, QA hands it to the developer, the developer recodes, QA retests.

**Where it is now.** The lesson is in `00-Lessons/Lesson_STP.md`. The document work area is `05-STP/`. Nothing of the document itself is written yet.

---

## Stage 9. What SE2 brings, from the manual

**The manual's timetable for SE2.** Week 1, presentation of the accepted project documents and coding starts. Weeks 2 to 5, coding and testing. Week 6, finalize the SDD and the Software Test Document. Week 7, the project defense, which is the prelim. Week 8, revisions. Week 9, deployment, installation and training. Weeks 10 to 14, deployment to end users, with User Acceptance Testing in weeks 13 and 14. Weeks 15 to 17, maintenance and the final deliverables.

**The deployment pipeline, once the Project Deployment Form is signed.** Installation and training, 3 to 4 days. Deployment and use, 2 to 3 weeks. User acceptance testing, 1 to 2 weeks. Maintenance, 1 to 2 weeks.

**One hard constraint.** At the project defense the prototype is locally hosted only. The system goes online only after the signed Project Deployment Form, verified by the adviser.

**The final deliverables, Appendix F.** Signed sign-off sheet. Accomplished UAT checklist. Sample output reports and screenshots. UAT survey results from beta. Photo proof of the signing. The Function Point, SMI, and DRE computations. The manuals. One full PDF of everything. The source code ZIP.

**The loop closes there.** The sign-off makes the project done, the client becomes the owner, and the team keeps recognition as the original developers.

---

## Stage 8. Version control, which is now

**What happened.** A Git repository was added and pushed to GitHub as a private repo.

**Why.** To keep a dated record of every change, even though most of the work is documents rather than code.

**Where.** https://github.com/rianne-nd/SE_Project

**Two histories.** The git log is line by line. `CHANGELOG.md` at the root is the narrative.

---

## Stage 9. The Manage Login redraw and the login swimlanes, November 17, 2026

**What happened.** The group redrew Manage Login as two per-actor activity diagrams and approved them. They replaced the generated R-5.1 canvas as R-5.1a, Authenticate Access for the Customer, and R-5.1b, Authenticate Access for the Owner and Staff. The canvas set is now twelve. The SRS use case, the R-5 blueprint, the generated indexes, and the submittable document with its DOCX and PDF were regenerated. Two Authenticate Access swimlanes were generated for the SDD from the approved canvases.

**Why.** The whole group reviewed the login flow and added a 2FA code at every login and a cooldown after three failed attempts. The drawn diagrams are clearer than the generated canvas and carry the failed-attempt counter the old canvas lacked.

**Where it is now.** The approved PNGs are in `02-Diagrams/SRS/svg/`, the written flows are in `03-SRS/R5-Steps-For-Aurora.md` sections R-5.1a and R-5.1b, and the swimlanes are in `02-Diagrams/SDD/`. The old generated canvas is in `02-Diagrams/SRS/archive/`. On November 18, 2026 the diagram set was split into the SRS and SDD folders, each with mermaid, svg, and drawio subfolders.

---

## Stage 10. The structure and transcription sync, November 18, 2026

**What happened.** The three authoritative transcriptions of the submitted board, fishbone, and use case images moved beside their subjects, the four submitted board slides were copied into `Validation-Board/` under board names, and the duplicate deck, question, workbook, and script files were removed. SRS section 8.1 now records that the submitted board slides display Experiments 1 to 5 while the delivered deck presents the twelve working experiments, verified against deck slide 15.

**Why.** The recovered figures had become the authoritative record of what was submitted, and the folder layout had drifted from the index. One home per artefact keeps the traceability walk honest.

**Where it is now.** The board transcription and slides are in `Validation-Board/`, the fishbone and use case transcriptions are in `02-Diagrams/`, the canonical figures stay in `03-SRS/BA-Working/figures/`, and `PROJECT-INDEX.md` maps all of it.

---

## The one-line summary

**Interview, then Validation Board, then recording and feedback, then the finalized board and fishbone, then SRS, then SDD, then STP, then the proposal defense. SE2 is coding, testing, deployment, maintenance, and the sign-off.**

Right now: the R-5 figures are being drawn, with the Authenticate Access pair approved and its two swimlanes generated, and the STP is the next document to write. `PROJECT-CHECKLIST.md` tracks the remaining work item by item.
