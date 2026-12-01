# All diagrams as Mermaid

**What this file is.** Every SRS activity canvas in one place, as Mermaid. Open it in
Obsidian and each block renders, or paste a block into mermaid.live.

**Hand-maintained since November 29, 2026.** All twelve canvases are transcriptions of the
group's redrawn, approved diagrams. `02-Diagrams/tools/build_mermaid_index.py` is retired:
it cannot parse the new Mermaid forms and running it would overwrite these transcriptions.
The per-canvas files in `SRS/mermaid/` and the raw `mmd/` files carry the same content.

| Canvas | Title |
|---|---|
| R-5.1a | Authenticate Access | Customer |
| R-5.1b | Authenticate Access | Owner and Staff |
| R-5.2a | Manage Services | Customer Side |
| R-5.2b | Manage Services | Owner and Staff Side |
| R-5.3a | Manage Booking | Customer Side |
| R-5.3b | Manage Booking | Owner and Staff Side |
| R-5.4a | Manage Inquiries | Customer Side |
| R-5.4b | Manage Inquiries | Owner and Staff Side |
| R-5.5a | Manage Account | Customer Side |
| R-5.5b | Manage Account | Owner |
| R-5.5c | Manage Account | Staff |
| R-5.6 | Manage Logs | Owner |
| R-5.3c | Manage Booking | Batch Change and Advisory, retired, see its section |

---

## R-5.1a, Authenticate Access | Customer

> Re-transcribed November 29, 2026 from the group's redrawn, approved diagram. The drawio
> re-export is pending.

```mermaid
flowchart TD
    S((Start)) --> A[Display Website]
    A --> B{Select Authentication Option}
    B -->|Login| C[Enter Login Credentials]
    C --> D{Forgot Password?}
    D -->|No| E{Valid Credentials?}
    E -->|No| F{Is Attempt Count >= 3?}
    F -->|No| C
    F -->|Yes| G[Enforce Cooldown Timer]
    G --> C
    E -->|Yes| H[Send 2FA Code to Email]
    H --> I[Enter 2FA Code]
    I --> J{2FA Code Correct and Unexpired?}
    J -->|No| I
    J -->|Yes| K[Initialize Authenticated Session]
    K --> L[Display Customer Homepage]
    L --> Z((End))

    D -->|Yes| M[Enter Registered Email]
    M --> N{Is Email Registered?}
    N -->|No| M
    N -->|Yes| O[Send Password Reset Code to Registered Email]
    O --> P[Enter Reset Code]
    P --> Q{Reset Code Correct and Unexpired?}
    Q -->|No| P
    Q -->|Yes| R[Enter & Confirm New Password]
    R --> T{Valid Password and Match?}
    T -->|No| R
    T -->|Yes| U[Update Password]
    U --> V[Redirect to Login Page]
    V --> C

    B -->|Register| AA[Enter Registration Details and Password]
    AA --> AB{Valid Password and Match?}
    AB -->|No| AA
    AB -->|Yes| AC{Is Email Already Registered?}
    AC -->|Yes| AA
    AC -->|No| AD[Send Email Verification Code]
    AD --> AE[Enter Verification Code]
    AE --> AF{Code Correct and Unexpired?}
    AF -->|No| AE
    AF -->|Yes| AG[Save New Account]
    AG --> AH[Redirect to Login Page]
    AH --> C
```

## R-5.1b, Authenticate Access | Owner and Staff

> Re-transcribed November 29, 2026 from the group's redrawn, approved diagram. The drawio
> re-export is pending.

