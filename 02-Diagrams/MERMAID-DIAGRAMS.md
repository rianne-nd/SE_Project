# All Mermaid diagrams, one file

**What this is.** Every diagram in the project as Mermaid source, in one place. Open this file in Obsidian and each block draws itself.

**Why Mermaid as well as draw.io.** The draw.io files are the submission. The Mermaid is the readable source, so you can check a diagram against its intended flow without opening draw.io.

**Individual files** are in `mermaid/`, one per diagram, each with a table of every connector.

---

## Index

| Figure | Title | Connectors |
| --- | --- | --- |
| R-3 | Use case diagram | 10 associations |
| R-5.1 | Login | 25 |
| R-5.2a | Manage Services \| Customer Side | 18 |
| R-5.2b | Manage Services \| Admin Side | 31 |
| R-5.3a | Manage Booking \| Customer Side | 28 |
| R-5.3b | Manage Booking \| Admin Side | 23 |
| R-5.3c | Manage Booking \| Batch and Advisory | 26 |
| R-5.4a | Manage Inquiries \| Customer Side | 20 |
| R-5.4b | Manage Inquiries \| Admin Side | 14 |
| R-5.5a | Manage Payments \| Customer Side | 13 |
| R-5.5b | Manage Payments \| Admin Side | 11 |

---

## Figure R-3, Use case diagram

**Actors:** Customer, Admin.
**Main functions:** Login, Manage Services, Manage Booking, Manage Inquiries, Manage Payments.

**Caveat.** This is the structural sketch. The R-3 draw.io file is laid out explicitly in `tools/build_r3.py`, because a use case diagram is two columns of shapes rather than a flow.

```mermaid
flowchart LR
    C([Customer]) --- UC1([Login])
    C --- UC2([Manage Services])
    C --- UC3([Manage Booking])
    C --- UC4([Manage Inquiries])
    C --- UC5([Manage Payments])

    A([Admin]) --- UC1
    A --- UC2
    A --- UC3
    A --- UC4
    A --- UC5
```

## R-5.1, Login

**Source:** `../03-SRS/R5-Steps-For-Aurora.md`, section 4. R-5.1 Login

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

## R-5.2a, Manage Services | Customer Side

**Source:** `../03-SRS/R5-Steps-For-Aurora.md`, section 5.1 R-5.2a Manage Services, Customer Side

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

## R-5.2b, Manage Services | Admin Side

**Source:** `../03-SRS/R5-Steps-For-Aurora.md`, section 5.2 R-5.2b Manage Services, Admin Side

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

## R-5.3a, Manage Booking | Customer Side

**Source:** `../03-SRS/R5-Steps-For-Aurora.md`, section 6.1 R-5.3a Manage Booking, Customer Side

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

## R-5.3b, Manage Booking | Admin Side

**Source:** `../03-SRS/R5-Steps-For-Aurora.md`, section 6.2 R-5.3b Manage Booking, Admin Side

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

## R-5.3c, Manage Booking | Batch and Advisory

**Source:** `../03-SRS/R5-Steps-For-Aurora.md`, section 6.3 R-5.3c Manage Booking, Batch and Advisory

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

## R-5.4a, Manage Inquiries | Customer Side

**Source:** `../03-SRS/R5-Steps-For-Aurora.md`, section 7.1 R-5.4a Manage Inquiries, Customer Side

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

## R-5.4b, Manage Inquiries | Admin Side

**Source:** `../03-SRS/R5-Steps-For-Aurora.md`, section 7.2 R-5.4b Manage Inquiries, Admin Side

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

## R-5.5a, Manage Payments | Customer Side

**Source:** `../03-SRS/R5-Steps-For-Aurora.md`, section 8.1 R-5.5a Manage Payments, Customer Side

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

## R-5.5b, Manage Payments | Admin Side

**Source:** `../03-SRS/R5-Steps-For-Aurora.md`, section 8.2 R-5.5b Manage Payments, Admin Side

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

