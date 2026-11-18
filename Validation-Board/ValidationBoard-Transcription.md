# Validation Board, full transcription

**What this file is.** The written transcription of the final Validation Board, so that a
person or an AI agent can read the board without opening an image. The board images stay
the formal artefact. This file is the searchable version.

**Authority.** The board content here is transcribed from `ValidationBoard_Final_LeftSide.md`
and the results table in `ValidationBoard.md`. The rendered images are
`ValidationBoard-Final-Board.png` for the whole board and `ValidationBoard_Final_RightSide_1.png`
and `_2.png` for the right side alone.

**Artefact note, November 18, 2026.** The submitted board slides display **Experiments 1 to 5**, with extended learning stickies for Experiments 2 and 5. `validation_board_current_state.md` in this folder is the authoritative transcription of those slides. The twelve experiments in section 3 are the working experiment record that the delivered deck presented and that the SRS evidence chain (`../03-SRS/SRS.md` section 7.1) is built on. Experiments 6 to 12 are not on the submitted board slides.

**How to read the board.** Start at the left. Brainstorm with stickies. Pull a column to the
right to start an experiment. The left side records what the team believes. The right side
records what the team tested and what it learned.

---

## 1. The actors on the board

| Column | Who |
|---|---|
| Owner | The business owner, who runs the business and monitors bookings and payments |
| Staff | The staff who answer inquiries, record bookings, and coordinate with providers |
| Customer | The guest who books a service |

---

## 2. The left side

### 2.1 Problems

| Role | # | Problem, in the user's own words |
|---|---|---|
| Owner | P1 | I find it challenging to monitor all the ongoing coordination between clients and service providers |
| Owner | P2 | We spend a considerable amount of time manually verifying customer booking details |
| Owner | P7 | I spend a lot of time re-coordinating bookings affected by the same cancellation notice |
| Owner | P13 | I find it difficult to track and process refunds for guests affected by sudden cancellations due to Coast Guard advisories |
| Staff | P3 | Verifying a booking takes time because some records are handwritten and must be checked one by one |
| Staff | P4 | I need a more streamlined way to monitor and update schedule changes |
| Staff | P8 | I have to follow up with customers for missing details, which delays the booking process |
| Staff | P9 | I find it difficult to identify and notify all customers affected by the same cancellation notice |
| Customer | P5 | I currently rely on manual replies when I reach out, rather than receiving automated responses |
| Customer | P6 | I find it challenging to navigate their social media platform and locate complete information about the services |
| Customer | P10 | I have difficulty finding which payment methods I can use and how to submit my proof of payment before confirming a booking |
| Customer | P11 | I am asked repeatedly to provide the exact same booking details multiple times during the booking process |
| Customer | P12 | I experience delays in getting my bookings or activity availability confirmed during peak hours or busy seasons |

**Thirteen problems in total**, four for the Owner, four for Staff, and five for the Customer.
P5 has a second wording, recorded as P5.2: having to send follow-up messages, slow or unclear
customer service, and not knowing whether the message was received at all.

### 2.2 Riskiest assumptions

| Role | Assumption |
|---|---|
| Owner | **A13.1** Refund details are recorded separately, making it difficult to track whether refunds are still pending or have already been completed |
| Staff | **A8.4** The delay in logging bookings happens because staff send incomplete requests that do not ask for all the necessary details upfront |
| Staff | **A9.5** A one-way cancellation notice will not reduce staff workload because affected guests immediately reply with follow-up requests, for a reschedule, a refund, or an alternative activity |
| Staff | **A8.3** Because the booking cannot proceed until the missing details arrive, the delay comes from waiting on the customer rather than from staff work |
| Customer | **Blank. This cell is still empty.** |

### 2.3 Solutions

Solutions carry an identifier that ties back to the problem they answer, in the form S plus the
problem number plus a sequence. A solution marked with an experiment number was the one pulled
to the right side to be tested.

**Owner**

| # | Solution |
|---|---|
| S1.1 | Automatic inquiry acknowledgment informing customers that their message has been received |
| S1.2 | Dashboard showing booking confirmation status and pending follow-ups |
| S1.3 | A simple indicator badge on the owner's view, color-coded by how long a booking has been pending supplier confirmation |
| S2.1 | Searchable cloud ledger holding customer names, booking details, selected services, assigned service providers, and confirmation status |
| S2.2 | A standardized booking form that captures selected services, travel dates, and guest counts |
| S2.3 | An admin view filter that highlights incomplete fields, such as hotel name or pax count |
| S7.1 | Mass broadcast messaging. Tag bookings by date and send a single-click bulk notification to all affected guests during a Coast Guard advisory |
| S7.2 | A reminder that alerts staff to follow up with a supplier when alternative arrangements remain unconfirmed after one business day |
| S13.1 | Refund status labels, Pending Review, Approved, Processing, and Completed |
| S13.2 | A refund summary listing all bookings affected by a cancellation, each customer's total payments, refunds already issued, and the automatically calculated remaining refund due |
| S13.3 | An advisory management section that lets staff select the water activities and dates affected by a Coast Guard advisory. The system highlights the affected bookings at the top of the booking list |