```mermaid
flowchart TD
    S((Start)) --> A[Access Website]
    A --> B[Enter Login Credentials]
    B --> C{Forgot Password?}
    C -->|No| D{Valid Credentials?}
    D -->|No| E[Log Failed Attempt and Increment Count]
    E --> F{Is Attempt Count >= 3?}
    F -->|No| B
    F -->|Yes| G[Enforce Cooldown Timer]
    G --> B
    D -->|Yes| H[Send 2FA Code to Email]
    H --> I[Enter 2FA Code]
    I --> J{2FA Code Correct and Unexpired?}
    J -->|No| I
    J -->|Yes| K[Initialize Authenticated Session]
    K --> L[Display Staff Homepage]
    L --> Z((End))

    C -->|Yes| M[Enter Registered Email]
    M --> N{Is Email Registered?}
    N -->|No| M
    N -->|Yes| O[Send Password Reset Code to Registered Email]
    O --> P[Enter Reset Code]
    P --> Q{Reset Code Correct and Unexpired?}
    Q -->|No| P
    Q -->|Yes| R[Enter and Confirm New Password]
    R --> T{Valid Password and Match?}
    T -->|No| R
    T -->|Yes| U[Update Password]
    U --> V[Redirect to Login Page]
    V --> B
```

## R-5.2a, Manage Services | Customer Side

> Re-transcribed November 29, 2026 from the group's redrawn, approved diagram. The drawio
> re-export is pending.

```mermaid
flowchart TD
    S((Start)) --> A[View and retrieve services]
    A --> B{Services available?}
    B -->|No| C[Display no services available message]
    C --> Z((End))
    B -->|Yes| D[Display services list]
    D --> E{Catalog action?}
    E -->|Browse / Filter| F[Select category]
    F --> G{Matching services found?}
    G -->|No| H["Display #quot;No matching services found#quot; and reset filters"]
    H --> D
    G -->|Yes| I[Display filtered services list]
    I --> J
    E -->|Select Service| J[Select a service and retrieve service details]
    J --> K[FORK - DISPLAY SERVICE DETAILS]
    K --> L[Display price and inclusions]
    K --> M[Display description, duration and images]
    K --> N[Display slot availability badges]
    L --> O[MERGE - DETAILS DISPLAYED]
    M --> O
    N --> O
    O --> P[Select date, time slot and pax]
    P --> Q{Selected slot fully booked?}
    Q -->|Yes| R[Display slot fully booked message]
    R --> P
    Q -->|No| T{Remaining slots >= requested pax?}
    T -->|No| U[Display insufficient-capacity warning]
    U --> P
    T -->|Yes| V{Choose next action?}
    V -->|View other services| D
    V -->|Proceed to Book| W[Click button to booking page with selected service and slot]
    W --> Z
```
## R-5.2b, Manage Services | Owner and Staff Side

> Re-transcribed November 29, 2026 from the group's redrawn, approved diagram. The drawio
> re-export is pending.

