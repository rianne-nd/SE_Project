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

## 2. The six main functions and the twelve canvases

Everything below follows the model approved on November 16, 2026. Login and account
creation are combined under **Authenticate Access**, so six functions fit the same
allowance as five. **Owner** and **Staff** are separate actors, and **Admin** is retired.

| # | Function | Verb first | Actors |
|---|---|---|---|
| 1 | **Authenticate Access** | Yes | Customer, Owner, Staff |
| 2 | **Manage Services** | Yes | Customer, Owner, Staff |
| 3 | **Manage Booking** | Yes | Customer, Owner, Staff |
| 4 | **Manage Inquiries** | Yes | Customer, Owner, Staff |
| 5 | **Manage Account** | Yes | Customer, Owner, Staff |
| 6 | **Manage Logs** | Yes | Owner |

**Manage Payments is retired as a function.** The payment steps already live inside
Manage Booking, where the customer uploads proof and the staff member verifies it. The
FR-PY requirements stay numbered and now trace to Manage Booking.

**Twelve canvases.** The class rule is one activity diagram per main function. Six
functions need at least six. Four of them have a customer side and a back-office side
that share almost no steps, and Manage Booking has one more for the batch and advisory
flow. Authenticate Access is drawn as two per-actor canvases, so the set is twelve.

| Canvas | Function | Side |
|---|---|---|
| R-5.1a | Authenticate Access | Customer |
| R-5.1b | Authenticate Access | Owner and Staff |
| R-5.2a | Manage Services | Customer |
| R-5.2b | Manage Services | Owner and Staff |
| R-5.3a | Manage Booking | Customer |
| R-5.3b | Manage Booking | Owner and Staff |
| R-5.3c | Manage Booking | Batch change and advisory |
| R-5.4a | Manage Inquiries | Customer |
| R-5.4b | Manage Inquiries | Owner and Staff |
| R-5.5a | Manage Account | Customer |
| R-5.5b | Manage Account | Owner and Staff |
| R-5.6 | Manage Logs | Owner |

**What changed from the earlier set.** The old R-5.1 Login is now Authenticate Access.
The old R-5.5a and R-5.5b Manage Payments canvases are retired, and their content moved
into R-5.3b. Manage Account and Manage Logs take their place.

**What changed on November 17, 2026.** The group redrew Authenticate Access as two
per-actor canvases, R-5.1a and R-5.1b, approved in the drawing session. Login now sends
a 2FA code at every login, and three failed attempts start a cooldown timer. The old
email-verification branch is replaced by the 2FA step. The generated R-5.1 canvas and
its files moved to `../02-Diagrams/archive/`.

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

## 4. Authenticate Access

### R-5.1a Authenticate Access | Customer

**Title:** Authenticate Access | Customer (Login)
**Precondition:** For login, the customer already has a registered account. For create an account, the customer has a valid email.
**Postcondition:** The customer can access the homepage and can create a booking request. Creating an account and recovering a password return to the login page.

**Source.** Drawn by the group and approved on November 17, 2026. The drawing is
`../02-Diagrams/SRS/svg/Activity Diagram-Manage Login for Customer.drawio.png`. This section
is the written flow record for it.

**What the group added, recorded so the model and the diagram agree.** Login now sends a
2FA code at every successful credential check, and three failed attempts start a cooldown
timer before another try. Neither step has a numbered FR yet, the same situation as
Manage Logs. The 2FA code is the one-time passcode that FR-AC-02 and NFR-SEC-04 already
describe. UC-01 in `SRS.md` records both additions.

**Trace.** FR-AC-01, FR-AC-02, FR-AC-03, FR-AC-04, and UC-01.

