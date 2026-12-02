# 04-SDD

Software Design Description.

## What belongs here

| Section | Content |
|---|---|
| Architecture | Overall structure, layers, and major components |
| Design diagrams | Detailed use case, swimlane, sequence, class, database |
| UI design | Screens per role, and the fields each screen shows |
| Data design | Tables, relationships, indexes |
| Interface design | How the system talks to chat, email, and payment |
| Traceability | Design element back to SRS requirement |

## What the professor asked for

A solution is only useful if the developers know what it looks like. From the feedback:

> "Para alam nung front-end developer mo ano yung lalabas sa screens, at alam rin nung back-end developer ano-ano yun."

**So every solution on the Validation Board needs a contents line**, and every screen needs its fields named. Carry that detail into this folder.

## Current contents

| File | What it is |
|---|---|
| `SDD-LESSONS-GUIDE.md` | **The distilled rules from every lesson PDF in this folder.** Read it before drawing any SDD figure, so the PDFs never need re-reading |
| `SDD Document.md` with `.pdf` | **The working SDD document.** The team draft completed on December 2, 2026: System Overview, the Detailed Use Case diagrams, the swimlanes, the main SSD, the ERD, the data dictionary, the class diagram, and the interface overview with mockups. The subsystem sequence diagrams are marked for SE2 |
| `unified_erd_and_ssd_blueprint.md` | **The unified ERD and SSD blueprint.** The proposed data design (19 entities with full SQL types) and the aligned SSD plan for Authenticate Access, Manage Account, and Manage Logs. From the group, December 2026 |
| `ssd_group_blueprint_and_naming_guide.md` | **The group-facing SSD naming guide** extracted from the blueprint. Actor names, operation signatures, parameter types, and fragment guards for D2.3 |
| `BLUEPRINT-HOLES-AND-RECONCILIATION.md` | **The audit of the unified blueprint.** Eight divergences from the approved SRS section 6 data dictionary, two data holes (Provider, Manifest), and the decision list for the team |
| `SDD1 Grp4 - 3ITE-Swimlane-Login-Customer.drawio` with `.svg` and `.png` | **Swimlane, Authenticate Access, Customer.** November 17, 2026, from the approved R-5.1a canvas |
| `SDD1 Grp4 - 3ITE-Swimlane-Login-StaffOwner.drawio` with `.svg` and `.png` | **Swimlane, Authenticate Access, Staff/Owner.** November 17, 2026, from the approved R-5.1b canvas |
| `SDD1 Grp4 - 3ITE-SystemSequence-Login.drawio` with `.svg` and `.png` | **System sequence diagram, Login.** November 17, 2026, from R-5.1a, R-5.1b, and UC-01. One SSD for SE1 with the Customer as the actor. The Staff/Owner flow is the same without the create-account fragment |
| `Readings for sequence diagram/` and `Resources for creaating UML class diagrams and Entity relationship diagrams/` | The class lesson PDFs, already distilled into `SDD-LESSONS-GUIDE.md` |
| `../02-Diagrams/SDD/` | **The drawn SDD figures moved here on November 29, 2026.** D2.1, the swimlanes, the SSDs, and their Mermaid sources live there now |
| `archive/SDD1 Grp4 - 3ITE-Detailed Use-Case Diagram.drawio.png` | Older detailed use case, Manage Services only and using Admin. Superseded by the approved D2.1 |
| `archive/SDD1 Grp4 - 3ITE-Swimlane Diagram.drawio.png` | Swimlane, Manage Booking, still using Admin. The source to redo with Customer, Owner, and Staff lanes |
| `SDD1 Grp4 - 3ITE-Swimlane-Login-Customer.drawio` plus `.svg` and `.png` | **Swimlane, Authenticate Access, Customer.** Generated November 17, 2026 from the approved R-5.1a canvas. Lanes: Customer, System, API |
| `SDD1 Grp4 - 3ITE-Swimlane-Login-StaffOwner.drawio` plus `.svg` and `.png` | **Swimlane, Authenticate Access, Staff/Owner.** Generated November 17, 2026 from the approved R-5.1b canvas. Lanes: Staff/Owner, System, API |
| `reference/SAMPLE_SDD diagrams-Page-1.drawio.png` | Class reference sample, not the group's work |
| `reference/SAMPLE_SDD SwimLane diagrams-Page-1.drawio.png` | Class reference sample, not the group's work. The two sample files are byte-identical |
| `reference/AppendixC_Software design document.pdf` | **The manual's template.** All eight required figures are defined there |

## Figure status

Cross-checked against `../03-SRS/SRS.md` section 5.4, which is the handover list. The SRS was revised to Owner and Staff on November 16, 2026, and now names six main functions and twelve activity canvases.

| Figure | What it is | State |
|---|---|---|
| D2.1 | Detailed use case, four pages: combined plus one per actor | **APPROVED, November 16, 2026.** The approved PNGs sit in `../02-Diagrams`. `../02-Diagrams/drawio/D2.1-DetailedUseCaseDiagram.drawio` regenerates them as four pages. Six main functions led by Authenticate Access, with a main function including a View first |
| D2.2 | Swimlane diagram, one per main function, six under the new model | **Two exist, November 17, 2026.** Authenticate Access, Customer and Staff/Owner, generated from the approved R-5.1a and R-5.1b activity canvases. Lanes are the actor, System, and API. The Manage Booking swimlane still uses Admin. Three swimlanes remain |
| D2.3 | System sequence diagram, one, actor to system | **Started, November 17, 2026.** The Login SSD exists in this folder, drawn from the approved R-5.1a and R-5.1b canvases and UC-01, with the alt, opt, and retry structure of the approved flows. The remaining functions follow when their activity canvases are approved |
| D2.4.x | Subsystem sequence diagrams | **SE2 only**, per the manual |
| D3 | E-R diagram, crow's foot, attributes, primary key underlined | **In the SDD document, December 2, 2026.** The unified blueprint's ERD is extracted at `../02-Diagrams/SDD/mermaid/D3-ERD-Diagram.md`. Pending the team's reconciliation of the blueprint divergences in `BLUEPRINT-HOLES-AND-RECONCILIATION.md` before submission |
| Table 3 | Data dictionary | Started, in SRS section 6.2 |
| D4 | Class diagram, one only, no crow's foot, no filled or hollow arrows | Missing |
| 5.2 | Screen mockups, Balsamiq, Figma, or Canva | Missing. Not interactive in SE1 |

## What the STP takes from this SDD

The Software Test Plan uses this folder twice. See `../05-STP/README.md`.

- **Low level test items.** Modules, units, and subfunctions named in the diagrams become individually testable items, alongside the five main functions from the SRS.
- **The RTM mapping.** The SE2 Requirements Traceability Matrix runs SRS requirement, to SDD model, to test case ID. Each figure should exist for a reason that can be traced back.
- **The UI test cases.** The screen mockups give the user's point of view for the STP's section 2.1.
- **The SE2 swaps.** Subsystem sequence diagrams arrive in SE2. The E-R diagram becomes a database diagram. Mockups become screenshots of the working pages.

## Rules

- Keep the `.drawio` source beside every `.png`.
- One swimlane per main function, six under the new model, with a lane for each actor involved. Use Customer, Owner, and Staff. Admin is retired. The detailed use case is approved, and the Authenticate Access pair exists. The remaining four follow the same pattern.
- Anonymize the client as **Client A**.
- Follow the build order in `PROJECT-MEMORY.md` section 12 unless the SRS overrides it.
