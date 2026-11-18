# Fishbone Diagram — Root Cause Analysis

> **Problem Statement (Effect):** Inefficiency in recording and referencing booking records

**Status:** **Finalized.** Transcribed directly from `figure-1.png` and cross-checked against `Fishbone-Final.md`.  
**Team:** ABUDA | AQUINO | CIAR | MUÑOZ | NUESTRO | PUNO | REYES | SANTOS  
**Course / Section:** Group 4 – Software Engineering | 3ITE

> **Repository note, November 18, 2026.** The transcription source image is held as `../03-SRS/BA-Working/figures/figure-1.png`. This file now sits beside `Fishbone-Final.md` in `02-Diagrams`. Where the two disagree, this transcription wins, per the grouping corrections at the end of this file.

> **Pre-SRS / SDD Cleanup Alerts:**
> 1. **Client Anonymization:** The **Methods** branch currently mentions **"Boracay Jade"** by name. Replace this with **Client A** before embedding the diagram or text into the SRS or SDD.
> 2. **Draft Note Left on Diagram:** The **Methods** branch still includes the internal team note: `"(Remove if meron naman kasi sabi nia lang “Very basic lang”)"`. Verify with your interview notes and strip the parenthetical note (or the entire card if a basic written procedure exists) before final documentation.

---

## Diagram Overview

| Branch (4Ms) | Position | Primary Causes (Along Bone) | Arrow-Linked Sub-Causes | Core Operational Theme |
|---|---|---|---|---|
| **1. Methods** | Top-Left | 2 *(+ 3 unlinked spine-level cards)* | 4 | Informal policies, missing written SOPs, and ad-hoc chat tracking |
| **2. Machines** | Top-Right | 2 | 2 | Fragmented media (boards, calendar, chat) with zero auto-sync |
| **3. Measurements** | Bottom-Left | 3 | 6 | Vague KPIs, inconsistent booking counts, and biased review tracking |
| **4. Man** | Bottom-Right | 5 | 3 | Delayed logging, staff handoff gaps, photo-based checks, and manual re-verification |
| **Total** | — | **12** *(+ 3 unlinked Methods cards)* | **15** | — |

*(Note: **Materials** and **Environment / Mother Nature** are intentionally omitted, as the root causes center on information systems, workflows, personnel habits, and metrics.)*

---

## Detailed Branch Breakdown

### 1. Methods *(Top-Left Branch)*

#### Primary Cause 1.1 — Informal and vaguely defined policies between staff, customers, and service-providers
* *Connects via branching arrow to:*
  * **Policies on payments:** No actual consequence in last-minute cancellation or rescheduling of activities.
  * **Defined policies on work distribution among staff:** *"Whoever is available"*, *"whoever can take this job/customer"*.
  * **Agreements with service providers:** No legally binding contracts and policies between ~~Boracay Jade~~ **[Client A]** and their partner service providers; last-minute changes on booked activities.

#### Primary Cause 1.2 — No single written/defined procedure that exists for handling a booking, from inquiry to confirmation
* *Connects via direct arrow to:*
  * **Multi-format recording:** Staff record details into multiple and different media and formats (board, calendar, messaging apps).

#### Additional Methods Factors *(Placed horizontally along the spine under Methods without direct connector arrows)*
* **Unclear inquiry-to-confirmation SOP:** Unclear if they have a written procedure for handling a booking from inquiry to confirmation. *(Diagram draft note: "Remove if meron naman kasi sabi nia lang 'Very basic lang'")*
* **Unclear change-tracking record:** Unclear if they have a booking record to keep track of booking changes. Booking changes are instead kept and passed around in the group chat.
* **Difficulty retrieving past records:** Looking for old information is difficult, so staff search conversations or ask whoever handled the booking.

---

### 2. Machines *(Top-Right Branch)*

#### Primary Cause 2.1 — Use of multiple platforms in recording booking details
* *Connects via direct arrow to:*
  * **Three disconnected media:** Bookings are logged across three different media: physical boards, booking list calendar, and online chat messages.

