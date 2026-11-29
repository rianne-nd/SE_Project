# SRS Changelog

**What this file is:** the dated history of the `03-SRS` area. It records changes to the canonical SRS, the R-5 blueprint, and the AI navigation layer.

**Rule:** add an entry whenever a requirement, use case, entity, diagram trace, count, or generated index changes.

---

## 2026-11-29, sixteenth entry. All twelve activity canvases redrawn, re-transcribed, and re-exported

- **The group redrew the full activity diagram set and approved it.** Twelve new transcriptions replaced the canvas files in `../02-Diagrams/SRS/mermaid/` under the house names, with new raw mmd files. The previous transcriptions, mmd files, PNG exports, and svg previews are archived in `../02-Diagrams/SRS/archive/`, the colliding names suffixed with their date.
- **Manage Account is now three canvases.** R-5.5a Customer, R-5.5b Owner, and R-5.5c Staff, splitting the earlier combined Owner and Staff canvas.
- **The batch and advisory canvas is retired.** The redrawn set contains no R-5.3c. Nine requirements traced to it, FR-UP-01 to FR-UP-04, FR-CX-01 to FR-CX-04, and FR-DB-03, currently have no canvas. Recorded in `SRS.md` section 8.1 for the team, not silently remapped.
- **The blueprint carries dated banners.** All twelve sections in `R5-Steps-For-Aurora.md` point at the new transcriptions as the approved flows. Rewriting the twelve flow narratives is an open item. The canvas table in section 2 reflects the new set.
- **The PNG exports were replaced** under the house names on November 29, 2026. The drawio re-exports and the svg previews are pending. `MERMAID-DIAGRAMS.md` was rebuilt with all twelve new blocks.
- Regenerated the four index files and `SRS-Document.md`. Validator: PASS.

---

## 2026-11-19, fifteenth entry. Five activity canvases redrawn and re-transcribed

- **The group redrew five activity diagrams and approved them.** R-5.1a and R-5.1b, Authenticate Access for the Customer and for Owner and Staff, R-5.3a and R-5.3b, Manage Booking for the Customer and for Owner and Staff, and R-5.5a, Manage Account for the Customer. Their Mermaid transcriptions replaced the generated versions in `../02-Diagrams/SRS/mermaid/` under the same names. The previous generated versions and their raw mmd files are archived in `../02-Diagrams/SRS/archive/`.
- **The blueprint sections were rewritten to the approved flows.** Each of the five sections in `R5-Steps-For-Aurora.md` now carries the redrawn Mermaid with the diagram's own precondition and postcondition, and names the transcription as the source. R-5.3a and R-5.3b carry notes where the redrawn transcription omits a printed postcondition node.
- **New in the flows.** The 2FA resend loop with its own cooldown, required by UC-01 extension 1d, and the password-rules check in both the registration and the recovery paths. Failed attempts are now logged on the staff and owner side, and unverified staff and owner addresses get an email verification subflow.
- **The generator is retired for the five redrawn canvases.** `build_mermaid_index.py` cannot parse their Mermaid forms, front-matter titles, dotted links, and labeled connector circles, and running it would overwrite the transcriptions. `MERMAID-DIAGRAMS.md` was hand-synced instead, and the raw mmd files were rewritten from the new blocks.
- **Pending.** The drawio and PNG re-exports for the five canvases. The remaining seven canvases are still in the approval process.

---

## 2026-11-18, fourteenth entry. The SRS figure paths follow the diagram split

