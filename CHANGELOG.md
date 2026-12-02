# Changelog

**What this file is.** The document-level history of the project, newest first. Git holds the line-by-line record. This file holds the narrative, so a reader can see what changed and why without reading diffs.

**Convention.** One entry per working session. Each names what changed, which files, and the reason. The detailed SRS history lives in `03-SRS/CHANGELOG.md`.

---

## 2026-12-02, the unified ERD and SSD blueprint adopted and audited

- Two group files moved from the root into `04-SDD/`. `unified_erd_and_ssd_blueprint.md`, the proposed data design with 19 entities and the aligned SSD plan for Authenticate Access, Manage Account, and Manage Logs, and `ssd_group_blueprint_and_naming_guide.md`, the group-facing D2.3 naming guide extracted from it.
- New `02-Diagrams/SDD/mermaid/D3-ERD-Diagram.md`. The blueprint's ERD extracted as Figure D3, pending reconciliation.
- New `04-SDD/BLUEPRINT-HOLES-AND-RECONCILIATION.md`. The audit found eight divergences from the approved SRS section 6 data dictionary and two data holes. Provider tracking demoted to a text field, and the per-guest manifest rows have no home, which breaks NFR-PRIV-05. Six new entities are legitimately backed. A decision list for the team is included.
- Flagged at the root, not moved. `SPMP Group 4.md` and `.pdf` belong with the PM, and `SRS Document.md` and `.pdf` duplicate `03-SRS/SRS-Document.md`.

---

## 2026-12-02, activity diagram refinements and the R-5.5b owner canvas

- Seven canvas transcriptions refined by the group, R-5.2a, R-5.2b, R-5.3a, R-5.3b, R-5.4b, R-5.5a, and R-5.5c, and the redrawn R-5.5b Owner canvas adopted under the canonical name. Every canvas now carries its precondition and postcondition.
- R-5.3a now draws the hotel-direct deposit flow from the BA chat messages. Deposit required decision, approval email with the booking reference, separate deposit instructions email with the amount, the customer pays outside the system and shares proof, and staff verification.
- `R-5_Activity_Diagrams_Combined.md` was added as the combined view, and `MERMAID-DIAGRAMS.md` was synced for the changed canvases. `mmd/R-5.5b.mmd` was rewritten.
- A Manage Account customer Mermaid source was added under `02-Diagrams/SDD/mermaid/`.

---

## 2026-12-01, the requirements evidence audit

- New `03-SRS/REQUIREMENTS-EVIDENCE-AUDIT.md`. All 45 functional requirements classified by provenance with primary line anchors. 8 are board-tested with completed experiments, 28 are board-derived with experiments pending or absent, 2 are direct client statements, 6 are model-derived inferences, and 1, FR-IQ-04, is a context inference and the weakest evidence in the document.
- The audit restates the open evidence conflicts that touch requirements. Experiment 11 tested A8.4 on the board while the chain records A8.2, affecting FR-BK-05 and FR-BK-07. S4.1 exists in two versions, affecting FR-BK-08. The retired R-5.3c canvas leaves nine requirements without a canvas.
- The 30 NFRs are assessed as a group. They are team-chosen engineering constraints per the course rule, with client anchors named where they exist.

---

## 2026-12-01, the client fact register

- New `01-Interview/CLIENT-FACT-REGISTER.md`. Every established fact about the client and the business in one file, each row carrying the exact primary line that proves it, as a clickable link to the transcript, follow-up answers, or the board transcription. The synthesis is deliberately not cited as a source because it is itself derived.
- The audit caught four claims that exist only in the derived documents and could not be traced to a primary line. Excel as a tracking tool, phone calls to provider secretaries, the no-minimum-participants wording, and the revenue model wording. They are listed in the register's unverified section rather than stated as fact.
- New `01-Interview/BA-Chat-Client-Messages.md`. Three client statements relayed by the Business Analyst, kept verbatim. They name the hotel payment channel, the 50 percent deposit paid directly to the hotel's account, the confirmation handoff from hotel to business to guest, and full payment accepted on request. Secondary evidence, pending the team's SRS decision, recorded in SOURCES.md.

