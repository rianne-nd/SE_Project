# R-5 Feature Checklist, requirements per activity diagram

**What this file is.** The content checklist for the twelve R-5 activity canvases, grouped by diagram. Each canvas lists every functional requirement the SRS traces to it, phrased as what the drawn diagram must show, with the evidence chain beside it. Tick a row when the drawn PNG visibly contains the feature. A canvas is done when every row here is ticked and the style checklist in `R5-Steps-For-Aurora.md` section 14 passes.

**The Traces to column.** It names the board items the requirement came from, spelled out so nothing rides on shorthand. Problem first, then the assumption it produced, then the solution built on the assumption, and the experiment result where one exists. The full wording of every problem, assumption, solution, and experiment sits in the board reference at the bottom of this file, so no second tab is needed. The chains are copied from the Source column of `REQUIREMENTS-INDEX.md`, which mirrors `SRS.md` section 7.1. If this file and the trace map disagree, the trace map wins.

**Drawn files.** Generated canvases live in `../02-Diagrams/SRS/drawio/` with exports in `../02-Diagrams/SRS/svg/`. The group-drawn Authenticate Access pair is `../02-Diagrams/SRS/svg/R-5.1a-AuthenticateAccess-Customer.png` and `R-5.1b-AuthenticateAccess-OwnerStaff.png`.

---

## R-5.1a Authenticate Access, Customer side

**Status.** Completed. Approved and drawn, November 17, 2026. Flow redrawn and re-transcribed November 19, 2026, now covering registration with email verification, 2FA with its resend and cooldown loop, and password reset with the password-rules check. The drawio and PNG re-exports are pending

| Tick | Requirement | Traces to | What the drawn PNG must show |
|---|---|---|---|
| [x] | **FR-AC-01** Must | Use case Login. Login activity diagram | Log in with an email address or username and a password, with a clear invalid-credentials path |
| [x] | **FR-AC-02** Should | Login activity diagram, recovery flow | Forgot password recovery through an emailed one-time passcode |
| [x] | **FR-AC-03** Must | Client statement that payment and guest records must be restricted. Constraint in 2.4 | The account created or used carries the Customer role, and role decides what the account may do |
| [x] | **FR-AC-04** Must | Client stated privacy requirement. RA 10173 | Nothing in the customer flow exposes payment records or other guests' contact details |

- [x] (team addition, no FR yet, from UC-01 extensions, November 17, 2026) The 2FA code step at every login, and the cooldown after three failed attempts

## R-5.1b Authenticate Access, Owner and Staff side

**Status.** Completed. Approved and drawn, November 17, 2026. Flow redrawn and re-transcribed November 19, 2026, now covering failed-attempt logging, conditional email verification, 2FA with its resend and cooldown loop, and password reset with the password-rules check. The drawio and PNG re-exports are pending

| Tick | Requirement | Traces to | What the drawn PNG must show |
|---|---|---|---|
| [x] | **FR-AC-01** Must | Use case Login. Login activity diagram | Log in with an email address or username and a password, with a clear invalid-credentials path |
| [x] | **FR-AC-02** Should | Login activity diagram, recovery flow | Forgot password recovery through an emailed one-time passcode |
| [x] | **FR-AC-03** Must | Client statement that payment and guest records must be restricted. Constraint in 2.4 | The account carries the Owner or Staff role, and the dashboard reached matches the role |
| [x] | **FR-AC-04** Must | Client stated privacy requirement. RA 10173 | The post-login path leads to views that carry payment records and guest contact details only for these roles |

- [x] (team addition, no FR yet, from UC-01 extensions, November 17, 2026) The 2FA code step at every login, the cooldown after three failed attempts, and first-login email verification

## R-5.2a Manage Services, Customer side

**Status.** Generated

