# Group Blueprint and Naming Guide for System Sequence Diagrams (SDD Section 2b, D2.3)

**Purpose of this document.** Share this file in the group chat and paste it at the start of any AI session as our single source of truth for **Figure D2.3 (System Sequence Diagrams)**. It aligns every group member on the exact actor names, operation signatures, parameter types, return values, and UML combined fragment guards (`alt`, `opt`, `loop`, `break`) so all diagrams stay consistent across the team. All ERD and database schema details have been excluded so we can focus strictly on black-box SSDs first.

## 1. Standing Deliverable Rules and Domain Guard Rails

### 1.1 Mandatory Rules for Every Diagram and Narrative

1. **System as a Black Box.** An SSD models only the external boundary of the software. Show interactions exclusively between external actors (`:Customer`, `:Owner`, `:Staff`), `:System`, and external services (`:API`). Never show internal classes, controllers, UI screens, database tables, or internal helper methods.
2. **Traceability Only.** Never invent features, actors, or client statements. Every message, branch, and narrative claim must trace to the updated Use Case hierarchy (Section 2), the Requirements Catalog (Section 3), or the approved R-5 activity diagrams.
3. **Anonymization Rule.** Always refer to the business as **Client A**. Never write the real business name anywhere.
4. **Prose Style Rule.** Never use em dashes and never use semicolons anywhere in deliverable prose, diagram notes, or figure narratives. Use commas, colons, and periods instead.
5. **Simple Domain Naming (No DTOs).** Use plain domain types, primitive types (`String`, `Int`, `Decimal`, `Boolean`, `Date`), or explicit field lists in message parameters and return values. Never use technical suffixes like `DTO`.

### 1.2 Project Overview and Critical Domain Rules

* **Client and Course Context:** **Client A**, a family-run travel and tours agency in Boracay, Philippines (UST, 3-IT3, Software Engineering 1, Group 4).
* **Target Deliverable:** Software Design Description (SDD), **Section 2b (Decomposition Description)**, **Figure D2.3 (System Sequence Diagrams)**, organized in one draw.io file named `SDD1 Grp4 - 3-IT3` with a separate page per diagram.
* **No Online Card Processing (`FR-PY-05`, `NFR-PRIV-02`):** The system does not process credit or debit cards, store card numbers or CVVs, or collect online deposits for activities. Guests pay via accepted external channels (such as bank transfer, e-wallet, or cash on arrival) and upload an image or PDF proof of payment (`FR-PY-02`) for verification (`FR-PY-04`). Hotel bookings may record a 50 percent deposit as a payment status only (`FR-PY-05`).
* **Bookings Start as Pending (`R-5.3a`, `R-5.3b`):** When a customer submits a booking request, it stays in `Pending` status until an Owner or Staff member reviews and approves or rejects it.
* **Coast Guard Water-Activity Advisories (`FR-CX-01` to `FR-CX-04`):** Severe weather advisories suspend water activities on specific dates. Staff select affected water activities and date ranges so the system highlights affected bookings, sends bulk notifications, tracks refund status labels (`PendingReview`, `Approved`, `Processing`, `Completed`), and preserves unaffected package components (airport transfers, hotel nights, and land activities).
* **Asynchronous Email Dispatch (`NFR-REL-03`):** External notifications and one-time passcodes (OTPs) are dispatched asynchronously via `:API`. An email send failure must never block a user transaction, and the system records failures for retry and visibility.

### 1.3 Excluded and Deferred Scope (Never Include)

* **Excluded `S5.1`:** Do not frame automated inquiry acknowledgments as a reply-speed fix. `FR-IQ-01` is strictly a receipt acknowledgment stating when a reply can be expected.
* **Excluded `S4.2`:** Do not frame any feature or narrative as reducing app switching.
* **Excluded `S13.2`:** Do not model automated refund math (total paid minus refund due). Guests pay externally or on arrival, so the system only tracks `RefundStatus` labels (`FR-CX-02`).
* **Deferred `S9.5`:** Do not include interactive cancellation messages with preset guest reply buttons that auto-log selections.

## 2. Authoritative Actors, Sub-Use Cases, and Discrepancy Resolutions

### 2.1 Three-Actor, Two-Boundary Black-Box Model

* **Initiating External Actors (Left Lifeline):** `:Customer`, `:Owner`, `:Staff`
* **System Black Box (Center Lifeline):** `:System`
* **External Email and OTP Service (Right Lifeline, included only when emails or OTPs are sent):** `:API`

### 2.2 Reconciled Sub-Use Case and R-5 Flow Catalog

| Main Function | Actor | Authoritative Sub-Use Cases and R-5 Flow Scope | Source Trace |
| :--- | :--- | :--- | :--- |
| **1. Authenticate Access** | `:Customer` | Register Account with email OTP verification, Log in to Account with 3-attempt cooldown and 2FA OTP loop, Forgot Password with OTP and password-rule validation | `R-5.1a`, `UC-01` |
| **1. Authenticate Access** | `:Owner`, `:Staff` | Log in to Account with failed-attempt logging, 3-attempt cooldown, conditional first-login email verification, and 2FA OTP loop, Forgot Password with OTP reset | `R-5.1b`, `UC-01` |
| **2. Manage Services** | `:Customer` | View Services catalog, filter by category, budget, duration, and age suitability, inspect service details, and check live read-only slot and pax availability | `R-5.2a`, `UC-02` |
| **2. Manage Services** | `:Owner`, `:Staff` | View, search, and filter Services, perform slot lookup with pax warning, and toggle slot capacity (`Full` or `Available`) | `R-5.2b`, `UC-02`, `UC-10` |
| **2. Manage Services** | `:Owner` | Add Service, Update Service, and Remove or Archive Service (enforced as Owner-only in `R-5.2b`) | `R-5.2b`, `UC-10` |
| **3. Manage Booking** | `:Customer` | Validate profile contact details, build multi-item itinerary (activities and hotel rooms), review itemized price and payment methods, submit `Pending` request, view/edit/cancel pending requests, upload proof of payment, and view or request reschedule/cancellation on `Confirmed` bookings | `R-5.3a`, `UC-03` to `UC-05` |
| **3. Manage Booking** | `:Owner`, `:Staff` | View dashboard with 24-hour update indicators, incomplete-field highlights, and standby sorting, search/sort bookings, approve/reject/suggest alternate slots for pending requests, create bookings on behalf of customers, edit/cancel confirmed bookings, mark bookings `Done`, and verify hotel deposit proof (`:Owner` only in `R-5.3b`) | `R-5.3b`, `UC-06` to `UC-08` |
| **3. Manage Booking** | `:Owner`, `:Staff` | Batch-select bookings for status or date updates with single-click `:API` notifications, process weather-cancelled dates and Coast Guard water-activity advisories, preserve non-water package components, track refund status labels, resolve affected bookings, and view grouped advisory dashboard counts (`R-5.3c` scope) | `R-5.3c`, `FR-UP`, `FR-CX` |
| **4. Manage Inquiries** | `:Customer` | Browse FAQ entries, submit inquiry with `:API` receipt acknowledgment and staff/owner alert, and submit post-trip review with rating, photo, and experience date | `R-5.4a`, `UC-09` |
| **4. Manage Inquiries** | `:Owner`, `:Staff` | View inquiries list and details (auto-marking as read), assign staff member, save and email response with retry handling, close inquiry, and delete inquiry (`:Owner` only in `R-5.4b`) | `R-5.4b`, `UC-09` |
| **5. Manage Account** | `:Customer` | View personal account, update profile, password, and email (with verification OTP), and delete account after active-booking check with audit log anonymization | `R-5.5a` |
| **5. Manage Account** | `:Owner` | View/update personal account (with current-password check, session invalidation, and security email on password change), view user accounts, register staff account, update staff details, and delete staff account after active-assignment check | `R-5.5b` |
| **5. Manage Account** | `:Staff` | View personal account and update non-role profile fields, email (with uniqueness check and OTP verification), and password (with current-password check and session invalidation) | `R-5.5c` |
| **6. Manage Logs** | `:Owner` | View staff audit logs list, inspect full log entry details, and download exported log file | `R-5.6` |

