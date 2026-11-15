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
| `SDD1 Grp4 - 3ITE-Detailed Use-Case Diagram.drawio.png` | Older detailed use case diagram, Manage Services only and using Admin. Superseded by the new D2.1 draft |
| `SDD1 Grp4 - 3ITE-Swimlane Diagram.drawio.png` | Swimlane diagram, Manage Booking, still using Admin. Needs the Customer, Owner, and Staff split |
| `SAMPLE_SDD diagrams-Page-1.drawio.png` | Reference sample, not the group's work |
| `SAMPLE_SDD SwimLane diagrams-Page-1.drawio.png` | Reference sample, not the group's work |
| `AppendixC_Software design document.pdf` | **The manual's template.** All eight required figures are defined there |

## Figure status

Cross-checked against `../03-SRS/SRS.md` section 5.4, which is the handover list. The SRS still lists five main functions: Login, Manage Services, Manage Booking, Manage Inquiries, and Manage Payments. **The November 15 model uses six**, adding Manage Account and Manage Logs and dropping Manage Payments. The SRS revision is pending.

| Figure | What it is | State |
|---|---|---|
| D2.1 | Detailed use case, all main functions plus subfunctions, one combined diagram | **Drafted, pending approval.** `../02-Diagrams/drawio/D2.1-DetailedUseCaseDiagram.drawio`, six functions and 42 bubbles, with a main function including a View first. A proposal with per-actor pages is at `../02-Diagrams/drawio/D2.1-DetailedUseCase-Proposal.drawio` |
| D2.2 | Swimlane diagram, one per main function, six under the new model | One exists, Manage Booking. It still uses Admin and needs the Customer, Owner, and Staff split. Blocked on the detailed use case |
| D2.3 | System sequence diagram, one, actor to system | Missing |
| D2.4.x | Subsystem sequence diagrams | **SE2 only**, per the manual |
| D3 | E-R diagram, crow's foot, attributes, primary key underlined | Missing |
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
- One swimlane per main function, six under the new model, with a lane for each actor involved. Use Customer, Owner, and Staff. Admin is retired. The swimlanes are blocked until the detailed use case is approved.
- Anonymize the client as **Client A**.
- Follow the build order in `PROJECT-MEMORY.md` section 12 unless the SRS overrides it.