| Tick | Requirement | Traces to | What the drawn PNG must show |
|---|---|---|---|
| [ ] | **FR-SC-01** Should | Problem P6, assumption A6.1, solution S6.1. Experiment 7 pending | The catalog shows each service with name, category, description, inclusions, duration, and price |
| [ ] | **FR-SC-02** Could | Problem P6, assumption A6.4, solution S6.4 | Catalog filters by budget range, duration, and age suitability |
| [ ] | **FR-SC-04** Should | Problem P12, assumption A12.1, solution S12.1 | A read-only availability badge per service and date, showing full or slots remaining |
| [ ] | **FR-SC-06** Should | Problem P12, assumption A12.3, solution S12.3 | A slot shown as full because of the capacity toggle is reflected here |
| [ ] | **FR-SC-07** Should | Problem P12, assumption A12.1. Supports FR-SC-04 | Availability figures reflect confirmed bookings |
| [ ] | **FR-IQ-04** Should | Customers reach the business on mobile through social media | The catalog presentation works on a mobile screen without horizontal scrolling |

## R-5.2b Manage Services, Owner and Staff side

**Status.** Generated

| Tick | Requirement | Traces to | What the drawn PNG must show |
|---|---|---|---|
| [ ] | **FR-AC-03** Must | Client statement that payment and guest records must be restricted. Constraint in 2.4 | Only the Owner and Staff reach the service management actions |
| [ ] | **FR-SC-01** Should | Problem P6, assumption A6.1, solution S6.1. Experiment 7 pending | The catalog data the staff side maintains matches what the customer side shows |
| [ ] | **FR-SC-05** Should | Problem P3, assumption A3.2, solution S3.2 | The slot lookup. Staff select an activity, then date, time, and group size, and see availability with a warning when slots cannot fit the pax |
| [ ] | **FR-SC-06** Should | Problem P12, assumption A12.3, solution S12.3 | The capacity toggle per service, date, and time, which updates the customer-facing catalog |
| [ ] | **FR-SC-07** Should | Problem P12, assumption A12.1. Supports FR-SC-04 | Availability derived from confirmed bookings, not entered by hand |

## R-5.3a Manage Booking, Customer side

**Status.** Completed. Drawn and revised, November 18, 2026, and redrawn with the flow re-transcribed November 19, 2026, covering confirmed booking management, pending request editing and cancellation, and new booking requests with itinerary building. The request stays Pending. The drawio and PNG re-exports are pending

| Tick | Requirement | Traces to | What the drawn PNG must show |
|---|---|---|---|
| [x] | **FR-BK-01** Must | Problem P5, assumption A5.2, solution S5.2. Experiment 9, 3 of 5 persevere | The booking form collects the chosen service, preferred date, number of guests, and contact details |
| [x] | **FR-BK-02** Must | Problem P10, assumption A10.3, solution S10.3. Experiment 8, 4 of 5 persevere | The total price and the accepted payment methods appear before the customer confirms |
| [x] | **FR-BK-03** Must | Problem P2, assumption A2.1, solution S2.1. Experiment 2, 100 percent persevere | One booking record is created holding guest, contact, date, and service details |
| [x] | **FR-BK-05** Should | Problem P8, assumption A8.1, solution S8.1 | The required fields block saving until they are filled |
| [x] | **FR-SC-03** Should | Problem P6, assumption A6.2, solution S6.2 | The booking runs as ordered steps with a visible progress indicator |
| [x] | **FR-SC-04** Should | Problem P12, assumption A12.1, solution S12.1 | Slot availability is visible before the request is made |
| [x] | **FR-UP-06** Should | Problem P11, assumption A11.1, solution S11.1 | A reservation acknowledgment summarizing the saved details |
| [x] | **FR-UP-07** Should | Problem P11, assumption A11.2, solution S11.2 | The staff-side table updates automatically when the customer submits |
| [x] | **FR-UP-08** Should | Problem P12, assumption A12.2, solution S12.2 | A request-under-review acknowledgment with an estimated confirmation time |
| [x] | **FR-PY-01** Must | Problem P10, assumption A10.3, solution S10.3. Experiment 8, 4 of 5 persevere | A payment summary with the price breakdown and accepted methods before confirmation |
| [x] | **FR-PY-02** Should | Problem P10, assumption A10.2, solution S10.2. Experiment 6 pending | Proof-of-payment upload as an image or PDF against the booking |
| [x] | **FR-PY-03** Should | Problem P10, assumption A10.1, solution S10.1 | A confirmation email stating the payment methods and where to submit proof |
| [x] | **FR-PY-05** Must | Client statement. Constraint in 2.4. Confirmed by Experiment 10 | No card processing and no deposit for services. A hotel booking records the 50 percent deposit as a status only |

