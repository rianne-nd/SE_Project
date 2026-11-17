# SRS Reasoning and Guide

**Purpose:** explain how the SRS was built, why each decision was made, and what you need to decide before submitting it. Read this before defending the document.

---

## 1. What the lessons actually taught

You dropped five lesson files. They do not all say the same kind of thing, which matters when you decide what goes in the SRS.

| Lesson file | What it actually is | What it contributes to the SRS |
|---|---|---|
| `Writing the SRS_UML Diagrams.pdf` | 33 slides on requirements analysis, then UML. Covers use cases, activity diagrams, swimlanes, class diagrams, sequence diagrams, and one slide of requirements validation questions | The **validation checklist** in SRS section 8 is taken almost directly from it |
| `UseCases.ppt` | Use case theory. Actors, main flow, extensions, include and extend, use case versus scenario | The **format of each use case description** in section 5.2 |
| `SSE.ppt` | Despite the name, this is an **activity diagram** lecture. Branches, forks, joins, swimlanes | The **activity diagram section** 5.3 and the swimlane reference |
| `ActivityDiagrams1.ppt` | Activity diagram basics. Action states versus activity states, initial and final states | Section 5.3 wording |
| `ActivityDiagrams2.ppt` | Activity diagrams, chapter 8 level. More on forks, joins, and partitioning | Section 5.3 |
| `04-SDD/reference/AppendixC_Software design document.pdf` | **Not an SRS source.** This is the SDD template with its required figures D2.1 to D5.2 | Section 5.4 lists the gaps so the SDD can pick them up |

**What the lessons do not give you: an SRS template.** There is no prescribed section list for the SRS the way AppendixC prescribes one for the SDD. So the structure had to be chosen deliberately. Section 3 below explains the choice.

---

## 2. The one rule that drove the whole document

Every functional requirement had to survive this chain:

> **Problem, then assumption, then experiment, then result, then requirement.**

That is not decoration. It produces a hard consequence that shapes the whole SRS:

**A requirement whose experiment pivoted must not exist.**

Four experiments pivoted. Each one tells you the team was about to build something the client does not need. Three solutions are excluded, and a fourth is deferred:

| Solution | Status and why |
|---|---|
| S5.1 | **Excluded.** Experiment 1 pivoted at 0 of 5. Customers wait under an hour, so a speed fix solves nothing |
| S4.2 | **Excluded.** Experiment 4 pivoted at 0 of 1. App switching did not cost the 15 minutes the criterion required |
| S13.2 | **Excluded.** Experiment 10 pivoted at 0 percent. Guests pay cash on arrival, so mass refunds do not exist |
| S9.5 | **Deferred, not deleted.** Experiment 12 pivoted, but the assumption was phrased negatively, so it needs restating before it can be traced |

**Be ready for this question in a defense.** Somebody will ask why the SRS has fewer features than the board. The answer is that the board records what was proposed, the experiments record what survived, and the SRS records only what survived. That is the method working.

---

## 3. Why the SRS has this structure

The structure is a deliberate hybrid. Here is the reasoning.

| Section | Why it exists | Why in this order |
|---|---|---|
| 1. Introduction | Purpose, scope, definitions, references | A reader who does not know Boracay or the business cannot read requirement 30 |
| 2. Overall description | The business, the users, the constraints, the assumptions | Requirements make no sense without knowing who does what and what is forbidden |
| 3. Functional requirements | 45 numbered, prioritised, sourced requirements | The core |
| 4. Non-functional requirements | Performance, security, privacy, usability | The lessons warn that not every NFR applies. Only the ones with a stated reason are included |
| 5. System models | Use case diagram, ten use case descriptions, five functions drawn as ten activity canvases | The lessons treat models as part of requirements, not as appendices |
| 6. Data requirements | 17 entities and a first-cut data dictionary | Gives the SDD its E-R diagram and data dictionary inputs |
| 7. Traceability | Problem to requirement, exclusions, pending experiments | Proof that nothing was invented |
| 8. Validation | The lesson checklist, answered. Conflicts and test methods | Shows the document was reviewed, not just written |
| 9. Open decisions | Seven items the team must settle | Honesty. Pretending these are decided would fail a defense |

**Why not copy a textbook IEEE 830 layout exactly?** Because two things would break. First, IEEE 830 has no place for a pivot, so the excluded features would have nowhere to be justified. Second, the traceability chain back to a Validation Board experiment is the strongest part of this project, and a generic template buries it. The structure above keeps the evidence chain visible on every row via the **Source** column.

---

## 4. How the functional requirements were derived

The starting point was **not** the problems. It was the **solutions**.

Here is why. A problem is a complaint. A solution is a proposed capability. The SRS specifies capabilities. So the mapping is:

> One solution becomes one functional requirement.

The Validation Board already pairs assumptions to solutions one to one, which the PM and the professor both insisted on. Reusing that pairing means the SRS inherits a tested structure rather than a new one.

