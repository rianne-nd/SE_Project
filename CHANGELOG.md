# Changelog

**What this file is.** The document-level history of the project, newest first. Git holds the line-by-line record. This file holds the narrative, so a reader can see what changed and why without reading diffs.

**Convention.** One entry per working session. Each names what changed, which files, and the reason. The detailed SRS history lives in `03-SRS/CHANGELOG.md`.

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