---

## 2026-11-29, the full activity diagram set replaced

- The group's redrawn set replaced all twelve canvas transcriptions and PNG exports under the house names, with the previous versions archived. Manage Account is now three canvases, R-5.5a Customer, R-5.5b Owner, and R-5.5c Staff, and the batch and advisory canvas R-5.3c is retired. Nine requirements traced to it have no canvas pending the team's decision, recorded in SRS section 8.1.
- The blueprint sections carry dated banners pointing at the new transcriptions; rewriting the twelve flow narratives is an open item. `MERMAID-DIAGRAMS.md` was rebuilt, and the raw mmd files rewritten.
- The drawio re-exports and svg preview refreshes are pending.

---

## 2026-11-22, the feature checklist appendix restored

- The working copy of `03-SRS/R5-FEATURE-CHECKLIST.md` had lost its appendix tail in an edit, ending mid-table at assumption A6.4. The Solutions table, the Experiments table, and the assumption rows A7.1 to A13.3 were restored from the committed version, keeping the status edits made since. Validator: PASS.
- `Validation-Board/ValidationBoard.md` was retitled to end its heading collision with `validation_board_current_state.md`, which shared the same title.

---

## 2026-11-19, the activity diagram redraw adopted for five canvases

- The group's redrawn R-5.1a, R-5.1b, R-5.3a, R-5.3b, and R-5.5a diagrams were transcribed into `02-Diagrams/SRS/mermaid/` under the same names, replacing the generated versions, which are archived with their raw mmd files.
- The five blueprint sections in `R5-Steps-For-Aurora.md` were rewritten to the approved flows. New in the flows: the 2FA resend loop with its cooldown, the password-rules check in registration and recovery, failed-attempt logging, and the email verification subflow for unverified staff and owner addresses. Two open checklist items are now drawn, the resend branch and the password-rules check.
- The generator is retired for the five. `MERMAID-DIAGRAMS.md` was hand-synced, and the raw mmd files were rewritten. The drawio and PNG re-exports are pending, and the remaining seven canvases are still in the approval process.

---

## 2026-11-18, the per-canvas feature checklist

- New `03-SRS/R5-FEATURE-CHECKLIST.md`. It groups the functional requirements by activity diagram. Each of the twelve canvases lists every FR the SRS traces to it, phrased as what the drawn PNG must show, with tick boxes and the Must, Should, or Could priority. It also lists the four requirements with no canvas by design, the two canvases that carry no numbered requirements yet, and the excluded and deferred solutions that may not be drawn.
- The mapping mirrors `TRACEABILITY-MAP.md` section 5, so the two stay consistent. `R5-Steps-For-Aurora.md` section 14 now points here for content, keeping that section as the drawing style check.
- Same evening, reworked into tables. Every row now carries its evidence chain in a Traces to column, spelled out as problem, assumption, solution, with the experiment result, copied from the Source column of the requirements index, so the trace map stays closed while drawing or checking a canvas.
- Later the same evening, the file gained a board reference appendix. The full wording of all thirteen problems, all thirty-five assumptions, every solution with its active, excluded, or deferred status, and the twelve working experiments now sit at the bottom of the checklist, so no second tab is needed.

---

## 2026-11-18, the diagram split into SRS and SDD folders

### What moved

- `02-Diagrams` now has one folder per document. `SRS/` holds the fishbone with its two transcriptions, the use case transcription, and the R-3 and R-5 canvases. `SDD/` holds D2.1 and the three SDD1 figures. Each has `mermaid/`, `svg/`, and `drawio/` subfolders.
- The three drawn SDD1 figures and the superseded Admin-era pair moved out of `04-SDD` into `02-Diagrams/SDD/`. `04-SDD` keeps the lessons guide, the course readings, and the AppendixC reference.
- The fishbone set, the group-drawn use case and activity PNGs, and the retired R-5.1 canvas moved into `02-Diagrams/SRS/`. The blueprints and the Mermaid index stay at the folder root.
- The generators were re-pointed. `build_diagrams.py`, `svg_to_png.py`, and `build_mermaid_index.py` write into `SRS/`, `build_d21.py` writes into `SDD/`, and `build_srs_document.py` reads the SRS exports from their new home. `build_mermaid_index.py` was rerun, which refreshed the per-canvas Mermaid files and the index in place.
- The stale `SRS/mermaid/README.md` table was rewritten for the current thirteen canvases.

