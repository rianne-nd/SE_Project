# R-5 Activity Diagrams

Combined Mermaid activity diagrams for Authenticate Access, Manage Services, Manage Booking, Manage Inquiries, Manage Account, and Manage Logs.

## Contents

1. [R-5.1a Authenticate Access | Customer](#r-51a-authenticate-access--customer)
2. [R-5.1b Authenticate Access | Owner and Staff](#r-51b-authenticate-access--owner-and-staff)
3. [R-5.2a Manage Services | Customer Side](#r-52a-manage-services--customer-side)
4. [R-5.2b Manage Services | Owner and Staff Side](#r-52b-manage-services--owner-and-staff-side)
5. [R-5.3a Manage Booking | Customer Side](#r-53a-manage-booking--customer-side)
6. [R-5.3b Manage Booking | Owner and Staff Side](#r-53b-manage-booking--owner-and-staff-side)
7. [R-5.4a Manage Inquiries | Customer Side](#r-54a-manage-inquiries--customer-side)
8. [R-5.4b Manage Inquiries | Owner and Staff Side](#r-54b-manage-inquiries--owner-and-staff-side)
9. [R-5.5a Manage Account | Customer Side](#r-55a-manage-account--customer-side)
10. [R-5.5b Manage Account | Owner](#r-55b-manage-account--owner)
11. [R-5.5c Manage Account | Staff](#r-55c-manage-account--staff)
12. [R-5.6 Manage Logs | Owner](#r-56-manage-logs--owner)

---

## R-5.1a Authenticate Access | Customer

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

**Precondition:** User is on the website landing page.  
**Postcondition:** User is logged in and redirected to the Customer Homepage.

### Review note
The activity flow and decision branches were checked against the supplied diagram. Mermaid recreates the logic, not the original page layout or connector-letter placement.

---

## R-5.1b Authenticate Access | Owner and Staff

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

**Precondition:** Staff/Owner is accessing the website with an account already existing in the system.  
**Postcondition:** Staff/Owner can access their respective dashboards.

### Review note
The activity flow and decision branches were checked against the supplied diagram. Mermaid recreates the logic, not the original page layout or connector-letter placement.

---

## R-5.2a Manage Services | Customer Side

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

**Precondition:** Customer is accessing the website.  
**Postcondition:** Customer has browsed available services, viewed service details and slot availability, and either exited or proceeded to book a chosen service and slot.

### Review note
The activity flow and decision branches were checked against the supplied diagram. Mermaid recreates the logic, not the original page layout or connector-letter placement.

---

## R-5.2b Manage Services | Owner and Staff Side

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
    AR --> AS[Edit service details - price, image, category, active / archived status]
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
    BL -->|Yes| BO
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

**Precondition:** The user is Staff or Owner and is logged in.  
**Postcondition:** Staff can view, search, filter, and check slot availability. Only the Owner can add, update, archive, or delete services.

### Review note
The activity flow and decision branches were checked against the supplied diagram. Mermaid recreates the logic, not the original page layout or connector-letter placement.

---

## R-5.3a Manage Booking | Customer Side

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
    P -->|Create booking request| X[Open Booking Request Flow]

    X --> Y{Contact Details Available in Profile?}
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

**Precondition:** Customer is signed in to a verified account.  
**Postcondition:** Submitted requests and booking updates are recorded and visible in Manage Booking.

### Review note
The activity flow and decision branches were checked against the supplied diagram. Mermaid recreates the logic, not the original page layout or connector-letter placement.

---

## R-5.3b Manage Booking | Owner and Staff Side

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
    N --> O[Email approval / rejection outcome to customer]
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
    AE -->|No| AF[Mark hotel deposit invalid and notify customer]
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

    U -->|Mark as done| AL{Was the service completed?}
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

**Precondition:** Staff or owner is signed in to a verified account.  
**Postcondition:** Booking and hotel-deposit updates appear on the dashboard and are recorded in the audit log.

### Review note
The activity flow and decision branches were checked against the supplied diagram. Mermaid recreates the logic, not the original page layout or connector-letter placement.

---

## R-5.4a Manage Inquiries | Customer Side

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

**Precondition:** Customer is accessing the website.  
**Postcondition:** Customer's inquiry is sent to the staff/owner email and dashboard and the customer receives an acknowledgment, or the customer finds an answer in the FAQ.

### Review note
The activity flow and decision branches were checked against the supplied diagram. Mermaid recreates the logic, not the original page layout or connector-letter placement.

---

## R-5.4b Manage Inquiries | Owner and Staff Side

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
    U -->|No| V[Record Failed Email, Show Error and Alert Staff]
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

**Precondition:** Staff or owner is signed in and has access to the dashboard.  
**Postcondition:** The inquiry record reflects the selected action. The system logs assignments, closures, and deletions.

### Review note
The activity flow and decision branches were checked against the supplied diagram. Mermaid recreates the logic, not the original page layout or connector-letter placement.

---

## R-5.5a Manage Account | Customer Side

```mermaid
flowchart TD
    S((Start)) --> A[Open Manage Account & Display Personal Details]
    A --> B{Choose an Action}
    B -->|Back| C[Return to Previous Page]
    C --> E((End))
    B -->|Update Account Details| D[Edit Account Details - Profile & Email]
    D --> F{Change Password?}
    F -->|Yes| G[Enter & Confirm New Password]
    F -->|No| H{Are Profile & Email Details Valid?}
    G --> I{Meets Rules & Passwords Match?}
    I -->|No| J[Display Password Error]
    J --> G
    I -->|Yes| H
    H -->|No| K[Display Error Message]
    K --> D
    H -->|Yes| L{Was Email Changed?}
    L -->|No| M[Save & Display Updated Account Details]
    L -->|Yes| G2[Enter & Confirm New Password]
    G2 --> I2{Meets Rules & Passwords Match?}
    I2 -->|No| J2[Display Password Error]
    J2 --> G2
    I2 -->|Yes| N[Send & Enter Verification Code]
    N --> O{Code Correct & Unexpired?}
    O -->|No| P["Display #quot;Invalid/Expired Code#quot;"]
    P --> N
    O -->|Yes| M
    M --> Q{Continue Managing Account?}
    Q -->|Yes| A
    Q -->|No| R((End))

    B -->|Delete Account| T{Has Pending or Confirmed Bookings?}
    T -->|Yes| U[Display Error: Cannot Delete Account with Active/Confirmed Bookings]
    U --> A
    T -->|No| V{Delete this Account?}
    V -->|No| A
    V -->|Yes| W[Delete Personal Data & Anonymize Logs]
    W --> X[Display Account Deletion Message]
    X --> Y[Log Out User & Return to Homepage]
    Y --> Z((End))
```

**Precondition:** Customer is logged into their verified account.  
**Postcondition:** The customer exits Manage Account after viewing or updating details, or is signed out and returned to the homepage after account deletion.

### Review note
The activity flow and decision branches were checked against the supplied diagram. Mermaid recreates the logic, not the original page layout or connector-letter placement.

---

## R-5.5b Manage Account | Owner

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
    I --> J[Enter & Confirm New Password]
    J --> K{Meets Rules & Matches?}
    K -->|No| L[Display Password Error]
    L --> J
    K -->|Yes| M{Are Details Valid & Changed?}
    H -->|No| M
    M -->|No| N[Display Validation / No Changes Error]
    N --> G
    M -->|Yes| O[Save Account Details & Record Audit Log Entry]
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
    AG -->|Yes| AH[Select Staff and Confirm Deletion]
    AH --> AI{Has Active or Assigned Inquiries or Bookings?}
    AI -->|Yes| AJ[Display Active Assignments Error]
    AJ --> D
    AI -->|No| AK[Delete Staff Account, Log Audit and Display Success]
    AK --> AB
```

**Precondition:** The owner is logged in.  
**Postcondition:** Completed registrations, updates, or account deactivations are saved with audit logs preserved.

### Review note
The activity flow and decision branches were checked against the supplied diagram. Mermaid recreates the logic, not the original page layout or connector-letter placement.

---

## R-5.5c Manage Account | Staff

```mermaid
flowchart TD
    S((Start)) --> A[Open Manage Account & Display Personal Account Page]
    A --> B{Choose an action}
    B -->|Back| Z((End))
    B -->|Update account details| C[Display Edit Form - Role Locked; Edit Name, Contact No., and Email]
    C --> D{Change Password?}
    D -->|Yes| E[Enter & Confirm New Password]
    D -->|No| F{Are Details Valid and Any Changes Made?}
    E --> G{Meets Password Rules & Passwords Match?}
    G -->|No| H[Display Password Error]
    H --> I{Retry?}
    I -->|Yes| E
    I -->|No| C
    G -->|Yes| F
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
    P -->|Yes| T{Password or email changed?}
    L -->|No| T
    T -->|Yes| U[Enter current password]
    T -->|No| V[Save Account Details & Record Audit Log Entry]
    U --> W{Current password correct?}
    W -->|No| X[Display invalid current password error]
    X --> Y{Retry?}
    Y -->|Yes| U
    Y -->|No - Cancel| C
    W -->|Yes| V
    V --> AA{Was password changed?}
    AA -->|Yes| AB[Send Security Email Notice, Log Out Other Sessions & Display Success]
    AA -->|No| K
    AB --> K
    K --> AC{Continue managing account?}
    AC -->|Yes| B
    AC -->|No| Z
```

**Precondition:** Staff is logged in and is on the staff dashboard.  
**Postcondition:** Successfully submitted profile or password changes are saved. Staff can only update their own account and cannot delete any account.

### Review note
The activity flow and decision branches were checked against the supplied diagram. Mermaid recreates the logic, not the original page layout or connector-letter placement.

---

## R-5.6 Manage Logs | Owner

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

**Precondition:** The user is the owner and is logged in as owner.  
**Postcondition:** Staff activity logs are displayed and any downloaded log file is saved to the Owner's device.

### Review note
The activity flow and decision branches were checked against the supplied diagram. Mermaid recreates the logic, not the original page layout or connector-letter placement.
