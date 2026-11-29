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

**Twelve canvases, updated November 29, 2026.** The class rule is one activity diagram per
main function. Six functions need at least six. Four of them have a customer side and a
back-office side that share almost no steps, Authenticate Access is drawn as two per-actor
canvases, and Manage Account is now drawn as three per-actor canvases. The batch and
advisory canvas, the old R-5.3c, is retired from the set pending the team's decision, so
the set stays at twelve.

| Canvas | Function | Side |
|---|---|---|
| R-5.1a | Authenticate Access | Customer |
| R-5.1b | Authenticate Access | Owner and Staff |
| R-5.2a | Manage Services | Customer |
| R-5.2b | Manage Services | Owner and Staff |
| R-5.3a | Manage Booking | Customer |
| R-5.3b | Manage Booking | Owner and Staff |
| R-5.4a | Manage Inquiries | Customer |
| R-5.4b | Manage Inquiries | Owner and Staff |
| R-5.5a | Manage Account | Customer |
| R-5.5b | Manage Account | Owner |
| R-5.5c | Manage Account | Staff |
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

> **Redrawn and re-transcribed November 29, 2026.** The approved flow is the transcription in
> `../02-Diagrams/SRS/mermaid/R-5.1a-AuthenticateAccessCustomerLogin.md`. The flow text and Mermaid below predate the redraw
> and are pending rewrite. The drawio re-export is pending. The PNG export was replaced
> November 29, 2026.

**Title:** Authenticate Access | Customer
**Precondition:** User is on the website landing page.
**Postcondition:** User is logged in and redirected to the Customer Homepage.

**Source.** Redrawn by the group, transcribed November 19, 2026. The transcription is
`../02-Diagrams/SRS/mermaid/R-5.1a-AuthenticateAccessCustomerLogin.md`. The diagram covers
customer login with failed-attempt cooldowns and 2FA, new account registration with email
verification, and password reset. Connector circles A to C link the pages of the drawn set.
The drawio and PNG re-exports are still pending.

**What the group added, recorded so the model and the diagram agree.** Login now sends a
2FA code at every successful credential check, and three failed attempts start a cooldown
timer before another try. Neither step has a numbered FR yet, the same situation as
Manage Logs. The 2FA code is the one-time passcode that FR-AC-02 and NFR-SEC-04 already
describe. UC-01 in `SRS.md` records both additions. The redrawn flow adds the 2FA resend
loop with its own cooldown, required by UC-01 extension 1d.

**Trace.** FR-AC-01, FR-AC-02, FR-AC-03, FR-AC-04, and UC-01.

