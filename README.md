# SE Group 4, the Client A Booking and Coordination System

Software Engineering 1 and 2, UST, 3-IT3. A mini capstone for **Client A**, a family-run travel and tours business in Boracay. The team is eight people: a Project Manager, a Systems Analyst, a Business Analyst, three Developers, and two QA.

The system being built is an internal booking and coordination system. It gives the business one booking record, an intake path that collects complete details the first time, availability and pricing the customer can see before confirming, and bulk actions for the coast guard cancellations that happen several times a year.

**Course coverage.** SE1 is planning, analysis, and design, producing four documents: SPMP, SRS, SDD, STP. SE2 is coding, testing, deployment, maintenance, and the final sign-off.

---

## Start here

**Switching AI harnesses?** Start with [`HANDOFF-TO-NEXT-HARNESS.md`](HANDOFF-TO-NEXT-HARNESS.md). It has the paste-ready prompt, the current state, the remaining work, and the validation commands.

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

**First push pending.** The initial commit exists locally. No credential helper is configured here, so the push needs your GitHub sign-in. One-time steps: [`GIT-SETUP.md`](GIT-SETUP.md).

Commit history is the line-by-line record. [`CHANGELOG.md`](CHANGELOG.md) is the narrative version, one entry per session, saying what changed and why.

**Do not make the repository public** without scrubbing the client's real business name. It appears in the interview transcript, the delivered presentation, and the fishbone images. Everything else uses Client A.

## Diagrams

**Want to read a diagram without opening draw.io?** Open [`02-Diagrams/MERMAID-DIAGRAMS.md`](02-Diagrams/MERMAID-DIAGRAMS.md). Every diagram in the project as Mermaid source, all eleven in one file. Render it in Obsidian and each block draws itself.

| Path | What it holds |
|---|---|
| `02-Diagrams/MERMAID-DIAGRAMS.md` | **All eleven diagrams in one file**, with an index and every precondition and postcondition |
| `02-Diagrams/mermaid/` | One file per diagram, each with a table of every connector |
| `02-Diagrams/mermaid/mmd/` | The raw `.mmd` source. Paste into mermaid.live to render online |
| `02-Diagrams/drawio/` | The editable `.drawio` files, which are the submission |
| `02-Diagrams/svg/` | SVG previews of the same diagrams |

## Folders

| Folder | What lives there |
|---|---|
| `00-Lessons/` | Class lessons, rubrics, and course rules extracted from the PM's weekly notes |
| `01-Interview/` | The client interview transcript, follow-up answers, synthesis, and interview guide |
| `02-Diagrams/` | The fishbone, activity and use case diagrams, and the diagram blueprints |
| `03-SRS/` | The Software Requirements Specification, version 1.0, the R-5 blueprint, and the AI navigation layer |
| `04-SDD/` | The Software Design Description work area: use case, swimlane, and the upcoming figures |
| `05-STP/` | The Software Test Plan work area. The next document to write |
| `Questions/` | The interview question bank, scoring matrix, and critique |
| `Validation-Board/` | The finalized Javelin board, experiments, survey responses, and the delivered deck |
| `tools/` | Generator scripts and diagnostics. Safe to ignore for the project itself |

## Status, November 14, 2026

| Phase | State |
|---|---|
| Requirements gathering | Done. Interview, follow-up, two surveys, synthesis |
| Validation Board and Fishbone | Done and delivered |
| SRS | Written, version 1.0. Figures in progress. Seven open decisions |
| SDD | In progress. Two figures exist, the rest are listed in the checklist |
| STP | Lessons received in Module 7. Not started. The last SE1 document |
| Proposal defense | Ahead, on the adviser's schedule |

The detailed to-do list is in `PROJECT-CHECKLIST.md`. The full open items list is in `PROJECT-INDEX.md` section 5.

## Standing rules

- Anonymize the client. Always **Client A**. Never the real business name.
- No em dashes and no semicolons in deliverable prose.
- Every requirement traces to evidence. Problem, then assumption, then experiment, then result, then requirement.
- No test case without a requirement behind it.