```mermaid
flowchart TD
    S((Start)) --> A[View and retrieve services]
    A --> B{Services exist?}
    B -->|No| C[Display empty catalog message]
    C --> D{Is user Owner?}
    D -->|No| E["Display #quot;Access restricted to Owner#quot;"]
    E --> A
    D -->|Yes| F{Add service?}
    F -->|No| Z((End))
    F -->|Yes| CA[Click Add Service Button]
    CA --> G[Enter service details - name, category, price, duration, inventory, provider and slots]
    G --> H{Are service details valid?}
    H -->|No| I[Display invalid service details error]
    I --> J{Cancel add?}
    J -->|Yes| T
    J -->|No| G
    H -->|Yes| K[Save service record]
    K --> L{Record saved successfully?}
    L -->|No| M[Display database save error]
    M --> MA{Manage Another Service?}
    MA -->|Yes| T
    MA -->|No| Z
    L -->|Yes| N[FORK - CREATE]
    N --> O[Update customer-facing catalog]
    N --> P[Record audit log entry - CREATE]
    O --> Q[MERGE - CREATE COMPLETE]
    P --> Q
    Q --> R[Display updated services list]
    R --> MA

    B -->|Yes| T[Display services list]
    T --> U{Search / filter services?}
    U -->|Yes| V{Search or filter?}
    V -->|Search services| W[Enter keyword, click Search and retrieve matching services]
    W --> X{Matching services found?}
    X -->|Yes| Y[Display matching services]
    Y --> AH
    X -->|No| AA[Display no results message]
    AA --> AB{Try another search?}
    AB -->|Yes| W
    AB -->|No| T
    V -->|Filter by category| AC[Select category, apply filter and retrieve services in category]
    AC --> AD{Services found in category?}
    AD -->|Yes| AE[Display filtered services]
    AE --> AH
    AD -->|No| AF[Display no services found message]
    AF --> AG{Try another filter?}
    AG -->|Yes| AC
    AG -->|No| T
    U -->|No| AH{Select action}

    AH -->|Update availability| AI[Choose activity, date, time, pax and view slot status]
    AI --> AJ{Change slot availability status?}
    AJ -->|Toggle as Full| AK[Toggle slot to Full]
    AJ -->|Toggle as Available| AL[Toggle slot to Available]
    AJ -->|No| AM[Keep slot status as-is]
    AK --> AN[Update customer-facing catalog and availability]
    AL --> AN
    AM --> MA
    AN --> MA

    AH -->|Add / Remove / Edit Service| AO{Is user Owner?}
    AO -->|No| AP["Display #quot;Access restricted to Owner#quot;"]
    AP --> T
    AO -->|Yes| AQ{Select action}

    AQ -->|Add service| CA
    AQ -->|Update service| AR[Select service]
    AR --> AS[Edit service details - price, image, category, active]
    AS --> AU{Are service details valid?}
    AU -->|No| AV[Display invalid service details error]
    AV --> AT{Cancel edit?}
    AT -->|Yes| T
    AT -->|No| AS
    AU -->|Yes| AW[Update service record]
    AW --> AX{Record updated successfully?}
    AX -->|No| AY[Display database update error]
    AY --> MA
    AX -->|Yes| AZ[FORK - UPDATE]
    AZ --> BA[Update customer-facing catalog]
    AZ --> BB[Record audit log entry - UPDATE]
    BA --> BC[MERGE - UPDATE COMPLETE]
    BB --> BC
    BC --> BD[Display updated services list]
    BD --> MA

    AQ -->|Remove service| BE[Select service]
    BE --> BF[Click Remove Service button]
    BF --> BG{Confirm removal?}
    BG -->|No| T
    BG -->|Yes| BH{Has existing bookings?}
    BH -->|No| BI[Delete service record]
    BH -->|Yes| BJ{Is booking still active?}
    BJ -->|No| BI
    BJ -->|Yes| BK[Notify Owner]
    BK --> BL{Archive service instead of deleting?}
    BL -->|No| BM[Show error: cannot delete a service with an associated active booking]
    BM --> MA
    BL -->|Yes| BX[Archive service record]
    BX --> BO
    BI --> BO{Record updated / deleted successfully?}
    BO -->|No| BP[Display database error]
    BP --> MA
    BO -->|Yes| BQ[FORK - REMOVE / ARCHIVE]
    BQ --> BR[Update customer-facing catalog]
    BQ --> BS[Record audit log entry - UPDATE / DELETE]
    BR --> BT[MERGE - REMOVE / ARCHIVE COMPLETE]
    BS --> BT
    BT --> BU[Display updated services list]
    BU --> MA
```
## R-5.3a, Manage Booking | Customer Side

> Re-transcribed November 29, 2026 from the group's redrawn, approved diagram. The drawio
> re-export is pending.

