# Handoff to the next AI harness

**What this file is.** A single entry point for another AI agent or harness to continue this project without rediscovering the state. Read it first, then follow the read order below.

**Project:** Client A Booking and Coordination System. Software Engineering 1, Group 4, 3-IT3. Client A is a family-run travel and tours business in Boracay. The client is anonymized everywhere.

**Canonical source:** `03-SRS/SRS.md`, version 1.0. If any derived file disagrees, `SRS.md` wins.

**Last prepared:** November 15, 2026. **Updated November 18, 2026:** the board and diagram assets were reorganized, the three authoritative transcriptions were placed beside their subjects, and SRS section 8.1 records the board versus deck experiment count. `PROJECT-INDEX.md` is the current map.

**Repository:** https://github.com/rianne-nd/SE_Project, **private**. **Pushed and current.** `origin/main` matches the local `main`. On this machine the bundled `niugit` cannot complete TLS, so use the standard Git for Windows at `C:/Program Files/Git/cmd/git.exe` for any push. Commit history plus `CHANGELOG.md` at the root.

---

## 1. Paste-ready transfer prompt

Copy this into the next harness.

```text
You are continuing the Client A Booking and Coordination System, an SE1 software engineering project. The working directory is the project root. Do not assume a git repository exists.

Start by reading, in this order:
1. HANDOFF-TO-NEXT-HARNESS.md
2. 03-SRS/AGENTS.md
3. 03-SRS/SRS-MAP.md
4. 03-SRS/SRS.md sections 1, 2, 3, 5, 7, 8, and 9
5. 03-SRS/TRACEABILITY-MAP.md sections 1, 2, 3, 6, 7, and 8
6. 03-SRS/R5-Steps-For-Aurora.md before any diagram work

Treat 03-SRS/SRS.md as canonical. Do not hand-edit SRS-MAP.md, REQUIREMENTS-INDEX.md, TRACEABILITY-MAP.md, or GLOSSARY.md. After any SRS edit, run:
    python 03-SRS/tools/build_srs_index.py
    python 03-SRS/tools/validate_docs.py

Current baseline in the SRS: FR 45, NFR 30, UC 10, entities 17, 5 main functions, 10 activity canvases. The validator must print Result: PASS.

**Scope change, November 15, 2026, pending SRS revision.** The team adopted a new use case model. Actors are **Customer, Owner, and Staff**, and Admin is retired. The six main functions are Login, Manage Services, Manage Booking, Manage Inquiries, Manage Account, and Manage Logs. Manage Payments leaves the use case model and Register Account is added for the Customer. The SDD detailed use case D2.1 is drafted for approval. **SRS.md, its generated indexes, and the SRS figures are deliberately unchanged** and still describe the earlier model.

Preserve these rules:
- Client A only. Never restore the real business name or personal names.
- No em dash, en dash, or semicolon in deliverable prose.
- The new actors are **Customer, Owner, and Staff**. Do not use Admin in new work. Do not use Manage Login. The function is Login.
- The new main functions are Authenticate Access, Manage Services, Manage Booking, Manage Inquiries, Manage Account, and Manage Logs. Login is a subfunction of Authenticate Access.
- **Naming, November 16, 2026.** Use Update Booking, not Edit Booking. Use Verify Email, not Authenticate User or Validate Credentials. Use Forgot Password across all three actors. A Customer creates a Booking Request and Staff confirm it into a Booking.
- Ten R-5 canvases: R-5.1, R-5.2a/b, R-5.3a/b/c, R-5.4a/b, R-5.5a/b.
- No evidence, no requirement. Do not invent a P, A, S, experiment, or result.
- S5.1, S4.2, and S13.2 are excluded. S9.5 is deferred, not deleted.

Order of work, strict, because each diagram depends on the one before it:
1. **Use case diagram.** The foundation. A revised version exists as a PNG in 02-Diagrams. The SRS figure R-3 is not redrawn yet.
2. **Detailed use case.** D2.1 is drafted at 02-Diagrams/SDD/drawio/D2.1-DetailedUseCaseDiagram.drawio. It needs team approval before the SRS follows.
3. **Activity diagrams.** Start only after the detailed use case is approved. Two deadlines.
4. **Swimlane diagrams.** Require the finished activity diagrams.
5. Then D2.3, mockups, and the STP. D3, Table 3, and D4 can run in parallel because they depend on the entities, not the figures.
6. Validate the SRS with python 03-SRS/tools/validate_docs.py.

See section 7 of the handoff for the full task list, section 8 for the unresolved gaps, and section 9 for the rules that fail silently.
```