- [x] (team revision, November 18, 2026) Customer booking management views for Confirmed Bookings (view, submit reschedule request as Pending, or submit cancellation request with reason and staff notification) and Pending Requests (edit details, cancel request, or upload proof of payment for hotel bookings), plus profile auto-fill with pre-catalog contact validation and returning to Review Details when filling in missing fields

## R-5.3b Manage Booking, Owner and Staff side

**Status.** Generated. The request is confirmed into a Booking. Flow redrawn and re-transcribed November 19, 2026, covering request approval and rejection, confirmed booking management with payment-proof verification, and bookings created on behalf of customers. The drawio and PNG re-exports are pending

| Tick | Requirement | Traces to | What the drawn PNG must show |
|---|---|---|---|
| [ ] | **FR-BK-04** Must | Problem P3, assumption A3.1, solution S3.1. Experiment 5 pending | Search and sort the booking record by guest name, date, and pax |
| [ ] | **FR-BK-05** Should | Problem P8, assumption A8.1, solution S8.1 | The required fields block saving until they are filled |
| [ ] | **FR-BK-06** Should | Problem P2, assumption A2.3, solution S2.3 | Incomplete fields are highlighted in the staff booking view |
| [ ] | **FR-BK-07** Must | Problem P8, assumption A8.2, solution S8.2. Experiment 11, persevere | A dashboard tab of incomplete or standby bookings, sorted by days waiting |
| [ ] | **FR-BK-08** Should | Problem P4, assumption A4.1, solution S4.1 | A visible indicator on a booking updated in the previous 24 hours |
| [ ] | **FR-UP-09** Must | Swimlane diagram, send email notifying customer of booking status. Supports FR-BK-07 | An approval or rejection email stating the outcome and the next step |
| [ ] | **FR-PY-04** Should | Problem P10, assumption A10.1. Client staff record cash collection by hand today | Staff mark proof of payment received and verified, with the staff member and timestamp recorded |

## R-5.3c Manage Booking, Batch change and advisory

**Status.** Generated

| Tick | Requirement | Traces to | What the drawn PNG must show |
|---|---|---|---|
| [ ] | **FR-UP-01** Must | Problem P9, assumption A9.1, solution S9.1 | Checkbox multi-select over bookings, then one status change or date move |
| [ ] | **FR-UP-02** Must | Problem P9, assumption A9.3, solution S9.3 | One notification to every guest affected by the selected change |
| [ ] | **FR-UP-03** Should | Problem P9, assumption A9.2, solution S9.2 | Cancelled dates entered once, affected bookings identified and emailed with the option to change the itinerary |
| [ ] | **FR-UP-04** Must | Problem P7, assumption A7.1, solution S7.1. Experiment 3, persevere | Bookings tagged by date and a single-click broadcast during a Coast Guard advisory |
| [ ] | **FR-CX-01** Must | Problem P13, assumption A13.3, solution S13.3 | The advisory management section. Staff select the water activities and date range, and affected bookings are highlighted at the top of the list |
| [ ] | **FR-CX-02** Must | Problem P13, assumption A13.1, solution S13.1. Experiment 10 pivot, so this tracks refunds rather than computes them | A refund status per booking, using Pending Review, Approved, Processing, and Completed |
| [ ] | **FR-CX-03** Must | Problem P13, assumption A13.3. Client cost of untangling package itineraries | A package itinerary is not cancelled in full. Transfers, hotel nights, and unaffected land activities survive |
| [ ] | **FR-CX-04** Should | Problem P13, assumption A13.3. Supports FR-CX-01 | A confirmed booking covered by the advisory cannot stay confirmed. Staff resolve it to rescheduled, refunded, or cancelled |
| [ ] | **FR-DB-03** Should | Problem P7, assumption A7.1. Supports FR-CX-01 and FR-CX-04 | The owner sees the advisory-affected bookings as one grouped view with counts by outcome |