### 2.3 Artifact Discrepancy Resolutions (Follow Across All Diagrams)

| Discrepancy Area | Conflict Between Docs | Authoritative Rule for All Group SSDs |
| :--- | :--- | :--- |
| **Service Catalog CRUD Permissions** | The old sub-use case table listed Add, Update, and Remove Service under both Owner and Staff, whereas `R-5.2b` explicitly blocks Staff with `"Access restricted to Owner"`. | Allow both `:Owner` and `:Staff` to view, search, filter, inspect slots, and toggle slot capacity (`toggleSlotCapacity`), while restricting `createService`, `updateService`, and `removeOrArchiveService` to `:Owner`. |
| **Staff Personal Account Separation** | Older pairing notes mentioned only `R-5.5a` and `R-5.5b`, omitting `R-5.5c`. | Use `R-5.5b` for `:Owner` personal and Staff account management, and use `R-5.5c` for `:Staff` personal account edits with role locking, email OTP, and current-password checks. |
| **Hotel Deposit Proof Verification** | `FR-PY-02` allows customers to upload proof of payment, while `R-5.3b` restricts `Verify payment` to `:Owner`. | Model `uploadPaymentProof` for `:Customer` (`R-5.3a`) and enforce the `:Owner`-only guard on `verifyHotelDepositProof` (`R-5.3b`). |
| **Missing `R-5.3c` Activity Diagram** | Requirements `FR-UP-01` to `FR-UP-04`, `FR-CX-01` to `FR-CX-04`, and `FR-DB-03` map to `R-5.3c`, which was missing from the combined SRS diagram file. | Follow Section 5.3 (`R-5.3c`) in this blueprint so every team member models batch updates and Coast Guard advisories identically. |
| **Extended Lifecycle Flows** | Some diagrams include extra steps omitted from the summary table (inquiry assignment/closure, booking `Done` status, slot suggestions, conditional first-login OTP, and post-trip reviews). | Include all of them using the exact signatures in Section 5 (`assignInquiryStaff`, `closeInquiry`, `suggestAlternativeSlot`, `markBookingDone`, `verifyFirstLoginOtp`, and `submitPostTripReview`). |

## 3. Complete Requirements Catalog for SDD Narrative Citations

Every SSD narrative must cite the exact Functional Requirements (`FR-xx-xx`), Non-Functional Requirements (`NFR-xx-xx`), and legacy Use Case IDs (`UC-01` to `UC-10`) satisfied by the diagram:

* **Access Control (`AC`) and Security (`UC-01`):**
  * `FR-AC-01` (Must): Credential login via email or username and password, showing an error and password recovery option on invalid credentials (`R-5.1a`, `R-5.1b`).
  * `FR-AC-02` (Should): Forgot-password recovery using a single-use expiring OTP sent by email (`R-5.1a`, `R-5.1b`, `NFR-SEC-04`).
  * `FR-AC-03` (Must): Strict role enforcement across `Customer`, `Owner`, and `Staff` on every action (`R-5.1a` to `R-5.6`).
  * `FR-AC-04` (Must): Restrict payment records, guest contact details, and proof-of-payment files to Owner and Staff, while Customers view only their own records (`R-5.1a`, `R-5.3a`, `R-5.5a`).
  * Team Additions (`R-5.1a`, `R-5.1b`): 2FA OTP login verification with resend and cooldown loop, 3-attempt login lockout with failed-attempt logging on Owner/Staff, registration email verification (`R-5.1a`), and conditional first-login verification (`R-5.1b`).
* **Service Catalog and Availability (`SC`) (`UC-02`, `UC-10`):**
  * `FR-SC-01` (Should): Service catalog across `AirportTransfer`, `WaterSports`, `LandActivities`, and `HotelAccommodation` with name, description, inclusions, duration, price, and images (`R-5.2a`, `R-5.2b`).
  * `FR-SC-02` (Could): Filter catalog by budget range, duration, and age suitability (`R-5.2a`).
  * `FR-SC-03` (Should): Guided ordered booking steps with progress indicator (`R-5.3a`).
  * `FR-SC-04` (Should): Read-only slot availability badges showing full, slots remaining, or available (`R-5.2a`, `R-5.3a`).
  * `FR-SC-05` (Should): Owner/Staff slot lookup by activity, date, time, and pax size with insufficient-capacity warning (`R-5.2b`).
  * `FR-SC-06` (Should): Owner/Staff manual slot capacity toggle marking a slot full on the customer catalog (`R-5.2a`, `R-5.2b`).
  * `FR-SC-07` (Should): Automatic availability derivation from confirmed bookings (`R-5.2a`, `R-5.2b`).
  * `FR-IQ-04` (Should): Mobile-friendly catalog display (`R-5.2a`).