```mermaid
flowchart TD
    S([Start]) --> W[Access the website]
    W --> LP[Display the login page]
    LP --> EX{Has an existing account?}
    EX -->|no| R1[Click create account]
    R1 --> R2[Enter the user details]
    R2 --> R3[Register the email]
    R3 --> R4[Enter a password]
    R4 --> R5[Confirm the password]
    R5 --> RM{Do the passwords match?}
    RM -->|no| RE[Display an error message]
    RE --> R5
    RM -->|yes| R6[Submit the registration]
    R6 --> R7[Send the email verification code]
    R7 --> R8[Enter the verification code]
    R8 --> RC{Correct and unexpired?}
    RC -->|no| RF[Display an error message]
    RF --> R8
    RC -->|yes| R9[Save the new account]
    R9 --> R10[Redirect to the login page]
    R10 --> LP
    EX -->|yes| B1[Enter the email or username]
    B1 --> B2[Enter the password]
    B2 --> FQ{Forgot the password?}
    FQ -->|yes| C1[Click forgot password]
    C1 --> C2[Enter the registered email]
    C2 --> C3[Send the password reset code to the registered email]
    C3 --> C4[Enter the 2FA code]
    C4 --> CC{Correct and unexpired?}
    CC -->|no| CD[Display an error message]
    CD --> C4
    CC -->|yes| C5[Enter the new password]
    C5 --> C6[Confirm the new password]
    C6 --> CM{Does the password match?}
    CM -->|no| CE[Display an error message]
    CE --> C6
    CM -->|yes| C7[Update the password]
    C7 --> C8[Redirect to the login page]
    C8 --> LP
    FQ -->|no| L1[Click the login button]
    L1 --> L2{Are the credentials valid?}
    L2 -->|no| L3[Display an error message]
    L3 --> L4[Increment the failed attempt count]
    L4 --> L5{Is the attempt count at 3 or more?}
    L5 -->|no| B2
    L5 -->|yes| L6[Calculate the cooldown timer]
    L6 --> L7[Display the cooldown timer]
    L7 --> L8{Has the cooldown timer finished?}
    L8 -->|no| L7
    L8 -->|yes| B2
    L2 -->|yes| L9[Send the 2FA code to the email]
    L9 --> L10[Enter the 2FA code]
    L10 --> L11{Correct and unexpired?}
    L11 -->|no| L12[Display an error message]
    L12 --> L10
    L11 -->|yes| L13[Display the homepage]
    L13 --> E([End])
    L7 --> L8{Has the cooldown timer finished?}
    L8 -->|no| L7
    L8 -->|yes| B2
    L2 -->|yes| L9[Send the 2FA code to the email]
    L9 --> L10[Enter the 2FA code]
    L10 --> L11{Correct and unexpired?}
    L11 -->|no| L12[Display an error message]
    L12 --> L10
    L11 -->|yes| L13[Display the homepage]
    L13 --> E([End])
```

### R-5.1b Authenticate Access | Owner and Staff

**Title:** Authenticate Access | Owner and Staff (Login)
**Precondition:** The Owner or a staff member is accessing the website with an account that already exists in the system.
**Postcondition:** The Owner or the staff member can access their respective dashboards.

**Source.** Drawn by the group and approved on November 17, 2026. The drawing is
`../02-Diagrams/SRS/svg/Activity Diagram-Manage Login for Staff_Owner.drawio.png`. The
recovery flow is the same as the customer canvas. There is no registration branch,
because the Owner registers staff accounts under Manage Account.

**Trace.** FR-AC-01, FR-AC-02, FR-AC-03, FR-AC-04, and UC-01.

```mermaid
flowchart TD
    S([Start]) --> W[Access the website]
    W --> LP[Display the login page]
    LP --> B1[Enter the email or username]
    B1 --> B2[Enter the password]
    B2 --> FQ{Forgot the password?}
    FQ -->|yes| C1[Click forgot password]
    C1 --> C2[Enter the registered email]
    C2 --> C3[Send the password reset code to the registered email]
    C3 --> C4[Enter the 2FA code]
    C4 --> CC{Correct and unexpired?}
    CC -->|no| CD[Display an error message]
    CD --> C4
    CC -->|yes| C5[Enter the new password]
    C5 --> C6[Confirm the new password]
    C6 --> CM{Does the password match?}
    CM -->|no| CE[Display an error message]
    CE --> C6
    CM -->|yes| C7[Update the password]
    C7 --> C8[Redirect to the login page]
    C8 --> LP
    FQ -->|no| L1[Click the login button]
    L1 --> L2{Are the credentials valid?}
    L2 -->|no| L3[Display an error message]
    L3 --> L4[Increment the failed attempt count]
    L4 --> L5{Is the attempt count at 3 or more?}
    L5 -->|no| B2
    L5 -->|yes| L6[Calculate the cooldown timer]
    L6 --> L7[Display the cooldown timer]
    L7 --> L8{Has the cooldown timer finished?}
    L8 -->|no| L7
    L8 -->|yes| B2
    L2 -->|yes| L9[Send the 2FA code to the email]
    L9 --> L10[Enter the 2FA code]
    L10 --> L11{Correct and unexpired?}
    L11 -->|no| L12[Display an error message]
    L12 --> L10
    L11 -->|yes| L13[Display the homepage]
    L13 --> E([End])
```


---

## 5. Manage Services

### R-5.2a Manage Services | Customer Side