## R-5.4a Manage Inquiries, Customer side

**Status.** Generated

| Tick | Requirement | Traces to | What the drawn PNG must show |
|---|---|---|---|
| [ ] | **FR-IQ-01** Should | Problem P1, assumption A1.1, solution S1.1 | An automatic acknowledgment when an inquiry or booking request arrives, stating that the message arrived and when a reply can be expected |
| [ ] | **FR-IQ-02** Could | Problem P5, assumption A5.3, solution S5.3 | A frequently asked questions path that answers common questions without staff |
| [ ] | **FR-IQ-03** Could | Problem P6, assumption A6.3, solution S6.3 | A rating, photo, and date submitted for a completed booking |

## R-5.4b Manage Inquiries, Owner and Staff side

**Status.** Generated

| Tick | Requirement | Traces to | What the drawn PNG must show |
|---|---|---|---|

- No numbered FR traces to this canvas yet, per `TRACEABILITY-MAP.md` section 5. The staff-side inquiry steps currently read through R-5.4a and R-5.3b. Confirm with the team whether the staff inquiry flow needs a mapped requirement (for example, website reply forwarded via email and auto-marked Responded) before this canvas carries features in the submission.

## R-5.5a Manage Account, Customer side

**Status.** Generated. Flow redrawn and re-transcribed November 19, 2026, covering profile, email, and password updates with validation and email verification, and account deletion with active booking checks and log anonymization. The drawio and PNG re-exports are pending

| Tick | Requirement | Traces to | What the drawn PNG must show |
|---|---|---|---|
| [ ] | **FR-AC-04** Must | Client stated privacy requirement. RA 10173 | The customer account flow never exposes payment records or guest contact details beyond the customer's own |

## R-5.5b Manage Account, Owner and Staff side

**Status.** Generated

| Tick | Requirement | Traces to | What the drawn PNG must show |
|---|---|---|---|
| [ ] | **FR-AC-03** Must | Client statement that payment and guest records must be restricted. Constraint in 2.4 | Owner and Staff roles are distinct, and the account actions respect the permission split |
| [ ] | **FR-AC-04** Must | Client stated privacy requirement. RA 10173 | Payment records and guest contact details stay restricted to these roles |

## R-5.6 Manage Logs, Owner only

**Status.** Generated

| Tick | Requirement | Traces to | What the drawn PNG must show |
|---|---|---|---|

- No numbered FR traces to this canvas yet. The Manage Logs function was added in the November 16 revision and its requirements are still unwritten, the same situation as the 2FA steps. Recorded as a gap in the SRS. Do not draw features that no requirement names.

---

## Requirements with no canvas, by design

These four are real requirements with real evidence. They are deliberately not drawn, and each carries a pointer note in `TRACEABILITY-MAP.md` section 5.

| Requirement | Traces to | What it is, and where it lives instead |
|---|---|---|
| **FR-BK-09** Must | Problem P4, assumption A4.1. Client process, staff record most bookings | Staff record a booking on behalf of a chat customer, same form and validation as R-5.3a. See R-5 section 6.4 of the blueprint |
| **FR-UP-05** Should | Problem P7, assumption A7.2, solution S7.2 | The supplier follow-up reminder after one business day. See SRS UC-07 |
| **FR-DB-01** Must | Problem P1, assumption A1.2, solution S1.2 | The owner dashboard of confirmation status and pending follow-ups. A screen, not a flow. See SRS UC-04 |
| **FR-DB-02** Should | Problem P1, assumption A1.3, solution S1.3 | The colour-coded pending-supplier badge. A screen element, not a flow. See SRS UC-04 |