### References updated

- `SRS.md`, `SOURCES.md`, `R5-Steps-For-Aurora.md`, `Ed-R5-Activity-Diagram-Brief.md`, the SRS document generator, `05-STP/README.md`, the board traceability checklist, the fishbone methods pointer, the root README, `PROJECT-INDEX.md`, `PROJECT-CHECKLIST.md`, `PROJECT-MEMORY.md`, the handoff, and the timeline all name the new folders.
- The four generated SRS index files and `SRS-Document.md` were regenerated and validated. Validator: PASS.

---

## 2026-11-18, the structure and transcription sync

### What moved

- The three authoritative transcriptions of the submitted images moved beside their subjects. `validation_board_current_state.md` to `Validation-Board/`, `fishbone_diagram_root_cause_analysis.md` and `use_case_diagram_system_functional_overview.md` to `02-Diagrams/`.
- The four submitted board slides were copied into `Validation-Board/` as `ValidationBoard_Final_Slide1.png` to `_Slide4.png`, byte-identical to the canonical `figure-2.png` to `figure-5.png` in `03-SRS/BA-Working/figures/`, which were updated to the finalized high-resolution set.
- Why the Validation Board folder held no copies of figure-2 to figure-5: the four images were recovered on November 16 from the base64 images inside the BA draft and kept as SRS working assets. With the transcription confirming them as the submitted board, they now also live in the board folder under board names.

### What was removed

- The `Group4-3ITE.pptx/` folder, three byte-identical deck copies.
- Root duplicates of `Operations_Question_Bank.md`, `Question_Critique_v1.md`, `Interview_Questions_Scoring_Matrix.xlsx`, `build_matrix.py`, and `build_matrix_v2.py`, each identical to the folder copy.
- The duplicate `Creating SDD diagrams.pdf` at the `04-SDD` root.
- The stale `02-Diagrams/UseCase_Activity.png` reference image, with its six references updated.

### What was recorded

- SRS section 8.1 and the board documents now distinguish the submitted board slides, which display Experiments 1 to 5, from the twelve-experiment working record that the delivered deck presented. Deck slide 15 was verified: four pivots, five perseveres, three pending.
- `Fishbone-Final.md` carries a supersession note pointing at the authoritative transcription and its three grouping corrections.
- `validate_docs.py` exempts the two verbatim image transcriptions from the deliverable-prose punctuation rule. Validator: PASS.

---

## 2026-11-18, the traceability audit and the manual checklist

### What was checked

- The full board to SRS to diagram chain was audited: problems, assumptions, and solutions on the board, the evidence chain in `TRACEABILITY-MAP.md` section 1, the use case and canvas maps, and the SDD figures. The chain is real and walkable, and the excluded solutions S5.1, S4.2, and S13.2 and the deferred S9.5 are correctly fenced off.
- **One conflict found.** The board records experiment 11 on P8 as testing A8.4. The SRS chain records A8.2 paired with S8.2. Recorded in `SRS.md` section 8.1 as an open conflict for the team, not silently changed.
- **One defect fixed.** `ValidationBoard-Transcription.md` was missing Staff solutions S8.1, S8.2, S9.1, S9.2, S9.3, S9.5, Customer solutions S10.1 and S11.2, and assumptions A7.2 and A10.1. All restored from `ValidationBoard_Final_LeftSide.md`, with a dated correction note. The transcription now mirrors the final left side.
- **One inconsistency recorded.** `ValidationBoard.md` claims the left side has S8.1 through S8.5. It has S8.1 and S8.2 only. Left for the team, noted in the checklist.

