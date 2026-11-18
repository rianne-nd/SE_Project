# R-5 Feature Checklist, requirements per activity diagram

**What this file is.** The content checklist for the twelve R-5 activity canvases, grouped by diagram. Each canvas lists every functional requirement the SRS traces to it, phrased as what the drawn diagram must show. Tick a box when the drawn PNG visibly contains the feature. A canvas is done when every box here is ticked and the style checklist in `R5-Steps-For-Aurora.md` section 14 passes.

**Where the mapping comes from.** `TRACEABILITY-MAP.md` section 5, generated from `SRS.md` section 7.1. If that table and this file disagree, the trace map wins. The flows themselves are `R5-Steps-For-Aurora.md`. Non-functional requirements are qualities, not drawn features, so they are not listed here.

**Drawn files.** Generated canvases live in `../02-Diagrams/SRS/drawio/` with exports in `../02-Diagrams/SRS/svg/`. The group-drawn Authenticate Access pair is `../02-Diagrams/SRS/svg/R-5.1a-AuthenticateAccess-Customer.png` and `R-5.1b-AuthenticateAccess-OwnerStaff.png`.

---

## R-5.1a Authenticate Access, Customer side

**Status.** Approved and drawn, November 17, 2026

- [ ] **FR-AC-01** (Must) Log in with an email address or username and a password, with a clear invalid-credentials path
- [ ] **FR-AC-02** (Should) Forgot password recovery through an emailed one-time passcode
- [ ] **FR-AC-03** (Must) The account created or used carries the Customer role, and role decides what the account may do
- [ ] **FR-AC-04** (Must) Nothing in the customer flow exposes payment records or other guests' contact details
- [ ] (team addition, no FR yet) The 2FA code step at every login, and the cooldown after three failed attempts, per UC-01 extensions

## R-5.1b Authenticate Access, Owner and Staff side

**Status.** Approved and drawn, November 17, 2026

- [ ] **FR-AC-01** (Must) Log in with an email address or username and a password, with a clear invalid-credentials path
- [ ] **FR-AC-02** (Should) Forgot password recovery through an emailed one-time passcode
- [ ] **FR-AC-03** (Must) The account carries the Owner or Staff role, and the dashboard reached matches the role
- [ ] **FR-AC-04** (Must) The post-login path leads to views that carry payment records and guest contact details only for these roles
- [ ] (team addition, no FR yet) The 2FA code step at every login, and the cooldown after three failed attempts, per UC-01 extensions

## R-5.2a Manage Services, Customer side

**Status.** Generated

- [ ] **FR-SC-01** (Should) The catalog shows each service with name, category, description, inclusions, duration, and price
- [ ] **FR-SC-02** (Could) Catalog filters by budget range, duration, and age suitability
- [ ] **FR-SC-04** (Should) A read-only availability badge per service and date, showing full or slots remaining
- [ ] **FR-SC-06** (Should) A slot shown as full because of the capacity toggle is reflected here
- [ ] **FR-SC-07** (Should) Availability figures reflect confirmed bookings
- [ ] **FR-IQ-04** (Should) The catalog presentation works on a mobile screen without horizontal scrolling

## R-5.2b Manage Services, Owner and Staff side

**Status.** Generated

- [ ] **FR-AC-03** (Must) Only the Owner and Staff reach the service management actions
- [ ] **FR-SC-01** (Should) The catalog data the staff side maintains matches what the customer side shows
- [ ] **FR-SC-05** (Should) The slot lookup. Staff select an activity, then date, time, and group size, and see availability with a warning when slots cannot fit the pax
- [ ] **FR-SC-06** (Should) The capacity toggle per service, date, and time, which updates the customer-facing catalog
- [ ] **FR-SC-07** (Should) Availability derived from confirmed bookings, not entered by hand

## R-5.3a Manage Booking, Customer side

**Status.** Generated. The request stays Pending

- [ ] **FR-BK-01** (Must) The booking form collects the chosen service, preferred date, number of guests, and contact details
- [ ] **FR-BK-02** (Must) The total price and the accepted payment methods appear before the customer confirms
- [ ] **FR-BK-03** (Must) One booking record is created holding guest, contact, date, and service details
- [ ] **FR-BK-05** (Should) The required fields block saving until they are filled
- [ ] **FR-SC-03** (Should) The booking runs as ordered steps with a visible progress indicator
- [ ] **FR-SC-04** (Should) Slot availability is visible before the request is made
- [ ] **FR-UP-06** (Should) A reservation acknowledgment summarizing the saved details
- [ ] **FR-UP-07** (Should) The staff-side table updates automatically when the customer submits
- [ ] **FR-UP-08** (Should) A request-under-review acknowledgment with an estimated confirmation time
- [ ] **FR-PY-01** (Must) A payment summary with the price breakdown and accepted methods before confirmation
- [ ] **FR-PY-02** (Should) Proof-of-payment upload as an image or PDF against the booking
- [ ] **FR-PY-03** (Should) A confirmation email stating the payment methods and where to submit proof
- [ ] **FR-PY-05** (Must) No card processing and no deposit for services. A hotel booking records the 50 percent deposit as a status only