```mermaid
---
title: Activity Diagram | Authenticate Access for Customer
---
flowchart TD
    %% Start & Pre-Condition
    Start(( ))
    PreCond["PRE-CONDITION: User is on the website landing page"]
    Start -.- PreCond

    Start --> DisplayWeb(["Display Website"])
    DisplayWeb --> SelectAuth{"Select Authentication Option"}

    %% =========================
    %% BRANCH 1: LOGIN & 2FA
    %% =========================
    SelectAuth -->|Login| ClickLogin1(["Click Login Button"])
    ClickLogin1 --> DisplayLogin(["Display Login Page"])
    ConnA((A)) --> DisplayLogin
    ConnB((B)) --> DisplayLogin

    DisplayLogin --> ForgotPass{"Forgot Password?"}
    ForgotPass -->|Yes| ConnC((C))
    ForgotPass -->|No| EnterLoginEmail(["Enter Email"])
    EnterLoginEmail --> EnterLoginPass(["Enter Password"])
    EnterLoginPass --> ClickLogin2(["Click Login Button"])
    ClickLogin2 --> ValidCreds{"Valid Credentials?"}

    %% Login Error & Cooldown Loop
    ValidCreds -->|No| ErrInvalidCreds(["Display Error Message 'Invalid Credentials'"])
    ErrInvalidCreds --> IncAttempts(["Increment Failed Attempt Count"])
    IncAttempts --> CheckAttempts{"Is Attempt Count >= 3?"}
    CheckAttempts -->|No| DisplayLogin
    CheckAttempts -->|Yes| CalcCooldown(["Calculate Cooldown Timer"])
    CalcCooldown --> DispCooldownLogin(["Display Cooldown Timer"])
    DispCooldownLogin --> CooldownLoginDone{"Cooldown Timer Finished?"}
    CooldownLoginDone -->|No| DispCooldownLogin
    CooldownLoginDone -->|Yes| DisplayLogin

    %% 2FA Verification Loop
    ValidCreds -->|Yes| Send2FA(["Send 2FA Code to Email"])
    Send2FA --> Resend2FA{"Resend 2FA Code?"}
    Resend2FA -->|Yes| Cooldown2FADone{"Cooldown Timer Finished?"}
    Cooldown2FADone -->|No| DispCooldown2FA(["Display Cooldown Timer"])
    DispCooldown2FA --> Cooldown2FADone
    Cooldown2FADone -->|Yes| Send2FA

    Resend2FA -->|No| Enter2FA(["Enter 2FA Code"])
    Enter2FA --> ClickVerify2FA(["Click Verify 2FA Button"])
    ClickVerify2FA --> Valid2FA{"2FA Code Correct and Unexpired?"}
    Valid2FA -->|No| Err2FA(["Display Error Message 'Invalid/Expired 2FA'"])
    Err2FA --> Enter2FA

    %% Session Start & Post-Condition
    Valid2FA -->|Yes| InitSession(["Initialize Authenticated Session"])
    InitSession --> DisplayHome(["Display Customer Homepage"])
    DisplayHome --> EndNode(( ))

    PostCond["POST-CONDITION: User is logged in and redirected to the Customer Homepage"]
    EndNode -.- PostCond

    %% =========================
    %% BRANCH 2: REGISTER
    %% =========================
    SelectAuth -->|Register| ClickReg(["Click Registration Button"])
    ClickReg --> DisplayReg(["Display Registration Page"])
    DisplayReg --> EnterUserDetails(["Enter User Details"])
    EnterUserDetails --> EnterRegPass(["Enter Password"])
    EnterRegPass --> ConfirmRegPass(["Confirm Password"])
    ConfirmRegPass --> RegMeetsRules{"Meets Password Rules?"}

    RegMeetsRules -->|No| RegErrRules(["Display Password Rule Failed"])
    RegErrRules --> EnterRegPass
    RegMeetsRules -->|Yes| RegPassMatch{"Do Passwords Match?"}
    RegPassMatch -->|No| RegErrMatch(["Display Error Message 'Passwords Do Not Match'"])
    RegErrMatch --> EnterRegPass

    RegPassMatch -->|Yes| ClickSubmitReg(["Click Submit Registration Button"])
    ClickSubmitReg --> EmailExists{"Is Email Already Registered?"}
    EmailExists -->|Yes| ErrEmailExists(["Display Error Message 'Email Already Registered'"])
    ErrEmailExists --> EnterUserDetails

    %% Registration Email Verification Loop
    EmailExists -->|No| SendVerifyCode(["Send Email Verification Code"])
    SendVerifyCode --> ResendVerify{"Resend Verification Code?"}
    ResendVerify -->|Yes| CooldownVerifyDone{"Cooldown Timer Finished?"}
    CooldownVerifyDone -->|No| DispCooldownVerify(["Display Cooldown Timer"])
    DispCooldownVerify --> CooldownVerifyDone
    CooldownVerifyDone -->|Yes| SendVerifyCode

    ResendVerify -->|No| EnterVerifyCode(["Enter Verification Code"])
    EnterVerifyCode --> ClickVerifyReg(["Click Verify Code Button"])
    ClickVerifyReg --> ValidVerifyCode{"Code Correct and Unexpired?"}
    ValidVerifyCode -->|No| ErrVerifyCode(["Display Error Message 'Invalid/Expired Code'"])
    ErrVerifyCode --> EnterVerifyCode

    ValidVerifyCode -->|Yes| SaveAccount(["Save New Account"])
    SaveAccount --> RedirectLoginReg(["Redirect to Login Page"])
    RedirectLoginReg --> ConnB

    %% =========================
    %% BRANCH 3: FORGOT PASSWORD
    %% =========================
    ConnC --> ClickForgotLink(["Click Forgot Password Link"])
    ClickForgotLink --> EnterRegEmail(["Enter Registered Email"])
    EnterRegEmail --> ClickSendReset(["Click Send Reset Code Button"])
    ClickSendReset --> EmailRegistered{"Is Email Registered?"}

    EmailRegistered -->|No| ErrEmailNotFound(["Display Error Message 'Email Not Found'"])
    ErrEmailNotFound --> EnterRegEmail

    %% Password Reset Code Loop
    EmailRegistered -->|Yes| SendResetCode(["Send Password Reset Code to Registered Email"])
    SendResetCode --> ResendReset{"Resend Reset Code?"}
    ResendReset -->|Yes| CooldownResetDone{"Cooldown Timer Finished?"}
    CooldownResetDone -->|No| DispCooldownReset(["Display Cooldown Timer"])
    DispCooldownReset --> CooldownResetDone
    CooldownResetDone -->|Yes| SendResetCode

    ResendReset -->|No| EnterResetCode(["Enter Reset Code"])
    EnterResetCode --> ClickVerifyReset(["Click Verify Code Button"])
    ClickVerifyReset --> ValidResetCode{"Reset Code Correct and Unexpired?"}
    ValidResetCode -->|No| ErrResetCode(["Display Error Message 'Invalid/Expired Code'"])
    ErrResetCode --> EnterResetCode

    %% New Password Validation Loop
    ValidResetCode -->|Yes| EnterNewPass(["Enter New Password"])
    EnterNewPass --> ConfirmNewPass(["Confirm New Password"])
    ConfirmNewPass --> ResetMeetsRules{"Meets Password Rules?"}

    ResetMeetsRules -->|No| ResetErrRules(["Display Password Rule Failed"])
    ResetErrRules --> EnterNewPass
    ResetMeetsRules -->|Yes| ResetPassMatch{"Do Passwords Match?"}
    ResetPassMatch -->|No| ResetErrMatch(["Display Error Message 'Passwords Do Not Match'"])
    ResetErrMatch --> EnterNewPass

    ResetPassMatch -->|Yes| ClickSubmitPass(["Click Submit Password Button"])
    ClickSubmitPass --> UpdatePass(["Update Password"])
    UpdatePass --> RedirectLoginReset(["Redirect to Login Page"])
    RedirectLoginReset --> ConnA
```

### R-5.1b Authenticate Access | Owner and Staff