```mermaid
flowchart TD
    S((Start)) --> A[Select Manage Booking]
    A --> B[Display Booking Management Page]
    B --> C{Which section does the customer open?}
    C -->|Confirmed bookings| D[Select a Confirmed Booking]
    D --> E{Select a Confirmed Booking Action}
    E -->|Back / view only| B
    E -->|Update booking| F[Modify Schedule, Guest Count or Selected Service]
    F --> G{Confirm Changes?}
    G -->|No| D
    G -->|Yes| H[Save Booking Change Request as Pending]
    E -->|Cancel booking| I[Enter Cancellation Reason]
    I --> J{Confirm Cancellation?}
    J -->|No| D
    J -->|Yes| K[Save Cancellation Request as Pending]
    H --> L[Notify Staff]
    K --> L
    L --> M[Display Updated Booking Management Page]
    M --> N{Perform Another Action?}
    N -->|Yes| B
    N -->|No| Z((End))

    C -->|Pending requests| O[Display Pending Booking Requests and Their Statuses]
    O --> P{Select a Pending Request Action}
    P -->|Back / view only| B
    P -->|Edit request| Q[Select a Request and Edit Booking Details]
    Q --> R{Confirm Changes?}
    R -->|No| O
    R -->|Yes| T[Save Changes to Pending Request and Update Staff Bookings Table]
    T --> M
    P -->|Cancel request| U[Select a Request and Enter Cancellation Reason]
    U --> V{Confirm Cancellation?}
    V -->|No| O
    V -->|Yes| W[Mark Request as Cancelled and Update Staff Bookings Table]
    W --> M
    P -->|Create booking request| Y{Contact Details Available in Profile?}
    Y -->|No| AA[Enter or Complete Contact Details]
    Y -->|Yes| AB[Review and Validate Required Contact Details]
    AA --> AB
    AB --> AC{Any Contact Details Missing?}
    AC -->|Yes| AA
    AC -->|No| AD[Select Activity, Date and Guest Count; for a Stay, Choose Room Type, Quantity and Guests per Room]
    AD --> AE[Add Selection to Itinerary]
    AE --> AF[Display Current Itinerary]
    AF --> AG{Select an Itinerary Action}
    AG -->|Add another activity| AD
    AG -->|Cancel| AH{Discard Itinerary and Lose Progress?}
    AH -->|No| AF
    AH -->|Yes| B
    AG -->|Review itinerary| AI[Review Booking Details and Itemized Prices]
    AI --> AJ{Submit Booking Request?}
    AJ -->|No / edit itinerary| AF
    AJ -->|Yes| AK[Validate Required Booking Details]
    AK --> AL{Any Required Details Missing?}
    AL -->|Yes| AM[Complete Missing Booking Details]
    AM --> AI
    AL -->|No| AN[Save Request as Pending Review and Display Reservation Summary]
    AN --> AO[Send Request Acknowledgment Email and Update Staff Bookings Table]
    AO --> AP[Staff/Owner Reviews Request and Checks Availability of Selected Activities and Rooms]
    AP --> AQ{Approve Booking Request?}
    AQ -->|No| AR[Mark Request as Rejected and Email Customer]
    AR --> M
    AQ -->|Yes| AS{Hotel Deposit Required?}
    AS -->|No deposit required| AT[Set Booking Status to Confirmed and Secure Rooms and Slots]
    AS -->|Yes| AU[Set Status to Awaiting Deposit and Hold Selected Rooms and Slots]
    AU --> AV[Send Approval Email with Booking Reference, Hotel Name and Address, Room Type, Room Count, Guest Count and Deposit Details]
    AV --> AW[Send Separate Deposit Instructions Email with Amount and Payment Details]
    AW --> AX[Customer Pays Deposit and Shares Proof Outside the System]
    AX --> AY[Staff/Owner Checks Payment Received Outside the System]
    AY --> AZ{Deposit Verified?}
    AZ -->|No| BA[Keep Status Awaiting Deposit and Notify Customer to Follow Up]
    BA --> AY
    AZ -->|Yes| BB[Staff/Owner Marks the Deposit as Paid]
    BB --> AT
    AT --> BC[Send Final Confirmation Email with Booking Reference, Secured Reservation Details and Payment Terms]
    BC --> M
```
## R-5.3b, Manage Booking | Owner and Staff Side

> Re-transcribed November 29, 2026 from the group's redrawn, approved diagram. The drawio
> re-export is pending.