---

## 2. Project in one screen

| Field | Detail |
|---|---|
| Client | Client A, a family-run travel and tours business in Boracay |
| Course | Software Engineering 1, 3-IT3, Group 4 |
| Current phase | Design. The SRS is written, version 1.0. SRS and SDD figures are in progress. The STP is not started |
| Canonical document | `03-SRS/SRS.md` |
| Main functions | Current model: Authenticate Access, Manage Services, Manage Booking, Manage Inquiries, Manage Account, Manage Logs. The SRS still lists Manage Payments |
| Functional requirements | 45 across 8 modules |
| Non-functional requirements | 30 |
| Use case descriptions | 10 |
| Data entities | 17 |
| R-5 canvases | 10 for 5 functions |
| Open decisions | 7 in the SRS, plus the scope-change items in DECISIONS-NEEDED.md |
| Git | Pushed. origin/main matches local main |

**The three deliverables in progress.**

1. **SRS figures.** Figure R-3, the main use case diagram, and Figure R-5, ten activity canvases.
2. **SDD figures.** D2.1 detailed use case, D2.2 swimlanes, D2.3 system sequence diagram, D3 E-R diagram, Table 3 data dictionary, D4 class diagram, and 5.2 screen mockups.
3. **STP.** The fourth and last SE1 document. The manual template is Appendix D.

---

## 3. Source hierarchy

Read in this order when sources disagree.

| Rank | Source | Role |
|---|---|---|
| 1 | `03-SRS/SRS.md` | Canonical requirements, models, data, validation, open decisions |
| 2 | `03-SRS/R5-Steps-For-Aurora.md` | Authoritative R-5 flow blueprint. Ten canvases, Mermaid source, pre and post conditions, requirement traces |
| 3 | `03-SRS/SRS-Reasoning-and-Guide.md` | Rationale, decisions, defense answers |
| 4 | `03-SRS/AGENTS.md` | Operating rules and known gaps |
| 5 | `03-SRS/SOURCES.md` | Where each input came from and which files are superseded |
| 6 | `03-SRS/CHANGELOG.md` | What changed and when |
| 7 | `03-SRS/SRS-MAP.md`, `REQUIREMENTS-INDEX.md`, `TRACEABILITY-MAP.md`, `GLOSSARY.md` | Generated views of `SRS.md`. Never hand-edited |
| 8 | `02-Diagrams/Blueprint-SRS-Diagrams.md` | Figure R-3 blueprint and drawing convention |
| 9 | `02-Diagrams/Blueprint-SDD-Diagrams.md` | Five swimlanes and one combined detailed use case |
| 10 | `03-SRS/Ed-R5-Activity-Diagram-Brief.md` | Original R-5 brief. Symbol and narrative rules only. The flows are superseded |

---

## 4. Current state

### 4.1 SRS

The SRS is complete as a text document. It has nine sections, 45 functional requirements, 30 non-functional requirements, 10 use case descriptions, 17 entities, a full evidence chain, a validation section, and seven open decisions.

**Counts and priorities.**

| Item | Count |
|---|---|
| Functional requirements | 45 |
| Must | 19 |
| Should | 23 |
| Could | 3 |
| Non-functional requirements | 30 |
| Use cases | 10 |
| Entities | 17 |
| Main functions | 6 |
| Activity canvases | 12 |

**The main functions and their actors. Current as of the November 16 revision, with the Manage Login split applied on November 17.**

The team adopted a new model on November 15, 2026. Actors are Customer, Owner, and Staff, and Admin is retired. Six main functions replace the earlier five. `03-SRS/SRS.md` is deliberately unchanged.

| Function | Actors |
|---|---|
| Authenticate Access | Customer, Owner, Staff |
| Manage Services | Customer, Owner, Staff |
| Manage Booking | Customer, Owner, Staff |
| Manage Inquiries | Customer, Owner, Staff |
| Manage Account | Customer, Owner, Staff |
| Manage Logs | Owner |

The earlier SRS model, still in `03-SRS/SRS.md` until approval.

| Function | Actors |
|---|---|
| Login | Customer, Admin |
| Manage Services | Customer, Admin |
| Manage Booking | Customer, Admin |
| Manage Inquiries | Customer, Admin |
| Manage Payments | Customer, Admin |

### 4.2 R-5 activity canvases

**All ten are generated.** Each has an editable `.drawio` in `02-Diagrams/SRS/drawio/` and an SVG preview in `02-Diagrams/SRS/svg/`. Title, precondition, and postcondition are on the canvas. Nodes and edges come from the Mermaid in `R5-Steps-For-Aurora.md`.