* **Booking Intake and Records (`BK`) (`UC-03`, `UC-04`, `UC-06`):**
  * `FR-BK-01` (Must): Complete customer booking intake form collecting service, date, pax, name, email, and contact number before submission (`R-5.3a`).
  * `FR-BK-02` (Must): Mandatory price and accepted payment methods preview before submission (`R-5.3a`).
  * `FR-BK-03` (Must): Single authoritative booking record (`R-5.3a`).
  * `FR-BK-04` (Must): Staff search and sort by guest name, date, and pax (`R-5.3b`).
  * `FR-BK-05` (Should): Required-field validation blocking incomplete booking saves (`R-5.3a`, `R-5.3b`).
  * `FR-BK-06` (Should): Highlight incomplete fields (such as missing hotel name or pax count) in staff view (`R-5.3b`).
  * `FR-BK-07` (Must): Standby/incomplete dashboard tab sorted by days waiting, oldest first (`R-5.3b`).
  * `FR-BK-08` (Should): 24-hour update highlight indicator on recently modified bookings (`R-5.3b`).
  * `FR-BK-09` (Must): Staff booking creation on behalf of a customer using the same validation (`R-5.3b`).
* **Schedule Updates and Notifications (`UP`) (`UC-03`, `UC-04`, `UC-07`, `UC-08`):**
  * `FR-UP-01` (Must): Multi-select checkbox batch status or date updates (`R-5.3c`).
  * `FR-UP-02` (Must): Single batch guest notification for selected bookings (`R-5.3c`).
  * `FR-UP-03` (Should): Weather-cancelled date lookup and itinerary-change emails (`R-5.3c`).
  * `FR-UP-04` (Must): Single-click Coast Guard advisory broadcast (`R-5.3c`).
  * `FR-UP-05` (Should): 1-business-day supplier follow-up reminder (`UC-07`).
  * `FR-UP-06` (Should): Reservation summary email (`R-5.3a`).
  * `FR-UP-07` (Should): Automatic staff dashboard updates on customer submission, reschedule, or cancellation (`R-5.3a`).
  * `FR-UP-08` (Should): Pending-review acknowledgment email with estimated confirmation window (`R-5.3a`).
  * `FR-UP-09` (Must): Approval or rejection outcome email with next steps (`R-5.3b`).
* **Cancellation, Advisory (`CX`), and Dashboards (`DB`) (`UC-04`, `UC-08`):**
  * `FR-CX-01` (Must): Select affected water activities and date ranges to highlight affected bookings at top of list (`R-5.3c`).
  * `FR-CX-02` (Must): Track refund status labels (`PendingReview`, `Approved`, `Processing`, `Completed`) (`R-5.3c`).
  * `FR-CX-03` (Must): Preserve non-water package components (transfers, hotel nights, land activities) during water advisories (`R-5.3c`).
  * `FR-CX-04` (Should): Require advisory-affected `Confirmed` bookings to resolve to `Rescheduled`, `Refunded`, or `Cancelled` (`R-5.3c`).
  * `FR-DB-01` (Must): Owner dashboard showing booking confirmation statuses and pending follow-ups (`UC-04`).
  * `FR-DB-02` (Should): Color-coded pending supplier confirmation duration badge (`UC-04`).
  * `FR-DB-03` (Should): Grouped Owner advisory view with counts of rescheduled, refunded, and unresolved bookings (`R-5.3c`).
* **Payments and Refunds (`PY`) (`UC-05`):**
  * `FR-PY-01` (Must): Pre-confirmation itemized payment summary (`R-5.3a`).
  * `FR-PY-02` (Should): Customer proof-of-payment upload form (`R-5.3a`).
  * `FR-PY-03` (Should): Confirmation email stating payment methods and proof submission instructions (`R-5.3a`).
  * `FR-PY-04` (Should): Proof-of-payment verification recording verifier and timestamp (`R-5.3b`).
  * `FR-PY-05` (Must): No card processing, card data storage, or activity deposits, while allowing 50 percent hotel deposit status tracking (`R-5.3a`).
* **Inquiries (`IQ`) and Non-Functional Audit/Reliability (`NFR`):**
  * `FR-IQ-01` (Should): Automatic inquiry receipt email stating expected reply window (`R-5.4a`).
  * `FR-IQ-02` (Could): Self-service FAQ section (`R-5.4a`).
  * `FR-IQ-03` (Could): Post-trip review submission with rating, photo, and experience date (`R-5.4a`).
  * `NFR-REL-03`: Non-blocking asynchronous `:API` email dispatch with failure logging and retries.
  * `NFR-PRIV-02`: Zero credit/debit card or CVV storage.
  * `NFR-AUDIT-01` & `NFR-AUDIT-02`: Audit logging of actor and timestamp for all booking status changes and payment verifications (`R-5.6`).
  * `NFR-SEC-04`: Single-use expiring OTP tokens.

## 4. UML SSD Notation Rules and Standard Parameter Dictionary

### 4.1 UML 2.0 SSD Structural Rules

* **Vertical and Horizontal Axes:** Time flows downward. Place the initiating actor (`:Customer`, `:Owner`, or `:Staff`) on the far left, `:System` in the center, and `:API` on the far right (only when emails or OTPs are dispatched).
* **Instance Naming:** Always use general instance notation with a leading colon and underline in draw.io (`:Customer`, `:Owner`, `:Staff`, `:System`, `:API`). Never use section prefixes such as `3ITE:Customer`.
* **Message Syntax and Arrow Types:**
  * Format synchronous calls as `[returnFields =] operationName(param1: Type, param2: Type)` using plain domain types or comma-separated return fields (never `DTO`).
  * **Synchronous Call (`->>` in Mermaid):** Solid line with filled triangle arrowhead.
  * **Return / Reply (`-->>` in Mermaid):** Dashed line with open stick arrowhead returning the result fields or status message.
  * **Asynchronous Call (`-)` in Mermaid):** Solid line with open arrowhead for `:System -) :API` notifications (`NFR-REL-03`).
  * **Activation Bars:** Show focus-of-control rectangles (`activate` / `deactivate` or `+` / `-`) over `:System` and `:API`.