```mermaid
flowchart TD
    S((Start)) --> A[Display booking dashboard with 24-hour update indicator]
    A --> B{Which section is opened?}

    B -->|Pending requests| C[Search for and select a pending booking request]
    C --> D{Request type?}
    D -->|Reschedule| E[Review requested change and check new slot]
    D -->|New booking| F[Review booking details and check slot availability]
    D -->|Cancellation| G[View booking and cancellation reason]
    E --> H{Select request}
    F --> H
    G --> H
    H -->|Back| A
    H -->|Suggest another slot if unavailable| I[Suggest another slot and keep request pending]
    I --> AA
    H -->|Approve| J[Confirm approval if slot is still available or request is a cancellation]
    H -->|Reject| K[Enter rejection reason]
    K --> L{Confirm rejection?}
    L -->|No| A
    L -->|Yes| M[Reject request and email customer]
    M --> AA
    N --> O[Email approval outcome to customer]
    J --> P{Apply approval by request type}
    P -->|Reschedule| Q[Apply booking changes and adjust reserved slots]
    P -->|New booking| R[Confirm booking and reserve slots]
    P -->|Cancellation| N[Cancel booking and release reserved slots]
    Q --> O
    R --> O
    O --> AA

    B -->|Confirmed bookings| T[Search for and select a confirmed booking]
    T --> U{Select booking action}
    U -->|Back / view only| A
    U -->|Edit| V[Edit schedule or guest count]
    V --> W{Details valid and slots available?}
    W -->|No| X[Show validation or availability issue]
    X --> V
    W -->|Yes| Y[Update booking, adjust slots and notify customer]
    Y --> AA[Show updated dashboard and record changes in audit log]

    U -->|Verify payment| AB{Hotel deposit required for this booking?}
    AB -->|No| A
    AB -->|Yes| AC{Is the user the owner?}
    AC -->|No| A
    AC -->|Yes| AD[Review proof of hotel deposit received outside the system]
    AD --> AE{Is the proof valid?}
    AE -->|No| AF[Mark proof invalid and notify customer]
    AE -->|Yes| AG[Mark hotel deposit received and verified]
    AF --> AA
    AG --> AA

    U -->|Cancel booking| AH{Can the booking be adjusted with customer agreement?}
    AH -->|Yes| V
    AH -->|No| AI[Enter cancellation reason]
    AI --> AJ{Confirm cancellation?}
    AJ -->|No| A
    AJ -->|Yes| AK[Mark booking cancelled, release slots and notify customer]
    AK --> AA

    U -->|Mark as done| AL0{Hotel booking included?}
    AL0 -->|No| AL{Was the service completed?}
    AL0 -->|Yes| AL1{Is the hotel deposit verified?}
    AL1 -->|No| A
    AL1 -->|Yes| AL
    AL -->|No| A
    AL -->|Yes| AM[Set booking status to Done]
    AM --> AA

    AA --> AN{Manage another booking?}
    AN -->|Yes| A
    AN -->|No| Z((End))

    B -->|Create booking| BA[Enter guest name, email and contact number]
    BA --> BB[Select activity, date and number of guests]
    BB --> BC{Enough slots for all guests?}
    BC -->|No| BD[Show insufficient capacity warning]
    BD --> BB
    BC -->|Yes| BE[Add activity to itinerary]
    BE --> BF[Display itinerary]
    BF --> BG{Select itinerary action}
    BG -->|Add activity| BB
    BG -->|Cancel| BH{Discard itinerary and lose progress?}
    BH -->|No| BF
    BH -->|Yes| A
    BG -->|Review| BI[Review itemized price and payment terms - hotel bookings: 50% hotel deposit; other bookings: no deposit]
    BI --> BJ{Confirm booking request?}
    BJ -->|No / edit itinerary| BB
    BJ -->|Yes| BK{Guest and booking details complete?}
    BK -->|No| BL[Complete missing details]
    BL --> BJ
    BK -->|Yes| BM[Save as pending, display summary and send acknowledgment email]
    BM --> AA
```
## R-5.4a, Manage Inquiries | Customer Side

> Re-transcribed November 29, 2026 from the group's redrawn, approved diagram. The drawio
> re-export is pending.

