# AGENTS.md

**What this file is:** the operating guide for an AI agent working in `03-SRS`. Read it before answering questions, editing the SRS, or touching the R-5 blueprint.

**Canonical source:** [`SRS.md`](SRS.md). Every generated index is a view of that file. If a generated file and `SRS.md` disagree, `SRS.md` wins.

---

## 1. Read order

### Full context, about 15 minutes

1. This file.
2. [`SRS-MAP.md`](SRS-MAP.md), for the document shape, counts, and section links.
3. `SRS.md` sections 1, 2, 3, 5, 7, 8, and 9.
4. [`TRACEABILITY-MAP.md`](TRACEABILITY-MAP.md), for the evidence chain and the known gaps.
5. [`SOURCES.md`](SOURCES.md), for what counts as evidence and which files are superseded.
6. [`R5-Steps-For-Aurora.md`](R5-Steps-For-Aurora.md), before any diagram work.

### One requirement

1. Find the ID in [`REQUIREMENTS-INDEX.md`](REQUIREMENTS-INDEX.md).
2. Open the linked line in `SRS.md`.
3. Read the evidence chain in `TRACEABILITY-MAP.md` section 1.
4. Check section 7.3 if the experiment is pending, or section 7.2 if the solution was excluded.

### A defense or review question

1. Read [`SRS-Reasoning-and-Guide.md`](SRS-Reasoning-and-Guide.md).
2. Read `SRS.md` sections 7, 8, and 9.
3. Use `TRACEABILITY-MAP.md` sections 1, 2, 3, 6, and 7 for the exact rows.
4. Use [`GLOSSARY.md`](GLOSSARY.md) if a term or role is unclear.

### A diagram task

1. Read `R5-Steps-For-Aurora.md` sections 2 and 3.
2. Read the canvas section for the function.
3. Read [`GLOSSARY.md`](GLOSSARY.md) sections 2 and 6.
4. Read [`../02-Diagrams/Blueprint-SRS-Diagrams.md`](../02-Diagrams/Blueprint-SRS-Diagrams.md) for Figure R-3 and the drawing conventions.
5. Read `SRS.md` section 5.1 and section 5.3.

---

## 2. File map

| File | Role | Edit by hand |
|---|---|---|
| [`README.md`](README.md) | Human entry point. Same map in a shorter form | Yes |
| [`SRS.md`](SRS.md) | **Canonical specification.** Requirements, models, data, traceability, validation, open decisions | Yes |
| [`SRS-Document.md`](SRS-Document.md) | **The submittable SRS.** Template sections 1 to 6. A view of `SRS.md` | **No, generated** |
| [`BA-Working/`](BA-Working/) | The BA's cleaned draft, the professor's template, the corrections note, and six recovered figures | Yes |
| [`archive/`](archive/) | The original PDFs and the markdown sources with embedded images | Reference |
| [`tools/build_srs_document.py`](tools/build_srs_document.py) | Generator for `SRS-Document.md` | Yes |
| [`R5-Steps-For-Aurora.md`](R5-Steps-For-Aurora.md) | **Authoritative R-5 flow blueprint.** Eleven canvases, Mermaid source, pre and post conditions, requirement traces | Yes |
| [`SRS-Reasoning-and-Guide.md`](SRS-Reasoning-and-Guide.md) | Rationale, decisions, defense answers | Yes |
| [`Ed-R5-Activity-Diagram-Brief.md`](Ed-R5-Activity-Diagram-Brief.md) | Original R-5 brief. Symbol and narrative rules only. The flows are superseded | Yes, with care |
| [`AGENTS.md`](AGENTS.md) | This guide | Yes |
| [`SOURCES.md`](SOURCES.md) | Source hierarchy, section-to-source map, unresolved source conflicts | Yes |
| [`CHANGELOG.md`](CHANGELOG.md) | Dated change history | Yes |
| [`SRS-MAP.md`](SRS-MAP.md) | Generated section, use case, entity, and decision map | **No** |
| [`REQUIREMENTS-INDEX.md`](REQUIREMENTS-INDEX.md) | Generated FR and NFR lookup with counts and coverage gaps | **No** |
| [`TRACEABILITY-MAP.md`](TRACEABILITY-MAP.md) | Generated evidence chain, exclusions, pending experiments, canvas map, conflicts | **No** |
| [`GLOSSARY.md`](GLOSSARY.md) | Generated terms, actors, ID scheme, status values, terms to avoid | **No** |
| [`tools/build_srs_index.py`](tools/build_srs_index.py) | Generator for the four files marked **No** | Yes |
| [`tools/validate_docs.py`](tools/validate_docs.py) | Validator for punctuation, links, Mermaid blocks, and counts | Yes |

