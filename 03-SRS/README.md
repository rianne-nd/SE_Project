# 03-SRS

The Software Requirements Specification for the Client A booking and coordination system, the reviewed R-5 activity blueprint, and the navigation layer that keeps both usable by a person or an AI agent.

## What belongs here

| Area | Content |
|---|---|
| Requirements | Functional and non-functional requirements, priorities, and evidence |
| Models | Use case diagram, use case descriptions, and activity diagrams |
| Data | Entities, data dictionary, and data rules |
| Traceability | Problem to requirement, exclusions, pending experiments, and use case mapping |
| Navigation | AI guide, generated indexes, source map, glossary, and changelog |

Design figures belong in `../04-SDD`. Raw interview and board evidence stays in `../01-Interview` and `../Validation-Board`. Test cases belong in `../05-STP`.

## Start here

| If you are | Open |
|---|---|
| An AI agent | [`AGENTS.md`](AGENTS.md) |
| A human reviewer | [`SRS.md`](SRS.md) |
| Preparing a defense | [`SRS-Reasoning-and-Guide.md`](SRS-Reasoning-and-Guide.md) |
| Drawing or checking R-5 | [`R5-Steps-For-Aurora.md`](R5-Steps-For-Aurora.md) for the flows, [`R5-FEATURE-CHECKLIST.md`](R5-FEATURE-CHECKLIST.md) for what each canvas must show |
| Looking for one requirement | [`REQUIREMENTS-INDEX.md`](REQUIREMENTS-INDEX.md) |
| Looking for the evidence behind a requirement | [`TRACEABILITY-MAP.md`](TRACEABILITY-MAP.md) and [`SOURCES.md`](SOURCES.md) |
| Looking for a term, actor, or status value | [`GLOSSARY.md`](GLOSSARY.md) |
| Looking for what changed | [`CHANGELOG.md`](CHANGELOG.md) |

## Canonical source

[`SRS.md`](SRS.md) is the authoritative specification. The files marked **generated** below are views of it. If a generated file and `SRS.md` disagree, `SRS.md` wins.

[`R5-Steps-For-Aurora.md`](R5-Steps-For-Aurora.md) is authoritative for the activity flows. If the generated canvas map and the blueprint disagree, the blueprint wins.

## Contents

| File | Role | Edit by hand |
|---|---|---|
| [`SRS.md`](SRS.md) | **Canonical specification.** 9 sections, 45 functional requirements, 30 non-functional requirements, 10 use cases, 17 entities, full traceability | Yes |
| [`AGENTS.md`](AGENTS.md) | AI read order, invariants, known gaps, and change protocol | Yes |
| [`SRS-MAP.md`](SRS-MAP.md) | Section, use case, entity, exclusion, and open-decision map | **No, generated** |
| [`REQUIREMENTS-INDEX.md`](REQUIREMENTS-INDEX.md) | Every FR and NFR with priority, source, use case, and line link | **No, generated** |
| [`TRACEABILITY-MAP.md`](TRACEABILITY-MAP.md) | Evidence chain, exclusions, pending experiments, R-5 canvas map, conflicts, trace gaps | **No, generated** |
| [`GLOSSARY.md`](GLOSSARY.md) | Business terms, actors, ID scheme, data enum values, terms to avoid | **No, generated** |
| [`SOURCES.md`](SOURCES.md) | Source hierarchy, client evidence, course inputs, section-to-source map, unresolved conflicts | Yes |
| [`CHANGELOG.md`](CHANGELOG.md) | Dated change history | Yes |
| [`SRS-Reasoning-and-Guide.md`](SRS-Reasoning-and-Guide.md) | **Read before defending the SRS.** How it was built, why each decision was made, what is still undecided, and the questions to expect | Yes |
| [`R5-Steps-For-Aurora.md`](R5-Steps-For-Aurora.md) | **The reviewed R-5 blueprint.** Twelve canvases for six functions, with Mermaid source, pre and post conditions, requirement traces, and fixes for the two existing PNGs | Yes |
| [`Ed-R5-Activity-Diagram-Brief.md`](Ed-R5-Activity-Diagram-Brief.md) | The original R-5 brief. Keep it for the narrative format and symbol rules. The flows are superseded by `R5-Steps-For-Aurora.md` | Yes, with care |
| [`tools/build_srs_index.py`](tools/build_srs_index.py) | Generator for the four derived files | Yes |
| [`tools/validate_docs.py`](tools/validate_docs.py) | Validator for punctuation, links, Mermaid blocks, and counts | Yes |

## AI read order

1. [`AGENTS.md`](AGENTS.md), for the rules and the file map.
2. [`SRS-MAP.md`](SRS-MAP.md), for the document shape and counts.
3. The task file, usually [`REQUIREMENTS-INDEX.md`](REQUIREMENTS-INDEX.md) or [`R5-Steps-For-Aurora.md`](R5-Steps-For-Aurora.md).
4. The exact section of `SRS.md`.
5. [`SOURCES.md`](SOURCES.md) and [`TRACEABILITY-MAP.md`](TRACEABILITY-MAP.md) when evidence matters.
6. [`CHANGELOG.md`](CHANGELOG.md) before editing.

## Fast lookup

