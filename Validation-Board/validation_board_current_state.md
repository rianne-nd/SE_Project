# Validation Board — Current State

> The board's own instruction: start here, brainstorm with stickies, then pull them over to the right to start an experiment.

**Status:** **Finalized and submitted.** This document is transcribed directly from the authoritative final Javelin Board slides (`figure-2_2.jpg`, `figure-3.jpg`, `figure-4.jpg`, and `figure-5.jpg`). Earlier drafts containing disregarded experiments (Experiments 6–12) are superseded.

**The recording is delivered. The project has moved on to the diagrams, the SRS, and the SDD.**

---

## Authoritative Sources

| Source | What it holds | Authority |
|---|---|---|
| `figure-2_2.jpg` | **Left Side (Set 1):** Owner (`P1`), Staff (`P3`), Customer (`P5`) + **Right Side:** Experiments 1 to 5 with Results and Learning | **Authoritative** |
| `figure-3.jpg` | **Left Side (Set 2):** Owner (`P2`, purple), Staff (`P4`), Customer (`P6`) + **Right Side:** Extended Learning stickies for Experiment 2 (Column 2) and Experiment 5 (Column 5) | **Authoritative** |
| `figure-4.jpg` | **Left Side (Set 3):** Owner (`P7`), Staff (`P8`), Customer (`P10`, `P11`) | **Authoritative** |
| `figure-5.jpg` | **Left Side (Set 4):** Owner (`P13`), Staff (`P9`), Customer (`P12`) | **Authoritative** |
| `validation_board_current_state.md` (this file) | **Complete searchable Markdown transcription** of the final board, with canvas typos (`S6.4` and `A13.1`) resolved | **Authoritative** |

**Files in this repository, noted November 18, 2026.** The transcription sources are held as `figure-2.png` to `figure-5.png` in `../03-SRS/BA-Working/figures/`, with board-named copies beside this file: `ValidationBoard_Final_Slide1.png` (figure 2, Left Set 1 plus Experiments 1 to 5), `ValidationBoard_Final_Slide2.png` (figure 3, Left Set 2 plus Extended Learning), `ValidationBoard_Final_Slide3.png` (figure 4, Left Set 3), and `ValidationBoard_Final_Slide4.png` (figure 5, Left Set 4).

---

## What the Final Board Contains

### Overview by Role

| Role | Board Column & Color | Problems | Solutions | Assumptions | Experiments |
|---|---|---|---|---|---|
| **Owner** | Column 1 (Blue/Green & Purple) | 4 | 11 | 11 | 2 (Experiment 3, plus shared Experiment 2) |
| **Staff** | Column 2 (Pink) | 4 | 8 | 9 | 2 (Experiment 4, plus shared Experiment 2) |
| **Customer** | Column 3 (Yellow/Orange) | 5 | 14 | 15 | 2 (Experiments 1 and 5) |
| **Total** | — | **13** | **33** | **35** | **5** |

### Index of Sticky Notes by Role

* **Owner**
  * **Problems:** P1, P2, P7, P13
  * **Solutions:** S1.1, S1.2, S1.3, S2.1, S2.2, S2.3, S7.1, S7.2, S13.1, S13.2, S13.3
  * **Assumptions:** A1.1, A1.2, A1.3, A2.1, A2.2, A2.3, A7.1, A7.2, A13.1, A13.2, A13.3
* **Staff**
  * **Problems:** P3, P4, P8, P9
  * **Solutions:** S3.1, S3.2, S4.1 *(S4.2 omitted after pivot)*, S8.1, S8.2, S9.1, S9.2, S9.3
  * **Assumptions:** A3.1, A3.2, A4.1, A4.2, A8.1, A8.2, A9.1, A9.2, A9.3
* **Customer**
  * **Problems:** P5, P6, P10, P11, P12
  * **Solutions:** S5.2, S5.3 *(S5.1 omitted after pivot)*, S6.1, S6.2, S6.3, S6.4 *(corrected from duplicate `S6.3` label on canvas)*, S10.1, S10.2, S10.3, S11.1, S11.2, S12.1, S12.2, S12.3
  * **Assumptions:** A5.1, A5.2, A5.3, A6.1, A6.2, A6.3, A6.4, A10.1, A10.2, A10.3, A11.1, A11.2, A12.1, A12.2, A12.3