**Staff**

| # | Solution |
|---|---|
| S3.1 | A digital booking record that can be searched or sorted by guest name, date, and pax |
| S3.2 | A booking slot lookup. Staff select an activity with the customer's desired date, time, and group size. The lookup shows whether the slot is full, how many slots remain, and a warning when the remaining slots cannot accommodate the required pax |
| S4.1 | A visual indicator, a red dot and a highlight, on a booking in the centralized record to notify staff that it was updated in the previous 24 hours |
| S8.1 | An entry form when creating a booking record for a customer that contains all required guest information fields (and optional notes) before they can proceed with creating their itinerary |
| S8.2 | A dashboard tab for incomplete bookings that shows how many days a customer has been on standby, helping staff spot and follow up on older requests first |
| S9.1 | A dashboard feature with checkboxes that lets staff select multiple bookings at once to change their booking status, for example mark as Pending Reschedule, or shift them to a new date without editing each record individually |
| S9.2 | An option for staff to automatically inform customers with affected itineraries due to weather suspensions by entering canceled dates. Affected bookings are identified and an email is sent to inform the customer and offer replacement activities |
| S9.3 | Batch notification via email that sends the change to all affected guests |
| S9.5 | Interactive cancellation message with preset reply options, Reschedule, Refund, or Alternate Activity, that automatically logs the guest's choice on the booking record. Deferred, see the SRS |

**Transcription correction, November 18, 2026.** The earlier version of this table listed only
S8.4. The final left side, `ValidationBoard_Final_LeftSide.md`, carries S8.1 and S8.2 but no
S8.3, S8.4, or S8.5. S8.4, an inquiry template for staff, appears only in the archived canvas
draft and in the experiment 11 row. Experiment 11 tested A8.4, and the SRS evidence chain
currently pairs it with A8.2 and S8.2. That conflict is recorded in `SRS.md` section 8.1 and in
`TRACEABILITY-CHECKLIST.md`.

**Customer**

| # | Solution |
|---|---|
| S5.2 | An online inquiry form that requires service, preferred date, guest count, and contact details before submission |
| S5.3 | An FAQ section that answers common booking questions without waiting for a staff reply |
| S6.1 | Online service catalog for available services and activities |
| S6.2 | A guided booking process with clear steps and a progress indicator |
| S6.3 | A review section for completed bookings, with ratings, photos, and dates |
| S6.4 | Activity filters by budget, duration, and age suitability |
| S10.1 | A confirmation email with payment instructions and stating where to submit proof of payment |
| S10.2 | A form-based payment upload page |
| S10.3 | A booking cost summary showing the itemized total and the accepted payment methods before confirmation |
| S11.1 | A reservation acknowledgment that summarizes the customer's saved details |
| S11.2 | An automatic update on the staff-side booking table when customers book, reschedule, or cancel |
| S12.1 | Read-only live slot availability with color-coded badges in the service catalog |
| S12.2 | An email confirming that a booking request is being reviewed, with an estimated response time |
| S12.3 | A full-capacity toggle in the admin dashboard that updates the customer-facing catalog when a provider reports a slot full |

### 2.4 Assumptions, in full

**Owner:** A1.1 inquiry response time correlates with purchase likelihood. A1.2 the owner
checks individual supplier conversations for confirmation status. A1.3 the owner cannot tell
from a booking list whether a booking is lagging, because supplier updates live only in the
chats between particular staff and suppliers. A2.1 verification time is tied to decentralized
paper-based records. A2.2 staff manually check whether services, dates, and guest counts match
the request. A2.3 the owner or staff manually double-check every booking detail before passing
it to a provider. A7.2 the owner must wait for service providers to confirm alternative arrangements before finalizing changes with guests. A13.1 refund details are recorded separately. A13.2 staff must check each
affected booking individually for the amount paid and the refund due. A13.3 staff spend
unnecessary time untangling package itineraries to see which activities an advisory affects.

**Staff:** A3.1 handwritten records cannot be searched by name or date, so each record must be
read. A3.2 manual verification becomes delayed and error-prone at peak season. A4.1 staff
overlook updates sent by other staff because they are buried under other messages. A4.2
navigating between multiple applications increases recording time. A8.1 information given in
the chat is often incomplete, so staff ask again. A8.2 staff lose track of pending bookings
when incomplete inquiries get buried under new messages. A9.1 there is no option to update all
affected bookings at once. A9.2 the time to handle a mass cancellation scales with the number
of guests. A9.3 the time in a mass cancellation is spent messaging each guest, not updating the
bookings.

**Customer:** A5.1 customers do not find waiting for manual replies helpful. A5.2 customers wait
for staff to say which details to provide. A5.3 customers write outside office hours expecting a
next-day reply. A6.1 customers prefer to navigate services themselves. A6.2 customers cannot
easily identify the steps needed to book. A6.3 customers doubt the authenticity of static social
media posts without verified photos. A10.1 booking information does not clearly explain where
customers should submit proof of payment. A10.2 customers are willing to upload proof of payment
through an automated form. A10.3 customers want to know the price and the payment methods before
confirming. A11.1 customers expect their details to be reused without being asked again. A11.2
customers experience delays because staff transfer information between records by hand. A12.1
customers expect availability to be confirmable in real time. A12.2 customers may abandon a
booking if confirmation is slow. A12.3 customers assume the agency can see providers' live slot
capacity.

