# Figure R-5, the activity diagrams, reviewed and ready to draw

**What this file is.** The checked flow for every activity diagram in Figure R-5. Each section gives the pre and post conditions, the Mermaid source, the requirements behind it, and a short narrative seed for the SRS.

**Reviewed:** November 14, 2026, against `SRS.md` version 1.0, the course rules in `../00-Lessons/Diagram-Rules-From-Weekly-Notes.md`, and the two existing diagrams in `../02-Diagrams/`.

**The short version.** Five main functions. Ten canvases. Login has one. The four other functions have a customer side and a admin side, and Manage Booking has one more for the batch and advisory flow. Two canvases exist and need small additions. Eight are new. **Manage Payments was missing from the earlier version entirely.**

---

## 1. What the review found

| # | Finding | Fix |
|---|---|---|
| 1 | **Manage Payments had no diagram**, even though it is a main function in SRS section 5.1 | Added R-5.5a and R-5.5b |
| 2 | The old file listed **seven diagrams for four functions**, with no Payments | Now five functions and ten canvases, mapped in section 2 |
| 3 | **"Manage Login"** was not the function name. SRS section 5.1 calls it **Login** | Renamed |
| 4 | The old file used **bars for menus of choices**. The class rule says a bar is for work that runs at the same time | Alternative choices now use a diamond. Bars only for parallel work |
| 5 | **Booking, customer side** was missing pax, the price and payment methods, the required-field check, and the saved details with the confirmation time | Added to R-5.3a |
| 6 | **Booking, admin side** had dropped the incomplete-bookings tab, the search and sort step, and the audit entry | Restored in R-5.3b |
| 7 | **Login** had no OTP resend and no failed-attempt log, both required by UC-01 | Added to R-5.1 |
| 8 | **Manage Services** had no staff slot lookup, which FR-SC-05 requires | Added to R-5.2b |
| 9 | **Manage Inquiries** had no rating branch, which FR-IQ-03 requires | Added to R-5.4a |
| 10 | The earlier draft used Admin while the SRS separated Owner and Staff | **Decided.** Admin is the single back-office actor for now. The owner and staff split returns in a later phase |
| 11 | **Catalog maintenance has no FR.** The owner add, edit, and remove actions come from UC-10 and the section 2.2 permission matrix, not from an FR-SC requirement | R-5.2b traces to FR-AC-03 for the role rule. A clean FR would need adding, see section 9 |
| 12 | **The staff reply to an inquiry has no FR.** UC-09 step 5 says staff answer, but no FR-IQ requirement states it | R-5.4b traces to FR-IQ-01 and UC-09. See section 9 |
| 13 | **FR-SC-06 contradicts the permission matrix.** FR-SC-06 gives the capacity toggle to staff and owner. Section 2.2 and UC-10 give catalog control to the owner only | R-5.2b follows the matrix. Confirm and fix one side, see section 9 |

---

## 2. The five functions and the ten canvases

| Function | Canvases | Actor on the canvas | Requirements | Use case |
|---|---|---|---|---|
| **Login** | R-5.1 | Customer, Admin | FR-AC-01 to FR-AC-04 | UC-01 |
| **Manage Services** | R-5.2a Customer side | Customer | FR-SC-01, FR-SC-02, FR-SC-04, FR-SC-06, FR-SC-07, FR-IQ-04 | UC-02 |
| | R-5.2b Admin side | Admin | FR-AC-03, FR-SC-01, FR-SC-05, FR-SC-06, FR-SC-07 | UC-10 |
| **Manage Booking** | R-5.3a Customer side | Customer | FR-BK-01 to FR-BK-03, FR-BK-05, FR-SC-03, FR-SC-04, FR-UP-06, FR-UP-07, FR-UP-08 | UC-03 |
| | R-5.3b Admin side | Admin | FR-BK-04 to FR-BK-08, FR-UP-09 | UC-04, UC-06 |
| | R-5.3c Batch and advisory | Admin | FR-UP-01 to FR-UP-04, FR-CX-01 to FR-CX-04, FR-DB-03 | UC-07, UC-08 |
| **Manage Inquiries** | R-5.4a Customer side | Customer | FR-IQ-01 to FR-IQ-03 | UC-09 |
| | R-5.4b Admin side | Admin | No direct FR. UC-09 step 5, see section 9 | UC-09 |
| **Manage Payments** | R-5.5a Customer side | Customer | FR-PY-01, FR-PY-02, FR-PY-03, FR-PY-05 | UC-05 |
| | R-5.5b Admin side | Admin | FR-PY-04 | UC-05 |

### Drawing status

**All ten canvases are now generated as editable draw.io files, with an SVG preview beside each.**