#### Primary Cause 2.2 — Information isolated in personal messaging apps
* *Connects via direct arrow to:*
  * **Lack of synchronization:** Online chat platforms do not have automatic data synchronization with other tracking records.

---

### 3. Measurements *(Bottom-Left Branch)*

#### Primary Cause 3.1 — Vague operational performance metrics
* *(Standalone primary cause along the Measurements bone)*

#### Primary Cause 3.2 — Discrepancy in lists of booking totals
* *Connects via branching arrow to:*
  * **Inconsistent cancellation/reschedule counts:** Cancelled or rescheduled bookings are not consistently reflected in totals.
  * **Omitted booking channels:** Bookings received through some channels are excluded from the count.

#### Primary Cause 3.3 — Reliance on self-curated testimonial data (tour reviews)
* *Connects via branching arrow to:*
  * **Hidden operational issues:** Biased feedback may hide operational errors or delays.
  * **Ad-hoc review collection:** Relies on spontaneous messages and reviews.
  * **Promotional bias:** Service satisfaction measured through promotional social media posts.
  * **Unlogged complaints:** Constructive criticism or complaints about services go unrecorded and unmeasured.

---

### 4. Man *(Bottom-Right Branch)*

#### Primary Cause 4.1 — Delayed recordings of booking information
* *(Standalone primary cause along the Man bone)*

#### Primary Cause 4.2 — Disconnect in information between staff during customer handoffs
* *(Standalone primary cause along the Man bone)*

#### Primary Cause 4.3 — Reliance on informal personal messages or broad group chats to record and pass guest information
* *(Standalone primary cause along the Man bone)*

#### Primary Cause 4.4 — Reliance on Photo-Based Information
* *Connects via direct arrow to:*
  * **Board photo messaging:** Messaging photos of the physical board back and forth to confirm schedule.

#### Primary Cause 4.5 — Manual Verification Habits
* *Connects via branching arrow to:*
  * **Repeated customer questioning:** Re-asking clients for previously provided details to re-confirm data scattered across chats.
  * **Manual cash payment logging:** Recording cash payments manually, creating extra administrative steps to log who collected the payments.

---

## Traceability to `ValidationBoard.md`

| Fishbone Branch & Root Cause | Linked Validation Board Problems & Assumptions |
|---|---|
| **Methods:** No single written procedure; changes passed in group chat; searching old info | **P2** (manual verification), **P3** (checking handwritten records), **P4** (monitoring schedule changes), **A4.1** (updates buried in chat) |
| **Machines:** Multiple platforms (board, calendar, chat) with zero auto-sync | **P2**, **A2.1** (decentralized/paper-based recordkeeping), **A4.2** (navigating multiple digital apps) |
| **Man:** Delayed recording, staff handoff disconnect, photo-based board checks, manual verification habits | **P1** (monitoring coordination), **P8** (missing details), **P10** (proof of payment tracking), **P11** (asked repeatedly for same details) |
| **Measurements:** Vague metrics, discrepant booking totals, unmeasured complaints | **P1**, **P2**, **P13** (tracking cancellations and refund totals accurately) |

---

## Grouping Corrections Made vs. `Fishbone-Final.md`

Cross-checking `Fishbone-Final.md` against `figure-1.png` caught three structural misgroupings that have been corrected in this file:
1. **Machines:** Reversed the parent-child relationship on the second pair so **Information isolated in personal messaging apps** is the primary cause pointing to **Online chat platforms do not have automatic data synchronization with other tracking records** (matching the `←` arrow in `figure-1.png`).
2. **Measurements:** Separated **Vague operational performance metrics**, **Discrepancy in lists of booking totals** (2 sub-causes), and **Reliance on self-curated testimonial data** (4 sub-causes) into three distinct primary causes along the bone rather than nesting the latter two under the first.
3. **Man:** Separated the five distinct primary causes along the bone (**Delayed recordings**, **Disconnect during handoffs**, **Reliance on informal messages/group chats**, **Reliance on Photo-Based Information**, and **Manual Verification Habits**) so **Manual Verification Habits** properly stands as its own primary cause branching into its two sub-causes.