> **Redrawn and re-transcribed November 29, 2026.** The approved flow is the transcription in
> `../02-Diagrams/SRS/mermaid/R-5.1b-AuthenticateAccessOwnerAndStaffLog.md`. The flow text and Mermaid below predate the redraw
> and are pending rewrite. The drawio re-export is pending. The PNG export was replaced
> November 29, 2026.

**Title:** Authenticate Access | Owner and Staff
**Precondition:** Staff/Owner is accessing the website with an account already existing in the system.
**Postcondition:** Staff/Owner can access their respective dashboards.

**Source.** Redrawn by the group, transcribed November 19, 2026. The transcription is
`../02-Diagrams/SRS/mermaid/R-5.1b-AuthenticateAccessOwnerAndStaffLog.md`. The diagram covers
staff and owner login with failed-attempt logging, cooldowns, conditional email verification
for unverified addresses, and 2FA, plus password reset. Connector circles A and C link the
pages of the drawn set. There is no registration branch, because the Owner registers staff
accounts under Manage Account. The drawio and PNG re-exports are still pending.

**Trace.** FR-AC-01, FR-AC-02, FR-AC-03, FR-AC-04, and UC-01.

```mermaid
---
title: Activity Diagram | Authenticate Access for Staff/Owner
---
flowchart TD
    %% Start & Pre-Condition
    Start(( ))
    PreCond["PRE-CONDITION: Staff/Owner is accessing the website with an account already existing in the system."]
    Start -.- PreCond

    Start --> AccessWeb(["Access Website"])
    AccessWeb --> DisplayLogin(["Display Login Page"])
    ConnA((A)) --> DisplayLogin

    DisplayLogin --> ForgotPass{"Forgot Password?"}
    ForgotPass -->|Yes| ConnC((C))
    ForgotPass -->|No| EnterLoginEmail(["Enter Email"])
    EnterLoginEmail --> EnterLoginPass(["Enter Password"])
    EnterLoginPass --> ClickLogin(["Click Login Button"])
    ClickLogin --> ValidCreds{"Valid Credentials?"}

    %% =========================
    %% BRANCH 1: INVALID LOGIN & COOLDOWN
    %% =========================
    ValidCreds -->|No| ErrInvalidCreds(["Display Error Message 'Invalid Credentials'"])
    ErrInvalidCreds --> LogFailed(["Log Failed Attempt"])
    LogFailed --> IncAttempts(["Increment Failed Attempt Count"])
    IncAttempts --> CheckAttempts{"Is Attempt Count >= 3?"}
    CheckAttempts -->|No| DisplayLogin
    CheckAttempts -->|Yes| CalcCooldown(["Calculate Cooldown Timer"])
    CalcCooldown --> DispCooldownLogin(["Display Cooldown Timer"])
    DispCooldownLogin --> CooldownLoginDone{"Cooldown Timer Finished?"}
    CooldownLoginDone -->|No| DispCooldownLogin
    CooldownLoginDone -->|Yes| DisplayLogin

    %% =========================
    %% BRANCH 2: EMAIL VERIFICATION & 2FA
    %% =========================
    ValidCreds -->|Yes| EmailVerified{"Is Email Address Verified?"}

    %% Unverified Email Sub-flow
    EmailVerified -->|No| SendVerifyCode(["Send Email Verification Code"])
    SendVerifyCode --> ResendVerify{"Resend Verification Code?"}
    ResendVerify -->|Yes| CooldownVerifyDone{"Cooldown Timer Finished?"}
    CooldownVerifyDone -->|No| DispCooldownVerify(["Display Cooldown Timer"])
    DispCooldownVerify --> CooldownVerifyDone
    CooldownVerifyDone -->|Yes| SendVerifyCode

    ResendVerify -->|No| EnterVerifyCode(["Enter Verification Code"])
    EnterVerifyCode --> ClickVerifyEmail(["Click Verify Code Button"])
    ClickVerifyEmail --> ValidVerifyCode{"Code Correct and Unexpired?"}
    ValidVerifyCode -->|No| ErrVerifyCode(["Display Error Message 'Invalid/Expired Code'"])
    ErrVerifyCode --> ResendVerify
    ValidVerifyCode -->|Yes| MarkVerified(["Mark Email as Verified"])
    MarkVerified --> Send2FA(["Send 2FA Code to Email"])

    %% Verified Email Direct Path
    EmailVerified -->|Yes| Send2FA

    %% 2FA Sub-flow
    Send2FA --> Resend2FA{"Resend 2FA Code?"}
    Resend2FA -->|Yes| Cooldown2FADone{"Cooldown Timer Finished?"}
    Cooldown2FADone -->|No| DispCooldown2FA(["Display Cooldown Timer"])
    DispCooldown2FA --> Cooldown2FADone
    Cooldown2FADone -->|Yes| Send2FA

    Resend2FA -->|No| Enter2FA(["Enter 2FA Code"])
    Enter2FA --> ClickVerify2FA(["Click Verify 2FA Button"])
    ClickVerify2FA --> Valid2FA{"2FA Code Correct and Unexpired?"}
    Valid2FA -->|No| Err2FA(["Display Error Message 'Invalid/Expired 2FA'"])
    Err2FA --> Resend2FA

    %% Session Start & Post-Condition
    Valid2FA -->|Yes| InitSession(["Initialize Authenticated Session"])
    InitSession --> DisplayHome(["Display Staff Homepage"])
    DisplayHome --> EndNode(( ))

    PostCond["POST-CONDITION: Staff/Owner can access their respective dashboards."]
    EndNode -.- PostCond

    %% =========================
    %% BRANCH 3: FORGOT PASSWORD
    %% =========================
    ConnC --> ClickForgotLink(["Click Forgot Password Link"])
    ClickForgotLink --> EnterRegEmail(["Enter Registered Email"])
    EnterRegEmail --> ClickSendReset(["Click Send Reset Code Button"])
    ClickSendReset --> EmailRegistered{"Is Email Registered?"}

    EmailRegistered -->|No| ErrEmailNotFound(["Display Error Message 'Email Not Found'"])
    ErrEmailNotFound --> EnterRegEmail

    %% Password Reset Code Loop
    EmailRegistered -->|Yes| SendResetCode(["Send Password Reset Code to Registered Email"])
    SendResetCode --> ResendReset{"Resend Reset Code?"}
    ResendReset -->|Yes| CooldownResetDone{"Cooldown Timer Finished?"}
    CooldownResetDone -->|No| DispCooldownReset(["Display Cooldown Timer"])
    DispCooldownReset --> CooldownResetDone
    CooldownResetDone -->|Yes| SendResetCode

    ResendReset -->|No| EnterResetCode(["Enter Reset Code"])
    EnterResetCode --> ClickVerifyReset(["Click Verify Code Button"])
    ClickVerifyReset --> ValidResetCode{"Reset Code Correct and Unexpired?"}
    ValidResetCode -->|No| ErrResetCode(["Display Error Message 'Invalid/Expired Code'"])
    ErrResetCode --> ResendReset

    %% New Password Validation Loop
    ValidResetCode -->|Yes| EnterNewPass(["Enter New Password"])
    EnterNewPass --> ConfirmNewPass(["Confirm New Password"])
    ConfirmNewPass --> ResetMeetsRules{"Meets Password Rules?"}

    ResetMeetsRules -->|No| ResetErrRules(["Display Password Rule Failed"])
    ResetErrRules --> EnterNewPass
    ResetMeetsRules -->|Yes| ResetPassMatch{"Do Passwords Match?"}
    ResetPassMatch -->|No| ResetErrMatch(["Display Error Message 'Passwords Do Not Match'"])
    ResetErrMatch --> EnterNewPass

    ResetPassMatch -->|Yes| ClickSubmitPass(["Click Submit Password Button"])
    ClickSubmitPass --> UpdatePass(["Update Password"])
    UpdatePass --> RedirectLogin(["Redirect to Login Page"])
    RedirectLogin --> ConnA
```