**Worked example.** Problem P9 says staff find it hard to identify and notify every customer affected by one cancellation. Its assumptions are A9.1, A9.2, A9.3. Their solutions are S9.1, S9.2, S9.3. Those become FR-UP-01, FR-UP-03, and FR-UP-02. Each row in section 7.1 shows the full chain, so a reader can walk backwards from any requirement to the client's own words.

### Where the one-to-one rule was deliberately broken

Three places. Each break is a judgement, and each is defensible.

**1. S2.1 and S3.1 were treated as one core capability with two functions.** S2.1 is a searchable cloud ledger. S3.1 is a digital booking record searchable by name, date, and pax. They describe the same data store from two angles. Rather than write two requirements for one thing, FR-BK-03 specifies the record and FR-BK-04 specifies the search on it.

**2. S10.3 supports two requirements.** The cost summary appears in FR-BK-02, because the customer must see it before submitting, and again in FR-PY-01, because it is also a payment record. That is one solution serving one assumption, with two points in the flow where it must appear.

**3. Five requirements came from outside the Validation Board.** They are real, but they were not on the board:

| Requirement | Where it came from | Why it is in the SRS anyway |
|---|---|---|
| FR-AC-01, FR-AC-02 | The Login activity diagram and the use case Login | The system cannot exist without authentication. The board never needed to test it |
| FR-AC-03, FR-AC-04 | The client stated that payment and guest records must be restricted | A direct client requirement, not an assumption. The fishbone Man branch shows manual payment logging |
| FR-UP-09 | The swimlane diagram shows "send email notifying customer of booking status" as a step | The team already designed it |
| FR-PY-04 | The fishbone Man branch names "recording cash payments manually" as an extra administrative step | Comes from the finalized fishbone, not the board |

**Defend this openly.** Say the board covers the pain points, and a small number of system-level requirements come from the client statement and the fishbone. Do not pretend the board produced all 45.

### How priority was assigned

| Priority | Rule applied |
|---|---|
| **Must** | Either a completed experiment said persevere, or the client stated it directly as a constraint |
| **Should** | Supported by survey data or a client statement, but no experiment was completed |
| **Could** | Weak or partial evidence. First to cut |

That produces 19 Must, 23 Should, and 3 Could. **The high Should count is honest, not lazy.** Only five experiments persevered, and the team has twelve problems. Most features therefore rest on survey and interview evidence rather than an experiment. Hiding that by marking everything Must would be the mistake.

---

## 5. The judgement calls, and the reason for each

These are the decisions a grader or the client may question. Each is here with its reasoning so you can answer without guessing.

### 5.1 Why the use case diagram in the folder was not simply adopted

The existing diagram has two actors, **Admin** and **Customer**, and four use cases. It is usable but incomplete in one important way. It treats the owner and staff as one Admin.

The business has different permissions for each. The client said payment records should be visible only to authorized people. A staff member approving a booking and an owner managing the catalog are different powers.

**The team decided to keep Admin as one actor for now.** Admin covers both the owner and the staff, and the split returns in a later phase. The client's restriction is preserved as an account level permission flag, so only an owner level Admin account manages the catalog and sees payment records. Section 2.2 states this. The diagram therefore keeps two actors, Customer and Admin, and the redraw is small.

### 5.2 Why a payment use case was added

The existing diagram has no payment use case, yet the fishbone names manual payment logging as an extra administrative step, and the client takes cash on arrival for every service.

Without a payment use case, FR-PY-01 to FR-PY-05 have nothing to hang from. UC-05 was added.

### 5.3 Why the data entities look larger than the feature list

Seventeen entities is more than the 45 requirements appear to need at first glance. The reason is the audit requirement. Once every status change must record who did it and when (NFR-AUDIT-01), and every notification must record whether it sent (NFR-REL-03), the `AuditEntry` and `Notification` entities become necessary even though no single feature names them.

`Manifest` is there because the paper manifest is the key operational document today and its fields are known exactly, name, age, sex, origin, hotel.

### 5.4 Why "email" is flagged as the biggest risk

Look at the sources of the notification requirements. S1.1, S9.3, S10.1, S11.1, and S12.2 all say **email**. But the customer survey shows customers reach travel businesses through **social media messaging** and messaging apps. The client himself works through Messenger.

So the solutions assume a channel the evidence does not clearly support. The SRS does not hide this. It is **AS-01** in section 2.5, restated in section 8.1, and listed as open decision 1 in section 9.

**Do not let this slide.** If the team ships email-only notifications, the cancellation notices may never be read, which is the exact failure the system exists to prevent.

### 5.5 Why there is no online payment requirement

This is the cleanest decision in the document. The client takes no deposit for services. Guests pay cash on arrival. Experiment 10 measured this and pivoted at 0 percent.

So the system records proof of payment and tracks refund status. It never processes money, never stores card data, and never needs PCI-style compliance. **That removes a large amount of risk from the project and should be said out loud.**

### 5.6 Why the NFRs carry a "Why" column

The lesson says not every NFR applies and the developers must choose based on the system. A bare list of quality attributes is not a decision, it is a wish. Each NFR here names the client fact that makes it matter. If somebody asks "why 99 percent availability", the answer is in the table: the operating day runs from 6 to 22 and bookings arrive throughout it.