* **Combined Fragments (Interaction Frames):**
  * `sd <Scenario Name>`: Outer frame wrapping the diagram.
  * `alt`: Mutually exclusive branches separated by a dashed line with `[guard]` and `[else]`.
  * `opt`: Optional interaction block with `[guard]`.
  * `loop`: Repeated interaction block with iteration `[guard]`.
  * `ref`: Reference frame pointing to another SSD (such as `ref Authenticate Access - Log in to Account`) instead of redrawing login steps.
  * `break`: Early exit from a loop or scenario (such as account lockout after 3 failed login attempts).

### 4.2 Canonical Enumerations and Standard SSD Parameter Dictionary

Use these exact parameter names, enum values, and data types across all group diagrams:

* **Enumerations:**
  * `UserRole`: `Customer`, `Owner`, `Staff`
  * `AccountStatus`: `Active`, `Deactivated`, `Deleted`
  * `ServiceCategory`: `AirportTransfer`, `WaterSports`, `LandActivities`, `HotelAccommodation`
  * `BookingStatus`: `Pending`, `AwaitingDeposit`, `Confirmed`, `Rescheduled`, `Refunded`, `Cancelled`, `Rejected`, `Done`
  * `DepositStatus`: `NotRequired`, `AwaitingDeposit`, `ProofSubmitted`, `Verified`, `Invalid`
  * `PaymentStatus`: `Unpaid`, `AwaitingDeposit`, `DepositVerified`, `DepositInvalid`, `PaidOnArrival`
  * `RefundStatus`: `NotApplicable`, `PendingReview`, `Approved`, `Processing`, `Completed`
  * `ChangeRequestType`: `Reschedule`, `Cancel`
  * `OtpPurpose`: `RegistrationVerify`, `FirstLoginVerify`, `LoginTwoFactor`, `PasswordReset`, `EmailChangeVerify`

* **Standard SSD Parameter and Variable Dictionary:**

| Parameter / Variable Name | Data Type | Domain Validation Rule |
| :--- | :--- | :--- |
| `userId` / `customerId` / `staffUserId` / `ownerUserId` | `String` | Unique actor identifier (`customerId` may be null on walk-in bookings) |
| `actorRole` | `UserRole` | `Customer`, `Owner`, or `Staff` (`FR-AC-03`) |
| `fullName` / `guestFullName` | `String` | Non-empty full name |
| `email` / `guestEmail` / `senderEmail` | `String` | Valid email address format |
| `contactNumber` / `guestContactNumber` | `String` | Non-empty phone number |
| `password` / `currentPassword` / `newPassword` | `String` | Meets system password rules and matches confirmation |
| `otpCode` | `String` | 6-digit single-use expiring passcode (`NFR-SEC-04`) |
| `otpPurpose` | `OtpPurpose` | `RegistrationVerify`, `FirstLoginVerify`, `LoginTwoFactor`, `PasswordReset`, `EmailChangeVerify` |
| `serviceId` | `String` | Unique service identifier |
| `category` | `ServiceCategory` | `AirportTransfer`, `WaterSports`, `LandActivities`, `HotelAccommodation` |
| `slotDate` / `scheduledDate` | `Date` | ISO date `YYYY-MM-DD` |
| `slotTime` / `scheduledTime` | `String` | `HH:mm` slot window or `null` for overnight hotel stays |
| `paxCount` / `totalPaxCount` | `Int` | Integer at least 1, validated against remaining slot capacity |
| `isManuallyFull` | `Boolean` | Staff/Owner slot full override toggle (`FR-SC-06`) |
| `bookingId` | `String` | Unique booking identifier |
| `bookingReference` | `String` | Human-readable booking reference code (for example, `BK-2026-0014`) |
| `hotelName` / `hotelAddress` | `String` | Guest hotel details, highlighted when missing (`FR-BK-06`) |
| `roomTypeName` / `roomQuantity` / `guestsPerRoom` | `String` / `Int` | Required when `category == "HotelAccommodation"` (`R-5.3a`) |
| `bookingStatus` | `BookingStatus` | `Pending`, `AwaitingDeposit`, `Confirmed`, `Rescheduled`, `Refunded`, `Cancelled`, `Rejected`, `Done` |
| `depositStatus` | `DepositStatus` | `NotRequired`, `AwaitingDeposit`, `ProofSubmitted`, `Verified`, `Invalid` |
| `paymentStatus` | `PaymentStatus` | `Unpaid`, `AwaitingDeposit`, `DepositVerified`, `DepositInvalid`, `PaidOnArrival` |
| `refundStatus` | `RefundStatus` | `NotApplicable`, `PendingReview`, `Approved`, `Processing`, `Completed` (`FR-CX-02`) |
| `changeRequestId` | `String` | Identifier for a pending reschedule or cancellation request on a confirmed booking |
| `suggestedDate` / `suggestedTime` | `Date` / `String` | Alternative slot proposed by Staff/Owner (`R-5.3b`) |
| `paymentVerificationId` | `String` | Identifier for a payment proof verification record |
| `inquiryId` | `String` | Unique inquiry identifier |
| `auditLogId` | `String` | Unique audit log entry identifier |

## 5. Master SSD Operation Catalog (All 6 Functions)

Use these exact operation signatures, return fields, and combined fragment guard conditions when drawing every diagram.

### 5.1 Function 1: Authenticate Access (`R-5.1a` Customer and `R-5.1b` Owner/Staff)