- `02-Diagrams` was split into `SRS/` and `SDD/` figure sets, each with mermaid, svg, and drawio subfolders. The SRS exports, the fishbone set, the group-drawn use case and activity PNGs, and the retired R-5.1 canvas now live in `02-Diagrams/SRS/`.
- `SRS.md` companion documents and the section 1.4 reference name `../02-Diagrams/SRS/Fishbone-Final.md`, and section 5.1 names the current model inside `../02-Diagrams/SRS/svg/`.
- `SOURCES.md` diagram rows point at the new SRS paths. `R5-Steps-For-Aurora.md` and `Ed-R5-Activity-Diagram-Brief.md` name the moved login and baseline PNGs.
- `tools/build_srs_document.py` reads the canvas exports from `02-Diagrams/SRS/svg/` and the fishbone and use case images from their new homes. `SRS-Document.md` was regenerated with the updated image paths, and the four index files were rebuilt. Validator: PASS.

---

## 2026-11-18, thirteenth entry. The stale use case reference fixed, and the board versus deck experiment count recorded

- **`UseCase_Activity.png` removed.** The stale reference image was deleted from `../02-Diagrams`. Section 5.1 now says the older reference was removed and names the current model, `Grp4_UseCase-[UPDATED] 2.0 Use-Case.drawio.png`.
- **Section 8.1 records the board versus deck experiment count.** The submitted board slides display Experiments 1 to 5. The delivered deck presents the twelve working experiments, verified against deck slide 15 on November 18, 2026. The evidence chain in section 7.1 is unchanged. The header Basis row is left for the team to confirm.
- **`SOURCES.md` updated.** The precedence note names the distinction, the submitted-board transcription and the four board slides are added as primary sources, the removed deck-copy folder is marked removed, and the two diagram transcriptions are listed with their authority.
- **The three authoritative transcriptions moved into their subject folders.** `validation_board_current_state.md` to `../Validation-Board/`, the fishbone and use case transcriptions to `../02-Diagrams/`. The recovered figures stay in `BA-Working/figures/`, updated to the finalized high-resolution set.
- Regenerated the four index files and validated.

---
## 2026-11-17, twelfth entry. Manage Login redrawn and approved as R-5.1a and R-5.1b

- **The generated R-5.1 canvas is retired.** The group drew and approved two per-actor canvases, R-5.1a Authenticate Access, Customer, and R-5.1b Authenticate Access, Owner and Staff. The canvas set is twelve. The old generated files moved to `../02-Diagrams/archive/`.
- **UC-01 updated.** The main flow now carries the 2FA code step. Extensions record the failed-attempt increment, the three-attempt cooldown, and the resend requirement as 1d. A note records that the 2FA code and the cooldown are team additions with no numbered FR yet.
- **`R5-Steps-For-Aurora.md` section 4 rewritten** as the written flow record for both canvases, with Mermaid, pre and post conditions, and the trace to FR-AC-01 to FR-AC-04 and UC-01.
- **Generators updated.** `CANVAS_TRACE`, the canvas status map, the UC canvas map, the diagram ID list, and the document canvas table all name R-5.1a and R-5.1b. `build_srs_document.py` embeds the two approved PNGs at the head of Figure R-5.
- **Regenerated and validated.** The four index files, `SRS-Document.md`, the DOCX, and the PDF. Counts unchanged: FR 45, NFR 30, UC 10, entities 17.

---
## 2026-11-16, eleventh entry. The SRS revised to Owner and Staff, and R-5 rebuilt

- **Admin retired.** `SRS.md` section 2.2, the permission matrix, the use case flows, and the data dictionary now use **Owner** and **Staff**. The migration is `tools/revision_owner_staff.py`.
- **Six main functions.** Authenticate Access replaces Login as a function. Manage Payments is retired as a function and FR-PY-01 to FR-PY-05 trace to Manage Booking. Manage Account and Manage Logs are added.
- **Section 5.3** now lists eleven canvases for six functions.
- **R5-Steps-For-Aurora.md** rewritten with new Mermaid for all eleven canvases, rebuilt by `tools/revision_r5_blueprint.py`.
- `SRS-Document.md` embeds the real figures. `tools/md_to_docx.py` exports the DOCX and `tools/md_to_pdf.py` exports the PDF with reportlab.
- Counts unchanged: FR 45, NFR 30, UC 10, entities 17.