**Title:** Manage Services | Customer Side
**Precondition:** The customer has the system open.
**Postcondition:** The customer knows what is offered and what is available, or leaves without choosing.

```mermaid
flowchart TD
    S([Start]) --> A[Open the service catalog]
    A --> B[View the service list with the availability badge]
    B --> C{Filter or search?}
    C -->|yes| D[Choose budget, duration, or age suitability]
    D --> B
    C -->|no| E[Open a service]
    E --> F[Read description, inclusions, duration, and price]
    F --> G{Check availability for a date?}
    G -->|yes| H[Choose the activity, date, and group size]
    H --> I[View the availability status and slots remaining]
    I --> J{Enough slots for the group?}
    J -->|no| K[Display a warning and suggest another date]
    K --> H
    J -->|yes| L[Start a booking request]
    G -->|no| L
    L --> End1([Ready to book])
    E --> M{Leave without choosing?}
    M -->|yes| End2([Left the catalog])
    M -->|no| B
```

### R-5.2b Manage Services | Owner and Staff Side

**Title:** Manage Services | Owner and Staff Side
**Precondition:** The Owner or a staff member is signed in.
**Postcondition:** The catalog reflects what the business sells, or the availability answer was given.

```mermaid
flowchart TD
    S([Start]) --> A{What is needed?}
    A -->|view the catalog| B[Open Manage Services]
    B --> C[View the service list]
    C --> D{Owner, and changing the catalog?}
    D -->|add| E[Enter name, category, description, and inclusions]
    E --> F[Set price, duration, and age suitability]
    F --> G[Assign the provider]
    G --> H[Save the service]
    D -->|update| I[Select the service and change the fields]
    I --> J[Save the changes]
    D -->|remove| K[Select the service]
    K --> L{Has existing bookings?}
    L -->|yes| M[Archive the service instead of deleting]
    L -->|no| N[Delete the service]
    D -->|view only| O[Read the service list]
    H --> P[Update the catalog and availability]
    J --> P
    M --> P
    N --> P
    O --> P
    A -->|look up availability| Q[Choose the activity, date, time, and group size]
    Q --> R[View full, slots remaining, or a pax warning]
    R --> T{Did a provider report the slot full?}
    T -->|yes| U[Toggle the slot to full]
    U --> V[Update the customer-facing catalog]
    T -->|no| W[Leave the slot as it is]
    P --> End1([Catalog current])
    V --> End2([Availability updated])
    W --> End2
```

**Staff may not add, edit, or remove a service.** Only the Owner manages the catalog.
Staff may look up availability and toggle a slot to full, which is FR-SC-06.

---

## 6. Manage Booking

### R-5.3a Manage Booking | Customer Side

**Title:** Manage Booking | Customer Side
**Precondition:** The customer is signed in, or is holding a booking link.
**Postcondition:** A booking request exists in Pending status, or a request was updated or cancelled.

```mermaid
flowchart TD
    S([Start]) --> A{What does the customer want?}
    A -->|create| B[Start a booking request]
    B --> C[Choose the service and the date]
    C --> D[Enter the number of guests]
    D --> E[Enter name, email, and contact number]
    E --> F[View the total price and the payment methods]
    F --> G{Confirm?}
    G -->|no| H[Return to the catalog]
    H --> End1([No booking made])
    G -->|yes| I[Submit the booking request]
    I --> J[Validate the required fields]
    J --> K{Any required field missing?}
    K -->|yes| L[Name the missing field]
    L --> E
    K -->|no| M[Save the request as Pending]
    M --> N[Send the acknowledgment email with the estimated confirmation time]
    N --> End2([Request Pending])
    A -->|view| O[Open the booking list]
    O --> P[Open the request or the booking]
    P --> Q{What next?}
    Q -->|update a request| R[Change the date, guests, or service and save]
    Q -->|cancel a request| T[Cancel the pending request]
    Q -->|nothing| End3([Viewed])
    R --> U[Confirm the change with the guest when the price or the schedule changes]
    U --> End4([Request updated])
    T --> End5([Request cancelled])
```

### R-5.3b Manage Booking | Owner and Staff Side

**Title:** Manage Booking | Owner and Staff Side
**Precondition:** The Owner or a staff member is signed in.
**Postcondition:** The booking is Confirmed, updated, or cancelled, and the customer was notified.