```mermaid
flowchart TD
    S((Start)) --> A[Open and display Contact Page]
    A --> B{Choose an action}
    B -->|Browse FAQ| C[View FAQ list]
    C --> D[Select question and display answer]
    D --> E{Answer found?}
    E -->|Yes| V
    E -->|No| G{Check another question?}
    G -->|Yes| C
    G -->|No| H[Open inquiry form and enter email, subject and message]
    B -->|Send inquiry| H
    B -->|Back| V
    H --> I[Click Send]
    I --> J{All fields filled and valid email format?}
    J -->|No| K[Highlight missing fields / display email error]
    K --> I
    J -->|Yes| L[Save inquiry with Pending status]
    L --> M{Inquiry saved?}
    M -->|No| N[Display submission error]
    N --> I
    M -->|Yes| O[FORK - SEND NOTIFICATIONS]
    O --> P[Show pending inquiry in staff / owner dashboard]
    O --> Q[Email inquiry to staff and owner]
    O --> R[Email acknowledgment to customer]
    P --> T[MERGE - NOTIFICATIONS COMPLETE]
    Q --> T
    R --> T
    T --> U[Display inquiry confirmation and general acknowledgment]
    U --> V{Stay on Contact Page?}
    V -->|Yes| A
    V -->|No| Z((End))
```

## R-5.4b, Manage Inquiries | Owner and Staff Side

> Re-transcribed November 29, 2026 from the group's redrawn, approved diagram. The drawio
> re-export is pending.

```mermaid
flowchart TD
    S((Start)) --> A[Open Manage Inquiries and Load Inquiries]
    A --> B{Any Inquiries?}
    B -->|No| C["Show #quot;No Inquiries#quot;"]
    C --> Z((End))
    B -->|Yes| D[Display Inquiries List]
    D --> E[Select an Inquiry and View Details]
    E --> F[Mark Inquiry as Read]
    F --> G{Choose an Inquiry Action}
    G -->|Assign Staff| H[Select Staff Member]
    H --> I[Save Assignment and Record Audit Entry]
    I --> J[Show Assignment Success]
    J --> CM{Continue Managing Inquiries?}
    CM -->|Yes| A
    CM -->|No| Z
    G -->|Respond| K[Open Reply Form and Enter Response]
    K --> L{Response Entered?}
    L -->|No| M[Show Required-Response Error]
    M --> CR{Cancel Reply?}
    CR -->|Yes| A
    CR -->|No| K
    L -->|Yes| N{Confirm Sending Reply?}
    N -->|No| A
    N -->|Yes| O[Save Response]
    O --> P{Response Saved?}
    P -->|No| Q[Show Save Error]
    Q --> R{Retry Save?}
    R -->|Yes| O
    R -->|No| CM
    P -->|Yes| T[Email Reply to Customer]
    T --> U{Email Sent?}
    U -->|No| V[Record Failed Email and Display Error]
    U -->|Yes| W[Mark Inquiry as Answered and Show Success Message]
    V --> RE{Retry Email?}
    RE -->|Yes| T
    RE -->|No| CM
    W --> CM
    G -->|Close Inquiry| X[Set Status to Closed and Record Audit Entry]
    X --> Y[Show Inquiry Closed Message]
    Y --> CM
    G -->|Delete| AA{Is the User the Owner?}
    AA -->|No| AB[Show Owner-Only Restriction]
    AB --> A
    AA -->|Yes| AC{Inquiry Answered?}
    AC -->|No| AD[Warn that the Inquiry is Unanswered]
    AC -->|Yes| AE{Confirm Deletion?}
    AD --> AE
    AE -->|No| A
    AE -->|Yes| AF[Delete Inquiry]
    AF --> AG{Deleted Successfully?}
    AG -->|No| AH[Show Deletion Error]
    AH --> AI{Retry Deletion?}
    AI -->|Yes| AF
    AI -->|No| CM
    AG -->|Yes| AJ[Record Deletion in Audit Log]
    AJ --> AK[Show Success and Refresh Inquiries List]
    AK --> CM
```
## R-5.5a, Manage Account | Customer Side

> Re-transcribed November 29, 2026 from the group's redrawn, approved diagram. The drawio
> re-export is pending.