---

## 5. Manage Services

### R-5.2a Manage Services | Customer Side

> **Redrawn and re-transcribed November 29, 2026.** The approved flow is the transcription in
> `../02-Diagrams/SRS/mermaid/R-5.2a-ManageServicesCustomerSide.md`. The flow text and Mermaid below predate the redraw
> and are pending rewrite. The drawio re-export is pending. The PNG export was replaced
> November 29, 2026.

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

> **Redrawn and re-transcribed November 29, 2026.** The approved flow is the transcription in
> `../02-Diagrams/SRS/mermaid/R-5.2b-ManageServicesOwnerAndStaffSide.md`. The flow text and Mermaid below predate the redraw
> and are pending rewrite. The drawio re-export is pending. The PNG export was replaced
> November 29, 2026.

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

> **Redrawn and re-transcribed November 29, 2026.** The approved flow is the transcription in
> `../02-Diagrams/SRS/mermaid/R-5.3a-ManageBookingCustomerSide.md`. The flow text and Mermaid below predate the redraw
> and are pending rewrite. The drawio re-export is pending. The PNG export was replaced
> November 29, 2026.

**Title:** Manage Booking | Customer
**Precondition:** The customer is signed in.
**Postcondition:** A booking request exists in Pending status, or a confirmed booking or pending request was updated or cancelled, with the staff side notified.

**Source.** Redrawn by the group, transcribed November 19, 2026. The transcription is
`../02-Diagrams/SRS/mermaid/R-5.3a-ManageBookingCustomerSide.md`. The diagram covers
viewing and managing confirmed bookings, managing pending booking requests, and creating
new booking requests with itinerary building and validation. Connector circles A to E link
the pages of the drawn set. The drawio and PNG re-exports are still pending. The redrawn
transcription carries no printed precondition or postcondition node. Confirm them with the
team before the PNG export. The lines above are carried from the earlier canvas.