### New file

- **`Validation-Board/TRACEABILITY-CHECKLIST.md`**, the manual reference: the per-problem walk with tick boxes, the counters, the open items, and the step list for checking any feature back to its board problem.

---
## 2026-11-17, the SDD started. Lessons guide, the Login SSD, and the folder organized

### The lessons guide

- Every SDD lesson PDF in `04-SDD/` was extracted with `03-SRS/tools/pdf_extract.py` and distilled into **`04-SDD/SDD-LESSONS-GUIDE.md`**: the Appendix C template with its eight figures, the Module 6 detailed use case and swimlane rules, the Larman, Felici, and Eichberg sequence diagram rules with frames and operation contracts, and the ER and class diagram notation with the weekly-notes overrides. Future sessions read the guide, not the PDFs.

### The Login SSD

- **D2.3, the System Sequence Diagram, started.** `04-SDD/SDD1 Grp4 - 3ITE-SystemSequence-Login.drawio` with `.svg` and `.png`, generated from the approved R-5.1a and R-5.1b canvases and UC-01. One SSD for SE1, the Customer as the actor, `:System` and `:API` as black-box lifelines. `opt [no existing account]` registration, `alt [credentials valid]` with the 2FA check and the `opt [failed attempts >= 3]` cooldown, and `opt [forgot password]` recovery.

### The folder organization

- Class samples and the manual template moved to `04-SDD/reference/`. The superseded Admin-era detailed use case and Manage Booking swimlane moved to `04-SDD/archive/`. Every path reference across the docs was updated. Nothing was deleted.

---
## 2026-11-17, Manage Login redrawn by the group and approved, plus the two login swimlanes

### The decision

- The group redrew Manage Login as two per-actor activity diagrams and approved them. They replace the generated R-5.1 canvas as **R-5.1a Authenticate Access, Customer** and **R-5.1b Authenticate Access, Owner and Staff**. The canvas set is now **twelve**.
- The old generated R-5.1 canvas and its drawio, svg, png, and Mermaid files moved to `02-Diagrams/archive/`. Nothing was deleted.
- New behavior recorded in UC-01 and the blueprint: a 2FA code at every login, and a cooldown timer after three failed attempts. Neither has a numbered FR yet, the same situation as Manage Logs.

### The SRS

- `SRS.md` section 5.3 now lists R-5.1a and R-5.1b as approved and drawn. UC-01 gained the 2FA step, the cooldown extension, and the resend requirement as extension 1d.
- `R5-Steps-For-Aurora.md` section 4 was rewritten as the written flow record for both new canvases, with Mermaid, pre and post conditions, and traces.
- Regenerated: the four index files, `SRS-Document.md`, the DOCX, and the PDF, now with 15 images including the two approved PNGs.

### The swimlanes

- Two SDD swimlanes generated from the approved canvases, following the class sample style: `04-SDD/SDD1 Grp4 - 3ITE-Swimlane-Login-Customer.drawio` and `04-SDD/SDD1 Grp4 - 3ITE-Swimlane-Login-StaffOwner.drawio`, each with `.svg` and `.png`. Lanes are the actor, System, and API.

### Documentation

- `02-Diagrams/README.md`, `02-Diagrams/Blueprint-SRS-Diagrams.md`, `02-Diagrams/Blueprint-SDD-Diagrams.md`, `04-SDD/README.md`, `PROJECT-INDEX.md`, `PROJECT-CHECKLIST.md`, `PROJECT-MEMORY.md`, `PROJECT-TIMELINE.md`, `HANDOFF-TO-NEXT-HARNESS.md`, `README.md`, and `03-SRS/AGENTS.md` updated.

### Punch list for the next re-export

- Relabel Enter Email to Enter Email or Username, per FR-AC-01.
- Add the resend branch after a wrong or expired 2FA code, per UC-01 extension 1d.
- Add the password-rules check to the registration and recovery paths.
- Align the R-5.1b end node with its postcondition wording.
- Rename the two titles from Manage Login to Authenticate Access.

