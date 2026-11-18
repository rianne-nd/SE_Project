# SE Group 4, the Client A Booking and Coordination System

Software Engineering 1 and 2, UST, 3-IT3. A mini capstone for **Client A**, a family-run travel and tours business in Boracay. The team is eight people: a Project Manager, a Systems Analyst, a Business Analyst, three Developers, and two QA.

The system being built is an internal booking and coordination system. It gives the business one booking record, an intake path that collects complete details the first time, availability and pricing the customer can see before confirming, and bulk actions for the coast guard cancellations that happen several times a year.

**Course coverage.** SE1 is planning, analysis, and design, producing four documents: SPMP, SRS, SDD, STP. SE2 is coding, testing, deployment, maintenance, and the final sign-off.

---

## Start here

**Switching AI harnesses?** Start with [`HANDOFF-TO-NEXT-HARNESS.md`](HANDOFF-TO-NEXT-HARNESS.md). It has the paste-ready prompt, the current state, the remaining work, and the validation commands.

### Starting a new AI session

When you open a fresh conversation in any AI chat, follow this order.

1. **Paste [`PROJECT-MEMORY.md`](PROJECT-MEMORY.md) first.** It holds the project's durable facts, evidence, ground rules, and definitions. It is written to be pasted as-is.
2. **Then send the task.** For live state, remaining work, and validation commands, point the AI at [`HANDOFF-TO-NEXT-HARNESS.md`](HANDOFF-TO-NEXT-HARNESS.md).
3. **If the AI lacks a detail, tell it where to look.** The AI may know a fact exists without having the file. Ask it which file it needs, then send that file or folder path. [`PROJECT-INDEX.md`](PROJECT-INDEX.md) section 3 maps each kind of information to the file that holds it.
4. **If the AI still cannot find it, grant the folder.** Send the directory that contains the file, for example `03-SRS/`, rather than one file, if several files may be needed.

**Rule for the AI:** never invent a client statement or a requirement. If the source is not available, say so and ask for the file.

| File | What it is |
|---|---|
| `PROJECT-INDEX.md` | **The full map of this folder.** What every file is, which is authoritative, what is open |
| `PROJECT-CHECKLIST.md` | **What is done and what is next,** phase by phase, through the SE2 sign-off |
| `PROJECT-TIMELINE.md` | The history. What happened at each stage, in order |
| `CHANGELOG.md` | **Document-level history,** newest first, one entry per session |
| `PROJECT-MEMORY.md` | Portable context, written to be pasted into any AI tool |
| `DECISIONS-NEEDED.md` | **Four decisions the group must settle before the SRS figures and the SDD.** Current wording, options, impact, and a recommendation for each |
| `03-SRS/AGENTS.md` | **The AI entry point for the SRS.** Read order, canonical-source rule, invariants, gaps, and change protocol |
| `00-Lessons/Lesson_STP.md` | The Module 7 lesson on the Software Test Plan, the current document |

## Version control

**Repository:** https://github.com/rianne-nd/SE_Project, **private**.

**Pushed and current.** `origin/main` matches the local `main`, so the earlier push-pending note is resolved. On this machine the bundled `niugit` cannot complete TLS, so use the standard Git for Windows at `C:/Program Files/Git/cmd/git.exe` for any push. One-time notes: [`GIT-SETUP.md`](GIT-SETUP.md).

Commit history is the line-by-line record. [`CHANGELOG.md`](CHANGELOG.md) is the narrative version, one entry per session, saying what changed and why.

**Do not make the repository public** without scrubbing the client's real business name. It appears in the interview transcript, the delivered presentation, and the fishbone images. Everything else uses Client A.

## Diagrams

**Want to read a diagram without opening draw.io?** Open [`02-Diagrams/MERMAID-DIAGRAMS.md`](02-Diagrams/MERMAID-DIAGRAMS.md). Every diagram in the project as Mermaid source, all twelve in one file. Render it in Obsidian and each block draws itself.