```mermaid
---
title: Activity Diagram | Manage Booking for Customer
---
flowchart TD
    %% Start & Navigation
    Start(( )) --> SelectManage(["Select Manage Booking"])
    SelectManage --> DisplayMgmt(["Display Booking Management Page"])
    ConnD((D)) --> DisplayMgmt

    DisplayMgmt --> WhichSection{"Which Section Does The Customer Open?"}

    %% ==========================================
    %% SECTION 1: CONFIRMED BOOKINGS
    %% ==========================================
    WhichSection -->|Confirmed Bookings| DisplayConfirmed(["Display Confirmed Bookings"])
    ConnC((C)) --> DisplayConfirmed

    DisplayConfirmed --> SelectConfirmed(["Select Confirmed Booking"])
    SelectConfirmed --> ConfirmedAction{"Select Confirmed Booking Action"}

    ConfirmedAction -->|Back / View Only| ConnD

    %% Update Confirmed Booking
    ConfirmedAction -->|Update Booking| EnterResched(["Enter Schedule, Guest Count, Or Service Changes"])
    EnterResched --> SaveReschedBtn(["Click Save Changes Button"])
    SaveReschedBtn --> ConfirmResched{"Confirm Changes?"}
    ConfirmResched -->|No| ConnC
    ConfirmResched -->|Yes| SaveReschedReq(["Save Reschedule Request As Pending"])

    %% Cancel Confirmed Booking
    ConfirmedAction -->|Cancel Booking| EnterCancelConf(["Enter Cancellation Reason"])
    EnterCancelConf --> SubmitCancelConf(["Click Submit Button"])
    SubmitCancelConf --> ConfirmCancelConf{"Confirm Cancellation?"}
    ConfirmCancelConf -->|No| ConnC
    ConfirmCancelConf -->|Yes| SaveCancelReq(["Save Cancellation Request As Pending"])

    %% Confirmed Booking Completion Loop
    SaveReschedReq --> NotifyStaff(["Notify Staff"])
    SaveCancelReq --> NotifyStaff
    NotifyStaff --> DisplayUpdatedMgmt(["Display Updated Booking Management Page"])
    ConnA((A)) --> DisplayUpdatedMgmt

    DisplayUpdatedMgmt --> AnotherAction{"Perform Another Action?"}
    AnotherAction -->|Yes| ConnD
    AnotherAction -->|No| EndNode(( ))

    %% ==========================================
    %% SECTION 2: PENDING BOOKING REQUESTS
    %% ==========================================
    WhichSection -->|Pending Requests| DisplayPending(["Display Pending Booking Requests"])
    ConnE((E)) --> DisplayPending

    DisplayPending --> PendingAction{"Select Pending Booking Request's Action"}

    PendingAction -->|Back / View Only| ConnE

    %% Edit Pending Request
    PendingAction -->|Edit Booking Request| SelectPendEdit(["Select Pending Request"])
    SelectPendEdit --> ViewPendEdit(["View Pending Request"])
    ViewPendEdit --> ModifyDetails(["Modify Booking Details (Date, Guests, Or Service)"])
    ModifyDetails --> SavePendBtn(["Click Save Changes Button"])
    SavePendBtn --> ConfirmPendEdit{"Confirm Changes?"}
    ConfirmPendEdit -->|No| ConnE
    ConfirmPendEdit -->|Yes| UpdateReqRecord(["Update Booking Request Record"])
    UpdateReqRecord --> UpdateTableEdit(["Update Staff Bookings Table"])
    UpdateTableEdit --> ConnA

    %% Cancel Pending Request
    PendingAction -->|Cancel Booking Request| SelectPendCancel(["Select Pending Request"])
    SelectPendCancel --> ViewPendCancel(["View Pending Request"])
    ViewPendCancel --> EnterCancelPend(["Enter Cancellation Reason"])
    EnterCancelPend --> CancelPendBtn(["Click Cancel Booking Button"])
    CancelPendBtn --> ConfirmPendCancel{"Confirm Cancellation?"}
    ConfirmPendCancel -->|No| ConnE
    ConfirmPendCancel -->|Yes| UpdateCancelled(["Update Status As Cancelled"])
    UpdateCancelled --> UpdateTableCancel(["Update Staff Bookings Table"])
    UpdateTableCancel --> ConnA

    %% Upload Proof of Payment (Hotel Only)
    PendingAction -->|Upload Proof Of Payment - Hotel Only| SelectHotelReq(["Select Pending Hotel Request"])
    SelectHotelReq --> UploadProofPend(["Upload Proof Of Payment (Image/PDF)"])
    UploadProofPend --> UpdateTableProof(["Update Staff Bookings Table"])
    UpdateTableProof --> ConnA

    %% ==========================================
    %% SECTION 3: CREATE BOOKING REQUEST
    %% ==========================================
    PendingAction -->|Create Booking Request| ClickCreateBtn(["Click Create Booking Request Button"])
    ClickCreateBtn --> InfoAutoFilled{"Is User Info Auto-Filled From Profile?"}
    InfoAutoFilled -->|No| EnterUserDetails(["Enter User Details"])
    EnterUserDetails --> VerifyUserForm(["Verify User Information Form"])
    InfoAutoFilled -->|Yes| VerifyUserForm

    VerifyUserForm --> ValidateContact(["Validate Required Contact Fields"])
    ValidateContact --> ContactMissing{"Any Contact Field Missing?"}
    ContactMissing -->|Yes| FillContactErr(["Display Error & Fill In Missing Contact Fields"])
    FillContactErr --> VerifyUserForm
    ContactMissing -->|No| ClickNextItin(["Click Next To Create Itinerary Button"])

    %% Itinerary Builder Loop
    ClickNextItin --> DisplayCatalogue(["Display Catalogue Of Activities"])
    ConnB((B)) --> DisplayCatalogue

    DisplayCatalogue --> ChooseActivity(["Choose An Activity And A Date"])
    ChooseActivity --> DisplaySlots(["Display Slot Availability (Slots Remaining / Full)"])
    DisplaySlots --> EnterGuests(["Enter The Number Of Guests"])
    EnterGuests --> AddService(["Add Service To Itinerary"])
    AddService --> ViewItinerary(["View Current Itinerary"])
    ViewItinerary --> ItinAction{"Select Action"}

    ItinAction -->|Add Another Activity| ConnB
    ItinAction -->|Cancel| ConfirmLoseProgress{"Are You Sure? All Progress Will Be Lost"}
    ConfirmLoseProgress -->|No| ViewItinerary
    ConfirmLoseProgress -->|Yes| ConnD

    %% Review & Pricing
    ItinAction -->|Confirm Itinerary| ReviewDetails(["Review Details"])
    ReviewDetails --> DisplayBreakdown(["Display Itemized Price Breakdown & Total"])
    DisplayBreakdown --> IncludesHotel1{"Includes Hotel Booking?"}
    IncludesHotel1 -->|No| DisplayNoDownpayment(["Display 'No Downpayment (Pay On Arrival In Boracay)'"])
    IncludesHotel1 -->|Yes| DisplayHotelDeposit(["Display 50% Hotel Deposit Requirement & Instructions"])

    DisplayNoDownpayment --> ConfirmBooking{"Confirm?"}
    DisplayHotelDeposit --> ConfirmBooking
    ConfirmBooking -->|No| ReviewDetails
    ConfirmBooking -->|Yes| ClickSubmitBooking(["Click Submit Booking Request Button"])

    %% Final Validation & Submission
    ClickSubmitBooking --> ValidateRequired(["Validate The Required Fields"])
    ValidateRequired --> ReqFieldMissing{"Any Required Field Missing?"}
    ReqFieldMissing -->|Yes| ErrMissingField(["Display Error Message 'Missing Field'"])
    ErrMissingField --> FillMissingField(["Fill In Missing Field"])
    FillMissingField --> ValidateRequired

    ReqFieldMissing -->|No| SavePendingReq(["Save The Request As Pending"])
    SavePendingReq --> DisplaySummary(["Display Reservation Summary"])
    DisplaySummary --> SendAckEmail(["Send Acknowledgment Email (With 50% Hotel Deposit Info If Applicable)"])
    SendAckEmail --> IncludesHotel2{"Includes Hotel Booking?"}
    IncludesHotel2 -->|Yes| UploadProofOpt(["Upload Proof Of Payment (Image/PDF) [Optional]"])
    UploadProofOpt --> UpdateTableCreate(["Update Staff Bookings Table"])
    IncludesHotel2 -->|No| UpdateTableCreate

    UpdateTableCreate --> RequestPending(["Request Pending"])
    RequestPending --> ConnA
```