| SSD Scenario and R-5 Branch | Participants | `:System` and `:API` Signatures | Return Fields | Combined Fragment Guards and Loops |
| :--- | :--- | :--- | :--- | :--- |
| **Customer Registration and Email Verification** (`R-5.1a`) | `:Customer`, `:System`, `:API` | `registerCustomerAccount(fullName: String, email: String, contactNumber: String, password: String, confirmPassword: String)` / `:System -) :API: sendVerificationOtp(targetEmail: String, otpCode: String, purpose: OtpPurpose)` / `verifyRegistrationOtp(email: String, otpCode: String)` | `challengeId, expiresAt` / `isAccountCreated, statusMessage` | `alt [isPasswordValid and isEmailAvailable]` / `loop [not isOtpVerified and otpAttempts < maxOtpAttempts]` / `opt [resendRequested and cooldownSeconds == 0]` |
| **Customer Login, Lockout, and 2FA OTP Loop** (`R-5.1a`) | `:Customer`, `:System`, `:API` | `authenticateUser(identifier: String, password: String)` / `:System -) :API: sendTwoFactorOtp(targetEmail: String, otpCode: String, purpose: OtpPurpose)` / `resendTwoFactorOtp(challengeId: String)` / `verifyTwoFactorOtp(challengeId: String, otpCode: String)` | `challengeId, maskedEmail` / `userId, actorRole, sessionToken` | `loop [not isAuthenticated and failedLoginAttempts < 3]` / `break [failedLoginAttempts >= 3]` (returns `lockoutUntil`) / `loop [not isTwoFactorVerified]` / `opt [resendRequested and cooldownSeconds == 0]` |
| **Owner and Staff Login, Failed-Attempt Logging, and First-Login Verification** (`R-5.1b`) | `:Owner` or `:Staff`, `:System`, `:API` | `authenticateStaffOrOwner(identifier: String, password: String)` / `:System -) :API: sendVerificationOtp(targetEmail: String, otpCode: String, purpose: OtpPurpose)` / `verifyFirstLoginOtp(challengeId: String, otpCode: String)` / `:System -) :API: sendTwoFactorOtp(targetEmail: String, otpCode: String, purpose: OtpPurpose)` / `verifyTwoFactorOtp(challengeId: String, otpCode: String)` | `challengeId, requiresFirstLoginVerify` / `userId, actorRole, sessionToken` | `alt [areCredentialsValid]` / `[else]` (records failed login in audit log and increments `failedLoginAttempts`) / `break [failedLoginAttempts >= 3]` / `opt [not isFirstLoginVerified]` |
| **Forgot Password Recovery** (`R-5.1a`, `R-5.1b`) | `:Customer`, `:Owner`, or `:Staff`, `:System`, `:API` | `requestPasswordResetOtp(email: String)` / `:System -) :API: sendPasswordResetOtp(targetEmail: String, otpCode: String, purpose: OtpPurpose)` / `verifyPasswordResetOtp(email: String, otpCode: String)` / `resetAccountPassword(resetToken: String, newPassword: String, confirmPassword: String)` | `challengeId, expiresAt` / `resetToken` / `isPasswordReset, statusMessage` | `alt [isEmailRegistered]` / `loop [not isResetOtpValid]` / `loop [not isNewPasswordValid or newPassword != confirmPassword]` |

### 5.2 Function 2: Manage Services (`R-5.2a` Customer and `R-5.2b` Owner/Staff)

| SSD Scenario and R-5 Branch | Participants | `:System` Signatures | Return Fields | Combined Fragment Guards and Loops |
| :--- | :--- | :--- | :--- | :--- |
| **Customer Catalog Browsing and Multi-Criteria Filtering** (`R-5.2a`, `FR-SC-01`, `FR-SC-02`) | `:Customer`, `:System` | `getServiceCatalog()` / `filterServiceCatalog(category: ServiceCategory, minBudget: Decimal, maxBudget: Decimal, maxDurationMinutes: Int, ageSuitability: String)` | `serviceList` / `filteredServiceList` | `alt [serviceList.isEmpty()]` / `opt [applyCatalogFilter]` (`alt [filteredServiceList.isEmpty()]` resets filter) |
| **Customer Service Details and Slot/Pax Availability Check** (`R-5.2a`, `FR-SC-04`, `FR-SC-07`) | `:Customer`, `:System` | `getServiceDetails(serviceId: String)` / `checkServiceSlotAvailability(serviceId: String, slotDate: Date, slotTime: String, requestedPax: Int)` | `serviceName, category, description, inclusions, durationMinutes, basePrice, imageUrls, slotBadges` / `remainingSlots, isFull, hasSufficientCapacity` | `loop [not isSlotSelectionValid]` (`alt [isFull or remainingSlots == 0]` / `[remainingSlots < requestedPax]` / `[else]` allows proceeding to booking) |
| **Owner and Staff Search, Category Filter, and Capacity Toggle** (`R-5.2b`, `FR-SC-05`, `FR-SC-06`) | `:Owner` or `:Staff`, `:System` | `getManageableServices()` / `searchServices(keyword: String)` / `filterServicesByCategory(category: ServiceCategory)` / `lookupSlotCapacity(serviceId: String, slotDate: Date, slotTime: String, requestedPax: Int)` / `toggleSlotCapacity(serviceId: String, slotDate: Date, slotTime: String, isManuallyFull: Boolean)` | `serviceList` / `matchingServiceList` / `remainingSlots, isFull, capacityWarning` / `slotDate, slotTime, isManuallyFull` | `alt [searchOrFilterMode == "Search"]` / `[searchOrFilterMode == "Filter"]` / `opt [toggleCapacityRequested]` |
| **Owner-Only Service Add, Update, and Remove/Archive** (`R-5.2b`, `FR-AC-03`) | `:Owner`, `:System` | `createService(serviceName: String, category: ServiceCategory, description: String, inclusions: String, durationMinutes: Int, basePrice: Decimal, maxCapacityPerSlot: Int, ageSuitability: String, assignedProvider: String, imageUrls: List<String>)` / `updateService(serviceId: String, serviceDetails: ServiceRecord)` / `removeOrArchiveService(serviceId: String, archiveIfActiveBookingsExist: Boolean)` | `serviceId, serviceName` / `isUpdated, statusMessage` / `removalOutcome, statusMessage` | `alt [actorRole != "Owner"]` (rejects access) / `alt [hasActiveBookings and not archiveIfActiveBookingsExist]` (returns error) / `[hasActiveBookings and archiveIfActiveBookingsExist]` (archives service) / `[not hasActiveBookings]` (deletes service) |

### 5.3 Function 3: Manage Booking (`R-5.3a` Customer, `R-5.3b` Owner/Staff, and `R-5.3c` Batch/Advisory)