```mermaid
flowchart TD
    S([Start]) --> A{What is needed?}
    A -->|record a booking| B[Open the booking form]
    B --> C[Enter the guest details and the service]
    C --> D[Check availability]
    D --> E{Enough slots?}
    E -->|no| F[Suggest another date or activity]
    F --> C
    E -->|yes| G[Save the booking as Pending]
    A -->|review requests| H[Open View Booking Requests]
    H --> I[Open a request]
    I --> J{Is provider availability verified?}
    J -->|no| K[Contact the provider]
    K --> J
    J -->|yes| L{Approve or reject?}
    L -->|reject| M[Reject with a reason]
    M --> N[Notify the customer]
    N --> End1([Request rejected])
    L -->|approve| O[Confirm the request into a Booking]
    O --> P[Set the status to Confirmed]
    P --> Q[Reduce the remaining slot count]
    Q --> R[Notify the customer]
    R --> End2([Booking Confirmed])
    A -->|manage bookings| T[Open View Bookings]
    T --> U[Search or sort by name, date, or pax]
    U --> V{What next?}
    V -->|update| W[Change the fields, the service, or the date and save]
    V -->|cancel| X[Cancel the booking]
    V -->|inspect| Y[Review the details, including a red dot when updated in the last 24 hours]
    W --> Z[Notify the customer of the change]
    X --> Z
    Z --> End3([Booking updated])
    Y --> End4([Inspected])
    G --> End5([Booking recorded as Pending])
```

### R-5.3c Manage Booking | Batch Change and Advisory

**Title:** Manage Booking | Batch Change and Advisory
**Precondition:** A Coast Guard advisory is issued, or a group of bookings needs the same change.
**Postcondition:** Every affected guest has one notification, and the affected bookings carry the new date or status.

```mermaid
flowchart TD
    S([Start]) --> A[Open the advisory and batch section]
    A --> B[Select the water activities and the date range]
    B --> C[Find every booking inside the range]
    C --> D[Group the affected bookings]
    D --> E[Show the counts, rescheduled, refunded, and unresolved]
    E --> F{Choose the action?}
    F -->|reschedule| G[Choose the new date]
    F -->|cancel and refund| H[Set the status and open the refund summary]
    F -->|notify only| I[Leave the dates as they are]
    G --> J[Show the affected list before saving]
    H --> J
    I --> J
    J --> K{Confirm the change?}
    K -->|no| End1([Nothing changed])
    K -->|yes| L[Apply the change to every selected booking]
    L --> M[Send one notification to every affected guest]
    M --> N{Did every email send?}
    N -->|no| O[Record the failures and show them to staff]
    N -->|yes| P[Record the verifier and the timestamp]
    O --> P
    P --> End2([Batch action complete])
```

**The booking lifecycle.** A customer creates a **Booking Request**, which is
**Pending**. Staff verify provider availability and then confirm it into a **Booking**,
which is **Confirmed**. The two states are distinct objects on the detailed use case
diagram and on this canvas.

**Payment sits inside this flow.** The customer uploads proof after confirmation, and a
staff member verifies or rejects it. That was the retired Manage Payments canvas.

---

## 7. Manage Inquiries

### R-5.4a Manage Inquiries | Customer Side

**Title:** Manage Inquiries | Customer Side
**Precondition:** None. A customer may inquire without an account.
**Postcondition:** The inquiry is queued and acknowledged, or the FAQ answered it.

```mermaid
flowchart TD
    S([Start]) --> A[Open the inquiry form or the FAQ]
    A --> B{Read the FAQ first?}
    B -->|yes| C[Read the FAQ entries]
    C --> D{Does the FAQ answer the question?}
    D -->|yes| End1([Answered from the FAQ])
    D -->|no| E[Submit the inquiry]
    B -->|no| E
    E --> F[Enter the topic and the details]
    F --> G[Submit]
    G --> H[Receive the acknowledgment with the expected reply time]
    H --> I[Receive the reply by email]
    I --> End2([Inquiry answered])
```

### R-5.4b Manage Inquiries | Owner and Staff Side

**Title:** Manage Inquiries | Owner and Staff Side
**Precondition:** The Owner or a staff member is signed in.
**Postcondition:** The inquiry is answered and closed, or converted into a booking request.

```mermaid
flowchart TD
    S([Start]) --> A[Open the inquiry queue]
    A --> B[Review the question]
    B --> C{Can it be answered now?}
    C -->|no| D[Gather the details from the provider]
    D --> C
    C -->|yes| E[Reply to the customer]
    E --> F[Send the reply by email]
    F --> G{Does this become a booking?}
    G -->|yes| H[Convert the inquiry into a booking request]
    H --> I[Record the conversion]
    I --> End1([Converted])
    G -->|no| J[Close the inquiry]
    J --> End2([Closed])
```

---

## 8. Manage Account

### R-5.5a Manage Account | Customer Side