| Canvas | draw.io source | Preview |
|---|---|---|
| R-5.1 Login | `../02-Diagrams/drawio/R-5.1-Login.drawio` | `../02-Diagrams/svg/R-5.1-Login.svg` |
| R-5.2a Services, Customer | `../02-Diagrams/drawio/R-5.2a-ManageServicesCustomerSide.drawio` | matching `.svg` |
| R-5.2b Services, Admin | `../02-Diagrams/drawio/R-5.2b-ManageServicesAdminSide.drawio` | matching `.svg` |
| R-5.3a Booking, Customer | `../02-Diagrams/drawio/R-5.3a-ManageBookingCustomerSide.drawio` | matching `.svg` |
| R-5.3b Booking, Admin | `../02-Diagrams/drawio/R-5.3b-ManageBookingAdminSide.drawio` | matching `.svg` |
| R-5.3c Booking, Batch and Advisory | `../02-Diagrams/drawio/R-5.3c-ManageBookingBatchAndAdvisory.drawio` | matching `.svg` |
| R-5.4a Inquiries, Customer | `../02-Diagrams/drawio/R-5.4a-ManageInquiriesCustomerSide.drawio` | matching `.svg` |
| R-5.4b Inquiries, Admin | `../02-Diagrams/drawio/R-5.4b-ManageInquiriesAdminSide.drawio` | matching `.svg` |
| R-5.5a Payments, Customer | `../02-Diagrams/drawio/R-5.5a-ManagePaymentsCustomerSide.drawio` | matching `.svg` |
| R-5.5b Payments, Admin | `../02-Diagrams/drawio/R-5.5b-ManagePaymentsAdminSide.drawio` | matching `.svg` |

**What is generated.** Every node and every edge from the Mermaid below, plus the title, the precondition, and the postcondition on the canvas. The layout is automatic, so it is readable but not hand-tuned. Open the `.drawio` in draw.io, nudge anything that crowds, then export the PNG.

**What is not generated.** The PNG exports. draw.io has no offline exporter here, so open each `.drawio` and use File, Export as, PNG. Save the PNG into `02-Diagrams/`.

**How to regenerate.** After editing any Mermaid block below, run:

```powershell
python 02-Diagrams/tools/build_r5.py
```

The generator reads this file, so the diagrams and the blueprint cannot drift apart.

---

### Why ten canvases for five functions

The course rule is one diagram per function. Four functions have two different actors and two different flows. Drawing them on one canvas would either need lanes, which the team has ruled out, or produce a canvas nobody can read.

Manage Booking has a third canvas because the batch and advisory flow is too large to fold into the staff approval flow. It is still the same function, seen from the staff and owner side.

The pair is presented as **one figure with two sides**, for example R-5.3a and R-5.3b under Manage Booking. The narrative treats the pair as one function. Confirm this presentation with the PM before submission. If the professor counts canvases rather than functions, present each pair under one caption with the sides as sub-figures, not as extra functions.

---

## 3. How the diagrams are drawn

| Element | How the team does it |
|---|---|
| **Grouping** | **None.** No lanes, no subgraphs. One flow, top to bottom |
| **Title** | Top of the canvas, naming the function and the side, for example **Manage Booking \| Customer Side** |
| **Precondition** | **Plain text above the start circle** |
| **Postcondition** | **Plain text beside or below the end circle** |
| **Start** | Filled black circle |
| **End** | Black circle with a ring inside |
| **Actions** | Rounded rectangles, each starting with a verb |
| **Decisions** | Diamonds, with a guard on every outgoing arrow, for example `yes` and `no` |
| **Alternative choices** | **Diamond with one guard per choice.** Not a bar |
| **Parallel work** | **Bar above and bar below**, for steps that genuinely run at the same time |
| **Loops** | An arrow travelling back up to the earlier action |

**The corrected rule on bars.** The class rule says a bar is for processes that run **simultaneously**. A menu of choices is a **decision**, even when it has six branches. The earlier version of this file used a bar for the Manage Services menu. That is corrected in R-5.2b.

**Mermaid note.** Mermaid has no sync bar shape. The source marks the bar as `FORK` and `JOIN`. In draw.io, draw both as thick horizontal bars.

**One start per canvas.** The start is the precondition. A canvas may have more than one end circle when the outcomes genuinely differ, and each end carries its own postcondition label. Where the outcomes are the same, share one end circle. The fork and advisory canvas and the customer catalog canvas both use this, because "left without choosing" and "ready to book" are different postconditions.

---

## 4. R-5.1 Login

**Title:** Login
**Precondition:** The user is on the login page and has an existing account.
**Postcondition:** The user has an authenticated session with access to the dashboard for their role. Failed attempts are logged.