---

## 2026-11-16, tenth entry. The submittable SRS document assembled

- New `SRS-Document.md`, the submittable SRS, following the professor's template, sections 1 to 6, with every section filled.
- Table R-1 carries the 45 functional requirements. Table R-2 carries the 30 non-functional requirements. Both are read from `REQUIREMENTS-INDEX.md`.
- Generated by `tools/build_srs_document.py`. `SRS.md` remains the canonical hub.
- The BA's draft, the professor's template, and the corrections note live in `BA-Working/`. The originals are in `archive/`.
- Six figures were recovered from the base64 images inside the BA's markdown.
- Repaired two broken links in `SOURCES.md` that pointed at archived Validation Board files.
- **`SRS.md` itself is unchanged.**

---

## 2026-11-16, ninth entry. The detailed use case diagrams approved

- The team approved three per-actor detailed use case diagrams, Customer, Owner, and Staff.
- Six main functions led by **Authenticate Access**. **Login is a subfunction**, not a main function. The max-5 note belongs to Activity Diagrams.
- **Verify Email** replaces Authenticate User and Validate Credentials. **Forgot Password** is the standard term.
- **Update Booking** replaces Edit Booking and cascades to the Use Case Diagram.
- A Customer creates a Booking Request and Staff confirm it into a Booking, with Pending before Confirmed.
- Account deletion removes the user and the personal data, keeps the logs, and anonymizes them.
- `SRS.md` and the generated indexes are unchanged, but the SRS revision is now unblocked.

---

## 2026-11-15, eighth entry. The D2.1 nesting rework

- D2.1 was rebuilt so a main function includes a View first and the other subfunctions extend that View.
- Subfunctions may carry their own subfunctions. Login is four levels deep.
- D2.1 is now 42 bubbles, 13 includes, and 23 extends.
- A proposal was added at `02-Diagrams/drawio/D2.1-DetailedUseCase-Proposal.drawio`, four pages, a suggestion only.
- `SRS.md` and the generated indexes are unchanged.

---

## 2026-11-15, seventh entry. The use case model change, SRS revision pending

### What changed outside the SRS

- The team adopted a new use case model. Actors are **Customer, Owner, and Staff**, and `Admin` is retired.
- Six main functions: Login, Manage Services, Manage Booking, Manage Inquiries, Manage Account, and Manage Logs.
- Manage Payments leaves the use case model and Register Account is added for the Customer.
- The detailed use case diagram D2.1 is drafted at `02-Diagrams/drawio/D2.1-DetailedUseCaseDiagram.drawio`, with the transcription `02-Diagrams/D2.1-DetailedUseCaseDiagram.md`.

### SRS.md is deliberately unchanged

- The canonical SRS still describes five main functions with Customer and Admin. It waits on approval of the detailed use case.
- The generated files, `SRS-MAP.md`, `REQUIREMENTS-INDEX.md`, `TRACEABILITY-MAP.md`, and `GLOSSARY.md`, were **not regenerated**, because `SRS.md` did not change.
- `AGENTS.md` invariants 5 and 6 now mark the new model as pending rather than settled. The FR-SC-06 and FR-SC-05 gap rows are reopened by the actor split.

### Open items

Manage Payments drop, the six-function deviation from the class cap, Register Account, and the booking subfunction overlap. See `../DECISIONS-NEEDED.md`.

---

## 2026-11-15, sixth entry. All diagrams consolidated into one Mermaid file

### One file to read every diagram

`02-Diagrams/MERMAID-DIAGRAMS.md` now holds all eleven diagrams, R-3 plus the ten R-5 canvases, as Mermaid, with an index and every precondition and postcondition.

**Why.** The Mermaid already existed but was split across eleven files two folders deep. A reader could not find it. The single file is the entry point.

### Raw source added

