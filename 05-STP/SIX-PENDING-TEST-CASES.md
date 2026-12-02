# The Six Pending Test Cases, ready to paste when the team decides

**What this file is.** Draft test cases for the six requirements left without test cases when the R-5.3c canvas was retired. They follow the workbook's ACTUAL FORMAT. Paste them into `Manage Booking (Staff-Owner)` only after the team decides the merge, recorded in SRS section 8.1.

---

## TC-BOOK-A-032. Enter cancelled dates for a weather suspension (FR-UP-03, Should)

**Pre-conditions:** A Coast Guard or weather suspension affecting booked water activities.  
**Dependencies:** Advisory management section.  

| Step | Test Steps | Test Data | Expected Result |
|---|---|---|---|
| 1 | Open the advisory section and enter the cancelled dates. | Cancelled date range | 1. The system lists every affected booking for those dates. |
| 2 | Send the notification with the itinerary-change option. | Valid recipients | 1. Every affected guest is emailed. 2. Each email offers the option to change the itinerary. |

**Post-conditions:** Every affected guest is notified with the change option.

## TC-BOOK-A-033. Single-click broadcast during a Coast Guard advisory (FR-UP-04, Must)

**Pre-conditions:** Bookings tagged by date during an active advisory.  
**Dependencies:** Advisory management section.  

| Step | Test Steps | Test Data | Expected Result |
|---|---|---|---|
| 1 | Tag the affected bookings by date. | Advisory date | 1. The tagged bookings are selected as a group. |
| 2 | Send the single-click broadcast. | One click | 1. All tagged bookings receive the notification in one action. 2. Req: FR-UP-04 |

**Post-conditions:** All tagged bookings are notified in one action.

## TC-BOOK-A-034. Advisory management section highlights affected bookings (FR-CX-01, Must)

**Pre-conditions:** An active Coast Guard advisory naming water activities and dates.  
**Dependencies:** Advisory management section.  

| Step | Test Steps | Test Data | Expected Result |
|---|---|---|---|
| 1 | Select the water activities and the date range from the advisory. | Advisory details | 1. The system identifies every affected booking. |
| 2 | View the booking list. | Affected bookings | 1. The affected bookings are highlighted at the top of the list. 2. Req: FR-CX-01 |

**Post-conditions:** Affected bookings are highlighted at the top of the list.

## TC-BOOK-A-035. Refund status tracking per booking (FR-CX-02, Must)

**Pre-conditions:** A booking affected by an advisory with a refund due.  
**Dependencies:** Advisory resolution flow.  

| Step | Test Steps | Test Data | Expected Result |
|---|---|---|---|
| 1 | Open the affected booking and set the refund status. | Pending Review | 1. The status is recorded. |
| 2 | Move the status through Approved, Processing, and Completed. | Each value in turn | 1. Every status value is accepted and recorded. 2. No card or CVV field appears. 3. Req: FR-CX-02, FR-PY-05 |

**Post-conditions:** The refund status is tracked through its four values.

## TC-BOOK-A-036. Package itinerary protection during an advisory (FR-CX-03, Must)

**Pre-conditions:** A package booking with a water activity plus transfers and hotel nights, hit by an advisory.  
**Dependencies:** Advisory resolution flow.  

| Step | Test Steps | Test Data | Expected Result |
|---|---|---|---|
| 1 | Mark the advisory as affecting only the water activity of the package. | Package booking | 1. The water activity is cancelled. |
| 2 | Inspect the rest of the itinerary. | Package components | 1. Transfers and hotel nights survive. 2. Nothing else is cancelled. 3. Req: FR-CX-03 |

**Post-conditions:** Only the affected water activity is cancelled.

## TC-BOOK-A-037. A covered confirmed booking cannot stay confirmed (FR-CX-04, Should)

**Pre-conditions:** A confirmed booking whose slot is covered by an active advisory.  
**Dependencies:** Advisory resolution flow.  

| Step | Test Steps | Test Data | Expected Result |
|---|---|---|---|
| 1 | Open the covered confirmed booking. | Covered booking | 1. The system requires a resolution: rescheduled, refunded, or cancelled. |
| 2 | Attempt to leave it confirmed. | No resolution | 1. The system refuses. 2. Req: FR-CX-04 |

**Post-conditions:** The booking is resolved to one of the three states.

---

**TC-BOOK-A-038. The owner's grouped advisory view (FR-DB-03, Should).** A screen check, not a flow: open the owner dashboard during an active advisory and verify the affected bookings appear as one grouped view with counts of rescheduled, refunded, and unresolved. Req: FR-DB-03.

---

**Where they came from.** FR-UP-03 and FR-UP-04 from P9 and P7 through S9.2 and S7.1, Experiment 3 persevere. FR-CX-01 to FR-CX-03 from P13 through A13.3 and S13.3, with FR-CX-02 reshaped by the Experiment 10 pivot. FR-CX-04 and FR-DB-03 are supporting requirements the team inferred, extending FR-CX-01.