---

## Left Side — Brainstorming Stickies (By Role)

### 1. Owner (Column 1 — Blue/Green & Purple)

#### P1 — Ongoing Client & Provider Coordination
* **P1:** "I find it challenging to monitor all the ongoing coordination between clients and service providers."
* **S1.1:** Automatic inquiry acknowledgment informing customers that their message has been received.
* **S1.2:** Dashboard showing booking confirmation status and pending follow-ups.
* **S1.3:** A simple indicator badge on the owner's view dashboard, color-coded depending on how long the booking has been 'pending supplier confirmation'.
* **A1.1:** There is a correlation between inquiry response times and a customer's likelihood to complete a purchase.
* **A1.2:** The owner checks individual supplier conversations to determine the current confirmation status of a booking.
* **A1.3:** The owner cannot tell, based on a booking list, whether a booking is lagging because supplier status updates are only visible in the chats between particular staff and suppliers.

#### P2 — Manual Verification of Booking Details *(Purple stickies)*
* **P2:** "We spend a considerable amount of time manually verifying customer booking details."
* **S2.1:** Searchable Cloud Ledger containing customer names, booking details, selected services, assigned service providers, confirmation status, etc.
* **S2.2:** A standardized booking form that captures selected services, travel dates, and guest counts.
* **S2.3:** An admin view filter, highlighting any incomplete fields, for example, 'hotel name', 'pax count', so the owner can see any gaps in a booking at a glance.
* **A2.1:** The time required to verify bookings is directly tied to the use of decentralized and paper-based record-keeping.
* **A2.2:** Staff manually check whether the selected services, travel dates, and number of guests match the customer's request.
* **A2.3:** The owner/staff manually double-check every booking detail before passing any information to the providers.

#### P7 — Re-Coordinating Bookings Affected by Cancellations
* **P7:** "I spend a lot of time re-coordinating bookings affected by the same cancellation notice."
* **S7.1:** Mass Broadcast Messaging: Tag bookings by date to send single-click bulk notifications to all affected guests during Coast Guard advisories.
* **S7.2:** A reminder that alerts staff to follow up with the supplier or service provider when requested alternative arrangements remain unconfirmed after one business day.
* **A7.1:** One cancellation notice affects multiple bookings at once, and re-coordinating them requires re-finding information for each.
* **A7.2:** The owner must wait for service providers to confirm alternative arrangements before finalizing changes with guests.

#### P13 — Tracking and Processing Refunds During Advisories
* **P13:** "I find it difficult to track and process refunds for guests affected by sudden cancellations due to Coast Guard advisories."
* **S13.1:** Refund status labels such as Pending Review, Approved, Processing, and Completed.
* **S13.2:** A refund summary listing all bookings affected by a cancellation, each customer's total payments, refunds already issued, and automatically calculated remaining refund due.
* **S13.3:** An advisory management section allows staff to select water activities and dates affected by a PCG advisory. The system automatically highlights affected bookings at the top of the booking list.
* **A13.1:** Refund details are recorded separately, making it **difficult** to track whether refunds are still pending or have already been completed.
* **A13.2:** Staff must check each affected booking individually to determine the amount paid and refund due.
* **A13.3:** The staff spends unnecessary time untangling package itineraries like transfers, hotels, and water sports, to see which water activities are affected by the Coast Guard Advisory.

---

### 2. Staff (Column 2 — Pink)

#### P3 — Checking Handwritten Records One by One
* **P3:** "Verifying a booking takes time because some records are handwritten and must be checked one by one"
* **S3.1:** A digital booking record that can be searched or sorted by guest name, date, and pax.
* **S3.2:** Booking slot lookup tool where staff can select an activity, with the customer's desired date, time, and group size, to view available slots to accommodate their desired addition to the itinerary. This lookup will display a status to indicate whether or not the time slot is full. Aside from status, it will display the number of available slots, and will reflect a warning when available slots are not enough to accommodate the required pax.
* **A3.1:** Handwritten records cannot be searched by name or date, so each record must be read thoroughly to find them.
* **A3.2:** Manual booking verification becomes significantly delayed and error-prone during peak seasons because physical boards and chat searches become operational bottlenecks.