### 5.7 Why performance targets have numbers

The client gave no volume figures, and the survey gives a useful reference point, 5 to 10 minutes to log one update, and 1 to 3 hours to coordinate a mass cancellation.

So the targets are set against those observed manual times rather than invented. NFR-PERF-01 at 2 seconds replaces a 5 to 10 minute manual search. NFR-PERF-04 at 10 seconds for 50 bookings replaces hours of one-by-one messaging. **That is how you defend a number you were not given: derive it from the measured manual baseline.**

---

## 6. What you must decide before submitting

Seven items are unresolved. Five need a person, not research.

| # | Decision | Who should decide | Why it blocks |
|---|---|---|---|
| 1 | **Notification channel.** Email, Messenger, or both | The team, then confirm with the client | Four requirement groups depend on it. This is the highest-risk item in the SRS |
| 2 | **S4.1: red dot indicator, or structured-field entry** | The team | The final left side and the delivered deck say different things. The SRS follows the left side |
| 3 | **S9.5: build it or not** | The team, with the experiment result in hand | The assumption is phrased negatively so the pivot is ambiguous |
| 4 | **Run Experiments 5, 6, 7, or accept them as untested** | The team | Three requirement groups currently rest on untested assumptions |
| 5 | **Peak-season booking volume** | The client | Needed to make NFR-SCALE-01 and NFR-PERF-01 concrete |
| 6 | **Owner and Staff as one role or two. DECIDED.** | The team | Closed. One actor, Admin, with an account level owner or staff flag. The split returns in a later phase |
| 7 | **Anonymization.** The real business name is in the fishbone and in slide 1 of the deck | Whoever owns those files | Any document that inherits them leaks the client identity |

**If you only settle one, settle number 1.** It changes the most requirements and it is the assumption most likely to fail in practice.

---

## 7. Questions you should expect, with answers

| Question | Answer |
|---|---|
| "Why does the SRS have fewer features than the Validation Board?" | The board lists what was proposed. The experiments tested which parts were real. Four pivoted. Three solutions were removed, and the fourth, S9.5, is deferred. Section 7.2 lists each with its result |
| "Where is the proof for requirement FR-BK-03?" | Section 7.1, the row for P2 to A2.1 to S2.1 to Experiment 2, which returned 100 percent persevere. Six of six respondents check both physical and digital records |
| "Why is this requirement only Should?" | Because no experiment completed for its assumption. Section 7.3 says what happens to it if the pending experiment fails |
| "Why no online payment?" | The client takes no deposit for services and collects cash on arrival. Experiment 10 confirmed it by pivoting at 0 percent. The system records proof, it does not process money |
| "Why 17 entities for 45 requirements?" | The audit and notification requirements need their own entities. Section 5.3 of this guide explains which ones and why |
| "Is this traceable to what the client said?" | Yes. The Source column on every requirement names the problem, and section 7.1 walks back to the assumption and the experiment |
| "What is the weakest part of this document?" | The email assumption, AS-01. The solutions specify email but the customers live in Messenger. It is stated openly rather than buried |
| "What is still missing?" | Section 5.4 lists eight SDD figures that do not exist yet. Section 9 lists seven open decisions |

---

## 8. What the SDD will need from this SRS

The SDD template asks for eight figures. The SRS gives the content for most of them, so the SDD becomes a drawing exercise rather than a discovery exercise.

| SDD requirement | What the SRS already provides |
|---|---|
| Figure D2.1 Detailed use case | The text use case model in 5.1, and ten use case descriptions in 5.2 |
| Figure D2.2 Swimlane | Ten activity canvases across five functions in 5.3 give the process flows. The SDD adds five swimlanes, one per function, with the actor lanes that the SRS canvases deliberately omit |
| Figure D2.3 System sequence diagram | Derivable from the use case main flows |
| Figure D2.4.x Subsystem sequence diagrams | The eight module prefixes in 3.1 suggest the subsystems |
| Figure D3 E-R diagram | The 17 entities and their keys in 6.1 and 6.2 |
| Table 3 Data dictionary | A first cut in 6.2, ready to extend |
| Figure D4 Class diagram | Derivable from the entities plus the behaviour in section 3 |
| Section 5.2 Screen mockups | Derivable from the use cases plus the permission matrix in 2.2 |

**The screens follow the permission matrix.** Build the customer screens from UC-01 to UC-05, the staff screens from UC-04 to UC-08, and the owner screens from UC-10 and the dashboards. That mapping is why section 2.2 exists.

---

## 9. How to keep this document honest

Three habits, carried from the Validation Board:

1. **Never add a requirement without a source row in section 7.1.** If it has no problem behind it, it is a feature nobody asked for.
2. **Never upgrade a priority without an experiment.** Changing a Could to a Must means new evidence, not a preference.
3. **When a requirement is cut, write down why.** Section 7.2 is the record. A defended exclusion is stronger than a silent deletion.