```mermaid
flowchart TD
    S([Start]) --> A[Enter email address or username]
    A --> B[Enter password]
    B --> C[Click the login button]
    C --> D{Credentials valid?}
    D -->|no| E[Display Invalid credentials]
    E --> F[Log the failed attempt]
    F --> G{Recover the password?}
    G -->|no| A
    G -->|yes| H[Enter the registered email address]
    H --> I[Generate a one-time passcode]
    I --> J[Send the passcode by email]
    J --> K[Enter the one-time passcode]
    K --> L{Passcode correct and not expired?}
    L -->|no| M{Resend the passcode?}
    M -->|yes| I
    M -->|no| K
    L -->|yes| N[Enter a new password]
    N --> O[Confirm the new password]
    O --> P{Passwords match and meet the rules?}
    P -->|no| Q[Display the password rule that failed]
    Q --> N
    P -->|yes| R[Save the password as a salted hash]
    R --> A
    D -->|yes| T[Load the dashboard for the user role]
    T --> U([End])
```

**Requirement trace:** FR-AC-01, FR-AC-02, FR-AC-03, FR-AC-04, NFR-SEC-01, NFR-SEC-04, NFR-USA-04, UC-01.

**What changed from the existing PNG.** Two additions. The passcode resend loop, because UC-01 extension 1c says a wrong or expired passcode allows a resend. The failed-attempt log, because UC-01's postcondition records it.

**Narrative seed.** This diagram models the only door into the system. Credentials decide whether the user enters. A failed attempt offers recovery, and recovery is guarded by a single-use passcode and a password rule check, so a forgotten password never becomes a bypass. The role loaded at the end decides which functions the user sees, which is the access rule in FR-AC-03.

---

## 5. R-5.2 Manage Services

### 5.1 R-5.2a Manage Services, Customer Side

**Title:** Manage Services \| Customer Side
**Precondition:** None. Browsing the catalog does not require an account.
**Postcondition:** The customer has selected an available slot and moved into Manage Booking, or has left the catalog without choosing.

```mermaid
flowchart TD
    S([Start]) --> A[Open the service catalog]
    A --> B[Browse services by category]
    B --> C{Filter the catalog?}
    C -->|yes| D[Enter a budget range, duration, or age preference]
    D --> E[Show the matching services]
    E --> F[Open a service]
    C -->|no| F
    F --> G[Read the description, inclusions, duration, price, and payment methods]
    G --> H[Choose a preferred date]
    H --> I[View the availability badge for that date]
    I --> J{Is the slot full?}
    J -->|yes| K[Display Fully Booked for that date]
    K --> L{Look at another service or date?}
    L -->|yes| B
    L -->|no| M([End without choosing])
    J -->|no| N[Select the slot]
    N --> O[Continue to Manage Booking, customer side]
    O --> P([End ready to book])
```

**Requirement trace:** FR-SC-01, FR-SC-02, FR-SC-04, FR-SC-06, FR-SC-07, FR-IQ-04, UC-02.

**What changed.** The optional filter is now a decision, not an action called "Optionally filter". The date is chosen before the availability check, because availability is per date and time. The full branch has a way out, so the customer is not trapped in a loop.

**Narrative seed.** This is the customer's window into what the business sells. The filter is optional because most customers browse by category, and the availability badge is read-only because FR-SC-04 and FR-SC-07 derive it from confirmed bookings, so only a confirmed booking changes the count. The full branch offers another date or another service, which is the alternative the survey respondents said they wanted instead of a dead end.

### 5.2 R-5.2b Manage Services, Admin Side

**Title:** Manage Services \| Admin Side
**Precondition:** The owner or a staff member is logged in. Catalog changes are owner-only.
**Postcondition:** The chosen task is complete. The catalog and slot availability reflect what the business sells, or staff have the availability answer they needed without changing anything.

```mermaid
flowchart TD
    S([Start]) --> A[Open Manage Services]
    A --> T{Which task?}
    T -->|add| AD1[Enter the service details]
    AD1 --> AD2[Set the price, inclusions, duration, and age suitability]
    AD2 --> AD3[Assign the provider]
    AD3 --> AD4[Save the service]
    T -->|edit| ED1[Select an existing service]
    ED1 --> ED2[Update the fields]
    ED2 --> ED3[Save the service]
    T -->|remove| RM1[Select the service]
    RM1 --> RM2{Has existing bookings?}
    RM2 -->|yes| RM3[Archive the service instead of deleting it]
    RM2 -->|no| RM4[Delete the service]
    T -->|view| VW1[Open the service list]
    VW1 --> VW2[Filter the list by category]
    T -->|set capacity| CP1[Choose the service, date, and time]
    CP1 --> CP2[Set the slots and capacity for the date]
    CP2 --> CP3{Did the provider report the slot full?}
    CP3 -->|yes| CP4[Toggle the slot to full]
    CP3 -->|no| CP5[Keep the slot available]
    T -->|check availability| CK1[Choose the activity, date, time, and group size]
    CK1 --> CK2[Display full, slots remaining, or a warning that the pax cannot fit]
    AD4 --> U[Update the customer-facing catalog]
    ED3 --> U
    RM3 --> U
    RM4 --> U
    CP4 --> U
    CP5 --> U
    U --> Z([End])
    VW2 --> Z
    CK2 --> Z
```