#### P4 — Monitoring and Updating Schedule Changes
* **P4:** "I need a more streamlined way to monitor and update schedule changes."
* **S4.1:** A visual indicator, like a red dot and a highlight, around a booking in the centralized booking record to notify staff that the booking was recently updated in the past 24 hours.
* **A4.1:** Staff tend to overlook booking and schedule updates sent by other staff because they are buried under other messages.
* **A4.2:** Navigating between multiple digital applications increases the time it takes for staff to record a customer's booking (assuming this is the initial recording and logging of customer details).

#### P8 — Following Up for Missing Customer Details
* **P8:** "I have to follow up with customers for missing details, which delays the booking process"
* **S8.1:** An entry form when creating a booking record for a customer that contains all required guest information fields (and optional notes) before they can proceed with creating their itinerary.
* **S8.2:** A dashboard tab for incomplete bookings that shows how many days a customer has been on standby, helping staff spot and follow up on older requests first.
* **A8.1:** Information provided in the booking conversation is often incomplete, so staff must ask the customer again before the booking can proceed.
* **A8.2:** Staff lose track of pending bookings because incomplete customer inquiries get buried under new incoming messages in Messenger.

#### P9 — Identifying and Notifying Customers Affected by Cancellations
* **P9:** "I find it difficult to identify and notify all customers affected by the same cancellation notice."
* **S9.1:** A dashboard feature with checkboxes that lets staff select multiple bookings at once to change their booking status (e.g., mark as "Pending Reschedule") or shift them to a new date without editing each record individually.
* **S9.2:** An option for staff to automatically inform customers with affected itineraries due to weather suspensions by entering canceled dates. Upon entering the affected dates, affected bookings are identified, and an email is sent to the customer to inform them of the cancellation of their activity and to provide them with the option of updating their itinerary in case they wish to choose possible replacement activities.
* **S9.3:** Batch notification via email that sends the change to all affected guests.
* **A9.1:** There is no option to update all affected bookings at once.
* **A9.2:** Time handling mass cancellation/rescheduling scales with the number of guests affected.
* **A9.3:** The time in a mass cancellation is spent messaging each guest, not updating the bookings.

---

### 3. Customer (Column 3 — Yellow/Orange)

#### P5 — Relying on Manual Replies Instead of Automated Responses
* **P5:** "I currently rely on manual replies when I reach out, rather than receiving automated responses."
* **S5.2:** An online inquiry form that requires customers to enter their chosen service, preferred date, number of guests, and contact details before submitting it for staff review. *(S5.1 removed following Experiment 1 pivot)*
* **S5.3:** An FAQ section containing a collection of commonly asked questions that customers typically have during the booking process to help answer similar questions without having to wait for a staff member to reply.
* **A5.1:** Customers do not find waiting for manual replies to be helpful because they rely on automated replies, expecting readily prepared information for frequently asked questions when reaching out to the business page.
* **A5.2:** Customers must wait for staff to tell them which details to provide before their inquiry can be processed.
* **A5.3:** Customers submit their questions and inquiries outside of standard operating hours with the expectation that they will have to wait until the next working day to receive a reply.

#### P6 — Navigating Social Media to Locate Complete Service Information
* **P6:** "I find it challenging to navigate their social media platform and locate complete information about the services."
* **S6.1:** Online Service Catalog for available services and activities.
* **S6.2:** A guided booking process with clear steps and a progress indicator.
* **S6.3:** A review section allowing customers with completed bookings to submit ratings, photos and the date of their experience.
* **S6.4:** Activity filters that let customers narrow their choices by budget, duration, and age suitability. *(Labeled `S6.3` in duplicate on the canvas; corrected to `S6.4` here.)*
* **A6.1:** Customers prefer the option to navigate through services that are offered by the company on their own, rather than inquiring through chat.
* **A6.2:** Customers cannot easily identify the steps needed to book after finding a service they want.
* **A6.3:** Customers doubt the authenticity and current quality of the activities shown in static social media posts without verified customer photos or itinerary previews.
* **A6.4:** Customers struggle to evaluate activity suitability because relevant information is scattered or omitted in social media posts.