| Question | Go to |
|---|---|
| What does FR-XX say | [`REQUIREMENTS-INDEX.md`](REQUIREMENTS-INDEX.md) section 2 |
| What does NFR-XX say and why | [`REQUIREMENTS-INDEX.md`](REQUIREMENTS-INDEX.md) section 3 |
| What use case covers this requirement | The UC column in `REQUIREMENTS-INDEX.md`, or `SRS.md` section 7.4 |
| What evidence supports this requirement | [`TRACEABILITY-MAP.md`](TRACEABILITY-MAP.md) section 1 |
| What is excluded | [`TRACEABILITY-MAP.md`](TRACEABILITY-MAP.md) section 2 |
| What experiment is still pending | [`TRACEABILITY-MAP.md`](TRACEABILITY-MAP.md) section 3 |
| What diagram covers this requirement | [`TRACEABILITY-MAP.md`](TRACEABILITY-MAP.md) section 5 |
| What is still undecided | [`TRACEABILITY-MAP.md`](TRACEABILITY-MAP.md) section 6, or `SRS.md` section 9 |
| What conflicts are known | [`TRACEABILITY-MAP.md`](TRACEABILITY-MAP.md) section 7, or `SRS.md` section 8.1 |
| Where did an input come from | [`SOURCES.md`](SOURCES.md) |
| How do I defend a decision | [`SRS-Reasoning-and-Guide.md`](SRS-Reasoning-and-Guide.md) |

## Current state

| Item | Status |
|---|---|
| Functional requirements | 45 written, 19 Must, 23 Should, 3 Could |
| Non-functional requirements | 30 written, each with a stated reason |
| Use case descriptions | 10 written |
| Activity diagrams | Six functions, twelve canvases. The Authenticate Access pair is drawn and approved, November 17, 2026. Booking customer side exists as a PNG. The remaining canvases are blueprinted and still to draw |
| Data entities | 17 listed, data dictionary started |
| Traceability | Complete in section 7, with the known gaps recorded |
| Excluded or deferred | S5.1, S4.2, S13.2, and S9.5. S9.5 is deferred, not deleted |
| Open decisions | 7, listed in section 9 and in the reasoning guide |

## The rule that governs this document

**Problem, then assumption, then experiment, then result, then requirement.**

A requirement whose experiment pivoted does not exist. Three solutions were excluded for that reason, and the fourth, S9.5, is deferred. Each is recorded in `SRS.md` section 7.2 with its result. This is the method working, not a gap.

## Requirement scheme

| Prefix | Module |
|---|---|
| FR-AC | Access control |
| FR-SC | Service catalog and availability |
| FR-BK | Booking intake and records |
| FR-UP | Schedule updates and notifications |
| FR-CX | Cancellation and advisory |
| FR-PY | Payments and refunds |
| FR-IQ | Inquiries and communication |
| FR-DB | Dashboards and monitoring |
| NFR-* | Non-functional requirements |

Priority: **Must** is validated by a persevere experiment or stated directly by the client. **Should** is supported by survey or interview but not experimentally validated. **Could** is weak evidence and first to cut.

Actors: **Customer** and **Admin**. Admin covers both the owner and the staff for now, by team decision dated November 14, 2026. The owner and staff split returns in a later phase, and the client's restriction is kept as an account level permission flag. The old Manage Login label stays retired.

## Generated indexes

The four generated files are rebuilt from `SRS.md`:

```powershell
python 03-SRS/tools/build_srs_index.py
```

Do not edit them by hand. Edit `SRS.md`, run the generator, then update [`CHANGELOG.md`](CHANGELOG.md). The current baseline is:

```text
FR: 45, NFR: 30, UC: 10, entities: 17
```

## What the STP takes from this SRS

The Software Test Plan, the next document, is filled from here. See [`../05-STP/README.md`](../05-STP/README.md).

- **Test items.** The 45 functional and 30 non-functional requirements. The five main functions in section 5.1 are the top level of the test item list, with units and modules below them.
- **The RTM seed.** Section 7 traces problem, to assumption, to experiment, to requirement. That is the basis for the SE2 Requirements Traceability Matrix, which maps an SRS requirement, to an SDD model, to a test case ID. Keep it current.
- **The excluded and deferred stay out.** Section 7.2 lists the solutions whose experiments pivoted: S5.1, S4.2, and S13.2 are excluded. S9.5 is deferred, not deleted. None become test cases until resolved.
- **The open decisions block test cases.** The seven decisions in section 9 need answers before the STP grows test cases out of them.

## Inputs

The short list is below. The full source map, including what is superseded, is in [`SOURCES.md`](SOURCES.md).

- [`../Validation-Board/ValidationBoard_Final_LeftSide.md`](../Validation-Board/ValidationBoard_Final_LeftSide.md), the 13 problems and their solutions.
- The delivered Validation Board deck, for the 12 experiment results.
- [`../02-Diagrams/SRS/Fishbone-Final.md`](../02-Diagrams/SRS/Fishbone-Final.md), for the causes the requirements address.
- [`../00-Lessons/SRS-Lessons/`](../00-Lessons/SRS-Lessons/), for the use case format and the validation checklist.
- [`../01-Interview/`](../01-Interview/), for client statements.
- [`../Validation-Board/Experiment_Booking Verification and Schedule Updates_Response.md`](../Validation-Board/Experiment_Booking%20Verification%20and%20Schedule%20Updates_Response.md), for the owner and staff survey.
- [`../Validation-Board/Experiment_Travel Booking Inquiry Experience Survey_Response.md`](../Validation-Board/Experiment_Travel%20Booking%20Inquiry%20Experience%20Survey_Response.md), for the customer survey.

## Rules

- Anonymize the client as **Client A**.
- Cite the source on every requirement. No source, no requirement.
- Do not upgrade a priority without new evidence.
- Do not use em dashes, en dashes, or semicolons in deliverable prose.
- Do not hand-edit a generated file.
- Do not build S5.1, S4.2, or S13.2. Do not build S9.5 until it is restated and tested.
- Use Customer and Admin. Admin covers the owner and the staff for now. Do not draw separate Staff or Owner actors until the team reverses the decision.
- Keep the six main functions and the twelve canvases.
- Bars are only for parallel work. Alternative choices use diamonds with one guard per branch.