---

## 3. The right side, the twelve experiments

> The submitted board's right side carries Experiments 1 to 5. This section records the working twelve, kept for the SRS evidence chain. See the artefact note at the top.

**Tested so far:** A5.1, A2.1, A7.1, A4.2, A3.1, A10.2, A6.1, and A10.3.

| # | Role | Problem | Riskiest assumption | Result |
|---|---|---|---|---|
| 1 | Customer | P5 | A5.1 | **0/5 PIVOT** |
| 2 | Owner and Staff | P2 | A2.1 | **100 percent PERSEVERE** |
| 3 | Owner | P7 | A7.1 | **PERSEVERE**, more than 6 bookings affected |
| 4 | Staff | P4 | A4.2 | **0/1 PIVOT** |
| 5 | Staff | P3 | A3.1 | Blank |
| 6 | Customer | P10 | A10.2 | Blank |
| 7 | Customer | P6 | A6.1 | Blank |
| 8 | Customer | P10 | A10.3 | **4/5 PERSEVERE** |
| 9 | Customer | P5.2 | A5.2 | **3/5 PERSEVERE** |
| 10 | Owner | P13 | A13.2 | **0 percent PIVOT** |
| 11 | Staff | P8 | A8.4 | **PERSEVERE** |
| 12 | Staff | P9 | A9.5 | **PIVOT** |

### Experiment details

**1. Customer, P5, assumption A5.1. 0/5, PIVOT.**
Success criterion, three of five customers say they wait more than 24 hours for a reply. The
result was zero of five. Learning, customer frustration is driven more by unclear trip
information than by wait times. Most customers get a reply within an hour, which is not long
enough to be frustrating.

**2. Owner and Staff, P2, assumption A2.1. 100 percent, PERSEVERE.**
Success criterion, at least half of the records for the past month are opened. Every respondent
checks both paper books and digital records, two to four sources, which delays verification and
lets information be missed. Reviewing the physical records adds time because staff must check
the boards or wait for a photograph of the updated board to be forwarded.

**3. Owner, P7, assumption A7.1. PERSEVERE, more than 6 bookings.**
Success criterion, the last cancellation affected more than five bookings or took over an hour to
coordinate. Frequent Coast Guard advisories, four or more a year, cause mass cancellations
where messaging guests by hand and processing refunds is the main bottleneck.

**4. Staff, P4, assumption A4.2. 0/1, PIVOT.**
Success criterion, it takes more than 15 minutes to transfer an update from the chat app to the
main record. Learning, task duration is not the bottleneck. Staff frustration comes from manual
booking errors and disorganization, not from how long a task takes.

**8. Customer, P10, assumption A10.3. 4/5, PERSEVERE.**
Success criterion, three of five say they want to know prices and total cost immediately.
Learning, cost transparency helps customers budget. Hidden fees cause hesitation. A displayed
price breakdown moves customers toward the transaction. Clear payment instructions remove
confusion.

**9. Customer, P5.2, assumption A5.2. 3/5, PERSEVERE.**

**10. Owner, P13, assumption A13.2. 0 percent, PIVOT.**
A pivot at zero keeps no solution, so the P13 solution cells are blank.

**11. Staff, P8, assumption A8.4. PERSEVERE.**

**12. Staff, P9, assumption A9.5. PIVOT.**
A9.5 is phrased negatively, so the pivot reads as support for the opposite, that bulk
notification alone is enough. S9.5 stays deferred.

**Experiments 5, 6, and 7 have no recorded result and no learning row.** Those three are the
remaining gaps on the right side.

---

## 4. What the board establishes

- **Eight of twelve experiments have a result.** Four are blank, experiments 5, 6, and 7.
- **Three pivots:** experiment 1 on reply wait time, experiment 4 on task duration, and
  experiment 10 on refund tracking by the owner.
- **Five persevere results:** experiments 2, 3, 8, 9, and 11. Experiment 3 exceeded its
  threshold with more than six affected bookings.
- **Experiment 12 pivoted**, which supports one-way bulk notification and keeps S9.5 deferred.
- **The dominant finding** is that the problem is fragmented record keeping and manual
  cross-checking, not slow staff or slow replies. That is the evidence behind the single
  centralized booking record.

---

## 5. Known gaps and issues on the board

1. **The Customer riskiest assumption cell is empty.**
2. **Experiments 5, 6, and 7 have no result and no learning row.**
3. **Experiment 2's learning** should name the two parallel records explicitly, a physical
   board that also carries information to providers, and a digital record that is only chat
   messages. The professor asked for that wording.
4. **A13.1 is worded two ways in the same file.** The assumption list says refund details are
   hard to track. The riskiest assumptions block says the same wording is possible to track.
   One of them must be corrected.
5. **A9.5 is phrased negatively,** which makes its pivot easy to misread.
6. **The real business name** still needs checking on any board image before it is submitted.