**Still missing.** The PNG exports. draw.io has no offline exporter here. Open each `.drawio`, export a PNG, save it beside the source.

| Canvas | Function | Status |
|---|---|---|
| R-5.1a | Authenticate Access, Customer | Approved and drawn, November 17, 2026 |
| R-5.1b | Authenticate Access, Owner and Staff | Approved and drawn, November 17, 2026 |
| R-5.2a | Manage Services, customer side | `.drawio` and `.svg` generated |
| R-5.2b | Manage Services, admin side | `.drawio` and `.svg` generated |
| R-5.3a | Manage Booking, customer side | `.drawio` and `.svg` generated |
| R-5.3b | Manage Booking, admin side | `.drawio` and `.svg` generated |
| R-5.3c | Manage Booking, batch and advisory | `.drawio` and `.svg` generated |
| R-5.4a | Manage Inquiries, customer side | `.drawio` and `.svg` generated |
| R-5.4b | Manage Inquiries, admin side | `.drawio` and `.svg` generated |
| R-5.5a | Manage Payments, customer side | `.drawio` and `.svg` generated |
| R-5.5b | Manage Payments, admin side | `.drawio` and `.svg` generated |

**Figure R-3** is also generated, at `02-Diagrams/SRS/drawio/R-3-UseCaseDiagram.drawio`. Two actors, Customer and Admin, five main functions, no subfunctions, no include or extend arrows. **This still matches `03-SRS/SRS.md` and is unchanged.**

**A revised use case diagram exists separately**, uploaded November 15, 2026 as `02-Diagrams/SRS/svg/Grp4_UseCase-[UPDATED] Use-Case.drawio.png`. It shows the new three actors and six functions. `R-3` is not regenerated from it yet, pending approval of the detailed use case.

**Regenerate after any Mermaid edit.**

```powershell
python 02-Diagrams/tools/build_r5.py
python 02-Diagrams/tools/build_r3.py
```

### 4.3 SDD

| Figure | State |
|---|---|
| D2.1 Detailed use case | Partly exists. Manage Services only, one of five functions. Uses Admin, which is still correct |
| D2.2 Swimlane | One of five exists. Manage Booking only, uses Admin, which is still correct. The title says Manage Bookings and needs fixing |
| D2.3 System sequence diagram | Missing |
| D2.4.x Subsystem sequence diagrams | SE2 only per the manual |
| D3 E-R diagram | Missing |
| Table 3 Data dictionary | Started in SRS section 6.2 |
| D4 Class diagram | Missing |
| 5.2 Screen mockups | Missing. Not interactive in SE1 |

### 4.4 STP

Not started. The guidance is in `05-STP/README.md` and `00-Lessons/Lesson_STP.md`. The manual template is Appendix D. The class note said Appendix B, which is the SRS appendix, so confirm with the professor before the first draft.

---

## 5. What changed in the latest session

This section records the work that must not be undone.

### 5.0 November 17, 2026. Manage Login redrawn and approved, and the login swimlanes

- The group-drawn Manage Login activity diagrams were checked against FR-AC-01 to FR-AC-04 and UC-01 and approved. They replace the generated R-5.1 canvas as **R-5.1a Authenticate Access, Customer** and **R-5.1b Authenticate Access, Owner and Staff**. The canvas set is twelve.
- The old generated R-5.1 canvas and its drawio, svg, png, and Mermaid files moved to `02-Diagrams/archive/`. Nothing was deleted.
- UC-01 in `SRS.md` gained the 2FA code at every login and the three-attempt cooldown, plus the resend requirement kept as extension 1d. The R-5 blueprint section 4 was rewritten as the written flow record for both canvases.
- Regenerated: the four index files, `SRS-Document.md`, the DOCX, and the PDF, now 15 images.
- Two SDD swimlanes were generated from the approved canvases: `04-SDD/SDD1 Grp4 - 3ITE-Swimlane-Login-Customer.drawio` and `04-SDD/SDD1 Grp4 - 3ITE-Swimlane-Login-StaffOwner.drawio`, each with `.svg` and `.png`.
- A punch list for the next re-export sits in `PROJECT-CHECKLIST.md`: relabel Enter Email to Enter Email or Username, add the resend branch, add the password-rules check, align the R-5.1b end wording, and rename the Manage Login titles.
- The SDD was started. Every lesson PDF in `04-SDD/` was read and distilled into `04-SDD/SDD-LESSONS-GUIDE.md`, so future sessions read the guide, not the PDFs. The folder was organized, class samples and the manual template into `04-SDD/reference/`, superseded Admin-era outputs into `04-SDD/archive/`, with every path reference updated.
- The Login system sequence diagram was generated as `04-SDD/SDD1 Grp4 - 3ITE-SystemSequence-Login.drawio` with `.svg` and `.png`, following the Larman SSD rules from the guide, with opt and alt frames matching the approved R-5.1a and R-5.1b flows and UC-01.