#### P10 — Finding Payment Methods and Submitting Proof of Payment
* **P10:** "I have difficulty finding which payment methods I can use and how to submit my proof of payment before confirming a booking."
* **S10.1:** A confirmation email with payment instructions and stating where to submit proof of payment.
* **S10.2:** Form-based payment upload page.
* **S10.3:** A booking cost summary showing the price breakdown, total cost, and available payment methods before the customer confirms the booking.
* **A10.1:** Booking information does not clearly explain where customers should submit proof of payment.
* **A10.2:** Customers are willing to upload proof of payment through an automated confirmation form rather than send it through chat.
* **A10.3:** Customers want to be able to know how much to expect and what payment methods are available before they confirm a booking.

#### P11 — Repeatedly Providing the Same Booking Details
* **P11:** "I am asked repeatedly to provide the exact same booking details multiple times during the booking process."
* **S11.1:** A reservation acknowledgment email summarizing customer details saved for staff processing.
* **S11.2:** Automatic update on the staff-side booking table when customers book, reschedule, or cancel.
* **A11.1:** Customers expect their personal and booking details to be recorded and used to process their reservations immediately upon confirmation, without needing to provide them again later.
* **A11.2:** Customers experience booking delays because staff manually transfer booking information between different records.

#### P12 — Delays in Availability Confirmation During Peak Hours
* **P12:** "I experience delays in getting my bookings or activity availability confirmed during peak hours or busy seasons."
* **S12.1:** In the service catalog, there is a read-only live slot availability that has color-coded badges. (e.g., 3 slots left for 2:00 PM Paraw Sailing)
* **S12.2:** Upon submitting a booking request, an email is sent to the customer to confirm that their booking request is being reviewed and processed, with an indicated estimated time for when they can receive their booking confirmation.
* **S12.3:** In the admin dashboard, there is a full capacity toggle that, when a staff member receives a call or text from the provider saying the time slot is full, they can tap the toggle, and the customer's view in the service catalog page will reflect that a specific date and time slot is full (e.g. Paraw 3:00 PM - Fully Booked).
* **A12.1:** Customers find waiting for schedule updates inconvenient and expect activity availability, especially during peak seasons, to be readily available for real-time confirmation rather than delayed by manual provider checks.
* **A12.2:** Customers may abandon their booking or switch to a competitor if confirmation takes too long during time-sensitive travel planning.
* **A12.3:** Customers assume travel agencies have direct, automated visibility in their partner providers' live slot capacities.

---

## Right Side — The Five Experiments

### Summary Table

| # | Target Role (Color) | Problem | Solution Tested | Riskiest Assumption | Result & Decision |
|---|---|---|---|---|---|
| **1** | Customer (Yellow) | P5 | *(Blank — pivoted)* | A5.1 | **0/5 — PIVOT!** |
| **2** | Owner/Staff (Purple) | P2 | S2.1 | A2.1 | **100% — PERSEVERE!** |
| **3** | Owner (Blue/Green) | P7 | S7.1 | A7.1 | **More than 6 bookings — PERSEVERE!** |
| **4** | Staff (Pink) | P4 | *(Blank — pivoted)* | A4.2 | **0/1 — PIVOT!** |
| **5** | Customer (Yellow) | P10 | S10.3 | A10.3 | **4/5 — PERSEVERE!** |

### Full Experiment Details

#### Experiment 1 — Customer (Yellow)
* **Problem:** P5 — "I currently rely on manual replies when I reach out, rather than receiving automated responses."
* **Solution:** *(Left blank per pivot rule)*
* **Riskiest Assumption:** A5.1 — Customers do not find waiting for manual replies to be helpful.
* **Success Criterion:** **INTERVIEW:** 3/5 of customers say that they wait for more than 24 hours to receive a reply.
* **Result & Decision:** **0/5 — PIVOT!**
* **Learning:**
  * Customer frustration is driven more by unclear trip information than by wait times.
  * Most customers receive replies within an hour, which isn't long enough to be frustrating for them.

#### Experiment 2 — Owner/Staff (Purple)
* **Problem:** P2 — "We spend a considerable amount of time manually verifying customer booking details."
* **Solution:** S2.1 — Searchable Cloud Ledger containing customer names, booking details, selected services, assigned service providers, confirmation status, etc.
* **Riskiest Assumption:** A2.1 — The time required to verify bookings is directly tied to the use of decentralized and paper-based record-keeping.
* **Success Criterion:** **ACTION RESEARCH:** 50% of records for the past month (physical and digital) are opened.
* **Result & Decision:** **100% — PERSEVERE!**
* **Learning (Main Board Cell):**
  * 100% of respondents always check both paper books and digital records (examining two to four sources), which delays the verification process and can cause information to be missed or incomplete.