**Requirement trace:** FR-AC-03, FR-SC-01, FR-SC-05, FR-SC-06, FR-SC-07, UC-10.

**What changed.** The menu is now a **decision**, not a bar. The old file used a bar for the five owner tasks, which reads as five things happening at once. The staff slot lookup from FR-SC-05 is added, and the title now names both actors. The remove branch archives a service with existing bookings instead of deleting it, so historical bookings stay valid.

**Narrative seed.** This is the back office of the catalog. Only the owner can add, edit, remove, or set capacity, while staff can look up a slot before answering a customer. The owner-only actions follow the role rule in FR-AC-03, and the staff lookup is FR-SC-05. The archive branch exists because a service with past bookings cannot disappear without breaking those records. The capacity toggle is the manual override the client asked for when a provider reports a slot full.

---

## 6. R-5.3 Manage Booking

### 6.1 R-5.3a Manage Booking, Customer Side

**Title:** Manage Booking \| Customer Side
**Precondition:** The customer has an account and is on the booking request page. When arriving from the catalog, the activity and timeslot are already chosen.
**Postcondition:** A booking exists in pending status. The customer has an acknowledgment. Admin can see the booking in the record and the incomplete-bookings tab.

```mermaid
flowchart TD
    S([Start]) --> A[Create a new booking request]
    A --> B[Enter name]
    B --> C[Enter email address]
    C --> D[Enter contact number]
    D --> E[Enter number of guests]
    E --> F[Choose an activity]
    F --> G[Choose a timeslot]
    G --> H{Are there sufficient slots?}
    H -->|no| I[Offer the next available timeslot or date]
    I --> G
    H -->|yes| J[Add the activity to the itinerary]
    J --> K{Add another activity?}
    K -->|yes| F
    K -->|no| L[Review the itinerary]
    L --> M[Display the total price and accepted payment methods]
    M --> N{Confirm the booking request?}
    N -->|no| O[Edit the booking details]
    O --> L
    N -->|yes| P[Press the submit button]
    P --> Q{All required fields complete?}
    Q -->|no| R[Name the missing field and what is needed]
    R --> O
    Q -->|yes| T[FORK]
    T --> U[Send the acknowledgment email with the saved details and the estimated confirmation time]
    T --> V[Save the booking as pending and upload it to Admin Booking Records]
    U --> W[JOIN]
    V --> W
    W --> X([End])
```

**Requirement trace:** FR-BK-01, FR-BK-02, FR-BK-03, FR-BK-05, FR-SC-03, FR-SC-04, FR-UP-06, FR-UP-07, FR-UP-08, NFR-REL-03, NFR-USA-04, UC-03.

**What changed from the existing PNG.** Four additions. **Number of guests**, which FR-BK-01 requires and the existing flow never asks for. **The total price and payment methods before the customer confirms**, which FR-BK-02 makes mandatory. **The required-field check**, which FR-BK-05 and UC-03 extension 6a require. **The saved details and the estimated confirmation time** in the acknowledgment, which FR-UP-06 and FR-UP-08 require. The fork and join are correct and stay.

**Narrative seed.** This diagram turns a chat conversation into a complete record. The customer cannot confirm until the price and the payment methods have been shown, which is the finding behind FR-BK-02. The required-field check exists because six of six owner and staff respondents named incomplete details as the reason they message the customer back. The fork sends the acknowledgment and writes the staff record at the same time, and the booking is saved even if the email fails.

### 6.2 R-5.3b Manage Booking, Admin Side

**Title:** Manage Booking \| Admin Side
**Precondition:** At least one booking request exists in the staff booking record. A staff member or the owner is logged in.
**Postcondition:** The booking is confirmed, rejected, or offered an alternative. The customer has been notified, or the failed send is visible to staff. The audit log records the decision and who made it.