### 5.1 SRS corrections

| Change | Why |
|---|---|
| Owner is not associated with Manage Inquiries in section 5.1 and the R-3 blueprint | The SRS actor map and the R-3 blueprint disagreed |
| Staff appears on Manage Services for browsing and slot lookup only | Section 2.2 keeps catalog changes owner-only |
| The third redraw change for the use case PNG removes subfunction side notes | The course rule keeps subfunctions off the SRS use case diagram |
| The email dependency count is six requirements, five of which name email explicitly | The earlier text said four |
| FR-UP-06 is mapped to UC-03 in section 7.4 | It was the last FR with no use case link |
| FR-SC-05 and UC-10 actor conflict is recorded in section 8.1 | FR-SC-05 gives Staff a slot lookup, but UC-10 names only the Owner |
| FR-IQ-04 moved to the Manage Services row in section 5.1 | UC-02 and R-5.2a carry it as a catalog presentation requirement |
| FR-SC-03 moved to the Manage Booking row in section 5.1 | UC-03 and R-5.3a carry it as the booking sequence |
| FR-SC-07 listed in both the Manage Services and Manage Booking rows | The derived count is displayed in one and changed by the other |
| Section 5.3 now points to `R5-Steps-For-Aurora.md` section 11 for the four Booking additions | The table row only said four additions, not what they are |

### 5.2 R-5 blueprint

- FR-IQ-04 was added to the R-5.2a requirement list in section 2, so the summary matches the canvas trace.

### 5.3 SDD blueprint

`02-Diagrams/Blueprint-SDD-Diagrams.md` was rewritten.

- Five swimlanes, one for each main function.
- One combined detailed use case covering all five functions.
- Register Account removed, because the SRS has no registration requirement.
- Owner removed from Manage Inquiries.
- The Manage Inquiries swimlane was corrected so the FAQ display precedes the read step, the FAQ choice is a diamond, and the dead-end path is gone.

### 5.4 Generated indexes

- Canvas status table added to `TRACEABILITY-MAP.md` section 5.
- Canvas trace notes changed from Drawn to Mapped.
- Known conflicts increased to five.
- Trace gaps updated. FR-UP-06 is no longer listed.
- `SRS-MAP.md` now includes the four unnumbered subsections: The five main functions, Diagram in text, What belongs in the SDD instead, and Branches inside the five functions that must not be dropped.
- The generator now has `EXTRA_SUBSECTIONS` for those four headings.

### 5.5 Documentation updates

Updated for the five-function SDD status.

- `02-Diagrams/README.md`
- `02-Diagrams/Blueprint-SRS-Diagrams.md`
- `04-SDD/README.md`
- `PROJECT-INDEX.md`
- `PROJECT-CHECKLIST.md`
- `PROJECT-TIMELINE.md`
- `PROJECT-MEMORY.md`
- `03-SRS/AGENTS.md`
- `03-SRS/SOURCES.md`
- `03-SRS/SRS-Reasoning-and-Guide.md`
- `03-SRS/Ed-R5-Activity-Diagram-Brief.md`
- `03-SRS/CHANGELOG.md`

### 5.6 Transfer tools

- `03-SRS/tools/validate_docs.py` added. It checks punctuation outside code, local links, Mermaid balance and guarded branches, and the counts.
- `03-SRS/AGENTS.md` and `03-SRS/README.md` now list the validator.
- This handoff file added at the project root.

---

## 6. File map

### Root

| File | What it is |
|---|---|
| `README.md` | Project entry point |
| `PROJECT-INDEX.md` | File inventory and current status |
| `PROJECT-CHECKLIST.md` | Master task list, phase by phase |
| `PROJECT-TIMELINE.md` | Stage history |
| `PROJECT-MEMORY.md` | Portable project context |
| `HANDOFF-TO-NEXT-HARNESS.md` | This file |

### 03-SRS