| SSD Scenario and R-5 Branch | Participants | `:System` and `:API` Signatures | Return Fields | Combined Fragment Guards and Loops |
| :--- | :--- | :--- | :--- | :--- |
| **Profile Contact Check and Iterative Itinerary Builder** (`R-5.3a`, `FR-SC-03`, `FR-BK-01`) | `:Customer`, `:System` | `getCustomerBookingDashboard(customerId: String)` / `validateOrUpdateBookingContact(customerId: String, guestFullName: String, guestEmail: String, guestContactNumber: String)` / `addBookingItineraryItem(draftSessionId: String, serviceId: String, scheduledDate: Date, scheduledTime: String, paxCount: Int, roomTypeName: String, roomQuantity: Int, guestsPerRoom: Int)` | `pendingBookings, confirmedBookings` / `isContactComplete, guestContact` / `draftSessionId, itineraryItems, runningTotal` | `loop [hasMissingContactDetails]` / `loop [itineraryAction == "AddAnotherItem"]` / `opt [itineraryAction == "Cancel" and confirmDiscard]` |
| **Price/Payment Summary Gate and Pending Booking Submission** (`R-5.3a`, `FR-BK-02`, `FR-PY-01`, `FR-UP-06` to `FR-UP-08`) | `:Customer`, `:System`, `:API` | `previewBookingSummaryAndPaymentTerms(draftSessionId: String)` / `submitBookingRequest(draftSessionId: String, hasReviewedPaymentTerms: Boolean)` / `:System -) :API: sendBookingRequestAcknowledgment(guestEmail: String, bookingReference: String, estimatedReviewWindow: String, paymentMethodsSummary: String)` | `itemizedPrices, totalAmount, depositAmount, acceptedPaymentMethods` / `bookingId, bookingReference, bookingStatus` | `alt [hasReviewedPaymentTerms and areRequiredFieldsComplete]` (creates `Booking` in `Pending` status, updates staff dashboard view per `FR-UP-07`, and dispatches `:API` acknowledgment) |
| **Customer Pending Request Edit, Cancel, and Proof Upload** (`R-5.3a`, `FR-PY-02`) | `:Customer`, `:System` | `updatePendingBookingRequest(bookingId: String, updatedItems: List<ItineraryItem>, totalPaxCount: Int)` / `cancelPendingBookingRequest(bookingId: String, cancellationReason: String)` / `uploadPaymentProof(bookingId: String, paymentChannel: String, proofFileUrl: String)` | `bookingId, bookingStatus, totalAmount` / `bookingId, bookingStatus` / `paymentVerificationId, depositStatus` | `alt [bookingStatus == "Pending"]` (updates staff table automatically per `FR-UP-07`) / `opt [uploadProofRequested]` (stores `proofFileUrl` without card/CVV data per `FR-PY-02` and `FR-PY-05`) |
| **Customer Confirmed Booking Change Request** (`R-5.3a`) | `:Customer`, `:System`, `:API` | `submitBookingChangeRequest(bookingId: String, requestType: ChangeRequestType, requestedStartDate: Date, requestedTime: String, requestedPaxCount: Int, requestedServiceId: String, reasonText: String)` / `:System -) :API: sendStaffChangeRequestAlert(bookingReference: String, requestType: ChangeRequestType)` | `changeRequestId, requestStatus` | `alt [bookingStatus == "Confirmed" and confirmRequest]` (saves change request as `Pending` and alerts staff) |
| **Staff/Owner Dashboard Retrieval, Search/Sort, and Standby Tab** (`R-5.3b`, `FR-BK-04` to `FR-BK-08`, `FR-DB-01`, `FR-DB-02`) | `:Owner` or `:Staff`, `:System` | `getStaffBookingDashboard(searchQuery: String, sortBy: String, filterTab: String)` | `bookingList, incompleteFieldFlags, recent24HourFlags, supplierFollowUpBadges` | `opt [filterTab == "StandbyOrIncomplete"]` (orders by oldest waiting first per `FR-BK-07`) |
| **Pending Request Review: Approve, Reject, or Suggest Slot** (`R-5.3b`, `FR-UP-09`) | `:Owner` or `:Staff`, `:System`, `:API` | `approveBookingRequest(bookingId: String, changeRequestId: String)` / `rejectBookingRequest(bookingId: String, changeRequestId: String, rejectionReason: String)` / `suggestAlternativeSlot(bookingId: String, changeRequestId: String, suggestedDate: Date, suggestedTime: String, notes: String)` / `:System -) :API: sendBookingDecisionEmail(guestEmail: String, bookingReference: String, decisionStatus: String, nextStepsDetails: String)` | `bookingId, bookingStatus, depositStatus` / `bookingId, bookingStatus` / `changeRequestId, suggestedDate, suggestedTime` | `alt [reviewAction == "SuggestSlot"]` (keeps `Pending`) / `[reviewAction == "Reject" and confirmRejection]` (sets `Rejected` + `:API` email) / `[reviewAction == "Approve"]` (`alt [depositRequired]` sets `AwaitingDeposit`, `[else]` sets `Confirmed`, sends `:API` outcome) |
| **Confirmed Booking Edit, Cancel, Completion, and Owner-Only Deposit Verification** (`R-5.3b`, `FR-PY-04`) | `:Owner` or `:Staff`, `:System`, `:API` | `updateConfirmedBooking(bookingId: String, updatedItems: List<ItineraryItem>, totalPaxCount: Int)` / `cancelConfirmedBooking(bookingId: String, cancellationReason: String)` / `markBookingDone(bookingId: String)` / `verifyHotelDepositProof(bookingId: String, isProofValid: Boolean, verificationNotes: String)` / `:System -) :API: sendBookingUpdateOrDepositEmail(guestEmail: String, bookingReference: String, updatedStatus: String, details: String)` | `bookingId, bookingStatus, totalAmount` / `bookingId, bookingStatus` / `bookingId, bookingStatus` / `paymentVerificationId, depositStatus, bookingStatus` | `alt [action == "Edit"]` (`[areDetailsValid and hasSlotCapacity]`) / `[action == "Cancel"]` (releases slots) / `[action == "MarkDone"]` (`[isServiceCompleted]` sets `Done`) / `[action == "VerifyPayment"]` (`alt [depositRequired and actorRole == "Owner"]` sets `Verified` -> `Confirmed` or `Invalid` -> keeps `AwaitingDeposit`) |
| **Staff/Owner Booking Creation on Behalf of Customer** (`R-5.3b`, `FR-BK-09`) | `:Owner` or `:Staff`, `:System`, `:API` | `createBookingOnBehalfOfCustomer(guestFullName: String, guestEmail: String, guestContactNumber: String, hotelName: String, items: List<ItineraryItem>, hasReviewedPaymentTerms: Boolean)` / `:System -) :API: sendBookingRequestAcknowledgment(guestEmail: String, bookingReference: String, estimatedReviewWindow: String, paymentMethodsSummary: String)` | `bookingId, bookingReference, bookingStatus` | `loop [hasMoreItems]` (`[hasSufficientSlotCapacity]`) / `alt [areAllRequiredDetailsComplete and hasReviewedPaymentTerms]` (saves `Pending` booking and dispatches `:API` acknowledgment) |
| **Batch Schedule Updates and Coast Guard Water-Activity Advisories** (`R-5.3c`, `FR-UP-01` to `FR-UP-04`, `FR-CX-01` to `FR-CX-04`, `FR-DB-03`) | `:Owner` or `:Staff`, `:System`, `:API` | `applyBatchBookingUpdate(selectedBookingIds: List<String>, newStatus: BookingStatus, newScheduledDate: Date)` / `:System -) :API: sendBatchBookingUpdateNotifications(affectedBookings: List<BookingNotification>, updateSummary: String)` / `findBookingsAffectedByWeatherDates(cancelledStartDate: Date, cancelledEndDate: Date)` / `createAndBroadcastCoastGuardAdvisory(title: String, affectedServiceIds: List<String>, affectedStartDate: Date, affectedEndDate: Date, preserveNonWaterPackageItems: Boolean, advisoryNotes: String)` / `:System -) :API: sendCoastGuardAdvisoryBroadcast(advisoryId: String, affectedRecipients: List<BookingNotification>, itineraryOptionsText: String)` / `updateAdvisoryBookingResolution(advisoryId: String, bookingId: String, resolutionStatus: BookingStatus, refundStatus: RefundStatus)` / `getOwnerAdvisoryDashboardSummary(advisoryId: String)` | `updatedCount, statusMessage` / `highlightedBookingList` / `advisoryId, affectedBookingCount` / `bookingId, resolutionStatus, refundStatus` / `rescheduledCount, refundedCount, unresolvedCount` | `alt [not selectedBookingIds.isEmpty()]` / `opt [preserveNonWaterPackageItems]` (suspends water items while keeping hotel, transfer, and land items active per `FR-CX-03`) / `alt [resolutionStatus in ["Rescheduled", "Refunded", "Cancelled"]]` (prevents `Confirmed` state per `FR-CX-04` and updates `refundStatus` label without automated refund math per `S13.2`) |