### R-5.3b Manage Booking | Owner and Staff Side

> **Redrawn and re-transcribed November 29, 2026.** The approved flow is the transcription in
> `../02-Diagrams/SRS/mermaid/R-5.3b-ManageBookingOwnerAndStaffSide.md`. The flow text and Mermaid below predate the redraw
> and are pending rewrite. The drawio re-export is pending. The PNG export was replaced
> November 29, 2026.

**Title:** Manage Booking | Owner and Staff
**Precondition:** Staff/Owner logged into their verified account.
**Postcondition:** The booking is Confirmed, updated, or cancelled, and the customer was notified.

**Source.** Redrawn by the group, transcribed November 19, 2026. The transcription is
`../02-Diagrams/SRS/mermaid/R-5.3b-ManageBookingOwnerAndStaffSide.md`. The diagram covers
reviewing and approving or rejecting pending requests, managing confirmed bookings with
payment-proof verification, and creating bookings on behalf of customers. Connector circles
A to F link the pages of the drawn set. The drawio and PNG re-exports are still pending.
The redrawn transcription carries no printed postcondition node. Confirm it with the team
before the PNG export. The postcondition line above is carried from the earlier canvas.

```mermaid
---
title: Activity Diagram | Manage Booking for Staff/Owner
---
flowchart TD
    %% Start & Pre-Condition
    Start(( ))
    PreCond["PRE-CONDITION: Staff/Owner logged into their verified account"]
    Start -.- PreCond

    Start --> SelectManage(["Select Manage Booking"])
    SelectManage --> M_Dash{" "}
    ConnC((C)) --> M_Dash

    M_Dash --> DisplayDash(["Display Booking Management Dashboard"])
    DisplayDash --> DisplayBadge(["Display 24-Hour Update Indicator / Badge"])
    DisplayBadge --> WhichSection{"Which Section Does The Staff/Owner Open?"}

    %% ==========================================
    %% SECTION 1: PENDING REQUESTS
    %% ==========================================
    WhichSection -->|Pending Requests| DisplayPending(["Display Pending Booking Requests"])
    DisplayPending --> SelectPending(["Select Pending Request"])
    SelectPending --> M_ReqDetails{" "}
    ConnE((E)) --> M_ReqDetails

    M_ReqDetails --> DisplayReqDetails(["Display Request Details"])
    DisplayReqDetails --> PendingAction{"Select Booking Request Action"}

    PendingAction -->|Back / View Only| ConnC

    %% Reject Request Sub-flow
    PendingAction -->|Reject Request| EnterRejectReason(["Enter Rejection Reason"])
    EnterRejectReason --> ConfirmReject{"Confirm Rejection?"}
    ConfirmReject -->|no| EnterRejectReason
    ConfirmReject -->|yes| UpdateRejected(["Update Status to Rejected"])
    UpdateRejected --> SendRejectNotice(["Send Rejection Notice to Customer"])
    SendRejectNotice --> ConnB((B))

    %% Approve Request Sub-flow
    PendingAction -->|Approve Request| RequestType{"Request Type?"}

    %% Approve Cancellation Request
    RequestType -->|Cancellation Request| ConfirmApproveCancel{"Confirm Approval?"}
    ConfirmApproveCancel -->|no| ConnE
    ConfirmApproveCancel -->|yes| CancelAndReleasePend(["Update Booking Status to Cancelled & Release Slot"])
    CancelAndReleasePend --> SendCancelConfEmail(["Send Cancellation Confirmation Email to Customer"])
    SendCancelConfEmail --> ConnB

    %% Approve New Booking or Change Request
    RequestType -->|Change Request| ConnF((F))
    RequestType -->|New Booking| M_SlotCheck{" "}
    ConnF --> M_SlotCheck

    M_SlotCheck --> IsSlotAvail{"Is The Requested Slot Available?"}
    IsSlotAvail -->|no| ErrSlotUnavailPend(["Display 'Slot Unavailable'"])
    ErrSlotUnavailPend --> ConnB

    IsSlotAvail -->|yes| ConfirmApproveBook{"Confirm Approval?"}
    ConfirmApproveBook -->|no| ConnE
    ConfirmApproveBook -->|yes| IsChangeReq{"Is Change Request?"}

    IsChangeReq -->|"no (New)"| ConfirmAndDeduct(["Update Status to Confirmed & Deduct Slot"])
    IsChangeReq -->|"yes (Change)"| AdjustSchedAndSlots(["Update Booking Schedule/Pax & Adjust Slots"])

    ConfirmAndDeduct --> M_ApproveEmail{" "}
    AdjustSchedAndSlots --> M_ApproveEmail
    M_ApproveEmail --> SendConfEmail(["Send Confirmation Email to Customer"])
    SendConfEmail --> ConnB

    %% ==========================================
    %% SECTION 2: CONFIRMED BOOKINGS
    %% ==========================================
    WhichSection -->|Confirmed Bookings| DisplayConfirmed(["Display Confirmed Bookings"])
    DisplayConfirmed --> SelectConfirmed(["Select Booking Record(s)"])
    SelectConfirmed --> M_ConfAction{" "}
    ConnA((A)) --> M_ConfAction

    M_ConfAction --> ConfirmedAction{"Select Confirmed Booking Action"}
    ConfirmedAction -->|Back / View Only| ConnC

    %% Edit Confirmed Booking
    ConfirmedAction -->|Edit Booking| ModifySchedGuests(["Modify Schedule or Guest Count"])
    ModifySchedGuests --> SaveEditBtn(["Click Save Changes Button"])
    SaveEditBtn --> NewSlotsAvail{"Are New Slots Available?"}
    NewSlotsAvail -->|no| ErrSlotUnavailConf(["Display 'Slot Unavailable'"])
    ErrSlotUnavailConf --> ConnB
    NewSlotsAvail -->|yes| Update
```