* **Extended Learning (`figure-3.jpg`, Column 2):**
  * Manual cross-checking slows the verification process.
  * Fragmented record-keeping.
  * It takes even more time to review the physical records kept by the business because they would have to physically check the boards or wait for pictures of the updated board to be forwarded to them.

#### Experiment 3 — Owner (Blue/Green)
* **Problem:** P7 — "When the Coast Guard announces that operations must stop, many bookings are affected at once, and re-coordinating all of them takes a long time"
* **Solution:** S7.1 — Mass Broadcast Messaging: Tag bookings by date to send single-click bulk notifications to all affected guests during Coast Guard advisories.
* **Riskiest Assumption:** A7.1 — The time to handle a mass cancellation is driven mainly by looking up each affected booking details across separate sources, rather than by contacting providers. Fewer sources means faster coordination.
* **Success Criterion:** **AUDIT:** The last cancellation event affected more than 5 bookings, or took over an hour to coordinate.
* **Result & Decision:** **More than 6 bookings were affected by the last cancellation event. — PERSEVERE!**
* **Learning:**
  * Frequent Coast Guard advisories (4+ times/year) cause mass cancellations, where manually messaging guests and processing refunds creates the main bottleneck.

#### Experiment 4 — Staff (Pink)
* **Problem:** P4 — "I need a more streamlined way to monitor and update schedule changes."
* **Solution:** *(Left blank per pivot rule)*
* **Riskiest Assumption:** A4.2 — Navigating between multiple digital applications increases the time it takes for staff to record a customer's booking (assuming this is the initial recording and logging of customer details).
* **Success Criterion:** **ACTION RESEARCH:** It takes more than 15 minutes to manually transfer a booking update from their chosen communication app to the main booking record.
* **Result & Decision:** **0/1 — PIVOT!**
* **Learning:**
  * Task duration is not a bottleneck for staff.
  * Staff frustration stems from manual booking mistakes and disorganization rather than task duration.

#### Experiment 5 — Customer (Yellow)
* **Problem:** P10 — "I have difficulty finding which payment methods I can use and how to submit my proof of payment before confirming a booking."
* **Solution:** S10.3 — A booking cost summary showing the total price and accepted payment methods before confirmation.
* **Riskiest Assumption:** A10.3 — Customers want to be able to know how much to expect and what payment methods are available before they confirm a booking.
* **Success Criterion:** **INTERVIEW:** At least 3/5 state that they want to immediately know prices and total cost in the activities they wish to book.
* **Result & Decision:** **4/5 — PERSEVERE!**
* **Learning (Main Board Cell):**
  * Cost transparency helps customers in their need to budget and prepare for expenses.
* **Extended Learning (`figure-3.jpg`, Column 5):**
  * Hidden fees cause hesitation and booking delays.
  * A displayed price breakdown pushes customers to proceed with the transaction.
  * Availability and clear instructions for payment methods eliminate payment confusion for customers.

---

## Audit & Corrections Applied

1. **Disregarded Experiments Removed:** Experiments 6–12 from earlier working drafts (and their associated extra stickies `A8.3`, `A8.4`, `A9.5`, `S8.3`–`S8.5`, `S9.5`) are removed so the file matches the submitted 5-experiment board.
2. **Extended Learning Mapped:** The overflow stickies in Columns 2 and 5 of `figure-3.jpg` are merged directly into **Experiment 2** and **Experiment 5**, respectively.
3. **Duplicate `S6.3` Label Fixed:** Renamed the fourth Customer solution sticky under `P6` (*"Activity filters that let customers narrow their choices..."*) from `S6.3` to **`S6.4`**.
4. **`A13.1` Wording Standardized:** Confirmed `A13.1` states *"making it **difficult** to track whether refunds are still pending or have already been completed"* (resolving the earlier draft contradiction).
5. **Professor Feedback Satisfied:**
   * Experiment 2 result displays **100%** and its extended Learning explicitly identifies the fragmented physical boards and digital chat records.
   * Zero-score pivots (Experiments 1 and 4) leave the Solution cell blank.
   * Tested solutions (`S2.1`, `S7.1`, `S10.3`) specify their internal contents.