---

## 3. Fast lookup

| Need | Go to |
|---|---|
| Text of FR-XX or NFR-XX | `REQUIREMENTS-INDEX.md` section 2 or 3 |
| Requirement to use case | `REQUIREMENTS-INDEX.md` UC column, or `SRS.md` section 7.4 |
| Requirement to R-5 canvas | `TRACEABILITY-MAP.md` section 5 |
| Why a requirement exists | `TRACEABILITY-MAP.md` section 1 |
| What was excluded | `TRACEABILITY-MAP.md` section 2 |
| Pending experiments | `TRACEABILITY-MAP.md` section 3 |
| Open decisions | `TRACEABILITY-MAP.md` section 6, or `SRS.md` section 9 |
| Known conflicts | `TRACEABILITY-MAP.md` section 7, or `SRS.md` section 8.1 |
| Trace gaps found in review | `TRACEABILITY-MAP.md` section 8 |
| What a term means | `GLOSSARY.md` section 1 |
| Which actor may do what | `GLOSSARY.md` section 2, `SRS.md` section 2.2 |
| Where an input came from | `SOURCES.md` |
| What changed and when | `CHANGELOG.md` |
| How to defend a decision | `SRS-Reasoning-and-Guide.md` |

---

## 4. Hard invariants

1. **Counts are read, not remembered.** As of November 16, 2026 the SRS counts are 45 functional requirements, 30 non-functional requirements, 10 use cases, 17 entities, **6 main functions**, and **12 activity canvases**. Re-read `SRS-MAP.md` before quoting them.
2. **No evidence, no requirement.** Every functional requirement traces to a problem, an assumption, a solution, and an experiment or a direct client statement. Do not invent any part of that chain.
3. **Three excluded solutions must never become features or test cases:** S5.1, S4.2, and S13.2. Their experiments pivoted.
4. **S9.5 is deferred, not deleted.** Do not build it or write a test case for it until the assumption is restated positively and a new experiment supports it.
5. **Actor model, applied November 16, 2026.** `SRS.md` uses **Customer, Owner, and Staff**, and **Admin is retired**. Section 2.2, the permission matrix, the use case flows, and the data dictionary all reflect it. Only the Owner manages the catalog, the staff accounts, and the logs, and only the Owner sees payment records. Do not use Manage Login. The main function is **Authenticate Access** and Login is a subfunction.
6. **Main functions, six.** **Authenticate Access**, Manage Services, Manage Booking, Manage Inquiries, Manage Account, and Manage Logs. **Login is a subfunction of Authenticate Access.** The max-5 note in the weekly notes belongs to Activity Diagrams. **Manage Payments is retired as a function** and FR-PY-01 to FR-PY-05 trace to Manage Booking. **Twelve R-5 canvases** cover the six functions. R-5.1 is drawn as two per-actor canvases, R-5.1a and R-5.1b, by the team decision of November 17, 2026. The approved PNG titles say Manage Login, which is the retired term, and map to these canvas IDs. Do not add a function or a canvas without an explicit decision from the team.
7. **R-5 notation.** Bars are only for work that runs at the same time. Alternative choices use diamonds with one guard per branch. Do not add swimlanes.
8. **Client A in every deliverable.** Never restore the real business name or personal names.
9. **House punctuation.** Do not use em dashes, en dashes, or semicolons in deliverable prose. Use a period or a comma.
10. **Generated files are never hand-edited.** Edit `SRS.md`, then run the generator. Edit `R5-Steps-For-Aurora.md` for flows, not the generated trace map.
11. **Do not edit evidence to fit the SRS.** If the transcript, board, or survey disagrees with the SRS, record the conflict and ask. Do not rewrite history.
12. **`SRS.md` wins on requirement content.** If a supporting file disagrees, follow `SRS.md` and flag the mismatch.