### R-5.3c Manage Booking | Batch Change and Advisory

> **RETIRED November 29, 2026.** The redrawn set contains no batch and advisory canvas. The
> nine requirements traced to it, FR-UP-01 to FR-UP-04, FR-CX-01 to FR-CX-04, and FR-DB-03,
> await the team's decision in `SRS.md` section 8.1. The previous canvas, transcription, and
> exports are archived in `../02-Diagrams/SRS/archive/`.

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

> **Redrawn and re-transcribed November 29, 2026.** The approved flow is the transcription in
> `../02-Diagrams/SRS/mermaid/R-5.4a-ManageInquiriesCustomerSide.md`. The flow text and Mermaid below predate the redraw
> and are pending rewrite. The drawio re-export is pending. The PNG export was replaced
> November 29, 2026.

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

> **Redrawn and re-transcribed November 29, 2026.** The approved flow is the transcription in
> `../02-Diagrams/SRS/mermaid/R-5.4b-ManageInquiriesOwnerAndStaffSide.md`. The flow text and Mermaid below predate the redraw
> and are pending rewrite. The drawio re-export is pending. The PNG export was replaced
> November 29, 2026.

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

> **Redrawn and re-transcribed November 29, 2026.** The approved flow is the transcription in
> `../02-Diagrams/SRS/mermaid/R-5.5a-ManageAccountCustomerSide.md`. The flow text and Mermaid below predate the redraw
> and are pending rewrite. The drawio re-export is pending. The PNG export was replaced
> November 29, 2026.

**Title:** Manage Account | Customer
**Precondition:** Customer is logged into their verified account.
**Postcondition:** The customer exits Manage Account after viewing or updating their details, or is signed out and returned to the homepage after account deletion.

**Source.** Redrawn by the group, transcribed November 19, 2026. The transcription is
`../02-Diagrams/SRS/mermaid/R-5.5a-ManageAccountCustomerSide.md`. The diagram covers viewing
personal account details, updating profile, email, and password with validation and email
verification, and deleting an account with active booking checks and log anonymization.
Connector circle A links the pages of the drawn set. The drawio and PNG re-exports are
still pending.