| File | What it is | Hand edit |
|---|---|---|
| `SRS.md` | Canonical specification | Yes |
| `R5-Steps-For-Aurora.md` | Authoritative R-5 flow blueprint | Yes |
| `SRS-Reasoning-and-Guide.md` | Rationale and defense answers | Yes |
| `AGENTS.md` | Operating guide | Yes |
| `SOURCES.md` | Source hierarchy and unresolved conflicts | Yes |
| `CHANGELOG.md` | Dated change history | Yes |
| `Ed-R5-Activity-Diagram-Brief.md` | Original R-5 brief. Flows superseded | Yes, with care |
| `README.md` | Human entry point | Yes |
| `SRS-MAP.md` | Generated section, use case, entity, and decision map | No |
| `REQUIREMENTS-INDEX.md` | Generated FR and NFR lookup | No |
| `TRACEABILITY-MAP.md` | Generated evidence chain, canvas map, conflicts, gaps | No |
| `GLOSSARY.md` | Generated terms, actors, ID scheme, status values | No |
| `tools/build_srs_index.py` | Generator for the four derived files | Yes |
| `tools/validate_docs.py` | Validator for punctuation, links, Mermaid, counts | Yes |

### 02-Diagrams

| File | What it is |
|---|---|
| `Blueprint-SRS-Diagrams.md` | Figure R-3 use case blueprint, drawing convention, ten-canvas map |
| `Blueprint-SDD-Diagrams.md` | Five swimlanes and one combined detailed use case |
| `SRS/` and `SDD/` | **The figure sets, split November 18, 2026.** SRS holds the fishbone, Figure R-3, and the R-5 canvases, SDD holds D2.1 and the SDD1 figures. Each has `mermaid/`, `svg/`, and `drawio/` |
| `SRS/Fishbone-Final.md` | Final fishbone transcription |
| `SRS/Fishbone-Diagram-Final-Full.png` | Final fishbone image. Still contains the real business name |
| `SRS/fishbone_diagram_root_cause_analysis.md` and `SRS/use_case_diagram_system_functional_overview.md` | The authoritative transcriptions of the submitted fishbone and use case images. The older `UseCase_Activity.png` reference was removed on November 18, 2026 |
| `SRS/svg/Activitydiagram_Grp4 - 3ITE-Login.drawio.png` | Existing Login activity PNG |
| `SRS/svg/Activitydiagram_Grp4 - 3ITE-Booking.drawio.png` | Existing Booking customer activity PNG |
| `README.md` | What belongs here and the figure status |

### 04-SDD

| File | What it is |
|---|---|
| `README.md` | Figure status and requirements |
| `reference/AppendixC_Software design document.pdf` | The manual template |
| `Readings for sequence diagram/Creating SDD diagrams.pdf` | Course reading. The duplicate copy at the folder root was removed on November 18, 2026 |
| `../02-Diagrams/SDD/` | **The SDD figures moved here on November 18, 2026.** The three drawn SDD1 figures in `drawio/` and `svg/`, D2.1, and the superseded Admin-era pair in `archive/` |
| `reference/SAMPLE_SDD diagrams-Page-1.drawio.png` | Reference sample, not the group's work |
| `reference/SAMPLE_SDD SwimLane diagrams-Page-1.drawio.png` | Reference sample, not the group's work |

### 05-STP

| File | What it is |
|---|---|
| `README.md` | STP structure, sources, and open items |

---

## 7. Remaining work, in priority order

**The order matters.** The four design-blocking decisions in section 8 come before the diagrams, because they change the actors and flows. D3, Table 3, and D4 can run in parallel because they depend on the entities, not the figures.

### 7.1 Settle the four design-blocking decisions

Before drawing anything, decide these four items with the team.

| Decision | Why it blocks the diagrams |
|---|---|
| Owner and Staff are one role or two | **Decided, one role named Admin.** See the changelog entry dated November 14, 2026 |
| FR-SC-06 versus section 2.2 | **Resolved.** Both belong to Admin now |
| FR-SC-05 and UC-10 actors | **Resolved.** UC-10 names Admin and includes the lookup at step 6 |
| S9.5 build or not | Changes the cancellation scope in R-5.3c, D2.1, and D2.2 |

Record the decision in `SRS.md` section 8.1 or section 9, then update the affected rows.

### 7.2 Redraw the three stale PNGs

**1. Figure R-3, the use case diagram.** The older `UseCase_Activity.png` reference was removed on November 18, 2026. See `PROJECT-CHECKLIST.md` section 2.2 for the current figure state.

A new `.drawio` and `.svg` exist at `02-Diagrams/drawio/R-3-UseCaseDiagram.drawio` and `02-Diagrams/svg/R-3-UseCaseDiagram.svg`. It shows Customer and Admin and all five main functions. The remaining work is to export a PNG and confirm it against this list:

- Customer and Admin.
- Five main functions: Login, Manage Services, Manage Booking, Manage Inquiries, Manage Payments.
- No subfunctions.
- No side notes.
- Owner is not associated with Manage Inquiries.
- Staff reaches Manage Services for browsing and slot lookup only.

Use `02-Diagrams/Blueprint-SRS-Diagrams.md` section 3.

**2. Login canvas. REPLACED by `R-5.1-Login.drawio`.** The generated canvas already carries the passcode resend loop and the failed-attempt log. Export a PNG from it and retire the old image. The original note follows for reference.

Add the passcode resend loop after a wrong or expired passcode. Add the failed-attempt log after the invalid credentials message. Use `03-SRS/R5-Steps-For-Aurora.md` section 4 and section 11.

**3. Booking customer canvas. REPLACED by `R-5.3a-ManageBookingCustomerSide.drawio`.** The generated canvas already carries pax, price and payment methods, the required-field check, and the acknowledgment with the estimated confirmation time. Export a PNG and retire the old image. The original note follows for reference.

Add four items:

- Number of guests after the contact number. FR-BK-01.
- Total price and payment methods before the confirm decision. FR-BK-02.
- Required-field check after submit. FR-BK-05.
- Saved details and estimated confirmation time in the acknowledgment. FR-UP-06 and FR-UP-08.

Keep the existing start, end, precondition, postcondition, decisions, fork, and join. Use `R5-Steps-For-Aurora.md` section 6.1 and section 11.

### 7.3 The eight missing R-5 canvases, GENERATED

All eight exist now as `.drawio` and `.svg`. **What remains is the PNG export and a visual check in draw.io.** The table below is kept as the map from canvas to blueprint section.

| Canvas | Section in the blueprint |
|---|---|
| R-5.2a Manage Services, customer side | 5.1 |
| R-5.2b Manage Services, admin side | 5.2 |
| R-5.3b Manage Booking, admin side | 6.2 |
| R-5.3c Manage Booking, batch and advisory | 6.3 |
| R-5.4a Manage Inquiries, customer side | 7.1 |
| R-5.4b Manage Inquiries, admin side | 7.2 |
| R-5.5a Manage Payments, customer side | 8.1 |
| R-5.5b Manage Payments, admin side | 8.2 |

**Style, already applied by the generator.** No swimlanes. Title at the top with the function and the side. Precondition above the start circle. Postcondition beside the end circle. Every action starts with a verb. A diamond for every choice, with one guard per branch. A bar only for work that runs at the same time, with a join bar to close it. **Colour scheme, confirmed by the team.** Shape fill `#FFFFC0` pale yellow, shape outline `#FF0000` red, text black, connectors red, start and end states black fill with a red outline. Connectors are curved so two lines never draw on top of each other.

### 7.4 SDD figures

**D2.1 Detailed use case. APPROVED, November 16, 2026.** The approved artifacts are three per-actor PNGs in `02-Diagrams/SDD/svg/`, Customer, Owner, and Staff. Built by `02-Diagrams/tools/build_d21.py` into `02-Diagrams/SDD/drawio/D2.1-DetailedUseCaseDiagram.drawio` as **four pages: Combined, Customer, Owner, and Staff**, with the transcription `02-Diagrams/SDD/mermaid/D2.1-DetailedUseCaseDiagram.md`. **A main function includes a View first, and the other subfunctions extend that View.** Owner reaches all six functions. Customer and Staff reach five, all but Manage Logs. The superseded single-page and proposal files were retired.

**The SRS document.** `03-SRS/SRS-Document.md` is the submittable SRS, sections 1 to 6, built by `03-SRS/tools/build_srs_document.py` from `SRS.md` as the fact hub. It is a first complete pass. It still needs the figure placeholders filled with the real figures, then a DOCX and PDF export.

**The BA working files.** `03-SRS/BA-Working/` holds the cleaned draft, the professor's template, `BA-Corrections-Note.md`, and six recovered figures. Her draft names the real client, mislabels the figures, and leaves sections 2.2 to 6 empty.

**The Validation Board.** `Validation-Board/ValidationBoard-Transcription.md` is the board as searchable markdown. Read it instead of the images. Superseded material is in `Validation-Board/archive/`.

**The SRS revision is done.** `SRS.md` uses **Owner** and **Staff**, and Admin is retired. There are six main functions, Authenticate Access replaces Login as a function, and Manage Payments is folded into Manage Booking. Run `python 03-SRS/tools/build_srs_index.py` after any further edit.