```mermaid
flowchart TD
    S([Start]) --> A[Open Admin Booking Records]
    A --> B[Search or sort the record by name, date, or pax]
    B --> C[Select a booking record]
    C --> D[Review the booking request]
    D --> E{All required details present?}
    E -->|no| F[Mark the booking as incomplete and highlight the missing fields]
    F --> G[List it on the incomplete-bookings tab, oldest waiting first]
    G --> H[Contact the customer for the missing details]
    H --> I[Update the booking record]
    I --> I2[Show the updated indicator on the record]
    I2 --> E
    E -->|yes| J[Contact the provider to confirm capacity]
    J --> K{Did the provider confirm?}
    K -->|no| L{Can another slot be offered?}
    L -->|yes| L1[Propose another slot to the customer]
    L -->|no| L2[Reject the booking]
    K -->|yes| M[Approve the booking]
    M --> N[Set the status to confirmed]
    L1 --> P[Record the decision, the staff member, and the time in the same transaction as the status change]
    L2 --> P
    N --> P
    P --> O[Send the email with the outcome and the next step]
    O --> Q([End])
```

**Requirement trace:** FR-BK-04, FR-BK-05, FR-BK-06, FR-BK-07, FR-BK-08, FR-UP-09, NFR-AUDIT-01, UC-04, UC-06.

**What changed from your version.** Three things were restored because the SRS makes them Must or Should. **Search or sort by name, date, or pax** (FR-BK-04, Must). **List the incomplete booking on the tab, oldest waiting first** (FR-BK-07, Must, and Experiment 11 persevered). **The audit entry** (NFR-AUDIT-01). The 24-hour updated indicator (FR-BK-08) is also added. "Reject the booking or propose another slot" is split into a decision, because the two outcomes send different messages.

**Narrative seed.** This is the step where a request becomes a commitment. The completeness check comes first because the fastest way to lose a booking is to confirm one with a missing hotel or pax count. The search step is FR-BK-04, and the incomplete tab that follows is FR-BK-07. The provider call is still manual because the client said providers have no fixed schedule. The tab is sorted oldest first so the guest who has waited longest is served first, and the audit entry makes the decision traceable.

### 6.3 R-5.3c Manage Booking, Batch and Advisory

**Title:** Manage Booking \| Batch and Advisory
**Precondition:** At least one confirmed booking exists. A staff member or the owner is logged in. For the advisory branch, a Coast Guard memorandum has been issued.
**Postcondition:** Either no booking was changed, or every affected booking has a resolved state. Every affected guest is notified, or the failed send is visible to staff. Every change and the actor are recorded.

```mermaid
flowchart TD
    S([Start]) --> A[Open the booking list]
    A --> B{What is the trigger?}
    B -->|schedule change| C[Select the bookings with checkboxes]
    C --> D[Choose the new date or status]
    D --> E[Show the affected bookings before saving]
    E --> F{Confirm the change?}
    F -->|no| G([End without changes])
    F -->|yes| H[Apply the change to all selected bookings]
    H --> J[Record the change and the actor]
    J --> I[Email every affected guest]
    I --> K([End])
    B -->|Coast Guard advisory| L[Open the advisory section]
    L --> M[Select the water activities and the date range from the advisory]
    M --> N[List every affected booking as one grouped view, marking transfers and hotel nights separately]
    N --> O{Are any bookings affected?}
    O -->|no| P[Display that no bookings are affected]
    P --> K
    O -->|yes| Q[Choose the action for each booking, reschedule, refund, or cancel]
    Q --> R{Does every booking take the same action?}
    R -->|no| S2[Resolve the exceptions one at a time]
    S2 --> T[Apply the action to the selected bookings]
    R -->|yes| T
    T --> V[Set the refund status where a refund applies]
    V --> W[Record the change and the actor]
    W --> U[Email each affected guest]
    U --> K
```

**Requirement trace:** FR-UP-01, FR-UP-02, FR-UP-03, FR-UP-04, FR-CX-01, FR-CX-02, FR-CX-03, FR-CX-04, FR-DB-03, NFR-AUDIT-01, UC-07, UC-08.

**Why this canvas exists.** The old file left out the batch and advisory flows entirely. This is the flow with the strongest experiment behind it. Experiment 3 persevered, and the client described mass cancellations affecting more than six bookings at once. Leaving it out would drop FR-UP-01 to FR-UP-04 and FR-CX-01 to FR-CX-04 from the model.

**Narrative seed.** This diagram handles one change that touches many bookings. The schedule-change branch is the direct replacement for opening each booking one at a time. The batch action is FR-UP-01, and the grouped advisory view is FR-CX-01 and FR-DB-03. The advisory branch follows a Coast Guard memorandum, which can suspend water operations for a date range and leave transfers and hotel nights untouched. The refund status is recorded, not computed, because Experiment 10 pivoted on the mass-refund assumption.