`02-Diagrams/mermaid/mmd/` holds the same eleven as plain `.mmd`, for pasting into mermaid.live when Obsidian is not available.

### Connector tables

Every file in `02-Diagrams/mermaid/` now carries a table of every connector, with the guard on each arrow. That table is the statement of what a diagram should contain, independent of how it happens to be routed.

### Pointers added

`README.md` at the project root gained a Diagrams section. `PROJECT-INDEX.md` lists the same paths.

### Counts unchanged

FR 45, NFR 30, UC 10, entities 17. The validator prints PASS.

---

## 2026-11-14, fifth entry. Connector routing rebuilt to match the team's style

### The team sent their own drawio file, which settled the style

`Activitydiagram_Grp4 - 3ITE_Login.drawio` uses `edgeStyle=orthogonalEdgeStyle`, `rounded=0`, `orthogonalLoop=1`, `endArrow=open`, Helvetica 11. The generator had used `curved=1` with a filled arrowhead. Both now match.

### A correctness bug, not just a style bug

A reader looking at the Login canvas saw the recover-password loop appear to leave **Click the login button**. It does not. Only one arrow enters that node, from Enter password. Three arrows enter Enter email address or username, from Start, from the `no` guard of Recover the password, and from Save the password as a salted hash. The curve was misleading.

### Four routing defects found and fixed

| Defect | Effect | Fix |
|---|---|---|
| Breadth-first layering | A node could sit in the same row as its own parent, so joining arrows were treated as loop-backs | Longest-path layering, with back edges detected by DFS first |
| Same-row arrows misread as loop-backs | Long detours out to the margin and back | Same-row arrows get their own route below both shapes |
| All lanes clamped to one line | Every branch of a five-way decision ran along one horizontal | Row spacing raised from 130 to 176, lane step reduced, so lanes fit |
| Long drop down one column | The arrow ran along the spine, on top of other arrows | Such arrows step out to the side |

### Measured result

- 209 arrows in the source, 209 connectors in the output
- 29 decisions, 29 rhombuses
- Node overlaps: 0
- Shared-segment overlaps: **4** of 209 connectors, down from 34
- All 11 files parse as valid XML

**Four remain** and are accepted. They are forward arrows that happen to share one column. Fixing them risks worse paths elsewhere.

### Documentation

Every file in `mermaid/` now carries a **connector table**, one row per arrow with its guard. That table is the definitive statement of what each diagram should contain, independent of how the drawing is routed.

---

## 2026-11-14, fourth entry. Decision shapes and connector routing corrected

### Every yes or no branch is now a rhombus

**The defect.** The parser read the Mermaid brace shape as a decision, then a second pass overwrote every node kind with a label-only check that could only return start, end, bar, or action. The result was that **all 29 decisions were drawn as rounded rectangles**.

**The fix.** The second pass no longer discards the parsed shape. `detect_kind` now also treats a question label as a decision, so a decision survives even if the Mermaid used the wrong bracket.

**Verified.** 29 decisions across the ten canvases, 29 rhombus shapes in the output, zero question labels left as pills.

### Colour scheme, confirmed by the team

Shape fill `#FFFFC0`, outline `#FF0000`, text black, connectors red, start and end states black fill with a red outline, white canvas.

### Connectors no longer stack

Orthogonal routing produced shared vertical and horizontal segments. The count of connectors drawn on top of one another went from 77 to 0 by switching to curved connectors, which cannot stack. Crossings remain, which is normal in a flowchart.

### Related layout fixes

- A stretched fork bar could run through a shape in the same row. It is now clamped to avoid neighbours.
- Node overlaps: zero across all ten canvases.
- All 11 files parse as valid XML.

**Counts unchanged.** FR 45, NFR 30, UC 10, entities 17. The validator prints PASS.

---

## 2026-11-14, third entry. SRS figures generated

### Figure R-3 and all ten R-5 canvases now exist as editable files