## Guard rails

- **S5.1, S4.2, and S13.2 are excluded and S9.5 is deferred.** None of them may appear as a drawn step or a named feature in any canvas. The full fence is `TRACEABILITY-MAP.md` section 2
- **R-5.4b and R-5.6 carry no numbered requirements yet.** Draw only what a mapped requirement or a recorded team addition names
- The two 2FA additions are drawn in R-5.1a and R-5.1b as team additions with no FR. They are recorded in UC-01 and in the SRS open items

---

## Board reference, the full wording

Everything the Traces to column names, in full, so the transcription and the trace map stay closed while checking a canvas. Wordings are copied from `validation_board_current_state.md` and `ValidationBoard-Transcription.md`, the searchable record of the submitted board.

### Problems, in the user's own words

| ID | Role | Problem |
|---|---|---|
| **P1** | Owner | I find it challenging to monitor all the ongoing coordination between clients and service providers |
| **P2** | Owner | We spend a considerable amount of time manually verifying customer booking details |
| **P3** | Staff | Verifying a booking takes time because some records are handwritten and must be checked one by one |
| **P4** | Staff | I need a more streamlined way to monitor and update schedule changes |
| **P5** | Customer | I currently rely on manual replies when I reach out, rather than receiving automated responses |
| **P6** | Customer | I find it challenging to navigate their social media platform and locate complete information about the services |
| **P7** | Owner | I spend a lot of time re-coordinating bookings affected by the same cancellation notice |
| **P8** | Staff | I have to follow up with customers for missing details, which delays the booking process |
| **P9** | Staff | I find it difficult to identify and notify all customers affected by the same cancellation notice |
| **P10** | Customer | I have difficulty finding which payment methods I can use and how to submit my proof of payment before confirming a booking |
| **P11** | Customer | I am asked repeatedly to provide the exact same booking details multiple times during the booking process |
| **P12** | Customer | I experience delays in getting my bookings or activity availability confirmed during peak hours or busy seasons |
| **P13** | Owner | I find it difficult to track and process refunds for guests affected by sudden cancellations due to Coast Guard advisories |

P5 has a second wording, recorded as P5.2, which Experiment 9 tested. Having to send follow-up messages, slow or unclear customer service, and not knowing whether the message was received at all.

### Assumptions