---

## 5. Known gaps and conflicts

These are real and unresolved. Do not silently fix them.

| Issue | Detail | Where |
|---|---|---|
| Catalog maintenance has no FR | Add, edit, and remove exist only in UC-10 and the section 2.2 matrix. Only the Owner manages the catalog | `SRS.md` UC-10 |
| Inquiry reply has no FR | UC-09 step 5 says the Owner or Staff answer, but no FR-IQ states the reply | `SRS.md` UC-09 |
| FR-SC-06, closed | The capacity toggle names the Owner and Staff. Only the Owner changes the catalog | Closed by the split |
| FR-SC-05 and UC-10, closed | Both name the Owner and Staff, and the lookup is at step 6 | Closed by the split |
| Manage Logs has no FR | Manage Logs is a main function with canvas R-5.6, and no numbered requirement states it | `SRS.md` section 5.1 |
| The STP appendix is unresolved | Class notes say Appendix B, the manual says Appendix D | `../05-STP/README.md` |
| Open decisions | Notification channel, S4.1 meaning, S9.5, experiments 5 and 6 and 7, peak volume, real business name. The November items are resolved: the six-function count, Create an Account, the booking split, and the retirement of Manage Payments as a function | `SRS.md` section 9 and `../DECISIONS-NEEDED.md` |

If a task depends on one of these, state the gap and ask before changing scope.

---

## 6. Stop conditions

Stop and ask the user when a request would:

1. Add a requirement with no P, A, S, experiment, result, or direct client statement.
2. Reintroduce S5.1, S4.2, or S13.2 as a feature or a test case.
3. Change the actor model, the main functions, or the exclusion list.
4. Publish the real business name or a client personal name.
5. Reverse the actor model without a team decision. The team moved to Customer, Owner, and Staff on November 16, 2026, and the SRS is revised.
6. Reconcile a conflict by deleting evidence instead of recording it.

---

## 7. Change protocol

### A. Change requirement wording or priority

1. Edit the row in `SRS.md` section 3 or 4.
2. If priority changes, update the module total in section 3.10.
3. Run the generator.
4. Add an entry to `CHANGELOG.md`.
5. Check the counts printed by the generator.

### B. Add a functional requirement

1. Confirm the evidence chain. If any link is missing, stop.
2. Assign the next free ID in the module.
3. Add the row to `SRS.md` section 3, with priority and source.
4. Add the row to section 7.1.
5. Add the requirement to section 7.4, or record it as a coverage gap.
6. Update the module total in section 3.10.
7. Add the canvas trace if it is drawn, and update `CANVAS_TRACE` in the generator if needed.
8. Run the generator.
9. Update `CHANGELOG.md`.
10. Re-check that the total is still 45 plus the number added.

### C. Add or change a non-functional requirement

1. Add it under the correct quality attribute in section 4.
2. State why it matters. An NFR with no reason is not accepted.
3. Run the generator.
4. Update `CHANGELOG.md`.

### D. Change a use case

1. Edit the UC table in section 5.2.
2. Update the UC to FR mapping in section 7.4.
3. Run the generator.
4. Update `CHANGELOG.md`.

### E. Change an entity

1. Edit section 6.1 and the data dictionary in section 6.2.
2. Check the data rules in section 6.3.
3. Run the generator.
4. Update `CHANGELOG.md`.

### F. Change an activity diagram

1. Edit the canvas in `R5-Steps-For-Aurora.md`. Keep the pre and post conditions and the requirement trace.
2. Update the status in `SRS.md` section 5.3.
3. Update `../02-Diagrams/Blueprint-SRS-Diagrams.md` if the canvas set or the Figure R-3 map changes.
4. Update `CANVAS_TRACE` in the generator if the requirement trace changes.
5. Run the generator.
6. Update `CHANGELOG.md`.