### 6.4 What sits inside Manage Booking but is not on these canvases

| Subfunction | Where it is covered | Note |
|---|---|---|
| Incomplete booking follow-up | R-5.3b | The decision and the tab |
| Batch schedule change | R-5.3c | The first branch |
| Mass cancellation and advisory | R-5.3c | The second branch |
| Record a booking on behalf of a customer, FR-BK-09 | Not drawn | Uses the same form and validation as R-5.3a. Add a branch only if the PM asks |
| Supplier follow-up reminder, FR-UP-05 | Not drawn | A reminder after one business day. Add it as a loop from the provider confirmation decision if the PM wants it |
| Update booking details, UC-06 | Partly in R-5.3b | The incomplete branch updates the record. A general edit path can reuse the same steps |
| Admin dashboard, FR-DB-01 to FR-DB-03 | Not drawn | A dashboard is a view, not a process. It is covered by the use case description and the screen mockup |

---

## 7. R-5.4 Manage Inquiries

### 7.1 R-5.4a Manage Inquiries, Customer Side

**Title:** Manage Inquiries \| Customer Side
**Precondition:** None for an inquiry. For a rating, the customer has a completed booking.
**Postcondition:** The inquiry is submitted and acknowledged, the customer answered the question from the FAQ, or the rating is submitted.

```mermaid
flowchart TD
    S([Start]) --> A[Open Manage Inquiries]
    A --> B{What does the customer need?}
    B -->|ask a question| C{Browse the FAQ first?}
    C -->|yes| D[Read the FAQ entries]
    D --> E{Is the question answered?}
    E -->|yes| Z([End answered from the FAQ])
    E -->|no| F[Fill in the inquiry form]
    C -->|no| F
    F --> G[Enter name]
    G --> H[Enter email address or contact number]
    H --> I[Enter the question]
    I --> J[Submit the inquiry]
    J --> K[Send an automatic acknowledgment with the expected reply time]
    K --> L([End inquiry or rating recorded])
    B -->|rate a completed experience| M[Select the completed booking]
    M --> N[Give a rating]
    N --> O[Upload a photo]
    O --> P[Enter the date of the experience]
    P --> Q[Submit the rating]
    Q --> L
```

**Requirement trace:** FR-IQ-01, FR-IQ-02, FR-IQ-03, NFR-USA-04, UC-09.

**What changed.** The FAQ is a branch, not a separate diagram, which matches the class rule that a webpage is content and not a function. The rating branch is added because FR-IQ-03 is folded into Manage Inquiries in SRS section 5.1. If the PM decides the rating is too small to model, remove the branch and say so in the narrative.

**Narrative seed.** This diagram keeps a customer from waiting when the answer already exists. The FAQ branch is tried first because most pre-booking questions repeat, and it is FR-IQ-02. The acknowledgment is FR-IQ-01 and is about clarity, not speed, which is what Experiment 1 showed when customers said they did not mind waiting but did mind not knowing. The rating branch is FR-IQ-03 and closes the loop after the trip.

### 7.2 R-5.4b Manage Inquiries, Admin Side

**Title:** Manage Inquiries \| Admin Side
**Precondition:** At least one new inquiry is in the queue. A staff member is logged in.
**Postcondition:** The inquiry is answered and either converted to a booking request or closed.

```mermaid
flowchart TD
    S([Start]) --> A[Open the inquiry queue]
    A --> B[Select an inquiry]
    B --> C[Review the question]
    C --> D{Can staff answer now?}
    D -->|no| E[Gather the details from the provider]
    E --> F[Add the details to the inquiry]
    F --> D
    D -->|yes| G[Reply to the customer]
    G --> H{Does this become a booking?}
    H -->|yes| I[Convert the inquiry into a booking request]
    I --> J[Continue to Manage Booking, admin side]
    J --> K([End])
    H -->|no| L[Close the inquiry]
    L --> K
```

**Requirement trace:** UC-09. FR-IQ-01 covers the inquiry record and the customer acknowledgment. The staff reply itself has no FR, see section 9.

**What changed.** The provider loop is explicit. A staff member who cannot answer yet gathers the details and returns to the same decision, instead of leaving the inquiry in limbo. The conversion path points into Manage Booking, so the two functions connect instead of duplicating each other.

**Narrative seed.** This is the admin side of the same conversation. The first decision asks whether the answer is already available, because many inquiries need a provider call before a reply is honest. The second decision asks whether the question is really a booking in disguise, which is how most chat inquiries arrive. Converting it creates a booking request with the details already captured. It supports FR-IQ-01 by keeping the inquiry in one record and closing it with an answer, although the reply itself has no FR of its own.

---

