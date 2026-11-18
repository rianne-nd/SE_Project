# Fishbone Diagram - FINAL

**Source:** `Fishbone-Diagram-Final-Full.png` and the four branch crops in this folder.
**Transcribed from:** the group's finalized diagram, submitted with the Validation Board work.
**Team:** ABUDA | AQUINO | CIAR | MUÑOZ | NUESTRO | PUNO | REYES | SANTOS. Group 4, Software Engineering, 3ITE.

> **Warning: the business name "Boracay Jade" appears in the Methods branch of the diagram.** All other submission material anonymizes the client as **Client A**. Replace it before the diagram goes into the SRS or SDD. See the issue at the end.
>
> **Supersession note, November 18, 2026.** `fishbone_diagram_root_cause_analysis.md` in this folder is the authoritative transcription of the submitted fishbone image (`figure-1.png` in `../03-SRS/BA-Working/figures/`). Cross-checking against the image caught three structural misgroupings in this file, on the Machines parent-child order, the Measurements nesting, and the Man sub-cause grouping. Where this file and that transcription disagree, the transcription wins.

---

## The head, meaning the effect being analysed

> **Inefficiency in recording and referencing booking records**

---

## Branch 1. Methods

**Cause 1.1. Informal and vaguely defined policies between staff, customers, and service-providers**

| Sub-cause | Detail |
|---|---|
| Policies on payments | No actual consequence in last-minute cancellation or rescheduling of activities |
| Defined policies on work distribution among staff | "Whoever is available", "whoever can take this job/customer" |
| Agreements with service providers | No legally binding contracts and policies between the business and their partner service providers. Last-minute changes on booked activities |

**Cause 1.2. No single written or defined procedure that exists for handling a booking, from inquiry to confirmation**

| Sub-cause | Detail |
|---|---|
| Staff record details into multiple and different media and formats | Board, calendar, messaging apps |
| Unclear if they have a written procedure for handling a booking from inquiry to confirmation | Diagram note: *remove if meron naman, kasi sabi nila "very basic lang"* |
| Unclear if they have a booking record to keep track of booking changes | Booking changes are instead kept and passed around in the group chat |
| Looking for old information is difficult | So staff search conversations or ask whoever handled the booking |

---

## Branch 2. Machines

**Cause 2.1. Use of multiple platforms in recording booking details**

| Sub-cause | Detail |
|---|---|
| Bookings are logged across three different media | Physical boards, booking list calendar, and online chat messages |
| Information isolated in personal messaging apps | Leads to the next factor |

**Cause 2.2. Online chat platforms do not have automatic data synchronization with other tracking records**

---

## Branch 3. Man

**Cause 3.1. Delayed recordings of booking information**

**Cause 3.2. Disconnect in information between staff during customer handoffs**

| Sub-cause | Detail |
|---|---|
| Reliance on informal personal messages or broad group chats | Used to record and pass guest information |

**Cause 3.3. Reliance on photo-based information**

| Sub-cause | Detail |
|---|---|
| Messaging photos of the physical board back and forth | Used to confirm schedule |
| Manual verification habits | Re-asking clients for previously provided details to re-confirm data scattered across chats |
| Manual verification habits | Recording cash payments manually, creating extra administrative steps to log who collected the payments |

---

## Branch 4. Measurements

**Cause 4.1. Vague operational performance metrics**

| Sub-cause | Detail |
|---|---|
| Discrepancy in lists of booking totals | Cancelled or rescheduled bookings are not consistently reflected in totals. Bookings received through some channels are excluded from the count |
| Reliance on self-curated testimonial data (tour reviews) | Biased feedback may hide operational errors or delays. Relies on spontaneous messages and reviews. Service satisfaction measured through promotional social media posts. Constructive criticism or complaints go unrecorded and unmeasured |

---

## Branch coverage

| Branch | Present in the final diagram | File |
|---|---|---|
| **Methods** | Yes | `Fishbone-Branch-Methods.png` |
| **Machines** | Yes | `Fishbone-Branch-Machines.png` |
| **Man** | Yes | `Fishbone-Branch-Man.png` |
| **Measurements** | Yes | `Fishbone-Branch-Measurements.png` |
| **Materials** | No | Not used |
| **Environment (Mother Nature)** | No | Not used |

**Four branches are used, not six.** Materials and Environment are left out. If the rubric expects all six Ms, that is a gap to raise with the professor. For a records and information problem, Methods, Machines, and Measurements carry most of the weight, so four is defensible, but the omission should be a deliberate choice rather than an accident.

---

## How this connects to the Validation Board

| Fishbone branch | Matching Validation Board problems |
|---|---|
| Methods: no written procedure | P3 (verification takes time), P2 (manual verification), P8 (missing details) |
| Machines: multiple platforms, no synchronization | P2 (verification), P4 (schedule updates), A2.1 (fragmentation) |
| Man: delayed recording, handoffs, photo-based, manual verification | P8 (follow up for missing details), P11 (asked repeatedly for the same details) |
| Measurements: vague metrics | Supports P1 and P2, and explains why the client cannot quantify the cost |

---

## Issue to fix before this diagram goes further

**Anonymization.** The Methods branch names the client's business directly:

> "Agreements with service providers → no legally binding contracts and policies between **Boracay Jade** and their partner service providers..."

**Every other document uses "Client A".** Replace the name in the diagram source before the SRS or SDD includes it.

**Second note, for the professor's question:** the diagram itself flags one factor as uncertain, "Unclear if they have a written procedure... (Remove if meron naman kasi sabi nila lang 'Very basic lang')". If the client did say they have a basic procedure, that block should come out, because leaving it in claims something the client denied, which is the same error that got P3 corrected earlier.