```mermaid
flowchart TD
    S((Start)) --> A[Open Manage Account & Display Personal Details]
    A --> B{Choose an Action}
    B -->|Back| C[Return to Previous Page]
    C --> E((End))
    B -->|Update Account Details| D[Edit Account Details - Profile & Email]
    D --> F{Change Password?}
    F -->|Yes| G0[Enter Current Password]
    G0 --> G1{Correct Password?}
    G1 -->|No| G2[Display Password Error]
    G2 --> G0
    G1 -->|Yes| G[Enter & Confirm New Password]
    G --> I{Meets Rules & Passwords Match?}
    I -->|No| J[Display Password Error]
    J --> G
    I -->|Yes| H
    F -->|No| H{Are Profile & Email Details Valid?}
    H -->|No| K[Display Error Message]
    K --> D
    H -->|Yes| L{Was Email Changed?}
    L -->|No| M[Save & Display Updated Account Details]
    L -->|Yes| N[Send & Enter Verification Code]
    N --> O{Code Correct & Unexpired?}
    O -->|No| P["Display #quot;Invalid/Expired Code#quot;"]
    P --> N
    O -->|Yes| M
    M --> Q{Continue Managing Account?}
    Q -->|Yes| A
    Q -->|No| R((End))

    B -->|Delete Account| T{Has Pending or Confirmed Bookings?}
    T -->|Yes| U["Display Error Message #quot;Cannot Delete Account with Active/Confirmed Bookings#quot;"]
    U --> A
    T -->|No| V{Delete this Account?}
    V -->|No| A
    V -->|Yes| W[Delete Personal Data & Anonymize Logs]
    W --> X[Display Account Deletion Message]
    X --> Y[Log Out User & Return to Homepage]
    Y --> Z((End))
```
## R-5.5b, Manage Account | Owner

> Re-transcribed November 29, 2026 from the group's redrawn, approved diagram. The drawio
> re-export is pending.

```mermaid
flowchart TD
    S((Start)) --> A[Open Manage Account & Display Account Management Page]
    A --> B{Which Section?}
    B -->|Personal Account| C[Display Personal Account Details]
    B -->|User Accounts| D[Display User Accounts]
    B -->|Exit / Back to Dashboard| E((End))
    C --> F{Choose an Action}
    F -->|Back| A
    F -->|Update Account Details| G[Edit Account Details - Profile & Email]
    G --> H{Change Password?}
    H -->|Yes| I[Enter Current Password]
    I --> I2{Correct Password?}
    I2 -->|No| I3[Display Password Error]
    I3 --> I
    I2 -->|Yes| J[Enter & Confirm New Password]
    J --> K{Meets Rules & Matches?}
    K -->|No| L[Display Password Error]
    L --> J
    K -->|Yes| M{Are Details Valid & Changed?}
    H -->|No| M
    M -->|No| N[Display Validation / No Changes Error]
    N --> G
    M -->|Yes| M2{Was Email Changed?}
    M2 -->|Yes| M3[Send & Enter Verification Code]
    M3 --> M4{Code Correct & Unexpired?}
    M4 -->|No| M5["Display #quot;Invalid/Expired Code#quot;"]
    M5 --> M3
    M4 -->|Yes| O
    M2 -->|No| O[Save Account Details & Record Audit Log Entry]
    O --> P{Was Password Changed?}
    P -->|Yes| Q[Send Security Email Notice & Log Out Other Sessions]
    P -->|No| R[Display Updated Account Details]
    Q --> R
    R --> AB

    D --> T{Choose an Action}
    T -->|Update Staff Details| U{Staff Accounts Exist?}
    U -->|No| V["Display #quot;No Staff Found#quot;"]
    V --> D
    U -->|Yes| W[Select & Edit Staff Details]
    W --> X{Are Details Valid & Email Unique?}
    X -->|No| Y[Display Validation / Email Error]
    Y --> W
    X -->|Yes| AA[Save Staff Details, Record Audit Log & Display Updated Details]
    AA --> AB{Manage Another Account?}
    AB -->|Yes| A
    AB -->|No| E
    T -->|Register Staff| AC[Enter Staff Details & Submit Registration]
    AC --> AD{Details Valid, Unique & Password OK?}
    AD -->|No| AE[Display Registration Error]
    AE --> AC
    AD -->|Yes| AF[Save Staff Account, Log Audit & Display Success Message]
    AF --> AB
    T -->|Delete Staff Account| AG{Staff Accounts Exist?}
    AG -->|No| V
    AG -->|Yes| AH[Select Staff]
    AH --> AI{Has Active or Assigned Inquiries or Bookings?}
    AI -->|Yes| AJ[Display Active Assignments Error]
    AJ --> D
    AI -->|No| AI2{Delete this Account?}
    AI2 -->|No| D
    AI2 -->|Yes| AK[Delete Staff Account, Log Audit and Display Success]
    AK --> AB
```
## R-5.5c, Manage Account | Staff