**Title:** Manage Account | Customer Side
**Precondition:** The customer is signed in.
**Postcondition:** The details are current, or the account is deleted and the logs are kept anonymized.

```mermaid
flowchart TD
    S([Start]) --> A[Open Manage Account]
    A --> B[View personal account details]
    B --> C{What next?}
    C -->|update| D[Change the name, email, mobile number, or address]
    D --> E[Save the changes]
    E --> F[Validate the required fields]
    F --> G{Valid?}
    G -->|no| H[Name the field that failed]
    H --> D
    G -->|yes| I[Confirm the change by email]
    I --> End1([Details updated])
    C -->|change password| J[Enter the current password]
    J --> K[Enter and confirm the new password]
    K --> L{Meets the rules?}
    L -->|no| M[Display the rule that failed]
    M --> K
    L -->|yes| N[Save the password as a salted hash]
    N --> End2([Password changed])
    C -->|delete account| O[Confirm the deletion]
    O --> P[Delete the personal data]
    P --> Q[Keep the logs with the identity anonymized]
    Q --> End3([Account deleted])
    C -->|nothing| End4([Viewed])
```

### R-5.5b Manage Account | Owner and Staff Side

**Title:** Manage Account | Owner and Staff Side
**Precondition:** The Owner or a staff member is signed in.
**Postcondition:** A staff account is created, updated, or removed, or the user's own details are current.

```mermaid
flowchart TD
    S([Start]) --> A{What is needed?}
    A -->|own account| B[View personal account details]
    B --> C[Update the details or the password]
    C --> End1([Own account updated])
    A -->|staff accounts| D[Open View User Accounts]
    D --> E{Is the user the Owner?}
    E -->|no| F[Display Access denied]
    F --> End2([Refused])
    E -->|yes| G{What next?}
    G -->|register| H[Enter the staff name, email, and mobile number]
    H --> I[Set the role and the permissions]
    I --> J[Send the invite]
    J --> End3([Staff account created])
    G -->|update| K[Change the staff details]
    K --> End4([Staff account updated])
    G -->|delete| L[Confirm the deletion]
    L --> M[Delete the staff account]
    M --> N[Keep the logs with the identity anonymized]
    N --> End5([Staff account deleted])
```

**Data Privacy.** Deleting an account removes the user and the personal data and keeps
the logs, which are anonymized so a row reads User #123 and not a real name.

---

## 9. Manage Logs

### R-5.6 Manage Logs | Owner

**Title:** Manage Logs | Owner
**Precondition:** The Owner is signed in.
**Postcondition:** The activity log has been reviewed or downloaded.

```mermaid
flowchart TD
    S([Start]) --> A[Open Manage Logs]
    A --> B[View the staff activity log]
    B --> C{Filter?}
    C -->|by staff| D[Choose a staff member]
    C -->|by date| E[Choose a date range]
    C -->|no| F[Read the log]
    D --> F
    E --> F
    F --> G{Download?}
    G -->|yes| H[Download the log as a file]
    H --> I[Record the download in the log]
    I --> End1([Log downloaded])
    G -->|no| End2([Log reviewed])
```

**Owner only.** Staff cannot reach Manage Logs. That restriction is enforced on the
server, not by hiding the menu entry.

---
## 10. What still needs a decision or a requirement before the drawings are final

| # | Decision | What it changes |
|---|---|---|
| 1 | The ten-canvas presentation, one figure with two sides | Whether the pairs are captioned as sub-figures or as separate figures |
| 2 | The notification channel, email, Messenger, or both | Every email action in R-5.1a, R-5.1b, R-5.3a, R-5.3b, R-5.3c, R-5.4a, and R-5.5a |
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

## 11. Who draws what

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

## 12. Fixes to the two existing PNGs

| PNG | What to add |
|---|---|
| `Activitydiagram_Grp4 - 3ITE-Login.drawio.png` | The passcode resend loop after a wrong or expired passcode. The failed-attempt log after the invalid credentials message |
| `Activitydiagram_Grp4 - 3ITE-Booking.drawio.png` | Number of guests after the contact number. The total price and payment methods before the confirm decision. The required-field check after submit. The saved details and the estimated confirmation time in the acknowledgment email |

Keep the rest of both files. They already have the correct start, end, precondition, postcondition, decisions, and fork and join.

---

## 13. Message to send Aurora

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

## 14. Checklist per diagram

This section checks the drawing style. The content checklist, which requirement each canvas must show, is [`R5-FEATURE-CHECKLIST.md`](R5-FEATURE-CHECKLIST.md).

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