**The R-5 canvases are rebuilt.** Eleven canvases, six functions. Regenerate with `python 02-Diagrams/tools/build_r5.py`, then `python 02-Diagrams/tools/build_mermaid_index.py`, then `python 02-Diagrams/tools/svg_to_png.py` to refresh the PNG exports.

**The SRS document and its DOCX.** `03-SRS/SRS-Document.md` embeds the figures. Export with `python 03-SRS/tools/md_to_docx.py`. The PDF is generated by `python 03-SRS/tools/md_to_pdf.py`.

**D2.2 Swimlanes.** Five, one per main function. Use Customer, Admin, System, and API lanes as appropriate. Keep one Admin lane and do not split it yet. The existing Manage Booking swimlane needs the title fixed and the missing pax, price, required-field, and acknowledgment steps added. Use sections 2.1 to 2.5 of the SDD blueprint.

**D2.3 System sequence diagram.** One, actor to system. Include the System and API lanes. Use alt, loop, and opt frames. The reference is the swimlane.

**D3 E-R diagram.** Crow's foot notation. Show attributes. Underline the primary key. Use the 17 entities in SRS section 6.1 and the data dictionary in 6.2.

**Table 3 Data dictionary.** Extend the first cut in SRS section 6.2.

**D4 Class diagram.** One only. Three rows per class: name, attributes, methods. No Crow's Foot, no filled arrow, no hollow arrow for relationships.

**5.2 Screen mockups.** Balsamiq, Figma, or Canva. Not interactive in SE1.

### 7.5 STP

Follow `05-STP/README.md` and `00-Lessons/Lesson_STP.md`.

- Confirm the appendix reference. The manual says Appendix D.
- Test items come from the SRS and the SDD. The main functions are the top level. Under the November 15 model there are six, pending the SRS revision.
- Test approach, acceptance test plan, features to be tested, pass or fail criteria, test deliverables.
- Minimum one test case per main function in SE1.
- Keep the SE1 STP mainly narrative. Execution, results, and the RTM belong to SE2.

### 7.6 Cleanups

- Remove the real business name from the fishbone image and the delivered deck. Check the follow-up file too.
- Remove the fishbone working note that asks whether to remove a block.
- Fill in the Customer riskiest assumption on the Validation Board.
- Confirm or fix the A13.1 wording conflict in the final left side.
- Name the two parallel records for Experiment 2, as the professor asked.
- Assemble the final Validation Board canvas.
- Confirm whether Figure R-4 is required. No file defines it.

---

## 8. Known gaps and unresolved decisions

These are real. Do not silently fix them.

| Gap | Detail | Where |
|---|---|---|
| Catalog maintenance has no FR | Owner add, edit, and remove exist only in UC-10 and the section 2.2 matrix | `SRS.md` UC-10 |
| Staff inquiry reply has no FR | UC-09 step 5 says staff answer, but no FR-IQ states the reply | `SRS.md` UC-09 |
| FR-SC-06, closed | The capacity toggle now belongs to Admin, consistent with the catalog | Closed by the actor decision |
| FR-SC-05 maps to UC-10, but UC-10 names only the Owner | The staff slot lookup is in FR-SC-05 and R-5.2b, but the use case actor and flow do not include Staff | `SRS.md` section 8.1 and UC-10 |
| STP appendix is unresolved | Class notes say Appendix B. The manual says Appendix D | `05-STP/README.md` |
| S9.5 is deferred | Experiment 12 pivoted on a negatively phrased assumption. Do not build it or write a test case for it | `SRS.md` section 7.2 |

**Six open decisions.**

1. Notification channel, email, Messenger, or both. This is the largest open assumption, AS-01.
2. Whether S4.1 is the red-dot indicator or the structured-field entry.
3. Whether S9.5 is built. Recommendation, keep it deferred.
4. Whether to run Experiments 5, 6, and 7.
5. Actual peak-season booking volume.
6. The real business name still appears in the fishbone and the deck.

**Closed.** The Owner and Staff split is decided. The owner and staff are one actor, Admin, for now. This also closes the FR-SC-06 conflict and the FR-SC-05 and UC-10 actor conflict.

**The diagrams are generated, not hand drawn.** `02-Diagrams/tools/build_r5.py` reads the Mermaid in `R5-Steps-For-Aurora.md` and writes `drawio/` and `svg/`. Never hand-edit a generated file and then regenerate, or the edit is lost.

**Read a diagram without draw.io:** `02-Diagrams/MERMAID-DIAGRAMS.md` holds all twelve as Mermaid in one file.

**Repository.** Private, at https://github.com/rianne-nd/SE_Project. Do not make it public without scrubbing the client name from the transcript, the deck, and the fishbone images.

