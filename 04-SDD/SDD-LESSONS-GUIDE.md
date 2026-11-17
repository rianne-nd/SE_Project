# SDD Lessons Guide, distilled from the class PDFs

**What this file is.** The rules from every SDD lesson PDF in this folder, extracted once so no session has to re-read the PDFs. Written November 17, 2026 from the text extractions of all eleven files, the two sample images, and `../00-Lessons/Diagram-Rules-From-Weekly-Notes.md`.

**Sources read.** `reference/AppendixC_Software design document.pdf`, `Creating SDD diagrams.pdf`, `Readings for sequence diagram/Sequence diagrams1.pdf` (Larman), `Sequence diagrams2.pdf` (Felici), `Sequence diagrams3.pdf` (Eichberg), and the four class and ER files in `Resources for creaating UML class diagrams and Entity relationship diagrams/`. The original extractions were deleted after distilling. The class PDFs are PowerPoint exports with broken xref tables, so the restricted PDF reader cannot open them. If a re-extract is ever needed, use `python 03-SRS/tools/pdf_extract.py <pdf> <out.txt>`.

---

## 1. The SDD template, from Appendix C

| Section | Content | Figures |
|---|---|---|
| 1. System Overview | Client, background, objectives, functionality, external interface requirements | |
| 2a. Architectural design | How responsibilities are partitioned into subsystems and how they collaborate. **Diagrams must include brief narratives to support it** | D2.1 Detailed use case, D2.2 Swimlane |
| 2b. Decomposition description | In-depth decomposition, system sequence, subsystem model, interface specifications. Subsystem sequence diagrams are shown separately from the general System Sequence Diagram | D2.3 System sequence diagram, D2.4.1 to D2.4.x Subsystem sequence diagram per function |
| 3a. Data description | How entities are stored, processed, organized | D3 E-R diagram |
| 3b. Data dictionary | Entities with types and descriptions, attributes, methods, parameters | Table 3 |
| 4. Component design | Each object member function, local data. Narratives again | D4 Class diagram |
| 5.1 Overview of user interface | Functionality from the user's point of view, feedback shown | |
| 5.2 Screen mockups | Balsamiq or similar. Working screens are SE2 only, not required in SE1 | |

**Module 6 lesson conventions.** One draw.io file named `SDD1 GrpNo - Section`, with **a separate Page per diagram**. That is why our files are `SDD1 Grp4 - 3ITE-`.

---

## 2. Detailed use case, D2.1

- Shows **main functions plus subfunctions**. Includes is part of the function, extends is a subsequent or optional action.
- The direction rule from the weekly notes: the **subfunction points to the main function**.
- Ours is done and approved. Four pages, Combined, Customer, Owner, Staff, in `../02-Diagrams/`.

## 3. Swimlane, D2.2

- A process flow, an activity diagram with lanes, one lane per actor, showing the **actor's interaction with the system**.
- One per main function. Lanes for the actors involved, plus System and API lanes for system work and email.
- Ours: Authenticate Access pair done, November 17, 2026, in this folder.

---

## 4. System Sequence Diagram, D2.3. The rules that matter

From Larman, Felici, and Eichberg:

- An SSD shows, **for one scenario of a use case**, the events that external actors generate, their order, and inter-system events. The **system is a black box**. No internal objects, no methods inside the system.
- Draw the **main success scenario** and the **frequent or complex alternatives**. Map the use case text steps to system events one for one.
- **Participants.** The external actor on the left, `:System` as one black-box lifeline. Our weekly notes add an **API** participant for email and external services, and allow it. The colon and underline mean an instance. Use the **general form** `:Customer`, `:System`, not `3ITE:Customer`.
- **Lifelines** are vertical dashed lines. **Activations** (focus of control) are thin tall rectangles on the lifeline while it processes. Time runs down the page. The horizontal order is by when each participant first takes part.
- **Messages.** A message from an actor goes to the system. **Name states the intention**, `submitCredentials(email, password)`, never a UI word like `clickButton`. Message syntax is `[return=]name(argument: type)`. **Synchronous** messages use a filled arrowhead. **Replies** use a dashed line with the return value named, and are optional when nothing returns. Asynchronous uses an open arrowhead.
- **Frames** (combined fragments) box part of the flow, with the operator in a tab at the top left: `alt` alternatives with one guard per section, `opt` optional single section, `loop` repetition with a guard in square brackets, `ref` content defined on another diagram, `par` parallel, `break`, `neg` invalid, `sd` around a whole diagram.
- System events become **system operations**, which can later carry operation contracts.

### Operation contracts, from Eichberg

| Field | Content |
|---|---|
| Operation | Name and parameters |
| Cross references | Use cases it occurs in |
| Preconditions | Noteworthy assumptions before it runs |
| Postconditions | State after, in **past tense**: instances created, associations formed or broken, attributes changed |

---

## 5. E-R diagram, D3

- Entities, entity types, attributes, domains, keys. A relationship relates two or more entities. A relationship attribute describes the relationship, for example `since`. A role names one end.
- **Our class rules from the weekly notes override the lecture notation.** Use **Crow's Foot**. Show relationships and attributes. **The primary key is underlined**.
- Mapping to tables, useful for the SE2 database diagram. Each entity type becomes a relation. Each relationship becomes a relation with the primary key of each role as foreign keys, plus the relationship attributes. Set-valued attributes need their own table. A one-to-one participation plus key constraint becomes a foreign key in the entity table.
- `IsA` hierarchies mean inheritance. The subtype inherits attributes and the key. Transitive.

## 6. Class diagram, D4

- A **static** structural view. Classes with three compartments, name, attributes, operations.
- Attribute syntax `visibility name: type = initial`, visibility `+ public, - private, # protected`. Operations `visibility name(parameters): return type`, omit the return type for constructors and void.
- Multiplicity on association ends, `*`, `1`, `0..1`, `1..*`, `2..4`.
- Relationship notation from the lectures. Association, solid line. Aggregation, white diamond at the whole. Composition, black diamond at the whole, parts die with it. Dependency, dashed line. Generalization, solid line with a hollow triangle to the superclass, dashed line for interface realization.
- **Our class rules from the weekly notes override.** **One class diagram only.** Three rows. **Do not use Crow's Foot. Do not use a dark filled arrow for association. Do not use a non-filled arrow for inheritance.**
- Finding classes, textual analysis. Common nouns are classes, proper nouns are instances, collective nouns are classes of groups, adjectives are attributes, doing verbs are operations, being verbs are classification, having verbs are aggregation or association.
- Association classes hold an attribute that belongs to two associated classes, for example `grade` between Student and CourseSection.

---

## 7. What our project does with this

- D2.1 done and approved. D2.2 two swimlanes done for Authenticate Access, November 17, 2026.
- D2.3, the System Sequence Diagram. SE1 needs one, actor to system. The Login SSD is drawn from the approved R-5.1a and R-5.1b canvases and UC-01. One SSD covers the login flow with the Customer as the actor, since the Staff/Owner flow is the same minus the create-account fragment.
- Narratives. Every figure needs one to three short paragraphs under the caption, saying what the process is, what the decisions mean, and which FR and UC it satisfies.