| ID | Role | Wording |
|---|---|---|
| **A1.1** | Owner | Inquiry response time correlates with a customer's likelihood to complete a purchase |
| **A1.2** | Owner | The owner checks individual supplier conversations to determine the current confirmation status of a booking |
| **A1.3** | Owner | The owner cannot tell from a booking list whether a booking is lagging, because supplier status updates live only in the chats between particular staff and suppliers |
| **A2.1** | Owner | The time required to verify bookings is tied to decentralized and paper-based record keeping |
| **A2.2** | Owner | Staff manually check whether services, dates, and guest counts match the request |
| **A2.3** | Owner | The owner or staff manually double-check every booking detail before passing it to a provider |
| **A3.1** | Staff | Handwritten records cannot be searched by name or date, so each record must be read |
| **A3.2** | Staff | Manual booking verification becomes significantly delayed and error-prone during peak seasons |
| **A4.1** | Staff | Staff overlook booking and schedule updates sent by other staff because they are buried under other messages |
| **A4.2** | Staff | Navigating between multiple digital applications increases the time it takes to record a customer's booking |
| **A5.1** | Customer | Customers do not find waiting for manual replies to be helpful |
| **A5.2** | Customer | Customers must wait for staff to tell them which details to provide before their inquiry can be processed |
| **A5.3** | Customer | Customers submit questions outside operating hours expecting to wait until the next working day for a reply |
| **A6.1** | Customer | Customers prefer to navigate the services offered by the company on their own, rather than inquiring through chat |
| **A6.2** | Customer | Customers cannot easily identify the steps needed to book after finding a service they want |
| **A6.3** | Customer | Customers doubt the authenticity and current quality of activities shown in static social media posts without verified customer photos or itinerary previews |
| **A6.4** | Customer | Customers struggle to evaluate activity suitability because relevant information is scattered or omitted in social media posts |
| **A7.1** | Owner | The time to handle a mass cancellation is driven mainly by looking up each affected booking across separate sources, rather than by contacting providers. Fewer sources means faster coordination |
| **A7.2** | Owner | The owner must wait for service providers to confirm alternative arrangements before finalizing changes with guests |
| **A8.1** | Staff | Information provided in the booking conversation is often incomplete, so staff must ask the customer again |
| **A8.2** | Staff | Staff lose track of pending bookings because incomplete customer inquiries get buried under new incoming messages |
| **A9.1** | Staff | There is no option to update all affected bookings at once |
| **A9.2** | Staff | The time to handle a mass cancellation or reschedule scales with the number of guests affected |
| **A9.3** | Staff | The time in a mass cancellation is spent messaging each guest, not updating the bookings |
| **A10.1** | Customer | Booking information does not clearly explain where customers should submit proof of payment |
| **A10.2** | Customer | Customers are willing to upload proof of payment through an automated confirmation form rather than send it through chat |
| **A10.3** | Customer | Customers want to know the price and the payment methods before they confirm a booking |
| **A11.1** | Customer | Customers expect their details to be reused without being asked again |
| **A11.2** | Customer | Customers experience delays because staff transfer information between records by hand |
| **A12.1** | Customer | Customers expect availability to be confirmable in real time |
| **A12.2** | Customer | Customers may abandon a booking if confirmation is slow |
| **A12.3** | Customer | Customers assume the agency can see providers' live slot capacity |
| **A13.1** | Owner | Refund details are recorded separately, making it difficult to track whether refunds are still pending or already completed |
| **A13.2** | Owner | Staff must check each affected booking individually for the amount paid and the refund due |
| **A13.3** | Owner | Staff spend unnecessary time untangling package itineraries to see which activities an advisory affects |

### Solutions