### G. Regenerate and validate

From the project root:

```powershell
python 03-SRS/tools/build_srs_index.py
python 03-SRS/tools/validate_docs.py
Select-String -Path 03-SRS\*.md -Pattern '[\u2013\u2014\u003B]'
```

The generator output must match the module totals in SRS section 3.10 and the NFR count in section 4. The baseline on November 14, 2026 is:

```text
FR: 45, NFR: 30, UC: 10, entities: 17
```

`validate_docs.py` must print `Result: PASS`. It checks punctuation outside code, local links, Mermaid balance and guarded branches, and the counts. If the FR count changed, the change was deliberate and section 3.10 was updated. If it changed by accident, stop.

The punctuation scan must return nothing. If it returns a line, fix the prose and run it again.

---

## 8. Answer recipes

### "What does FR-BK-05 require?"

1. Open `REQUIREMENTS-INDEX.md` and find the row.
2. Quote the requirement text and priority.
3. Give the source and the linked use case.
4. If asked why, add the evidence chain from `TRACEABILITY-MAP.md` section 1.
5. Cite the file and section. Do not paraphrase a requirement from memory.

### "Why is this a requirement?"

1. Find the FR ID.
2. Read its row in `TRACEABILITY-MAP.md` section 1.
3. State the problem, assumption, solution, experiment, and result in that order.
4. If the experiment is pending, say so and cite section 7.3.
5. If the solution was excluded, say so and cite section 7.2.

### "What diagram shows this?"

1. Find the FR ID in `TRACEABILITY-MAP.md` section 5.
2. If the canvas is `none`, say it is not drawn and cite the use case or `R5-Steps-For-Aurora.md` section 6.4.
3. If the canvas exists, cite the canvas ID and the matching section in `R5-Steps-For-Aurora.md`.

### "Can we add this feature?"

1. Ask for the problem, assumption, solution, and experiment or client statement.
2. If the evidence is missing, say it cannot become an SRS requirement yet.
3. If the evidence exists, follow protocol B.
4. Never turn a good idea into a requirement just because it sounds useful.

### "Is this still undecided?"

1. Check `TRACEABILITY-MAP.md` section 6.
2. Check `SRS.md` section 9.
3. Check `TRACEABILITY-MAP.md` section 3 for pending experiments.
4. Do not present an open decision as settled.

### "Summarize the SRS"

Use this order:

1. Purpose and scope, section 1.
2. Users and permissions, section 2.
3. Main functions and the twelve canvases, section 5.
4. Requirement counts and priorities, section 3.10.
5. Evidence and exclusions, section 7.
6. Open decisions, section 9.

Keep the summary tied to section numbers. Do not add features that are not in the document.

---

## 9. Output rules

1. Cite the file and section for every factual claim about the SRS.
2. Quote requirement IDs exactly. Do not renumber them.
3. Separate what the document says from what the team has decided and from what is still open.
4. State uncertainty plainly. "Not in the SRS" is a valid answer.
5. Do not claim a diagram exists when only a blueprint exists.
6. Do not present the 26 NFR figure from older notes. The current count is 30.
7. Keep the client anonymized in examples, summaries, and commit messages.

---

## 10. Related areas

| Area | Start at |
|---|---|
| Whole project | [`../PROJECT-INDEX.md`](../PROJECT-INDEX.md) |
| Portable project context | [`../PROJECT-MEMORY.md`](../PROJECT-MEMORY.md) |
| Master task list | [`../PROJECT-CHECKLIST.md`](../PROJECT-CHECKLIST.md) |
| Stage history | [`../PROJECT-TIMELINE.md`](../PROJECT-TIMELINE.md) |
| Diagrams | [`../02-Diagrams/README.md`](../02-Diagrams/README.md) |
| Design | [`../04-SDD/README.md`](../04-SDD/README.md) |
| Test plan | [`../05-STP/README.md`](../05-STP/README.md) |
| Evidence | [`../Validation-Board/`](../Validation-Board/) and [`../01-Interview/`](../01-Interview/) |