> Re-transcribed November 29, 2026 from the group's redrawn, approved diagram. The drawio
> re-export is pending.

```mermaid
flowchart TD
    S((Start)) --> A[Open Manage Account & Display Personal Account Page]
    A --> B{Choose an action}
    B -->|Back| Z((End))
    B -->|Update account details| C[Display Edit Form - Role Locked; Edit Name, Contact No., and Email]
    C --> D{Change Password?}
    D -->|Yes| E[Enter current password]
    E --> E2{Current password correct?}
    E2 -->|No| E3[Display invalid current password error]
    E3 --> E4{Retry?}
    E4 -->|Yes| E
    E4 -->|No| C
    E2 -->|Yes| E5[Enter & Confirm New Password]
    E5 --> G{Meets Password Rules & Passwords Match?}
    G -->|No| H[Display Password Error]
    H --> I{Retry?}
    I -->|Yes| E5
    I -->|No| C
    G -->|Yes| F
    D -->|No| F{Are Details Valid and Any Changes Made?}
    F -->|Invalid| J[Display Validation Error]
    J --> C
    F -->|No Changes| K[Display Updated Account Details]
    F -->|Yes| L{Was email changed?}
    L -->|Yes| M{Email available - not in use?}
    M -->|No| N["Display #quot;Email Taken#quot;"]
    N --> C
    M -->|Yes| O[Send & Enter Verification Code]
    O --> P{Code correct and unexpired?}
    P -->|No| Q[Display invalid or expired code error]
    Q --> R{Resend code?}
    R -->|Yes| O
    R -->|No| C
    P -->|Yes| V
    L -->|No| V[Save Account Details & Record Audit Log Entry]
    V --> AA{Was password changed?}
    AA -->|Yes| AB[Send Security Email Notice, Log Out Other Sessions & Display Success]
    AA -->|No| K
    AB --> K
    K --> AC{Continue managing account?}
    AC -->|Yes| B
    AC -->|No| Z
```
    W -->|Yes| V
    V --> AA{Was password changed?}
    AA -->|Yes| AB[Send Security Email Notice, Log Out Other Sessions & Display Success]
    AA -->|No| K
    AB --> K
    K --> AC{Continue managing account?}
    AC -->|Yes| B
    AC -->|No| Z
```

## R-5.6, Manage Logs | Owner

> Re-transcribed November 29, 2026 from the group's redrawn, approved diagram. The drawio
> re-export is pending.

```mermaid
flowchart TD
    S((Start)) --> A[Retrieve and View Staff Logs]
    A --> B{Logs Exist?}
    B -->|No| C[Display Empty Logs Message]
    C --> Z((End))
    B -->|Yes| D[Display Staff Logs Page]
    D --> E{Choose an Action}
    E -->|View Log Details| F[Select Log Entry & Display Full Log Details]
    F --> G{Continue to Manage Logs?}
    G -->|Yes| D
    G -->|No| Z
    E -->|Download| H[Click Download Button]
    H --> I{Confirm Download?}
    I -->|No| D
    I -->|Yes| J[Generate Log File]
    J --> K{File Generated?}
    K -->|No| L[Display File Generation Failed Error]
    L --> M{Retry Download?}
    M -->|Yes| J
    M -->|No| G
    K -->|Yes| N[Save File to Device & Display Success Message]
    N --> G
```

## R-5.3c, Manage Booking | Batch Change and Advisory (retired)

> **Retired November 29, 2026.** The redrawn set contains no batch and advisory canvas. Nine
> requirements traced to it, FR-UP-01 to FR-UP-04, FR-CX-01 to FR-CX-04, and FR-DB-03, await
> the team's decision, recorded in `../../03-SRS/SRS.md` section 8.1. The previous canvas and
> its transcription are archived in `SRS/archive/`.