| ID | Role | Wording | Status |
|---|---|---|---|
| **S1.1** | Owner | Automatic inquiry acknowledgment informing customers that their message has been received | Active |
| **S1.2** | Owner | Dashboard showing booking confirmation status and pending follow-ups | Active |
| **S1.3** | Owner | A simple indicator badge on the owner's view dashboard, color-coded depending on how long the booking has been pending supplier confirmation | Active |
| **S2.1** | Owner | Searchable cloud ledger containing customer names, booking details, selected services, assigned service providers, and confirmation status | Active |
| **S2.2** | Owner | A standardized booking form that captures selected services, travel dates, and guest counts | Active |
| **S2.3** | Owner | An admin view filter, highlighting any incomplete fields, for example hotel name or pax count, so the owner can see gaps in a booking at a glance | Active |
| **S3.1** | Staff | A digital booking record that can be searched or sorted by guest name, date, and pax | Active |
| **S3.2** | Staff | A booking slot lookup. Staff select an activity with the customer's desired date, time, and group size. The lookup shows whether the slot is full, how many slots remain, and a warning when the remaining slots cannot accommodate the required pax | Active |
| **S4.1** | Staff | A visual indicator, a red dot and a highlight, on a booking in the centralized record to notify staff that it was updated in the previous 24 hours | Active |
| **S4.2** | Staff | Removed after the Experiment 4 pivot. The final left side carries the pivot marker in its cell | Excluded |
| **S5.1** | Customer | Removed after the Experiment 1 pivot | Excluded |
| **S5.2** | Customer | An online inquiry form that requires service, preferred date, guest count, and contact details before submission | Active |
| **S5.3** | Customer | An FAQ section that answers common booking questions without waiting for a staff reply | Active |
| **S6.1** | Customer | Online service catalog for available services and activities | Active |
| **S6.2** | Customer | A guided booking process with clear steps and a progress indicator | Active |
| **S6.3** | Customer | A review section for completed bookings, with ratings, photos, and dates | Active |
| **S6.4** | Customer | Activity filters by budget, duration, and age suitability. Labeled S6.3 in duplicate on the canvas, corrected to S6.4 in the transcription | Active |
| **S7.1** | Owner | Mass broadcast messaging. Tag bookings by date and send a single-click bulk notification to all affected guests during a Coast Guard advisory | Active |
| **S7.2** | Owner | A reminder that alerts staff to follow up with a supplier when alternative arrangements remain unconfirmed after one business day | Active |
| **S8.1** | Staff | An entry form when creating a booking record for a customer that contains all required guest information fields, and optional notes, before they can proceed | Active |
| **S8.2** | Staff | A dashboard tab for incomplete bookings that shows how many days a customer has been on standby, helping staff spot and follow up on older requests first | Active |
| **S9.1** | Staff | A dashboard feature with checkboxes that lets staff select multiple bookings at once to change their status or shift them to a new date without editing each record individually | Active |
| **S9.2** | Staff | An option for staff to automatically inform customers with affected itineraries by entering canceled dates. Affected bookings are identified and an email is sent to inform the customer and offer replacement activities | Active |
| **S9.3** | Staff | Batch notification via email that sends the change to all affected guests | Active |
| **S9.5** | Staff | Interactive cancellation message with preset reply options, reschedule, refund, or alternate activity, that automatically logs the guest's choice on the booking record | Deferred |
| **S10.1** | Customer | A confirmation email with payment instructions, stating where to submit proof of payment | Active |
| **S10.2** | Customer | A form-based payment upload page | Active |
| **S10.3** | Customer | A booking cost summary showing the itemized total and the accepted payment methods before confirmation | Active |
| **S11.1** | Customer | A reservation acknowledgment that summarizes the customer's saved details | Active |
| **S11.2** | Customer | An automatic update on the staff-side booking table when customers book, reschedule, or cancel | Active |
| **S12.1** | Customer | Read-only live slot availability with color-coded badges in the service catalog | Active |
| **S12.2** | Customer | An email confirming that a booking request is being reviewed, with an estimated response time | Active |
| **S12.3** | Customer | A full-capacity toggle in the admin dashboard that updates the customer-facing catalog when a provider reports a slot full | Active |
| **S13.1** | Owner | Refund status labels, Pending Review, Approved, Processing, and Completed | Active |
| **S13.2** | Owner | A refund summary listing all bookings affected by a cancellation, each customer's total payments, refunds already issued, and the automatically calculated remaining refund due | Excluded in the SRS |
| **S13.3** | Owner | An advisory management section that lets staff select the water activities and dates affected by a Coast Guard advisory. The system highlights the affected bookings at the top of the booking list | Active |

### Experiments, the working twelve

The submitted board displays Experiments 1 to 5. The working twelve below are the record the SRS evidence chain is built on, and the experiment results quoted in the Traces to column come from this table.

| # | Role | Problem | Assumption | Result |
|---|---|---|---|---|
| 1 | Customer | P5 | A5.1 | 0 of 5, PIVOT |
| 2 | Owner and Staff | P2 | A2.1 | 100 percent, PERSEVERE |
| 3 | Owner | P7 | A7.1 | PERSEVERE, more than 6 bookings affected |
| 4 | Staff | P4 | A4.2 | 0 of 1, PIVOT |
| 5 | Staff | P3 | A3.1 | Blank |
| 6 | Customer | P10 | A10.2 | Blank |
| 7 | Customer | P6 | A6.1 | Blank |
| 8 | Customer | P10 | A10.3 | 4 of 5, PERSEVERE |
| 9 | Customer | P5.2 | A5.2 | 3 of 5, PERSEVERE |
| 10 | Owner | P13 | A13.2 | 0 percent, PIVOT |
| 11 | Staff | P8 | A8.4 | PERSEVERE |
| 12 | Staff | P9 | A9.5 | PIVOT |

Experiment 11 is the known conflict. The board says it tested A8.4, the SRS chain pairs it with A8.2 and S8.2. Recorded in `SRS.md` section 8.1 for the team.