## 8. R-5.5 Manage Payments

### 8.1 R-5.5a Manage Payments, Customer Side

**Title:** Manage Payments \| Customer Side
**Precondition:** The customer has a confirmed booking with an amount due.
**Postcondition:** The proof of payment is stored privately and is waiting for staff verification. No card data is stored.

```mermaid
flowchart TD
    S([Start]) --> A[Open the confirmation email with the payment methods and the upload link]
    A --> B[Open the confirmed booking]
    B --> C[Open the payment section]
    C --> D[View the price breakdown, total, and accepted payment methods]
    D --> E[Pay outside the system by bank transfer, GCash, or cash]
    E --> F[Upload the proof of payment as an image or PDF]
    F --> G{Is the file type and size accepted?}
    G -->|no| H[Display the accepted formats and the reason]
    H --> F
    G -->|yes| I[Submit the proof of payment]
    I --> J[Store the file privately against the booking]
    J --> K[Display Waiting for verification]
    K --> L([End waiting for staff verification])
```

**Requirement trace:** FR-PY-01, FR-PY-02, FR-PY-03, FR-PY-05, NFR-PRIV-02, NFR-PRIV-04, NFR-USA-04, UC-05.

**Why this canvas is new.** The old file had no Payments diagram. FR-PY-01 and FR-PY-02 are functional requirements and UC-05 has a full flow, so the function needs a canvas.

**Narrative seed.** This diagram records a payment without processing money. The system never takes a card, which is the constraint in FR-PY-05. The customer pays through a channel the business already uses, then uploads proof, and the file is stored privately so a screenshot of a receipt never becomes a public link. The confirmation email tells the customer where to submit the proof, and the waiting message says the next step is a staff check, not another payment.

### 8.2 R-5.5b Manage Payments, Admin Side

**Title:** Manage Payments \| Admin Side
**Precondition:** At least one proof of payment is waiting for verification. A staff member or the owner is logged in.
**Postcondition:** The payment is verified or rejected with a reason. The acting staff member and the timestamp are recorded.

```mermaid
flowchart TD
    S([Start]) --> A[Open the payment queue]
    A --> B[Select a booking]
    B --> C[View the amount due and the uploaded proof]
    C --> D{Is the proof clear and correct?}
    D -->|no| E[Mark the proof as rejected with a reason]
    E --> E2[Record the rejection, the staff member, and the timestamp]
    E2 --> F[Notify the customer to submit a new proof]
    F --> G([End])
    D -->|yes| H[Mark the payment as verified and update the payment status on the booking]
    H --> I[Record the verifying staff member and the timestamp]
    I --> G
```

**Requirement trace:** FR-PY-04, NFR-AUDIT-01, NFR-AUDIT-02, NFR-PRIV-03, UC-05.

**Why this canvas is new.** Same reason as R-5.5a. The verification step is the one the client currently does by hand, and NFR-AUDIT-02 requires the verifier and the time.

**Narrative seed.** This is the manual check the client already performs, moved into the record. Admin compares the proof against the amount due and either verify it or send it back with a reason. The verifier and the timestamp are recorded because NFR-AUDIT-02 requires them and a payment dispute without provenance cannot be settled. Access is limited by NFR-PRIV-03, so only Admin sees the proof, and within Admin only the owner level flag. A rejected proof stays in the record, so the customer cannot claim a second upload was the first.

---

## 9. What still needs a decision or a requirement before the drawings are final

| # | Decision | What it changes |
|---|---|---|
| 1 | The ten-canvas presentation, one figure with two sides | Whether the pairs are captioned as sub-figures or as separate figures |
| 2 | The notification channel, email, Messenger, or both | Every email action in R-5.1, R-5.3a, R-5.3b, R-5.3c, R-5.4a, and R-5.5a |
| 3 | S4.1, the red-dot indicator or the structured-field entry | R-5.3b shows only "the updated indicator", which fits either answer |
| 4 | Whether S9.5 is built | The advisory branch uses FR-UP-01 and FR-UP-02, so it works without S9.5. If S9.5 returns, add its preset replies to the notification step |
| 5 | Experiments 5, 6, and 7 | If Experiment 5 fails, drop the search step in R-5.3b. If 6 fails, drop the upload branch in R-5.5a. If 7 fails, drop the guided booking in R-5.3a |
| 6 | **Decided.** Owner and Staff are one actor, Admin, for now | Closed. Titles and permission notes on R-5.2b and R-5.3b now name Admin |
| 7 | The real business name in the fishbone and the deck | Nothing in these diagrams, but the SRS that contains them |

**Two trace gaps and one contradiction to be honest about.**