### 5.4 Function 4: Manage Inquiries (`R-5.4a` Customer and `R-5.4b` Owner/Staff)

| SSD Scenario and R-5 Branch | Participants | `:System` and `:API` Signatures | Return Fields | Combined Fragment Guards and Loops |
| :--- | :--- | :--- | :--- | :--- |
| **Customer FAQ Lookup and Inquiry Submission** (`R-5.4a`, `FR-IQ-01`, `FR-IQ-02`) | `:Customer`, `:System`, `:API` | `getFaqEntries()` / `submitCustomerInquiry(senderEmail: String, subject: String, messageBody: String, customerId: String)` / `:System -) :API: sendStaffInquiryAlert(inquiryId: String, senderEmail: String, subject: String)` / `:System -) :API: sendCustomerInquiryReceipt(senderEmail: String, inquiryId: String, expectedReplyWindow: String)` | `faqList` / `inquiryId, expectedReplyWindow` | `opt [browseFaqFirst]` (`loop [checkAnotherFaq]`) / `alt [areInquiryFieldsValid and isEmailFormatValid]` (dispatches `:API` receipt stating expected reply time without `S5.1` reply-speed claims) |
| **Customer Post-Trip Review Submission** (`FR-IQ-03`) | `:Customer`, `:System` | `submitPostTripReview(bookingId: String, serviceId: String, rating: Int, commentText: String, photoUrl: String, experienceDate: Date)` | `reviewId, statusMessage` | `alt [bookingStatus == "Done" and customerId == actorUserId]` |
| **Owner and Staff Inquiry Inspection, Assignment, Response, Closure, and Deletion** (`R-5.4b`, `NFR-REL-03`) | `:Owner` or `:Staff`, `:System`, `:API` | `getInquiriesList()` / `openInquiryDetails(inquiryId: String)` / `assignInquiryStaff(inquiryId: String, assignedStaffId: String)` / `respondToInquiry(inquiryId: String, responseBody: String)` / `:System -) :API: sendInquiryReplyEmail(recipientEmail: String, subject: String, responseBody: String)` / `retryInquiryReplyEmail(inquiryId: String)` / `closeInquiry(inquiryId: String)` / `deleteInquiry(inquiryId: String, confirmUnansweredDelete: Boolean)` | `inquiryList` / `inquiryId, senderEmail, subject, messageBody, inquiryStatus, isRead` / `inquiryId, assignedStaffId` / `inquiryId, emailDispatchStatus` / `inquiryId, inquiryStatus` / `isDeleted, statusMessage` | `alt [action == "Assign"]` / `[action == "Respond"]` (`opt [emailDispatchStatus == "Failed" and retryEmail]`) / `[action == "Close"]` / `[action == "Delete"]` (`alt [actorRole == "Owner"]` with `opt [inquiryStatus != "Answered"]` warning) |

### 5.5 Function 5: Manage Account (`R-5.5a` Customer, `R-5.5b` Owner, and `R-5.5c` Staff)