**Generated.** `02-Diagrams/drawio/` holds 11 `.drawio` files. `02-Diagrams/svg/` holds the same 11 as SVG previews.

**How.** `02-Diagrams/tools/build_r5.py` parses the Mermaid already in `R5-Steps-For-Aurora.md` and lays out each canvas. `build_r3.py` builds the use case diagram. `build_diagrams.py` holds the shared drawing code. No external dependency, no network.

**Why generated rather than drawn.** The flows live in one place, the Mermaid in the R-5 blueprint. Generating from it means the diagram and the specification cannot drift apart.

**What is on each canvas.** Title, precondition, postcondition, every node, every edge, every guard label.

**What is not generated.** The PNG exports. draw.io has no offline exporter here. Open each `.drawio` and use File, Export as, PNG.

**Counts are unchanged.** FR 45, NFR 30, UC 10, entities 17. The validator prints PASS.

**Still open.** The SDD figures. The STP. The six open decisions.

---

## 2026-11-14, second entry. Actor decision applied

### The team decided the owner and staff are one actor, named Admin, for now

The decision reverses the earlier note in this changelog that retired Admin. It is deliberate and temporary. The owner and staff split returns in a later phase.

**Why Admin rather than a new name.** The original use case and swimlane diagrams already used Admin. Reusing it means the existing PNGs stay close to valid, and the redraw work is smaller.

**How the client's restriction survives.** The rule that only the owner manages the catalog, and the rule that payment records are restricted, move from the actor level to the **account level**. An Admin account carries an owner level or staff level flag, and FR-AC-04 is enforced on that flag. The diagrams show one actor. The permission check still uses two levels.

**What changed.**

| File | Change |
|---|---|
| `SRS.md` section 1.3 | Admin is the single back office actor. Owner and Staff are permission levels, not actors |
| `SRS.md` section 2.1 | Interface context row now names Admin |
| `SRS.md` section 2.2 | User classes table has Customer and Admin. The permission matrix has two columns. A note records that the owner only rules moved to the account level |
| `SRS.md` section 5.1 | The change list now says Admin stays one actor. The five function rows name Customer and Admin. The text diagram has two actors |
| `SRS.md` section 5.2 | All ten use case actor rows name Admin. UC-10 step 6 adds the slot lookup |
| `SRS.md` section 3 | FR-AC-03, FR-AC-04, FR-SC-05, and FR-SC-06 name Admin. NFR-PRIV-03, NFR-PERF-02, and NFR-USA-01 name Admin |
| `SRS.md` section 2.5 | AS-02 names Admin |
| `SRS.md` section 5.3 | Canvas titles say Admin side |
| `SRS.md` section 6.2 | `verified_by` and `assigned_to` name an Admin account |
| `SRS.md` section 8.1 | Two conflicts marked resolved, and a new row records the decision |
| `SRS.md` section 9 | Open decision 6 is closed. Six decisions remain |
| `R5-Steps-For-Aurora.md` | All ten canvas titles and actor cells name Admin. Staff Booking Records renamed Admin Booking Records |
| `02-Diagrams/Blueprint-SRS-Diagrams.md` | Figure R-3 has two actors. The five function table, canvas table, and checklist name Admin |
| `02-Diagrams/Blueprint-SDD-Diagrams.md` | Swimlanes use Admin. The Services swimlane merges the owner and staff lanes |
| `AGENTS.md` | Rule 5 reversed, gaps closed, do not do list updated |
| `DECISIONS-NEEDED.md` | Decision 1 recorded as decided. Decisions 2 and 3 marked resolved |

**Counts are unchanged.** FR 45, NFR 30, UC 10, entities 17. The validator prints PASS.

**Still open.** Decision 4 on S9.5. The notification channel. The S4.1 meaning. Experiments 5, 6, and 7. Peak volume. The real business name.

---

## 2026-11-14