```mermaid
---
title: Activity Diagram | Manage Account for Customer
---
flowchart TD
    %% Start & Pre-Condition
    Start(( ))
    PreCond["PRE-CONDITION: Customer is logged into their verified account"]
    Start -.- PreCond

    Start --> OpenManage(["Open Manage Account"])
    OpenManage --> M1{" "}
    ConnA((A)) --> M1

    M1 --> DisplayDetails(["Display Personal Account Details"])
    DisplayDetails --> ChooseAction{"Choose An Action"}

    %% =========================
    %% BRANCH 1: BACK
    %% =========================
    ChooseAction -->|Back| ReturnPrev(["Return to Previous Page"])
    ReturnPrev --> End1(( ))

    %% =========================
    %% BRANCH 2: DELETE ACCOUNT
    %% =========================
    ChooseAction -->|Delete Account| ClickDelete(["Click Delete Account"])
    ClickDelete --> HasBookings{"Has Active or Confirmed Bookings?"}
    HasBookings -->|yes| ErrBookings(["Display Error Message 'Cannot Delete Account with Active/Confirmed Bookings'"])
    ErrBookings --> ConnA

    HasBookings -->|no| ConfirmDelete{"Delete this Account?"}
    ConfirmDelete -->|no| ConnA
    ConfirmDelete -->|yes| DeleteData(["Delete Personal Data"])
    DeleteData --> AnonymizeLogs(["Keep the logs and anonymize logs"])
    AnonymizeLogs --> DisplayDelMsg(["Display Account Deletion Message"])
    DisplayDelMsg --> LogoutUser(["Log out User"])
    LogoutUser --> ReturnHome(["Return to Homepage"])
    ReturnHome --> End2(( ))

    %% =========================
    %% BRANCH 3: UPDATE ACCOUNT DETAILS
    %% =========================
    ChooseAction -->|Update Account Details| M2{" "}
    M2 --> EditDetails(["Edit Account Details (Profile & Email)"])
    EditDetails --> ChangePass{"Change Password?"}

    ChangePass -->|yes| EnterNewPass(["Enter New Password"])
    EnterNewPass --> ConfirmNewPass(["Confirm New Password"])
    ConfirmNewPass --> ClickSave(["Click Save Changes Button"])
    ChangePass -->|no| ClickSave

    %% Profile & Email Validation
    ClickSave --> DetailsValid{"Are Profile & Email Details Valid?"}
    DetailsValid -->|no| ErrDetails(["Display Error Message"])
    ErrDetails --> M2

    %% Password Validation Loop
    DetailsValid -->|yes| PassEntered{"Was Password Entered?"}
    PassEntered -->|yes| MeetsRules{"Meets Password Rules?"}
    MeetsRules -->|no| ErrPassRules(["Display Password Rule Failed"])
    ErrPassRules --> EnterNewPass
    MeetsRules -->|yes| PassMatch{"Do Passwords Match?"}
    PassMatch -->|no| ErrPassMatch(["Display Error Message 'Passwords Do Not Match'"])
    ErrPassMatch --> EnterNewPass
    PassMatch -->|yes| M3{" "}
    PassEntered -->|no| M3

    %% Email Verification Loop
    M3 --> EmailChanged{"Was Email Changed?"}
    EmailChanged -->|yes| SendCode(["Send Verification Code to New Email"])
    SendCode --> M4{" "}
    M4 --> EnterVerifyCode(["Enter & Verify Code"])
    EnterVerifyCode --> CodeValid{"Code Correct & Unexpired?"}
    CodeValid -->|no| ErrCode(["Display Error Message 'Invalid/Expired Code'"])
    ErrCode --> M4
    CodeValid -->|yes| M5{" "}
    EmailChanged -->|no| M5

    %% Save & Post-Condition
    M5 --> SaveDetails(["Save Account Details"])
    SaveDetails --> DisplayUpdated(["Display Updated Account Details"])
    DisplayUpdated --> ContinueManaging{"Continue Managing Account?"}
    ContinueManaging -->|yes| ConnA
    ContinueManaging -->|no| End3(( ))

    PostCond["POST-CONDITION: The customer exits Manage Account after viewing or updating their details, or is signed out and returned to the homepage after account deletion."]
    End3 -.- PostCond
```

### R-5.5b Manage Account | Owner

> **Redrawn and re-transcribed November 29, 2026.** The approved flow is the transcription in
> `../02-Diagrams/SRS/mermaid/R-5.5b-ManageAccountOwner.md`. The flow text and Mermaid below predate the redraw
> and are pending rewrite. The drawio re-export is pending. The PNG export was replaced
> November 29, 2026.

**The split, November 29, 2026.** Manage Account now has three canvases: R-5.5a Customer,
R-5.5b Owner, and R-5.5c Staff. The earlier combined Owner and Staff canvas is archived.

### R-5.5c Manage Account | Staff

> **Redrawn and re-transcribed November 29, 2026.** The approved flow is the transcription in
> `../02-Diagrams/SRS/mermaid/R-5.5c-ManageAccountStaff.md`. The flow text and Mermaid below predate the redraw
> and are pending rewrite. The drawio re-export is pending. The PNG export was replaced
> November 29, 2026.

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

> **Redrawn and re-transcribed November 29, 2026.** The approved flow is the transcription in
> `../02-Diagrams/SRS/mermaid/R-5.6-ManageLogsOwner.md`. The flow text and Mermaid below predate the redraw
> and are pending rewrite. The drawio re-export is pending. The PNG export was replaced
> November 29, 2026.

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