## R-5.3b Manage Booking, Owner and Staff side

**Status.** Generated. The request is confirmed into a Booking

- [ ] **FR-BK-04** (Must) Search and sort the booking record by guest name, date, and pax
- [ ] **FR-BK-05** (Should) The required fields block saving until they are filled
- [ ] **FR-BK-06** (Should) Incomplete fields are highlighted in the staff booking view
- [ ] **FR-BK-07** (Must) A dashboard tab of incomplete or standby bookings, sorted by days waiting
- [ ] **FR-BK-08** (Should) A visible indicator on a booking updated in the previous 24 hours
- [ ] **FR-UP-09** (Must) An approval or rejection email stating the outcome and the next step
- [ ] **FR-PY-04** (Should) Staff mark proof of payment received and verified, with the staff member and timestamp recorded

## R-5.3c Manage Booking, Batch change and advisory

**Status.** Generated

- [ ] **FR-UP-01** (Must) Checkbox multi-select over bookings, then one status change or date move
- [ ] **FR-UP-02** (Must) One notification to every guest affected by the selected change
- [ ] **FR-UP-03** (Should) Cancelled dates entered once, affected bookings identified and emailed with the option to change the itinerary
- [ ] **FR-UP-04** (Must) Bookings tagged by date and a single-click broadcast during a Coast Guard advisory
- [ ] **FR-CX-01** (Must) The advisory management section. Staff select the water activities and date range, and affected bookings are highlighted at the top of the list
- [ ] **FR-CX-02** (Must) A refund status per booking, using Pending Review, Approved, Processing, and Completed
- [ ] **FR-CX-03** (Must) A package itinerary is not cancelled in full. Transfers, hotel nights, and unaffected land activities survive
- [ ] **FR-CX-04** (Should) A confirmed booking covered by the advisory cannot stay confirmed. Staff resolve it to rescheduled, refunded, or cancelled
- [ ] **FR-DB-03** (Should) The owner sees the advisory-affected bookings as one grouped view with counts by outcome

## R-5.4a Manage Inquiries, Customer side

**Status.** Generated

- [ ] **FR-IQ-01** (Should) An automatic acknowledgment when an inquiry or booking request arrives, stating that the message arrived and when a reply can be expected
- [ ] **FR-IQ-02** (Could) A frequently asked questions path that answers common questions without staff
- [ ] **FR-IQ-03** (Could) A rating, photo, and date submitted for a completed booking

## R-5.4b Manage Inquiries, Owner and Staff side

**Status.** Generated

- No numbered FR traces to this canvas yet, per `TRACEABILITY-MAP.md` section 5. The staff-side inquiry steps currently read through R-5.4a and R-5.3b. Confirm with the team whether the staff inquiry flow needs a mapped requirement before this canvas carries features in the submission.

## R-5.5a Manage Account, Customer side

**Status.** Generated

- [ ] **FR-AC-04** (Must) The customer account flow never exposes payment records or guest contact details beyond the customer's own

## R-5.5b Manage Account, Owner and Staff side

**Status.** Generated

- [ ] **FR-AC-03** (Must) Owner and Staff roles are distinct, and the account actions respect the permission split
- [ ] **FR-AC-04** (Must) Payment records and guest contact details stay restricted to these roles

## R-5.6 Manage Logs, Owner only

**Status.** Generated

- No numbered FR traces to this canvas yet. The Manage Logs function was added in the November 16 revision and its requirements are still unwritten, the same situation as the 2FA steps. Recorded as a gap in the SRS. Do not draw features that no requirement names.

---

## Requirements with no canvas, by design

These four are real requirements with real evidence. They are deliberately not drawn, and each carries a pointer note in `TRACEABILITY-MAP.md` section 5.

- **FR-BK-09** (Must). Staff record a booking on behalf of a customer who inquired through chat, using the same form and validation as R-5.3a. See R-5 section 6.4 of the blueprint
- **FR-UP-05** (Should). The supplier follow-up reminder after one business day. See SRS UC-07
- **FR-DB-01** (Must). The owner dashboard of confirmation status and pending follow-ups. A screen, not a flow. See SRS UC-04
- **FR-DB-02** (Should). The colour-coded pending-supplier badge. A screen element, not a flow. See SRS UC-04

## Guard rails

- **S5.1, S4.2, and S13.2 are excluded and S9.5 is deferred.** None of them may appear as a drawn step or a named feature in any canvas. The full fence is `TRACEABILITY-MAP.md` section 2
- **R-5.4b and R-5.6 carry no numbered requirements yet.** Draw only what a mapped requirement or a recorded team addition names
- The two 2FA additions are drawn in R-5.1a and R-5.1b as team additions with no FR. They are recorded in UC-01 and in the SRS open items