| # | Gap | What to say or do |
|---|---|---|
| A | **Catalog maintenance has no FR of its own.** The owner adding, editing, and removing a service sits in UC-10 and in the section 2.2 permission matrix, but no FR-SC requirement states it. R-5.2b traces to FR-AC-03 for the role rule and to FR-SC-01 for the catalog itself | If the panel asks which requirement authorizes the add and remove actions, the answer is the permission matrix and UC-10. Add FR-SC-08 for catalog maintenance if a clean trace is wanted |
| B | **The staff reply to an inquiry has no FR of its own.** UC-09 step 5 says staff answer, and R-5.4b traces to FR-IQ-01 and UC-09. No requirement states the reply itself | Add FR-IQ-05 for the staff reply if the panel asks. Otherwise cite UC-09 step 5 |
| C | **FR-SC-06 contradicts the permission matrix.** FR-SC-06 gives the capacity toggle to staff and owner. Section 2.2 and UC-10 give catalog management to the owner only. R-5.2b follows the matrix and treats capacity as an owner task | Confirm with the PM. If staff may toggle a slot to full, add staff to that branch and update section 2.2. If not, change FR-SC-06 to owner only |

These are SRS gaps, not diagram errors. The diagrams are faithful to the use cases. Do not invent a requirement ID on the canvas to cover any of them.

---

## 10. Who draws what

| Canvas | Person | Why |
|---|---|---|
| R-5.3b Booking, Admin Side | Ed | Largest canvas, carries the 6 of 6 incomplete-details finding |
| R-5.3c Booking, Batch and Advisory | Ed | Carries Experiment 3 and the mass-cancellation problem |
| R-5.5a Payments, Customer Side | Ed | Short |
| R-5.5b Payments, Admin Side | Ed | Short |
| R-5.2a Services, Customer Side | Aurora | Short |
| R-5.2b Services, Admin Side | Aurora | Medium, six branches |
| R-5.4a Inquiries, Customer Side | Aurora | Short |
| R-5.4b Inquiries, Admin Side | Aurora | Short |
| R-5.1 Login and R-5.3a Booking, Customer Side | Both | Check the existing PNGs, then add the missing steps in section 11 |

**If time runs short**, draw R-5.3b and R-5.3c first. They carry the two strongest findings in the Validation Board. The Payments pair is next because it is short and closes a whole main function.

---

## 11. Fixes to the two existing PNGs

| PNG | What to add |
|---|---|
| `Activitydiagram_Grp4 - 3ITE-Login.drawio.png` | The passcode resend loop after a wrong or expired passcode. The failed-attempt log after the invalid credentials message |
| `Activitydiagram_Grp4 - 3ITE-Booking.drawio.png` | Number of guests after the contact number. The total price and payment methods before the confirm decision. The required-field check after submit. The saved details and the estimated confirmation time in the acknowledgment email |

Keep the rest of both files. They already have the correct start, end, precondition, postcondition, decisions, and fork and join.

---

## 12. Message to send Aurora

> "I reviewed the R-5 file against the SRS. There are ten canvases for five functions now, not seven. Manage Payments was missing, so it has two new canvases. Four functions have a customer side and a admin side.
>
> Two canvases exist, Login and Booking Customer Side. They need small additions, listed in the file. The other eight are new.
>
> I take the Booking Admin canvas, the Booking batch canvas, and the Payments pair. You take Services Customer, Services Admin, Inquiries Customer, and Inquiries Admin.
>
> Same style as our existing files. No lanes. Title at the top with the function and the side. Precondition above the start circle, postcondition beside the end circle. Actions start with a verb. A diamond for every choice, with a guard on every arrow. A bar only for work that runs at the same time, with a join bar to close it.
>
> The Mermaid source for every canvas is in the file, and the canvases are already generated from it. Regenerate rather than redraw by hand. Colour scheme, confirmed by the team: shape fill `#FFFFC0` pale yellow, outline `#FF0000` red, text black, connectors red, start and end states black fill with a red outline."

---

## 13. Checklist per diagram

- [ ] Precondition written on the canvas
- [ ] Postcondition written on the canvas
- [ ] One start circle, and every end circle has its postcondition
- [ ] Title names the function and the side
- [ ] The side names an SRS actor, Customer or Admin
- [ ] No lanes or grouping boxes
- [ ] Start is a filled circle, end is a ringed circle
- [ ] Every action starts with a verb
- [ ] Every decision has a guard on every outgoing arrow
- [ ] Alternative choices use a diamond, not a bar
- [ ] Parallel work uses a fork bar and a join bar
- [ ] No crossing arrows
- [ ] Every diagram has a caption and a narrative that names at least one FR
- [ ] Text legible at print size
- [ ] No real business name in any label
