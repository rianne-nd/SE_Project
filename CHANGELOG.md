# Changelog

**What this file is.** The document-level history of the project, newest first. Git holds the line-by-line record. This file holds the narrative, so a reader can see what changed and why without reading diffs.

**Convention.** One entry per working session. Each names what changed, which files, and the reason. The detailed SRS history lives in `03-SRS/CHANGELOG.md`.

---

## 2026-11-16, the detailed use case diagrams approved

### The approved model

- Six main functions: **Authenticate Access**, Manage Services, Manage Booking, Manage Inquiries, Manage Account, and Manage Logs. Login is now a **subfunction** of Authenticate Access.
- Approved as three per-actor diagrams, Customer, Owner, and Staff, all in `02-Diagrams`.
- The Use Case Diagram was updated as `Grp4_UseCase-[UPDATED] 2.0 Use-Case.drawio.png`.

### The team decisions

- The main-function count is six. The max-5 note in the class notes belongs to Activity Diagrams, and Login and registration are combined under Authenticate Access, so no seventh function is added.
- Forgot Password is the standard term. The Customer PNG still reads Reset Password and needs a re-export.
- Authenticate User is renamed **Verify Email**, arrows unchanged.
- A Customer creates a Booking Request and Staff confirm it into a Booking. The Activity and Sequence diagrams must show Pending before Confirmed.
- Deleting an account removes the user and the personal data, keeps the logs, and anonymizes them, so a row reads User #123.

### Rebuilt

- `build_d21.py` now emits **four pages, Combined, Customer, Owner, and Staff**, into one `.drawio`, with one `.svg` preview per page.
- The superseded single-page D2.1 and the four-page proposal were retired.
- The Combined page carries 40 bubbles, 11 includes, 23 extends, and 16 associations.

### Documentation

- `02-Diagrams/README.md`, `PROJECT-INDEX.md`, `PROJECT-MEMORY.md`, `PROJECT-CHECKLIST.md`, `HANDOFF-TO-NEXT-HARNESS.md`, `DECISIONS-NEEDED.md`, `03-SRS/AGENTS.md`, `03-SRS/CHANGELOG.md`, `02-Diagrams/Blueprint-SDD-Diagrams.md`, `04-SDD/README.md`, and `05-STP/README.md` updated.
- **`03-SRS/SRS.md` and its generated indexes are unchanged.** The approval unblocks the SRS revision.

---

## 2026-11-15, the D2.1 nesting rework and the proposal

### The nesting rule

- A main function now **includes a View first**. The other subfunctions **extend that View**, not the main function.
- A subfunction may carry its own subfunctions, so the diagram runs several levels deep.
- Login is the deepest at four levels. Login includes Authenticate User, which includes Enter Email and Enter Password, which include Validate Credentials, which is extended by Redirect to Dashboard and Show Error Message.

### Rebuilt

- `02-Diagrams/tools/build_d21.py` now builds the nested model from one spec.
- D2.1 is now 42 bubbles, 13 includes, 23 extends, and 16 associations.
- The earlier flat version connected every subfunction straight to the main function. That is replaced.

### The proposal

- New `02-Diagrams/drawio/D2.1-DetailedUseCase-Proposal.drawio`. Four pages, an expanded combined model and one page each for Customer, Owner, and Staff.
- The per-actor pages match the per-actor scratch diagrams and drop the subfunctions the actor cannot reach.
- The proposal is a suggestion only. It is not approved.

---

## 2026-11-15, the use case model change and the detailed use case diagram

### The model

- The team adopted a new use case model. Actors are **Customer**, **Owner**, and **Staff**. `Admin` is retired. This restores the three user classes already in `03-SRS/SRS.md` section 2.2 and reverses Decision 1, the temporary Admin merge.
- Six main functions: Login, Manage Services, Manage Booking, Manage Inquiries, Manage Account, and Manage Logs.
- **Manage Payments leaves the use case model**, following the updated diagram. Its five requirements and two activity canvases stay in the SRS and are recorded as an open decision.
- **Register Account** is added for the Customer. The SRS has no requirement for it, so it is recorded as an open decision.
- Six main functions exceeds the weekly-notes cap of five including Login. The team accepted the deviation and it is recorded as an open item.

### Diagram built

- `02-Diagrams/tools/build_d21.py` generates the SDD figure **D2.1**, the one combined detailed use case diagram.
- Outputs: `02-Diagrams/drawio/D2.1-DetailedUseCaseDiagram.drawio`, `02-Diagrams/svg/D2.1-DetailedUseCaseDiagram.svg`, and the transcription `02-Diagrams/D2.1-DetailedUseCaseDiagram.md`.
- 36 bubbles, 16 associations, 10 includes, 20 extends. Zero overlaps. The builder self-checks overlaps and counts on every run.
- Style is the plain drawio default from the class example. White fill, black outline, black text.
- The diagram is a **draft pending approval**. The SRS figures are not redrawn.

### The strict diagram order

The diagrams depend on one another, so the order is enforced.