---

## 9. Rules that fail silently

1. **`SRS.md` wins.** If a generated file disagrees, follow `SRS.md`.
2. **Generated files are never hand-edited.** Edit `SRS.md` or `R5-Steps-For-Aurora.md`, then run the generator.
3. **Run the generator after every SRS edit.** Line anchors and section ranges shift. The generated `SRS.md#L243` links are line anchors and become stale otherwise.
4. **Run the validator after every documentation edit.** It catches punctuation, broken links, Mermaid defects, and count drift.
5. **The validator has a hardcoded baseline.** If a requirement is added deliberately, update `SRS.md` section 3.10, the generator if needed, `EXPECTED` in `validate_docs.py`, the baseline in `AGENTS.md`, and `CHANGELOG.md`.
6. **The canvas trace is curated.** `CANVAS_TRACE` and `CANVAS_STATUS` in the generator are not parsed from the blueprint. If `R5-Steps-For-Aurora.md` section 2 changes, update them.
7. **The map has curated extras.** `EXTRA_SUBSECTIONS` in the generator adds the four unnumbered headings. If a new unnumbered heading matters, add it there.
8. **No evidence, no requirement.** Do not invent a problem, assumption, solution, experiment, result, or client statement.
9. **Do not edit evidence to fit the SRS.** If the transcript, board, or survey disagrees, record the conflict and ask.
10. **Use Admin, not separate Staff and Owner actors, until the team reverses it.** The actors are Customer and Admin. Optionally record an owner or staff permission level on an Admin account, but do not draw them as two actors yet.
11. **Do not add Register Account.** It is not in the SRS.
12. **Do not put Owner on Manage Inquiries.** The SRS section 5.1 actor map and the R-3 blueprint both exclude the Owner.
13. **Do not add a seventh function or a thirteenth canvas** without an explicit team decision.
14. **Do not use swimlanes in R-5.** Lanes belong to the SDD swimlane diagrams.
15. **Bars are only for parallel work.** Choices use diamonds with one guard per branch.
16. **No em dash, en dash, or semicolon in deliverable prose.** Use a period or a comma. The validator checks this outside fenced code, so also keep Mermaid labels clean.
17. **Keep Client A anonymized** in every deliverable, example, summary, and commit message.

---

## 10. Validation

Run both commands from the project root.

```powershell
python 03-SRS/tools/build_srs_index.py
python 03-SRS/tools/validate_docs.py
```

Expected generator output:

```text
Wrote SRS-MAP.md, REQUIREMENTS-INDEX.md, TRACEABILITY-MAP.md, GLOSSARY.md
FR: 45, NFR: 30, UC: 10, entities: 17
Unmapped FR: none
```

Expected validator output:

```text
Files checked: 25
Punctuation problems: 0
Link problems: 0
Mermaid blocks: 16, problems: 0
Counts: FR 45, NFR 30, UC 10, entities 17
Baseline: FR 45, NFR 30, UC 10, entities 17
Result: PASS
```

The direct punctuation scan is also available.

```powershell
Select-String -Path 03-SRS\*.md -Pattern '[\u2013\u2014\u003B]'
```

It must return nothing.

**Last validated:** November 14, 2026. The result was PASS.

---

## 11. First 15 minutes for the next agent

1. Read this file.
2. Read `03-SRS/AGENTS.md`.
3. Read `03-SRS/SRS-MAP.md`.
4. Read `03-SRS/SRS.md` sections 1, 2, 3.10, 5.1, 5.3, 7.2, 8.1, and 9.
5. Read `03-SRS/R5-Steps-For-Aurora.md` section 2 and the section for the canvas you will draw.
6. Run both validation commands and confirm the baseline.
7. Open the PNG you are about to replace and compare it with the blueprint.
8. Confirm the four design-blocking decisions in section 7.1 before any redraw.
9. Ask the user which diagram is the immediate target before starting a redraw.

---

## 12. What not to do

- Do not rewrite the SRS to match a stale PNG.
- Do not add features that sound useful but have no evidence.
- Do not reverse the Admin decision without a team decision. Admin covers the owner and staff on purpose for now.
- Do not delete S9.5. It is deferred, not excluded.
- Do not present the 26 NFR figure from older notes. The current count is 30.
- Do not claim a diagram exists when only a Mermaid blueprint exists.
- Do not move generated indexes into the canonical source role. They are views.
- Do not add an em dash, en dash, or semicolon while editing prose.
- Do not publish the real business name or a client personal name.

---

*End of handoff.*