### R-5 activity blueprint finished

- Reviewed the full R-5 blueprint against the five main functions in SRS section 5.1.
- Settled on ten canvases for five functions: R-5.1 Login, R-5.2a and R-5.2b Services, R-5.3a, R-5.3b, and R-5.3c Booking, R-5.4a and R-5.4b Inquiries, and R-5.5a and R-5.5b Payments.
- Added Manage Payments, which had no diagram even though it is a main function.
- Added R-5.3c for batch work and Coast Guard advisories.
- Restored the staff search and sort step and the incomplete-bookings tab in R-5.3b.
- Added the customer rating branch to R-5.4a.
- Added the staff slot lookup to R-5.2b.
- Added OTP resend and the failed-attempt log to R-5.1.
- Split the reject path from the propose-slot path in Booking.
- Added pax, price, payment methods, required-field checks, and saved details with the confirmation time to R-5.3a.
- Added audit entries before notifications in the affected canvases.
- Tightened the postconditions for Services, Booking batch, and Payments.
- Corrected the bar misuse in the Services menu. A menu of choices is a decision, not parallel work.
- Corrected actor names to Customer, Staff, and Owner. Retired Admin and Manage Login.
- Added review findings, requirement traces, per-canvas narratives, an assignment table, fixes for the two existing PNGs, and a checklist.

### SRS and project documents aligned

- Updated `SRS.md` section 5.3 to point at the ten-canvas blueprint.
- Rewrote `../02-Diagrams/Blueprint-SRS-Diagrams.md` as the current Figure R-3 and drawing-convention reference, with the ten-canvas map.
- Updated `README.md`, `Ed-R5-Activity-Diagram-Brief.md`, `SRS-Reasoning-and-Guide.md`, `../02-Diagrams/README.md`, `../PROJECT-CHECKLIST.md`, `../PROJECT-INDEX.md`, `../PROJECT-MEMORY.md`, `../PROJECT-TIMELINE.md`, and `../00-Lessons/Diagram-Rules-From-Weekly-Notes.md`.
- Removed stale R-5 references that described fewer canvases or the retired Admin role.

### AI navigation layer added

- Added `AGENTS.md`, the read order, invariants, gaps, and change protocol for an AI agent.
- Added `SOURCES.md`, the source hierarchy, section-to-source map, and unresolved source conflicts.
- Added `CHANGELOG.md`, this file.
- Added `tools/build_srs_index.py`, the generator for the derived indexes.
- Generated `SRS-MAP.md`, `REQUIREMENTS-INDEX.md`, `TRACEABILITY-MAP.md`, and `GLOSSARY.md` from `SRS.md`.
- Updated `README.md` to link the AI suite and state the canonical-source rule.

### Corrections

- Corrected the non-functional requirement count from 26 to 30 in `README.md` and the project status files. `SRS.md` section 4 contains 30 NFR.
- Fixed the generator so section 7.1 skips the table header and does not treat it as an evidence row.
- Fixed the FR to canvas map so FR-BK-05 traces to both R-5.3a and R-5.3b.
- Added FR-IQ-04 to the R-5.2a trace, matching the requirement trace in the blueprint.
- Changed use case line ranges in the generated map to use the real heading end instead of a fixed offset.
- Added a use case to canvas column and direct UC links to the generated map.
- Removed unnumbered headings from the generated subsection table.
- Corrected the generated open-decisions pointer.
- Changed the generated glossary to read all data enums from SRS section 6.2. The earlier hardcoded payment status list was wrong.
- Standardized the S9.5 wording across the timeline, memory, reasoning guide, STP notes, and generated intros. Three solutions are excluded. S9.5 is deferred, not deleted.

### Diagram and SDD consistency review