1. Use case diagram, the foundation.
2. Detailed use case, which can only be finalized from the use case diagram.
3. Activity diagrams, split into two deadlines, started only after the detailed use case.
4. Swimlane diagrams, which require the finished activity diagrams.

### Documentation

- `README.md`, `PROJECT-CHECKLIST.md`, `PROJECT-INDEX.md`, `PROJECT-MEMORY.md`, `HANDOFF-TO-NEXT-HARNESS.md`, `DECISIONS-NEEDED.md`, `02-Diagrams/README.md`, `02-Diagrams/Blueprint-SDD-Diagrams.md`, `04-SDD/README.md`, and `03-SRS/AGENTS.md` were updated to record the new model and its pending status.
- **`03-SRS/SRS.md`, the generated indexes, and the SRS figures are deliberately unchanged.** They wait on approval of the detailed use case.
- The repository is pushed. Commit history is current on `origin/main`.

---

## 2026-11-15, version control and diagram consolidation

### Repository

- Added a Git repository for `https://github.com/rianne-nd/SE_Project`.
- Initial commit made locally, 159 files, about 37 MB.
- **Push pending your GitHub sign-in.** No credential helper is configured on this machine. The one-time steps are in `GIT-SETUP.md`.
- Added `.gitignore`, excluding `_old-superseded/`, `__pycache__`, and OS files.
- The repository is private. It contains the client's real business name in the interview transcript, the delivered presentation, and the fishbone images. Do not make it public without scrubbing those first.

### Diagrams

- `02-Diagrams/MERMAID-DIAGRAMS.md` added. All eleven diagrams in one file, as Mermaid, with an index and every precondition and postcondition.
- `02-Diagrams/mermaid/mmd/` added. Raw `.mmd` source for each diagram.
- Every file in `02-Diagrams/mermaid/` gained a connector table, one row per arrow with its guard.

### Documentation

- `README.md` gained a Diagrams section.
- `PROJECT-INDEX.md` lists the Mermaid paths.
- `03-SRS/CHANGELOG.md` gained entries five and six.

---

## 2026-11-14, SRS figures generated

### What was built

- Figure R-3, the use case diagram, and all ten R-5 activity canvases, generated as `.drawio` with an SVG preview each.
- Generators in `02-Diagrams/tools/`. `build_r5.py` reads the Mermaid in `R5-Steps-For-Aurora.md`.
- Colour scheme confirmed by the team. Pale yellow fill, red outline, black text, black start and end states.
- Every decision drawn as a rhombus. All 29 of them. An earlier build drew them as pills because a cleanup pass overwrote the parsed shape.
- Connector routing rebuilt to match the team's own drawio style: orthogonal, open arrowheads, loop-backs entering the target from the right. Shared-segment overlaps went from 34 to 4.

### Why it matters

The canvas and the specification cannot drift apart. If a flow changes, edit the Mermaid and rerun the generator.

---

## 2026-11-14, actor decision

**The team decided the owner and the staff remain one back-office actor, named Admin, for now.** The split returns in a later phase.

This closed three open items at once. The one-role-or-two decision, the capacity toggle conflict with the permission matrix, and the use case that owned the staff slot lookup.

The client's restriction survives as an **account level permission flag**, not a separate actor. Only an owner level Admin account manages the catalog and sees payment records.

---

## 2026-11-14, SRS written

`03-SRS/SRS.md`, version 1.0. Nine sections, 45 functional requirements across eight modules, 30 non-functional requirements, 10 use case descriptions, 17 data entities, full traceability, and a validation section.

**The governing rule.** Problem, then assumption, then experiment, then result, then requirement. A requirement whose experiment pivoted does not exist. Four were excluded for that reason, each recorded with its result.

Companion documents added: `SRS-Reasoning-and-Guide.md`, `AGENTS.md`, `SOURCES.md`, `SRS-MAP.md`, `REQUIREMENTS-INDEX.md`, `TRACEABILITY-MAP.md`, `GLOSSARY.md`, and the two validation scripts.

---

## 2026-11-10, Validation Board and fishbone finalised

- The finalized left side added, with S4.1 changed to a red-dot indicator and A4.1 reworded.
- The right side rendered, twelve experiments, four pivots.
- The fishbone finalized, four branches, transcribed into `02-Diagrams/Fishbone-Final.md`.
- Folders prepared for diagrams, SRS, and SDD.

---

## 2026-10-24, professor feedback

The board was reviewed. Corrections recorded in `Validation-Board/VB_ProfFeedback.md`.

- The Experiment 2 result reads 100 percent, not 50.
- A Learning must explain **why** the respondents answered that way, not repeat the word manual.
- A pivot at zero needs no solution.
- Every solution must state what is inside it.
- Two assumptions cannot share one solution.

---

## 2026-10, Validation Board and recording

- Thirteen problems across Owner, Staff, and Customer.
- Twelve experiments, four pivots, five perseveres, three pending.
- The 45 minute recording delivered.
- Deadline was October 26, 11:59 PM.

---

## Earlier, 2026-09 and 2026-10

- The client interview, transcribed and synthesized.
- Written follow-up questions answered.
- Two surveys sent and answered, six owner and staff responses, seven customer responses.
- The question scoring workbook built.