---
## 2026-11-16, the SRS revised to Owner and Staff, and the R-5 canvases rebuilt

### The SRS revision

- **Admin is retired.** \`SRS.md\` now uses **Owner** and **Staff** as separate actors in section 2.2, the permission matrix, the use case flows, and the data dictionary.
- **Six main functions.** Login and account creation are combined under **Authenticate Access**. **Manage Payments is retired as a function** and FR-PY-01 to FR-PY-05 now trace to Manage Booking. **Manage Account** and **Manage Logs** take their place.
- The permission matrix is now three columns, and the client's restriction is enforced at the actor level: only the Owner manages the catalog, the staff accounts, and the logs, and only the Owner sees payment records.
- The migration script is kept at \`03-SRS/tools/revision_owner_staff.py\` so every replacement is auditable.
- Counts are unchanged: FR 45, NFR 30, UC 10, entities 17.

### The R-5 activity canvases

- **Eleven canvases**, up from ten, so every main function has one. R-5.1 is now Authenticate Access. The retired Manage Payments pair is replaced by **Manage Account** and **Manage Logs**.
- The blueprint \`03-SRS/R5-Steps-For-Aurora.md\` was rewritten: new Mermaid, preconditions, postconditions, and requirement traces.
- Regenerated: 11 \`.drawio\`, 11 \`.svg\`, **11 \`.png\`**, the per-diagram Mermaid files, and \`MERMAID-DIAGRAMS.md\`.
- **The PNG exports now exist.** \`02-Diagrams/tools/svg_to_png.py\` rasterizes the generated SVGs, which the project could not do before.
- **R-3** was regenerated for six functions and three actors.

### The SRS document

- \`03-SRS/SRS-Document.md\` now embeds the real figures, R-1, R-2, R-3, and all eleven R-5 canvases.
- \`03-SRS/SRS-Document.docx\` is generated by \`tools/md_to_docx.py\`, with 14 images embedded.
- \`03-SRS/SRS-Document.pdf\` is generated by \`tools/md_to_pdf.py\` with reportlab, 14 images embedded.

### New tools

- \`revision_owner_staff.py\`, \`revision_r5_blueprint.py\`, \`build_mermaid_index.py\`, \`svg_to_png.py\`, and \`md_to_docx.py\`.

---

## 2026-11-16, the SRS document assembled and the Validation Board cleaned up

### The SRS document

- New `03-SRS/SRS-Document.md`, the submittable SRS, generated by `03-SRS/tools/build_srs_document.py`.
- It follows the professor's template, sections 1 to 6, and fills every one of them.
- Table R-1 carries the 45 functional requirements. Table R-2 carries the 30 non-functional requirements. Both are read from the generated requirements index, so they cannot drift from `SRS.md`.
- The client is anonymized to Client A throughout.
- `SRS.md` stays the canonical fact hub. The document is a re-presentation of it.

### The BA working files

- `03-SRS/BA-Working/` holds the cleaned draft, the professor's template, a corrections note, and the six figures recovered from her documents.
- `03-SRS/archive/` holds the original PDFs and the markdown files that carried embedded images.
- The corrections note records the real business name in her draft, the wrong figure numbering, the empty sections, and the content that still needs a team decision.

### The Validation Board

- `Validation-Board/ValidationBoard-Transcription.md` is the whole board as searchable markdown, all thirteen problems, twelve experiments, the results, and the learnings.
- The board images were renamed. `Group4-3ITE.png` became `ValidationBoard-Final-Board.png`. Three intermediate snapshots moved to `archive/`.
- The two board drafts and the mid-session canvas moved to `Validation-Board/archive/`.
- **No file was deleted.**

### New tools

- `pdf_extract.py`, `clean_md.py`, `md_extract_images.py`, and `build_srs_document.py`.

### Validation

- `validate_docs.py` prints PASS across 28 files, with 0 punctuation problems and 0 link problems.
- Two pre-existing broken links in `03-SRS/SOURCES.md` were repaired.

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