| Path | What it holds |
|---|---|
| `02-Diagrams/MERMAID-DIAGRAMS.md` | **All twelve diagrams in one file**, with an index and every precondition and postcondition |
| `02-Diagrams/SRS/` | **The SRS figure set.** Fishbone, use case, and the twelve activity canvases, each side with `mermaid/`, `svg/`, and `drawio/` subfolders |
| `02-Diagrams/SRS/mermaid/` | One file per SRS canvas, each with a table of every connector, plus `mmd/` |
| `02-Diagrams/SRS/drawio/` | The editable SRS `.drawio` files, which are the submission |
| `02-Diagrams/SRS/svg/` | SVG and PNG previews of the SRS diagrams |
| `02-Diagrams/SDD/` | **The SDD figure set.** D2.1 and the SDD1 figures, with the same three format subfolders |
| `02-Diagrams/SDD/mermaid/` | The D2.1 transcription with its Mermaid and connector tables |
| `02-Diagrams` transcriptions | `SRS/fishbone_diagram_root_cause_analysis.md` and `SRS/use_case_diagram_system_functional_overview.md`, the authoritative transcriptions of the submitted images |

## Folders

| Folder | What lives there |
|---|---|
| `00-Lessons/` | Class lessons, rubrics, and course rules extracted from the PM's weekly notes |
| `01-Interview/` | The client interview transcript, follow-up answers, synthesis, and interview guide |
| `02-Diagrams/` | The fishbone, activity and use case diagrams, the diagram blueprints, and the authoritative transcriptions of the submitted fishbone and use case images |
| `03-SRS/` | The Software Requirements Specification, version 1.0, the R-5 blueprint, and the AI navigation layer |
| `04-SDD/` | The Software Design Description work area: use case, swimlane, and the upcoming figures |
| `05-STP/` | The Software Test Plan work area. The next document to write |
| `Questions/` | The interview question bank, scoring matrix, and critique |
| `Validation-Board/` | The finalized Javelin board, its transcription and the four submitted board slides, experiments, survey responses, and the delivered deck |
| `tools/` | Generator scripts and diagnostics. Safe to ignore for the project itself |

## Status, November 18, 2026

| Phase | State |
|---|---|
| Requirements gathering | Done. Interview, follow-up, two surveys, synthesis |
| Validation Board and Fishbone | Done and delivered |
| SRS | Written, version 1.0. Figures in progress. Seven open decisions |
| SDD | In progress. The detailed use case D2.1 is drafted pending approval. The rest are listed in the checklist |
| STP | Lessons received in Module 7. Not started. The last SE1 document |
| Proposal defense | Ahead, on the adviser's schedule |

The detailed to-do list is in `PROJECT-CHECKLIST.md`. The full open items list is in `PROJECT-INDEX.md` section 5.

## Current model change, pending SRS revision

The team adopted a new use case model on November 15, 2026. **Actors are Customer, Owner, and Staff.** `Admin` is retired. The **six main functions** are Login, Manage Services, Manage Booking, Manage Inquiries, Manage Account, and Manage Logs. Manage Payments leaves the use case model and Register Account is added for the Customer.

**`03-SRS/SRS.md` and its generated indexes are deliberately unchanged.** They still describe the earlier five-function, Customer-and-Admin model, and they wait on approval of the detailed use case. The draft is at [`02-Diagrams/SDD/mermaid/D2.1-DetailedUseCaseDiagram.md`](02-Diagrams/SDD/mermaid/D2.1-DetailedUseCaseDiagram.md).

**The strict diagram order.** Each diagram depends on the one before it, so work follows this sequence.

1. Use case diagram, the foundation.
2. Detailed use case, finalized from the use case diagram.
3. Activity diagrams, started only after the detailed use case.
4. Swimlane diagrams, which need the finished activity diagrams.

Open items created by the change are in [`DECISIONS-NEEDED.md`](DECISIONS-NEEDED.md) and in section 5 of the transcription.

## Standing rules

- Anonymize the client. Always **Client A**. Never the real business name.
- No em dashes and no semicolons in deliverable prose.
- Every requirement traces to evidence. Problem, then assumption, then experiment, then result, then requirement.
- No test case without a requirement behind it.