| SSD Scenario and R-5 Branch | Participants | `:System` and `:API` Signatures | Return Fields | Combined Fragment Guards and Loops |
| :--- | :--- | :--- | :--- | :--- |
| **Customer Profile, Password, and Email Update** (`R-5.5a`) | `:Customer`, `:System`, `:API` | `getPersonalAccount(userId: String)` / `updateCustomerAccount(userId: String, fullName: String, contactNumber: String, newEmail: String, newPassword: String, confirmPassword: String)` / `:System -) :API: sendEmailChangeOtp(targetEmail: String, otpCode: String, purpose: OtpPurpose)` / `confirmCustomerEmailChange(userId: String, otpCode: String)` | `fullName, email, contactNumber` / `isUpdated, requiresEmailOtp` / `fullName, email, contactNumber` | `opt [isPasswordChangeRequested]` (`[isPasswordRuleValid and newPassword == confirmPassword]`) / `alt [isEmailChanged]` (`loop [not isEmailOtpValid]`) |
| **Customer Account Deletion and Log Anonymization** (`R-5.5a`) | `:Customer`, `:System` | `deleteCustomerAccount(userId: String, confirmDeletion: Boolean)` | `isAccountDeleted, statusMessage` | `alt [activeBookingCount > 0]` (blocks deletion) / `[activeBookingCount == 0 and confirmDeletion]` (deletes personal account and anonymizes audit logs) |
| **Owner Personal Account Update** (`R-5.5b`) | `:Owner`, `:System`, `:API` | `getPersonalAccount(userId: String)` / `updateOwnerPersonalAccount(userId: String, fullName: String, email: String, contactNumber: String, currentPassword: String, newPassword: String, confirmPassword: String)` / `:System -) :API: sendSecurityChangeNotice(targetEmail: String, changeSummary: String)` | `fullName, email, contactNumber` / `isUpdated, statusMessage` | `opt [isPasswordChangeRequested]` (`[isCurrentPasswordValid and isNewPasswordValid]` revokes other active sessions and sends `:API` security email) |
| **Owner Staff Account CRUD** (`R-5.5b`) | `:Owner`, `:System` | `listStaffAccounts()` / `registerStaffAccount(fullName: String, username: String, email: String, contactNumber: String, initialPassword: String)` / `updateStaffAccount(staffUserId: String, fullName: String, email: String, contactNumber: String, accountStatus: AccountStatus)` / `deleteStaffAccount(staffUserId: String, confirmDeletion: Boolean)` | `staffAccountList` / `staffUserId, fullName, email` / `staffUserId, isUpdated` / `isDeleted, statusMessage` | `alt [staffAccountList.isEmpty()]` / `alt [isInputValid and isEmailUnique]` / `alt [activeAssignedInquiries > 0 or activeAssignedBookings > 0]` (blocks Staff deletion) |
| **Staff Personal Account Update** (`R-5.5c`) | `:Staff`, `:System`, `:API` | `getPersonalAccount(userId: String)` / `requestStaffEmailChangeOtp(userId: String, newEmail: String)` / `:System -) :API: sendEmailChangeOtp(targetEmail: String, otpCode: String, purpose: OtpPurpose)` / `updateStaffPersonalAccount(userId: String, fullName: String, contactNumber: String, newEmail: String, emailOtpCode: String, currentPassword: String, newPassword: String, confirmPassword: String)` / `:System -) :API: sendSecurityChangeNotice(targetEmail: String, changeSummary: String)` | `fullName, email, contactNumber, actorRole` / `challengeId, expiresAt` / `isUpdated, statusMessage` | `alt [hasFieldChanges]` / `opt [isEmailChanged]` (`[isEmailAvailable]` + `loop [not isOtpValid]`) / `opt [isEmailChanged or isPasswordChanged]` (`[isCurrentPasswordValid]`) / `opt [isPasswordChanged]` (revokes other sessions + `:API` notice) |

### 5.6 Function 6: Manage Logs (`R-5.6` Owner)

| SSD Scenario and R-5 Branch | Participants | `:System` Signatures | Return Fields | Combined Fragment Guards and Loops |
| :--- | :--- | :--- | :--- | :--- |
| **View Staff Audit Logs and Details** (`R-5.6`) | `:Owner`, `:System` | `getStaffAuditLogs(filterActionType: String, startDate: Date, endDate: Date)` / `getAuditLogDetails(auditLogId: String)` | `auditLogList` / `auditLogId, actorRole, actorDisplayLabel, actionType, targetEntityId, summaryDetails, createdAt` | `alt [auditLogList.isEmpty()]` / `loop [continueViewingLogs]` |
| **Download Staff Audit Logs** (`R-5.6`) | `:Owner`, `:System` | `exportStaffAuditLogs(exportFormat: String, filterActionType: String, startDate: Date, endDate: Date)` | `fileName, fileUrl` | `opt [confirmDownload]` / `loop [not isFileGenerated and retryDownload]` |

## 6. Required Output Format for Every Generated SSD

When generating SSDs in your next chat, produce the following two parts for each diagram:

### Part A: Mermaid Sequence Diagram

Provide valid Mermaid `sequenceDiagram` code that can be rendered directly or imported into draw.io (without any `DTO` type names):

```mermaid
sequenceDiagram
    autonumber
    actor Customer as :Customer
    participant System as :System
    participant API as :API

    Note over Customer, API: sd Manage Inquiries - Customer Create Inquiry

    opt [browseFaqFirst]
        Customer->>+System: getFaqEntries()
        System-->>-Customer: faqList
    end

    Customer->>+System: submitCustomerInquiry(senderEmail: String, subject: String, messageBody: String, customerId: String)
    System-)API: sendStaffInquiryAlert(inquiryId: String, senderEmail: String, subject: String)
    System-)API: sendCustomerInquiryReceipt(senderEmail: String, inquiryId: String, expectedReplyWindow: String)
    System-->>-Customer: inquiryId, expectedReplyWindow
```

### Part B: Supporting SDD Narrative (1 to 3 Short Paragraphs)

Directly under each diagram caption (`Figure D2.3.x`), write **1 to 3 concise paragraphs** that cover:

1. The main function, actor role, and specific scenario depicted.
2. What the actor inputs, system responses, and any `alt`, `opt`, `loop`, `break`, or `ref` fragments represent.
3. The exact Use Cases (`UC-xx`) and Functional or Non-Functional Requirements (`FR-xx-xx`, `NFR-xx-xx`) satisfied by the interaction.

**Mandatory Prose Check:** Verify that the narrative contains **zero em dashes** and **zero semicolons**.

## 7. Copy-Paste Prompts for Your Next Chat

### Step 1: Initial Context Prompt (Send once with this `.md` file attached)

> "I have attached `ssd_group_blueprint.md`, which contains the complete project context, updated actors and sub-use cases, all functional and non-functional requirements, guard rails, R-5 mappings, and standardized UML SSD operation signatures for Client A's Booking and Coordination System. Read and confirm you will strictly follow all black-box SSD rules, use plain domain types without any DTO names, follow the exact signatures and guards in Section 5, and obey all prose formatting rules (zero em dashes and zero semicolons). Wait for me to attach the first R-5 activity diagram."

### Step 2: Per-Function Generation Prompt (Send once per function with the matching R-5 file attached)

> "Using the rules, operation signatures, and guard conditions in `ssd_group_blueprint.md` and the attached R-5 activity diagram, generate the D2.3 System Sequence Diagrams for **[Function Name, e.g., Manage Services]** for **[Actor(s), e.g., Customer / Owner and Staff]**. Cover every sub-use case for this actor, preserve the decision branches and loops from the attached R-5 diagram, avoid all DTO names, and include a 2-paragraph SDD narrative under each figure caption citing exact FRs, NFRs, and UCs with zero em dashes and zero semicolons."