- Fixed the Owner association in `SRS.md` section 5.1 and the R-3 blueprint. Owner is not associated with Manage Inquiries.
- Added the third redraw change for the existing use case PNG, removing the subfunction side notes.
- Corrected the email dependency count. Six requirements depend on the notification channel, and five name email explicitly.
- Mapped FR-UP-06 to UC-03 in `SRS.md` section 7.4, closing the last FR-to-use-case gap.
- Recorded the FR-SC-05 and UC-10 actor conflict in `SRS.md` section 8.1, `AGENTS.md`, `SOURCES.md`, and the generated trace map.
- Replaced the stale four-swimlane SDD blueprint with five swimlanes and one combined five-function detailed use case.
- Removed Register Account from the detailed use case, because the SRS has no registration requirement.
- Fixed the Manage Inquiries swimlane so the FAQ display precedes the read step, the FAQ choice is a diamond, and the dead-end path is removed.
- Updated the SDD README, diagram README, project index, checklist, timeline, memory, AGENTS, SOURCES, and reasoning guide for the five-function SDD status.
- Changed the generated canvas trace note from Drawn to Mapped and added a canvas status table.
- Added FR-IQ-04 to the R-5.2a requirement list in `R5-Steps-For-Aurora.md` section 2, so the summary matches the canvas trace.
- Moved FR-IQ-04 to the Manage Services row in `SRS.md` section 5.1, because UC-02 and R-5.2a carry it as a catalog presentation requirement.
- Moved FR-SC-03 to the Manage Booking row in `SRS.md` section 5.1, because UC-03 and R-5.3a carry it as the booking sequence.
- Listed FR-SC-07 in both the Manage Services and Manage Booking rows, because the derived count is displayed in one and changed by the other.
- Corrected the SRS section 5.3 note to point to `R5-Steps-For-Aurora.md` section 11 for the four Booking additions.
- Extended the generated `SRS-MAP.md` to include the four unnumbered subsections, so the five-function table, the ASCII actor map, the SDD handover list, and the branch list are directly addressable.

### Decision brief

- Added `DECISIONS-NEEDED.md` with the four design-blocking decisions: Owner and Staff, the capacity toggle, the staff slot lookup, and S9.5.
- Updated the handoff to put the four decisions before the SRS figures and to add a decision-gate subsection.

### Transfer preparation

- Added `03-SRS/tools/validate_docs.py`, a reusable check for punctuation, links, Mermaid blocks, and counts.
- Added `HANDOFF-TO-NEXT-HARNESS.md` at the project root for the harness transfer.
- Updated `AGENTS.md` and `03-SRS/README.md` to list the validator.

### Validation

- Counts: 45 functional requirements, 30 non-functional requirements, 10 use cases, 17 entities, 5 main functions, 10 activity canvases.
- Functional priority split: 19 Must, 23 Should, 3 Could.
- Excluded or deferred: S5.1, S4.2, S13.2, and S9.5. S9.5 is deferred, not deleted.
- Pending experiments: 5, 6, and 7.
- Open decisions: 7.
- The ten Mermaid blocks in `R5-Steps-For-Aurora.md`, the five in `../02-Diagrams/Blueprint-SDD-Diagrams.md`, and the one in `../02-Diagrams/Blueprint-SRS-Diagrams.md` are bracket-balanced.
- The edited Markdown files contain no em dash, en dash, or semicolon.

---

## Baseline

The SRS reached version 1.0 before this changelog existed. The baseline has 9 sections, 45 functional requirements, 30 non-functional requirements, 10 use case descriptions, and 17 entities. The baseline date is not recorded in the files.

Older project notes said 26 non-functional requirements. That figure was stale. The canonical count is 30, and the generated indexes now read it directly from `SRS.md`.

---

## How to add an entry

1. Put the newest date first, in `YYYY-MM-DD` form.
2. Group the entry under a short heading.
3. Say what changed and which files were touched.
4. State any count change.
5. Note any validation performed.
6. Do not rewrite older entries. Add a correction entry if an earlier statement was wrong.
