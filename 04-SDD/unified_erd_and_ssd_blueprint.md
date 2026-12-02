## 1. Scope Baseline and Artifact Reconciliation

### 1.1 External Actors, Black-Box Boundaries, and Function Catalog

The system architecture uses a three-actor, two-boundary UML model where `:Customer`, `:Owner`, and `:Staff` interact exclusively with `:System`, and `:System` dispatches asynchronous notifications and one-time passcodes (OTPs) to `:API`. The authoritative mapping across the six main functions reconciles the Master Sub-Use Case Table with the extended operational steps captured in the R-5 activity diagrams:

| Main Function | Actor | Authoritative Sub-Use Cases and R-5 Flow Scope | Source Trace |
| --- | --- | --- | --- |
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

### 1.2 Functional and Non-Functional Requirements Baseline

Every ERD attribute and SSD operation traces directly to the approved requirements catalog:

* **Access Control (`FR-AC-01` to `FR-AC-04` and Team Additions):** Credential login (`FR-AC-01`), OTP password recovery (`FR-AC-02`), strict role enforcement across `Customer`, `Owner`, and `Staff` (`FR-AC-03`), restriction of payment files and guest contacts to Owner/Staff while Customers view only their own records (`FR-AC-04`), plus 2FA OTP login loops, 3-attempt login lockouts, failed-attempt logging, registration verification (`R-5.1a`), and conditional first-login verification (`R-5.1b`).
* **Service Catalog and Availability (`FR-SC-01` to `FR-SC-07`, `FR-IQ-04`):** Catalog presentation across `airport transfer`, `water sports`, `land activities`, and `hotel accommodation` (`FR-SC-01`), filtering by budget, duration, and age suitability (`FR-SC-02`), ordered guided booking steps (`FR-SC-03`), read-only slot badges (`FR-SC-04`), staff/owner slot lookup with pax warning (`FR-SC-05`), manual slot capacity toggles (`FR-SC-06`), automatic availability derivation from confirmed bookings (`FR-SC-07`), and mobile-friendly catalog payloads (`FR-IQ-04`).
* **Booking Intake and Records (`FR-BK-01` to `FR-BK-09`):** Complete intake form (`FR-BK-01`), mandatory price and payment-method preview before submission (`FR-BK-02`), single authoritative booking record (`FR-BK-03`), search/sort by guest name, date, and pax (`FR-BK-04`), required-field validation (`FR-BK-05`), incomplete-field highlighting (`FR-BK-06`), oldest-first standby/incomplete tab (`FR-BK-07`), 24-hour update highlight indicator (`FR-BK-08`), and staff on-behalf-of booking creation (`FR-BK-09`).
* **Schedule Updates and Notifications (`FR-UP-01` to `FR-UP-09`):** Multi-select checkbox batch status/date updates (`FR-UP-01`), batch guest notifications (`FR-UP-02`), weather-cancelled date lookup and itinerary-change emails (`FR-UP-03`), single-click Coast Guard advisory broadcasts (`FR-UP-04`), 1-business-day supplier follow-up reminders (`FR-UP-05`), reservation summary emails (`FR-UP-06`), automatic staff dashboard updates (`FR-UP-07`), pending-review acknowledgment emails (`FR-UP-08`), and approval/rejection outcome emails (`FR-UP-09`).
* **Cancellation, Advisory, and Dashboards (`FR-CX-01` to `FR-CX-04`, `FR-DB-01` to `FR-DB-03`):** Water-activity advisory selection and top-of-list booking highlighting (`FR-CX-01`), refund status labels (`PendingReview`, `Approved`, `Processing`, `Completed`) (`FR-CX-02`), preservation of non-water package components (`FR-CX-03`), mandatory resolution of advisory-affected `Confirmed` bookings to `Rescheduled`, `Refunded`, or `Cancelled` (`FR-CX-04`), Owner confirmation/follow-up dashboard (`FR-DB-01`), color-coded supplier pending duration badges (`FR-DB-02`), and grouped Owner advisory counts (`FR-DB-03`).
* **Payments and Refunds (`FR-PY-01` to `FR-PY-05`):** Pre-confirmation itemized payment summary (`FR-PY-01`), customer proof-of-payment upload form (`FR-PY-02`), payment instructions email (`FR-PY-03`), proof verification recording verifier and timestamp (`FR-PY-04`), and prohibition on card processing, card/CVV storage, or activity deposits while allowing 50 percent hotel deposit status tracking (`FR-PY-05`).
* **Inquiries (`FR-IQ-01` to `FR-IQ-03`):** Automatic inquiry receipt acknowledgment stating expected reply window (`FR-IQ-01`), self-service FAQ browsing (`FR-IQ-02`), and post-trip review submission with rating, photo, and experience date (`FR-IQ-03`).
* **Non-Functional Requirements (`NFR-REL-03`, `NFR-PRIV-02`, `NFR-AUDIT-01`, `NFR-AUDIT-02`, `NFR-SEC-04`):** Non-blocking asynchronous `:API` email dispatch with failure logging and retries (`NFR-REL-03`), zero credit/debit card or CVV storage (`NFR-PRIV-02`), audit trail of actor and timestamp for all booking status changes (`NFR-AUDIT-01`) and payment verifications (`NFR-AUDIT-02`), and single-use expiring OTP tokens (`NFR-SEC-04`).

### 1.3 Project Guard Rails and Excluded Scope

All ERD entities, SSD operations, and narrative descriptions enforce these mandatory boundaries:

* **Business Anonymization:** The agency is exclusively referenced as **Client A** across all identifiers, documentation, and diagram titles.
* **Black-Box System Abstraction:** SSDs display only `:Customer`, `:Owner`, `:Staff`, `:System`, and `:API`, omitting UI widgets, internal controllers, and database table lifelines.
* **Excluded `S5.1`:** Inquiry auto-acknowledgments (`FR-IQ-01`) state receipt and expected reply time only, never framing automation as a reply-speed improvement.
* **Excluded `S4.2`:** No feature or narrative frames the booking record as reducing app switching.
* **Excluded `S13.2`:** No automated refund math (total paid minus refund due) is modeled because guests pay externally or on arrival, so only `RefundStatus` labels are stored.
* **Deferred `S9.5`:** No interactive cancellation messages with preset guest reply buttons that auto-log selections are included.
* **Deliverable Prose Rule:** Zero em dashes and zero semicolons appear anywhere in generated narratives or documentation.

### 1.4 Artifact Discrepancy Resolution Log

| Discrepancy Area | Context Guide Specification | R-5 Mermaid Diagram Behavior | Authoritative Resolution for ERD and SSDs |
| --- | --- | --- | --- |
| **Service Catalog CRUD Permissions** | Master Sub-Use Case Table lists Add, Update, and Remove Service under both `:Owner` and `:Staff`. | `R-5.2b` explicitly checks `Is user Owner?` and blocks `:Staff` with `"Access restricted to Owner"` for Add, Update, and Remove/Archive Service. | Enforce `R-5.2b` and `FR-AC-03`: allow both `:Owner` and `:Staff` to view, search, filter, inspect slots, and toggle slot capacity, while restricting `createService`, `updateService`, and `removeOrArchiveService` to `:Owner`. |
| **Staff Personal Account Separation** | Section 5 Pairing Guide lists `R-5.5a` (Customer) and `R-5.5b` (Owner/Staff) without mentioning `R-5.5c`. | `R-5.5b` models Owner personal and Staff management, while `R-5.5c` models Staff personal account edits with role locking, email OTP, and current-password checks. | Adopt `R-5.5c` as the authoritative SSD flow for `:Staff` personal account management alongside `R-5.5b` for `:Owner`. |
| **Payment Proof Upload vs External Deposit Verification** | `FR-PY-02` specifies a customer form to upload image/PDF proof of payment, and `FR-PY-04` allows staff verification. | `R-5.3a` notes the customer pays the hotel deposit and shares proof outside the system, and `R-5.3b` restricts `Verify payment` to `:Owner` (`Is the user the owner?`). | Support both optional in-system proof upload (`uploadPaymentProof` per `FR-PY-02`) and external proof receipt (`proofReceivedOutsideSystem`) on `PaymentVerification`, while enforcing the `R-5.3b` Owner-only guard on `verifyHotelDepositProof` and logging `verifiedByUserId` and `verifiedAt` (`FR-PY-04`, `NFR-AUDIT-02`). |
| **Missing `R-5.3c` Activity Diagram** | Sections 2.2, 4.4, 4.5, and 5 define batch updates (`FR-UP-01` to `FR-UP-04`) and Coast Guard advisories (`FR-CX-01` to `FR-CX-04`, `FR-DB-03`) mapped to `R-5.3c`. | `R-5_Activity_Diagrams_Combined.md` ends Manage Booking at `R-5.3b` and contains no `R-5.3c` flowchart. | Construct the `R-5.3c` SSD specification directly from `FR-UP-01` through `FR-UP-04`, `FR-CX-01` through `FR-CX-04`, `FR-DB-03`, and the Section 5 Pairing Guide. |
| **Extended Lifecycle Flows Across Diagrams** | Master table omits inquiry assignment/closure, booking `Done` status, and slot suggestions, while `FR-IQ-03` specifies post-trip reviews. | `R-5.4b` includes `Assign Staff` and `Close Inquiry`, `R-5.3b` includes `Suggest another slot` and `Mark as done`, `R-5.1b` omits conditional first-login email verification, and `R-5.4a` omits post-trip reviews. | Include all flows in the ERD and SSDs: model `assignInquiryStaff`, `closeInquiry`, `suggestAlternativeSlot`, `markBookingDone`, conditional first-login OTP in `R-5.1b`, and `submitPostTripReview` (`FR-IQ-03`). |

---

## 2. Unified ERD and SSD Naming Conventions, Parameter Dictionary, and Alignment Rules

### 2.1 ERD Schema Naming Standards and Status Separation

All database entities and attributes follow strict relational modeling rules to map directly into SSD signatures and SQL DDL definitions:

* **Entity Names:** `PascalCase` singular nouns (`User`, `Booking`, `BookingItem`, `ServiceSlotOverride`).
* **Attribute Names:** `camelCase` descriptive nouns matching domain terminology (`fullName`, `contactNumber`, `paxCount`, `isWaterActivity`), with explicit SQL types (`UUID`, `VARCHAR`, `DECIMAL(10,2)`, `BOOLEAN`, `DATETIME`, `DATE`, `TEXT`), nullability (`NOT NULL` vs `NULLABLE`), and default values documented in Section 3.
* **Primary Keys:** Surrogate UUID strings formatted as `{entityCamelCase}Id` (`userId`, `serviceId`, `bookingId`, `inquiryId`).
* **Foreign Keys:** Named `{referencedEntityCamelCase}Id` (`customerId`, `bookingId`, `serviceId`), or role-qualified when referencing `User` in multiple capacities (`assignedStaffId`, `verifiedByUserId`, `actorUserId`, `reviewedByUserId`).
* **Associative / Junction Entities:** Compound `PascalCase` nouns representing many-to-many or composite line items (`BookingItem` linking `Booking` and `Service`, and `WeatherAdvisoryBooking` linking `WeatherAdvisory` and `Booking`).
* **Status Separation:** Keep booking lifecycle state (`status`), deposit tracking state (`depositStatus`), overall payment state (`paymentStatus`), and weather-advisory refund state (`refundStatus`) as separate attributes on `Booking` so partial updates never overwrite unrelated states.
* **Timestamps and Actor Attribution:** Every transactional table includes `createdAt: DATETIME` and `updatedAt: DATETIME`, and auditable tables record `createdByUserId: UUID` and `updatedByUserId: UUID` (`NFR-AUDIT-01`, `NFR-AUDIT-02`).
* **Soft-Archival and Anonymization Flags:** Catalog items with historical bookings use `isArchived: BOOLEAN` (`R-5.2b`), while `AuditLog` uses nullable `actorUserId`, `isActorAnonymized: BOOLEAN`, and `actorDisplayLabel: VARCHAR(100)` so customer deletion preserves audit history without exposing personal data (`R-5.5a`).
* **Canonical Enumerations:**
  * `UserRole`: `Customer`, `Owner`, `Staff`
  * `AccountStatus`: `Active`, `Deactivated`, `Deleted`
  * `ServiceCategory`: `AirportTransfer`, `WaterSports`, `LandActivities`, `HotelAccommodation`
  * `BookingStatus`: `Pending`, `AwaitingDeposit`, `Confirmed`, `Rescheduled`, `Refunded`, `Cancelled`, `Rejected`, `Done`
  * `BookingItemStatus`: `Active`, `SuspendedByAdvisory`, `Rescheduled`, `Cancelled`
  * `DepositStatus`: `NotRequired`, `AwaitingDeposit`, `ProofSubmitted`, `Verified`, `Invalid`
  * `PaymentStatus`: `Unpaid`, `AwaitingDeposit`, `DepositVerified`, `DepositInvalid`, `PaidOnArrival`
  * `RefundStatus`: `NotApplicable`, `PendingReview`, `Approved`, `Processing`, `Completed`
  * `ChangeRequestType`: `Reschedule`, `Cancel`
  * `ChangeRequestStatus`: `Pending`, `Approved`, `Rejected`, `Cancelled`
  * `InquiryStatus`: `Pending`, `Read`, `Answered`, `Closed`
  * `OtpPurpose`: `RegistrationVerify`, `FirstLoginVerify`, `LoginTwoFactor`, `PasswordReset`, `EmailChangeVerify`
  * `AuditActionType`: `AuthFailedLogin`, `ServiceCreate`, `ServiceUpdate`, `ServiceArchive`, `ServiceDelete`, `BookingStatusChange`, `BookingUpdate`, `DepositVerify`, `AdvisoryBroadcast`, `InquiryAssign`, `InquiryClose`, `InquiryDelete`, `AccountUpdate`, `StaffRegister`, `StaffDelete`, `AccountAnonymize`, `LogExport`
  * `EmailDispatchStatus`: `Queued`, `Sent`, `Failed`

### 2.2 SSD Operation, Variable, and Guard Naming Standards

All SSD message labels and interaction frames preserve black-box abstraction while mirroring ERD attributes:

* **Participant Lifelines:** Strictly `:Customer`, `:Owner`, `:Staff` on the left, `:System` in the center, and `:API` on the right when external email/OTP delivery occurs.
* **Operation Naming (`camelCase`):** Verb-first domain actions (`submitBookingRequest`, `approveBookingRequest`, `toggleSlotCapacity`). UI verbs (`click`, `openPage`, `typeText`) and database verbs (`insert`, `selectRow`) are prohibited.
* **Parameter and Return Signatures:** Formatted as `[returnVar =] operationName(param1: Type, param2: Type): ReturnType` where parameter names match ERD columns or structured input DTOs (`guestFullName: String, travelStartDate: Date, totalPaxCount: Int`) and return payloads are echoed on dashed reply arrows (`-->>`).
* **Asynchronous `:API` Calls:** Modeled with open-arrowhead asynchronous arrows (`-)`) prefixed with `send` or `dispatch` (`sendBookingAcknowledgment(...)`) so email failures never block `:System` execution (`NFR-REL-03`).
* **Combined Fragment Guards and Loops:** Enclosed in square brackets (`[guardCondition]`) referencing explicit variables from the interaction (`[failedLoginAttempts < 3 and not isAuthenticated]`, `[hasActiveBookings == false]`, `[depositStatus == "AwaitingDeposit"]`).

### 2.3 Master SSD Variable and Parameter Dictionary

Every SSD parameter and return variable below maps 1-to-1 to its aligned ERD entity attribute and domain validation rule:

| SSD Parameter Name | Data Type | Aligned ERD Attribute | Validation and Domain Rule |
| --- | --- | --- | --- |
| `userId` / `customerId` / `staffUserId` / `ownerUserId` | `String` (`UUID`) | `User.userId` | Valid UUID for the authenticated actor (`customerId` is nullable on walk-in `Booking`) |
| `role` | `UserRole` | `User.role` | One of `Customer`, `Owner`, or `Staff` (`FR-AC-03`) |
| `fullName` / `guestFullName` | `String` | `User.fullName` / `Booking.guestFullName` | Non-empty string up to 150 characters |
| `email` / `guestEmail` / `senderEmail` | `String` | `User.email` / `Booking.guestEmail` / `Inquiry.senderEmail` | Valid email format, unique in `User` |
| `contactNumber` / `guestContactNumber` | `String` | `User.contactNumber` / `Booking.guestContactNumber` | Non-empty phone number up to 30 characters |
| `password` / `currentPassword` / `newPassword` | `String` | `User.passwordHash` | Meets system complexity rules and matches confirmation |
| `otpCode` | `String` | `OtpToken.codeHash` | 6-digit single-use code checked against `expiresAt` and `consumedAt` (`NFR-SEC-04`) |
| `otpPurpose` | `OtpPurpose` | `OtpToken.purpose` | `RegistrationVerify`, `FirstLoginVerify`, `LoginTwoFactor`, `PasswordReset`, `EmailChangeVerify` |
| `serviceId` | `String` (`UUID`) | `Service.serviceId` | Existing non-archived service identifier |
| `category` | `ServiceCategory` | `Service.category` | `AirportTransfer`, `WaterSports`, `LandActivities`, `HotelAccommodation` |
| `slotDate` / `scheduledDate` | `Date` | `ServiceSlotOverride.slotDate` / `BookingItem.scheduledDate` | ISO date `YYYY-MM-DD` |
| `slotTime` / `scheduledTime` | `String` | `ServiceSlotOverride.slotTime` / `BookingItem.scheduledTime` | `HH:mm` slot window or `null` for overnight hotel stays |
| `paxCount` / `totalPaxCount` | `Int` | `BookingItem.paxCount` / `Booking.totalPaxCount` | Integer at least 1, checked against live remaining slot capacity |
| `isManuallyFull` | `Boolean` | `ServiceSlotOverride.isManuallyFull` | Staff/Owner slot full override toggle (`FR-SC-06`) |
| `bookingId` | `String` (`UUID`) | `Booking.bookingId` | Existing booking identifier |
| `bookingReference` | `String` | `Booking.bookingReference` | Generated unique human-readable code (for example, `BK-2026-0014`) |
| `hotelName` / `hotelAddress` | `String` | `Booking.hotelName` / `Booking.hotelAddress` | Highlighted when incomplete (`FR-BK-06`) and included in approval notices (`R-5.3a`) |
| `roomTypeName` / `roomQuantity` / `guestsPerRoom` | `String` / `Int` | `BookingItem.roomTypeName`, `roomQuantity`, `guestsPerRoom` | Required when `category == "HotelAccommodation"` (`R-5.3a`) |
| `bookingStatus` | `BookingStatus` | `Booking.status` | `Pending`, `AwaitingDeposit`, `Confirmed`, `Rescheduled`, `Refunded`, `Cancelled`, `Rejected`, `Done` |
| `depositStatus` | `DepositStatus` | `Booking.depositStatus` | `NotRequired`, `AwaitingDeposit`, `ProofSubmitted`, `Verified`, `Invalid` |
| `paymentStatus` | `PaymentStatus` | `Booking.paymentStatus` | `Unpaid`, `AwaitingDeposit`, `DepositVerified`, `DepositInvalid`, `PaidOnArrival` |
| `refundStatus` | `RefundStatus` | `Booking.refundStatus` | `NotApplicable`, `PendingReview`, `Approved`, `Processing`, `Completed` (`FR-CX-02`) |
| `changeRequestId` | `String` (`UUID`) | `BookingChangeRequest.changeRequestId` | Existing pending reschedule or cancellation request |
| `suggestedDate` / `suggestedTime` | `Date` / `String` | `BookingChangeRequest.suggestedDate` / `suggestedTime` | Alternative slot proposed by Staff/Owner (`R-5.3b`) |
| `paymentVerificationId` | `String` (`UUID`) | `PaymentVerification.paymentVerificationId` | Payment proof verification record identifier |
| `inquiryId` | `String` (`UUID`) | `Inquiry.inquiryId` | Existing inquiry identifier |
| `auditLogId` | `String` (`UUID`) | `AuditLog.auditLogId` | Existing audit log identifier |

---

## 3. Normalized ERD Schema Specification and Data Dictionary

```mermaid
erDiagram
    User ||--o{ OtpToken : "requests"
    User ||--o{ UserSession : "holds"
    User ||--o{ AuditLog : "performs"
    User ||--o{ Booking : "books_as_customer"
    User ||--o{ Booking : "creates_or_updates"
    User ||--o{ Inquiry : "submits_or_handles"
    User ||--o{ CustomerReview : "writes"
    User ||--o{ PaymentVerification : "verifies_as_owner"
    User ||--o{ WeatherAdvisory : "issues"

    Service ||--o{ ServiceImage : "has"
    Service ||--o{ ServiceSlotOverride : "has_capacity_toggle"
    Service ||--o{ BookingItem : "booked_in"
    Service ||--o{ CustomerReview : "reviewed_in"

    Booking ||--|{ BookingItem : "contains"
    Booking ||--o{ BookingChangeRequest : "receives"
    Booking ||--o{ PaymentVerification : "tracked_by"
    Booking ||--o{ WeatherAdvisoryBooking : "affected_by"
    Booking ||--o| CustomerReview : "reviewed_via"

    WeatherAdvisory ||--|{ WeatherAdvisoryBooking : "flags"

    User {
        string userId PK
        string role
        string email UK
        string username UK
        string passwordHash
        string fullName
        string contactNumber
        string accountStatus
        boolean isEmailVerified
        boolean isFirstLoginVerified
        int failedLoginAttempts
        datetime lockoutUntil
        boolean isAnonymized
        datetime createdAt
        datetime updatedAt
    }

    OtpToken {
        string otpTokenId PK
        string userId FK
        string targetEmail
        string purpose
        string codeHash
        datetime expiresAt
        datetime consumedAt
        int resendCount
        datetime lastSentAt
        datetime createdAt
    }

    UserSession {
        string sessionId PK
        string userId FK
        string tokenHash
        boolean isRevoked
        datetime expiresAt
        datetime createdAt
        datetime revokedAt
    }

    AuditLog {
        string auditLogId PK
        string actorUserId FK
        string actorRole
        string actorDisplayLabel
        string actionType
        string targetEntity
        string targetEntityId
        string summaryDetails
        boolean isActorAnonymized
        datetime createdAt
    }

    EmailDispatchLog {
        string emailLogId PK
        string recipientEmail
        string templateType
        string relatedEntity
        string relatedEntityId
        string dispatchStatus
        int retryCount
        string errorMessage
        datetime createdAt
        datetime sentAt
    }

    Service {
        string serviceId PK
        string serviceName
        string category
        string description
        string inclusions
        int durationMinutes
        decimal basePrice
        int maxCapacityPerSlot
        string ageSuitability
        string assignedProvider
        string roomTypeName
        int totalRoomInventory
        int maxGuestsPerRoom
        boolean isArchived
        string createdByUserId FK
        string updatedByUserId FK
        datetime createdAt
        datetime updatedAt
    }

    ServiceImage {
        string serviceImageId PK
        string serviceId FK
        string imageUrl
        int displayOrder
        boolean isPrimary
        datetime createdAt
    }

    ServiceSlotOverride {
        string slotOverrideId PK
        string serviceId FK
        date slotDate
        string slotTime
        boolean isManuallyFull
        string updatedByUserId FK
        datetime updatedAt
    }

    FaqEntry {
        string faqId PK
        string question
        string answer
        int displayOrder
        boolean isPublished
        datetime updatedAt
    }

    Inquiry {
        string inquiryId PK
        string customerId FK
        string senderEmail
        string subject
        string messageBody
        string status
        boolean isRead
        string assignedStaffId FK
        string responseBody
        string respondedByUserId FK
        datetime respondedAt
        datetime closedAt
        datetime createdAt
        datetime updatedAt
    }

    CustomerReview {
        string reviewId PK
        string bookingId FK
        string customerId FK
        string serviceId FK
        int rating
        string commentText
        string photoUrl
        date experienceDate
        datetime createdAt
    }

    Booking {
        string bookingId PK
        string bookingReference UK
        string customerId FK
        string createdByUserId FK
        string guestFullName
        string guestEmail
        string guestContactNumber
        string hotelName
        string hotelAddress
        date travelStartDate
        date travelEndDate
        int totalPaxCount
        decimal totalAmount
        boolean depositRequired
        decimal depositAmount
        string status
        string depositStatus
        string paymentStatus
        string refundStatus
        boolean hasIncompleteFields
        string incompleteFieldNotes
        datetime supplierFollowUpDueAt
        datetime lastActivityUpdatedAt
        string cancellationReason
        string rejectionReason
        string suggestedAlternativeNotes
        string updatedByUserId FK
        datetime createdAt
        datetime updatedAt
    }

    BookingItem {
        string bookingItemId PK
        string bookingId FK
        string serviceId FK
        date scheduledDate
        string scheduledTime
        int paxCount
        int roomQuantity
        int guestsPerRoom
        decimal unitPrice
        decimal subtotalAmount
        string itemStatus
        boolean isWaterActivity
        datetime createdAt
        datetime updatedAt
    }

    BookingChangeRequest {
        string changeRequestId PK
        string bookingId FK
        string requestedByCustomerId FK
        string requestType
        date requestedStartDate
        string requestedTime
        int requestedPaxCount
        string requestedServiceId FK
        date suggestedDate
        string suggestedTime
        string reasonText
        string status
        string reviewedByUserId FK
        string reviewerNotes
        string rejectionReason
        datetime createdAt
        datetime reviewedAt
    }

    PaymentVerification {
        string paymentVerificationId PK
        string bookingId FK
        string paymentChannel
        string proofFileUrl
        boolean proofReceivedOutsideSystem
        decimal depositAmountRequired
        string verificationStatus
        string verifiedByUserId FK
        string verificationNotes
        datetime verifiedAt
        datetime createdAt
    }

    WeatherAdvisory {
        string advisoryId PK
        string title
        date affectedStartDate
        date affectedEndDate
        string affectedServiceIdsJson
        string advisoryNotes
        string createdByUserId FK
        datetime createdAt
    }

    WeatherAdvisoryBooking {
        string advisoryBookingId PK
        string advisoryId FK
        string bookingId FK
        boolean preservesNonWaterItems
        string resolutionStatus
        datetime notifiedAt
        string resolvedByUserId FK
        datetime resolvedAt
    }
```

### 3.1 Identity, Verification, and Audit Entities

* **`User`:** Stores all authenticated actors (`Customer`, `Owner`, `Staff`) under role-based access control (`FR-AC-03`), tracks `failedLoginAttempts` (`INT`, `NOT NULL`, `DEFAULT 0`) and `lockoutUntil` (`DATETIME`, `NULLABLE`) for the 3-attempt cooldown (`R-5.1a`, `R-5.1b`), and tracks `isEmailVerified` (`BOOLEAN`, `NOT NULL`, `DEFAULT FALSE`), `isFirstLoginVerified` (`BOOLEAN`, `NOT NULL`, `DEFAULT FALSE`), and `accountStatus` (`VARCHAR(20)`, `NOT NULL`, `DEFAULT 'Active'`). Core fields include `userId` (`UUID`, `PK`), `role` (`VARCHAR(20)`, `NOT NULL`), `email` (`VARCHAR(255)`, `UNIQUE`, `NOT NULL`), `username` (`VARCHAR(100)`, `UNIQUE`, `NULLABLE`), `passwordHash` (`VARCHAR(255)`, `NOT NULL`), `fullName` (`VARCHAR(150)`, `NOT NULL`), and `contactNumber` (`VARCHAR(30)`, `NULLABLE`).
* **`OtpToken`:** Stores hashed single-use expiring OTP codes (`NFR-SEC-04`) scoped by `purpose` (`VARCHAR(30)`, `NOT NULL`), alongside `otpTokenId` (`UUID`, `PK`), `userId` (`UUID`, `FK`, `NULLABLE`), `targetEmail` (`VARCHAR(255)`, `NOT NULL`), `codeHash` (`VARCHAR(255)`, `NOT NULL`), `expiresAt` (`DATETIME`, `NOT NULL`), `consumedAt` (`DATETIME`, `NULLABLE`), `resendCount` (`INT`, `NOT NULL`, `DEFAULT 0`), and `lastSentAt` (`DATETIME`, `NOT NULL`).
* **`UserSession`:** Tracks active authentication sessions (`sessionId` `UUID` `PK`, `userId` `UUID` `FK` `NOT NULL`, `tokenHash` `VARCHAR(255)` `UNIQUE` `NOT NULL`, `isRevoked` `BOOLEAN` `NOT NULL` `DEFAULT FALSE`, `expiresAt` `DATETIME` `NOT NULL`, `revokedAt` `DATETIME` `NULLABLE`) so password changes in `R-5.5b` and `R-5.5c` revoke all other active sessions.
* **`AuditLog`:** Persists immutable records (`auditLogId` `UUID` `PK`, `actorUserId` `UUID` `FK` `NULLABLE`, `actorRole` `VARCHAR(20)` `NOT NULL`, `actorDisplayLabel` `VARCHAR(100)` `NOT NULL`, `actionType` `VARCHAR(40)` `NOT NULL`, `targetEntity` `VARCHAR(50)` `NOT NULL`, `targetEntityId` `VARCHAR(64)` `NOT NULL`, `summaryDetails` `TEXT` `NOT NULL`, `isActorAnonymized` `BOOLEAN` `NOT NULL` `DEFAULT FALSE`, `createdAt` `DATETIME` `NOT NULL`) covering failed staff/owner logins (`R-5.1b`), service mutations (`R-5.2b`), booking and deposit updates (`NFR-AUDIT-01`, `NFR-AUDIT-02`), inquiry assignments/closures/deletions (`R-5.4b`), and account updates (`R-5.5b`, `R-5.5c`). Nullable `actorUserId` supports customer log anonymization (`R-5.5a`).
* **`EmailDispatchLog`:** Records every outbound `:API` email attempt (`emailLogId` `UUID` `PK`, `recipientEmail` `VARCHAR(255)` `NOT NULL`, `templateType` `VARCHAR(50)` `NOT NULL`, `relatedEntity` `VARCHAR(50)` `NOT NULL`, `relatedEntityId` `VARCHAR(64)` `NOT NULL`, `dispatchStatus` `VARCHAR(20)` `NOT NULL` `DEFAULT 'Queued'`, `retryCount` `INT` `NOT NULL` `DEFAULT 0`, `errorMessage` `TEXT` `NULLABLE`, `sentAt` `DATETIME` `NULLABLE`) so email failures never block user transactions (`NFR-REL-03`, `R-5.4b`).

### 3.2 Catalog, Capacity, and Inquiry Entities

* **`Service`:** Represents bookable offerings across `AirportTransfer`, `WaterSports`, `LandActivities`, and `HotelAccommodation` (`FR-SC-01`), storing `serviceId` (`UUID`, `PK`), `serviceName` (`VARCHAR(150)`, `NOT NULL`), `category` (`VARCHAR(30)`, `NOT NULL`), `description` (`TEXT`, `NOT NULL`), `inclusions` (`TEXT`, `NOT NULL`), `durationMinutes` (`INT`, `NOT NULL`), `basePrice` (`DECIMAL(10,2)`, `NOT NULL`), `maxCapacityPerSlot` (`INT`, `NOT NULL`), `ageSuitability` (`VARCHAR(50)`, `NULLABLE`), `assignedProvider` (`VARCHAR(150)`, `NOT NULL`), hotel room attributes (`roomTypeName` `VARCHAR(100)` `NULLABLE`, `totalRoomInventory` `INT` `NULLABLE`, `maxGuestsPerRoom` `INT` `NULLABLE` for `R-5.3a`), and `isArchived` (`BOOLEAN`, `NOT NULL`, `DEFAULT FALSE`) for soft-archival when active bookings prevent deletion (`R-5.2b`).
* **`ServiceImage`:** Stores representative gallery URLs (`serviceImageId` `UUID` `PK`, `serviceId` `UUID` `FK` `NOT NULL`, `imageUrl` `VARCHAR(500)` `NOT NULL`, `displayOrder` `INT` `NOT NULL` `DEFAULT 0`, `isPrimary` `BOOLEAN` `NOT NULL` `DEFAULT FALSE`) for each `Service` (`FR-SC-01`).
* **`ServiceSlotOverride`:** Stores manual capacity toggles (`slotOverrideId` `UUID` `PK`, `serviceId` `UUID` `FK` `NOT NULL`, `slotDate` `DATE` `NOT NULL`, `slotTime` `VARCHAR(20)` `NULLABLE`, `isManuallyFull` `BOOLEAN` `NOT NULL` `DEFAULT FALSE`, `updatedByUserId` `UUID` `FK` `NOT NULL`), which combine dynamically with live `Confirmed` and `AwaitingDeposit` `BookingItem` pax sums (`FR-SC-07`) to compute customer-facing slot badges (`FR-SC-04`) without risking stale counter drift.
* **`FaqEntry`:** Stores published questions and answers (`faqId` `UUID` `PK`, `question` `VARCHAR(300)` `NOT NULL`, `answer` `TEXT` `NOT NULL`, `displayOrder` `INT` `NOT NULL` `DEFAULT 0`, `isPublished` `BOOLEAN` `NOT NULL` `DEFAULT TRUE`) displayed on the Contact page (`FR-IQ-02`, `R-5.4a`).
* **`Inquiry`:** Tracks customer questions (`inquiryId` `UUID` `PK`, `customerId` `UUID` `FK` `NULLABLE` for unauthenticated guests, `senderEmail` `VARCHAR(255)` `NOT NULL`, `subject` `VARCHAR(200)` `NOT NULL`, `messageBody` `TEXT` `NOT NULL`, `status` `VARCHAR(20)` `NOT NULL` `DEFAULT 'Pending'`, `isRead` `BOOLEAN` `NOT NULL` `DEFAULT FALSE`, `assignedStaffId` `UUID` `FK` `NULLABLE`, `responseBody` `TEXT` `NULLABLE`, `respondedByUserId` `UUID` `FK` `NULLABLE`, `respondedAt` `DATETIME` `NULLABLE`, `closedAt` `DATETIME` `NULLABLE`).
* **`CustomerReview`:** Stores post-trip feedback (`reviewId` `UUID` `PK`, `bookingId` `UUID` `FK` `NOT NULL`, `customerId` `UUID` `FK` `NOT NULL`, `serviceId` `UUID` `FK` `NOT NULL`, `rating` `INT` `NOT NULL`, `commentText` `TEXT` `NULLABLE`, `photoUrl` `VARCHAR(500)` `NULLABLE`, `experienceDate` `DATE` `NOT NULL`) linked to a completed (`Done`) `Booking` (`FR-IQ-03`).

### 3.3 Booking, Itinerary, Payment, and Weather-Advisory Entities

* **`Booking`:** The single authoritative booking record (`FR-BK-03`) storing `bookingId` (`UUID`, `PK`), `bookingReference` (`VARCHAR(30)`, `UNIQUE`, `NOT NULL`), `customerId` (`UUID`, `FK`, `NULLABLE` so staff can record walk-in or chat bookings for unregistered guests per `FR-BK-09`), `createdByUserId` (`UUID`, `FK`, `NOT NULL`), guest contact snapshot (`guestFullName` `VARCHAR(150)` `NOT NULL`, `guestEmail` `VARCHAR(255)` `NOT NULL`, `guestContactNumber` `VARCHAR(30)` `NOT NULL`), hotel details (`hotelName` `VARCHAR(150)` `NULLABLE`, `hotelAddress` `VARCHAR(255)` `NULLABLE` for `FR-BK-06` and `R-5.3a`), date range (`travelStartDate` `DATE` `NOT NULL`, `travelEndDate` `DATE` `NOT NULL`), `totalPaxCount` (`INT`, `NOT NULL`), `totalAmount` (`DECIMAL(10,2)`, `NOT NULL`), hotel deposit tracking (`depositRequired` `BOOLEAN` `NOT NULL` `DEFAULT FALSE`, `depositAmount` `DECIMAL(10,2)` `NOT NULL` `DEFAULT 0.00` for `FR-PY-05`), separated status attributes (`status` `VARCHAR(25)` `NOT NULL` `DEFAULT 'Pending'`, `depositStatus` `VARCHAR(25)` `NOT NULL` `DEFAULT 'NotRequired'`, `paymentStatus` `VARCHAR(25)` `NOT NULL` `DEFAULT 'Unpaid'`, `refundStatus` `VARCHAR(25)` `NOT NULL` `DEFAULT 'NotApplicable'`), `hasIncompleteFields` (`BOOLEAN`, `NOT NULL`, `DEFAULT FALSE`), `supplierFollowUpDueAt` (`DATETIME`, `NULLABLE`), and `lastActivityUpdatedAt` (`DATETIME`, `NOT NULL`).
* **`BookingItem`:** Represents individual activities or hotel stays within a `Booking` (`R-5.3a`), capturing `bookingItemId` (`UUID`, `PK`), `bookingId` (`UUID`, `FK`, `NOT NULL`), `serviceId` (`UUID`, `FK`, `NOT NULL`), `scheduledDate` (`DATE`, `NOT NULL`), `scheduledTime` (`VARCHAR(20)`, `NULLABLE`), `paxCount` (`INT`, `NOT NULL`), hotel-specific `roomQuantity` (`INT`, `NULLABLE`) and `guestsPerRoom` (`INT`, `NULLABLE`), `unitPrice` (`DECIMAL(10,2)`, `NOT NULL`), `subtotalAmount` (`DECIMAL(10,2)`, `NOT NULL`), `isWaterActivity` (`BOOLEAN`, `NOT NULL`, `DEFAULT FALSE`), and `itemStatus` (`VARCHAR(25)`, `NOT NULL`, `DEFAULT 'Active'`) so Coast Guard advisories preserve non-water package items (`FR-CX-03`).
* **`BookingChangeRequest`:** Captures customer-submitted `Reschedule` or `Cancel` requests on `Confirmed` bookings (`R-5.3a`) while keeping the confirmed booking intact until reviewed (`R-5.3b`). Stores `changeRequestId` (`UUID`, `PK`), `bookingId` (`UUID`, `FK`, `NOT NULL`), `requestedByCustomerId` (`UUID`, `FK`, `NOT NULL`), `requestType` (`VARCHAR(20)`, `NOT NULL`), `requestedStartDate` (`DATE`, `NULLABLE`), `requestedTime` (`VARCHAR(20)`, `NULLABLE`), `requestedPaxCount` (`INT`, `NULLABLE`), `requestedServiceId` (`UUID`, `FK`, `NULLABLE`), `suggestedDate` (`DATE`, `NULLABLE`), `suggestedTime` (`VARCHAR(20)`, `NULLABLE`), `reasonText` (`TEXT`, `NULLABLE`), `status` (`VARCHAR(20)`, `NOT NULL`, `DEFAULT 'Pending'`), `reviewedByUserId` (`UUID`, `FK`, `NULLABLE`), `reviewerNotes` (`TEXT`, `NULLABLE`), and `rejectionReason` (`TEXT`, `NULLABLE`).
* **`PaymentVerification`:** Tracks external payment channels (`paymentVerificationId` `UUID` `PK`, `bookingId` `UUID` `FK` `NOT NULL`, `paymentChannel` `VARCHAR(30)` `NOT NULL`), optional uploaded proof file (`proofFileUrl` `VARCHAR(500)` `NULLABLE` per `FR-PY-02`), external receipt flag (`proofReceivedOutsideSystem` `BOOLEAN` `NOT NULL` `DEFAULT FALSE` per `R-5.3a`/`R-5.3b`), `depositAmountRequired` (`DECIMAL(10,2)`, `NOT NULL`, `DEFAULT 0.00`), `verificationStatus` (`VARCHAR(25)`, `NOT NULL`, `DEFAULT 'PendingVerification'`), and Owner verification metadata (`verifiedByUserId` `UUID` `FK` `NULLABLE`, `verifiedAt` `DATETIME` `NULLABLE` per `FR-PY-04` and `NFR-AUDIT-02`), while containing zero credit/debit card or CVV fields (`NFR-PRIV-02`).
* **`WeatherAdvisory` and `WeatherAdvisoryBooking`:** Record Coast Guard water-activity suspension date ranges (`advisoryId` `UUID` `PK`, `title` `VARCHAR(150)` `NOT NULL`, `affectedStartDate` `DATE` `NOT NULL`, `affectedEndDate` `DATE` `NOT NULL`, `affectedServiceIdsJson` `TEXT` `NOT NULL`, `advisoryNotes` `TEXT` `NULLABLE`), link affected bookings via `WeatherAdvisoryBooking` (`advisoryBookingId` `UUID` `PK`, `advisoryId` `UUID` `FK` `NOT NULL`, `bookingId` `UUID` `FK` `NOT NULL`, `preservesNonWaterItems` `BOOLEAN` `NOT NULL` `DEFAULT TRUE`, `resolutionStatus` `VARCHAR(25)` `NOT NULL` `DEFAULT 'Unresolved'`, `notifiedAt` `DATETIME` `NULLABLE`, `resolvedByUserId` `UUID` `FK` `NULLABLE`, `resolvedAt` `DATETIME` `NULLABLE`), and enforce mandatory resolution of `Confirmed` bookings (`FR-CX-04`, `FR-DB-03`).

### 3.4 Referential Integrity and Cardinality Summary

| Parent Entity | Child Entity | Cardinality | Foreign Key and `ON DELETE` Referential Rule |
| --- | --- | --- | --- |
| `User` | `UserSession` | `1 : N` | `UserSession.userId` (`ON DELETE CASCADE`) |
| `User` | `OtpToken` | `1 : N` | `OtpToken.userId` (`ON DELETE SET NULL`) |
| `User` | `AuditLog` | `1 : N` | `AuditLog.actorUserId` (`ON DELETE SET NULL` to support `R-5.5a` customer log anonymization) |
| `User` | `Booking` (Customer) | `1 : N` | `Booking.customerId` (`ON DELETE SET NULL` when customer deletes account after active bookings finish) |
| `User` | `Booking` (Creator) | `1 : N` | `Booking.createdByUserId` (`ON DELETE RESTRICT` to preserve staff accountability) |
| `User` | `Inquiry` (Assigned Staff) | `1 : N` | `Inquiry.assignedStaffId` (`ON DELETE RESTRICT` while active inquiries remain assigned per `R-5.5b`) |
| `Service` | `ServiceImage` | `1 : N` | `ServiceImage.serviceId` (`ON DELETE CASCADE`) |
| `Service` | `ServiceSlotOverride` | `1 : N` | `ServiceSlotOverride.serviceId` (`ON DELETE CASCADE`) |
| `Service` | `BookingItem` | `1 : N` | `BookingItem.serviceId` (`ON DELETE RESTRICT`, forcing `isArchived = true` when bookings exist per `R-5.2b`) |
| `Booking` | `BookingItem` | `1 : N` | `BookingItem.bookingId` (`ON DELETE CASCADE`) |
| `Booking` | `BookingChangeRequest` | `1 : N` | `BookingChangeRequest.bookingId` (`ON DELETE CASCADE`) |
| `Booking` | `PaymentVerification` | `1 : N` | `PaymentVerification.bookingId` (`ON DELETE CASCADE`) |
| `Booking` | `WeatherAdvisoryBooking` | `1 : N` | `WeatherAdvisoryBooking.bookingId` (`ON DELETE CASCADE`) |
| `WeatherAdvisory` | `WeatherAdvisoryBooking` | `1 : N` | `WeatherAdvisoryBooking.advisoryId` (`ON DELETE CASCADE`) |

---

## 4. Aligned SSD Plan for Authenticate Access, Manage Account, and Manage Logs

### 4.1 Authenticate Access (`R-5.1a` Customer and `R-5.1b` Owner/Staff)

| SSD Scenario and R-5 Branch | Actor and Participants | `:System` and `:API` Signatures | Return Payload Variables | Combined Fragment Guards and Loop Variables |
| --- | --- | --- | --- | --- |
| **Customer Registration and Email Verification** (`R-5.1a`) | `:Customer`, `:System`, `:API` | `registerCustomerAccount(fullName: String, email: String, contactNumber: String, password: String, confirmPassword: String): OtpChallengeDTO`<br>`:System -) :API: sendVerificationOtp(targetEmail: String, otpCode: String, purpose: "RegistrationVerify")`<br>`verifyRegistrationOtp(email: String, otpCode: String): AuthResultDTO` | `registrationChallenge: OtpChallengeDTO`<br>`accountCreatedResult: AuthResultDTO` | `alt [isPasswordValid and isEmailAvailable]`<br>`loop [not isOtpVerified and otpAttempts < maxOtpAttempts]`<br>`opt [resendRequested and cooldownSecondsRemaining == 0]` |
| **Customer Login, Lockout, and 2FA OTP Loop** (`R-5.1a`) | `:Customer`, `:System`, `:API` | `authenticateUser(identifier: String, password: String): TwoFactorChallengeDTO`<br>`:System -) :API: sendTwoFactorOtp(targetEmail: String, otpCode: String, purpose: "LoginTwoFactor")`<br>`resendTwoFactorOtp(challengeId: String): OtpChallengeDTO`<br>`verifyTwoFactorOtp(challengeId: String, otpCode: String): SessionContextDTO` | `loginChallenge: TwoFactorChallengeDTO`<br>`sessionContext: SessionContextDTO` | `loop [not isAuthenticated and failedLoginAttempts < 3]`<br>`break [failedLoginAttempts >= 3]` (returns `lockoutUntil`)<br>`loop [not isTwoFactorVerified]`<br>`opt [resendRequested and cooldownSecondsRemaining == 0]` |
| **Owner and Staff Login, Failed-Attempt Logging, and Conditional First-Login Verification** (`R-5.1b`) | `:Owner` or `:Staff`, `:System`, `:API` | `authenticateStaffOrOwner(identifier: String, password: String): TwoFactorChallengeDTO`<br>`:System -) :API: sendVerificationOtp(targetEmail: String, otpCode: String, purpose: "FirstLoginVerify")`<br>`verifyFirstLoginOtp(challengeId: String, otpCode: String): OtpVerificationDTO`<br>`:System -) :API: sendTwoFactorOtp(targetEmail: String, otpCode: String, purpose: "LoginTwoFactor")`<br>`verifyTwoFactorOtp(challengeId: String, otpCode: String): SessionContextDTO` | `loginChallenge: TwoFactorChallengeDTO`<br>`dashboardSession: SessionContextDTO` | `alt [areCredentialsValid]` / `[else]` (records `AuditLog` with `AuthFailedLogin` and increments `failedLoginAttempts`)<br>`break [failedLoginAttempts >= 3]`<br>`opt [not user.isFirstLoginVerified]` |
| **Forgot Password Recovery** (`R-5.1a`, `R-5.1b`) | `:Customer`, `:Owner`, or `:Staff`, `:System`, `:API` | `requestPasswordResetOtp(email: String): OtpChallengeDTO`<br>`:System -) :API: sendPasswordResetOtp(targetEmail: String, otpCode: String, purpose: "PasswordReset")`<br>`verifyPasswordResetOtp(email: String, otpCode: String): ResetTokenDTO`<br>`resetAccountPassword(resetToken: String, newPassword: String, confirmPassword: String): OperationStatusDTO` | `resetChallenge: OtpChallengeDTO`<br>`resetVerificationToken: ResetTokenDTO`<br>`passwordResetStatus: OperationStatusDTO` | `alt [isEmailRegistered]`<br>`loop [not isResetOtpValid]`<br>`loop [not isNewPasswordValid or newPassword != confirmPassword]` |

### 4.2 Manage Account (`R-5.5a` Customer, `R-5.5b` Owner, and `R-5.5c` Staff)

| SSD Scenario and R-5 Branch | Actor and Participants | `:System` and `:API` Signatures | Return Payload Variables | Combined Fragment Guards and Loop Variables |
| --- | --- | --- | --- | --- |
| **Customer Profile, Password, and Email Update** (`R-5.5a`) | `:Customer`, `:System`, `:API` | `getPersonalAccount(userId: String): UserProfileDTO`<br>`updateCustomerAccount(userId: String, fullName: String, contactNumber: String, newEmail: String, newPassword: String, confirmPassword: String): AccountUpdateDTO`<br>`:System -) :API: sendEmailChangeOtp(targetEmail: String, otpCode: String, purpose: "EmailChangeVerify")`<br>`confirmCustomerEmailChange(userId: String, otpCode: String): UserProfileDTO` | `accountProfile: UserProfileDTO`<br>`updateOutcome: AccountUpdateDTO`<br>`updatedProfile: UserProfileDTO` | `opt [isPasswordChangeRequested]` (`[isPasswordRuleValid and newPassword == confirmPassword]`)<br>`alt [isEmailChanged]` (`loop [not isEmailOtpValid]`) |
| **Customer Account Deletion and Log Anonymization** (`R-5.5a`) | `:Customer`, `:System` | `deleteCustomerAccount(userId: String, confirmDeletion: Boolean): DeletionOutcomeDTO` | `deletionResult: DeletionOutcomeDTO` | `alt [activeBookingCount > 0]` (blocks deletion)<br>`[activeBookingCount == 0 and confirmDeletion]` (deletes `User`, sets `AuditLog.isActorAnonymized = true` and `actorUserId = null`, revokes `UserSession`) |
| **Owner Personal Account Update** (`R-5.5b`) | `:Owner`, `:System`, `:API` | `getPersonalAccount(userId: String): UserProfileDTO`<br>`updateOwnerPersonalAccount(userId: String, fullName: String, email: String, contactNumber: String, currentPassword: String, newPassword: String, confirmPassword: String): UserProfileDTO`<br>`:System -) :API: sendSecurityChangeNotice(targetEmail: String, changeSummary: String)` | `ownerProfile: UserProfileDTO`<br>`updatedOwnerProfile: UserProfileDTO` | `opt [isPasswordChangeRequested]` (`[isCurrentPasswordValid and isNewPasswordValid]` revokes other `UserSession` records and sends `:API` security email) |
| **Owner Staff Account CRUD** (`R-5.5b`) | `:Owner`, `:System` | `listStaffAccounts(): List<UserProfileDTO>`<br>`registerStaffAccount(fullName: String, username: String, email: String, contactNumber: String, initialPassword: String): UserProfileDTO`<br>`updateStaffAccount(staffUserId: String, fullName: String, email: String, contactNumber: String, accountStatus: AccountStatus): UserProfileDTO`<br>`deleteStaffAccount(staffUserId: String, confirmDeletion: Boolean): OperationStatusDTO` | `staffAccounts: List<UserProfileDTO>`<br>`createdStaff: UserProfileDTO`<br>`updatedStaff: UserProfileDTO`<br>`staffDeletionResult: OperationStatusDTO` | `alt [staffAccounts.isEmpty()]`<br>`alt [isInputValid and isEmailUnique]`<br>`alt [activeAssignedInquiries > 0 or activeAssignedBookings > 0]` (blocks Staff deletion) |
| **Staff Personal Account Update** (`R-5.5c`) | `:Staff`, `:System`, `:API` | `getPersonalAccount(userId: String): UserProfileDTO`<br>`requestStaffEmailChangeOtp(userId: String, newEmail: String): OtpChallengeDTO`<br>`:System -) :API: sendEmailChangeOtp(targetEmail: String, otpCode: String, purpose: "EmailChangeVerify")`<br>`updateStaffPersonalAccount(userId: String, fullName: String, contactNumber: String, newEmail: String, emailOtpCode: String, currentPassword: String, newPassword: String, confirmPassword: String): UserProfileDTO`<br>`:System -) :API: sendSecurityChangeNotice(targetEmail: String, changeSummary: String)` | `staffProfile: UserProfileDTO`<br>`otpChallenge: OtpChallengeDTO`<br>`updatedStaffProfile: UserProfileDTO` | `alt [hasFieldChanges]`<br>`opt [isEmailChanged]` (`[isEmailAvailable]` and `loop [not isOtpValid]`)<br>`opt [isEmailChanged or isPasswordChanged]` (`[isCurrentPasswordValid]`)<br>`opt [isPasswordChanged]` (revokes other sessions and sends `:API` notice) |

### 4.3 Manage Logs (`R-5.6` Owner)

| SSD Scenario and R-5 Branch | Actor and Participants | `:System` Signatures | Return Payload Variables | Combined Fragment Guards and Loop Variables |
| --- | --- | --- | --- | --- |
| **View Staff Audit Logs and Details** (`R-5.6`) | `:Owner`, `:System` | `getStaffAuditLogs(filterActionType: String, startDate: Date, endDate: Date): List<AuditLogSummaryDTO>`<br>`getAuditLogDetails(auditLogId: String): AuditLogDetailDTO` | `auditLogEntries: List<AuditLogSummaryDTO>`<br>`auditLogDetail: AuditLogDetailDTO` | `alt [auditLogEntries.isEmpty()]`<br>`loop [continueViewingLogs]` |
| **Download Staff Audit Logs** (`R-5.6`) | `:Owner`, `:System` | `exportStaffAuditLogs(exportFormat: String, filterActionType: String, startDate: Date, endDate: Date): FileDownloadDTO` | `exportedLogFile: FileDownloadDTO` | `opt [confirmDownload]`<br>`loop [not isFileGenerated and retryDownload]` |

---

## 5. Aligned SSD Plan for Manage Services and Manage Inquiries

### 5.1 Manage Services (`R-5.2a` Customer and `R-5.2b` Owner/Staff)

| SSD Scenario and R-5 Branch | Actor and Participants | `:System` Signatures | Return Payload Variables | Combined Fragment Guards and Loop Variables |
| --- | --- | --- | --- | --- |
| **Customer Catalog Browsing and Multi-Criteria Filtering** (`R-5.2a`, `FR-SC-01`, `FR-SC-02`) | `:Customer`, `:System` | `getServiceCatalog(): List<ServiceCardDTO>`<br>`filterServiceCatalog(category: ServiceCategory, minBudget: Decimal, maxBudget: Decimal, maxDurationMinutes: Int, ageSuitability: String): List<ServiceCardDTO>` | `serviceCatalog: List<ServiceCardDTO>`<br>`filteredServices: List<ServiceCardDTO>` | `alt [serviceCatalog.isEmpty()]`<br>`opt [applyCatalogFilter]` (`alt [filteredServices.isEmpty()]` resets filter) |
| **Customer Service Details and Slot/Pax Availability Check** (`R-5.2a`, `FR-SC-04`, `FR-SC-07`) | `:Customer`, `:System` | `getServiceDetails(serviceId: String): ServiceDetailDTO`<br>`checkServiceSlotAvailability(serviceId: String, slotDate: Date, slotTime: String, requestedPax: Int): SlotAvailabilityDTO` | `serviceDetail: ServiceDetailDTO` (includes `images`, `inclusions`, `slotBadges`)<br>`slotCheckResult: SlotAvailabilityDTO` | `loop [not isSlotSelectionValid]` (`alt [slotCheckResult.isManuallyFull or slotCheckResult.remainingSlots == 0]` / `[slotCheckResult.remainingSlots < requestedPax]` / `[else]` allows proceeding to booking) |
| **Owner and Staff Search, Category Filter, and Capacity Toggle** (`R-5.2b`, `FR-SC-05`, `FR-SC-06`) | `:Owner` or `:Staff`, `:System` | `getManageableServices(): List<ServiceAdminDTO>`<br>`searchServices(keyword: String): List<ServiceAdminDTO>`<br>`filterServicesByCategory(category: ServiceCategory): List<ServiceAdminDTO>`<br>`lookupSlotCapacity(serviceId: String, slotDate: Date, slotTime: String, requestedPax: Int): SlotCapacityWarningDTO`<br>`toggleSlotCapacity(serviceId: String, slotDate: Date, slotTime: String, isManuallyFull: Boolean): SlotOverrideDTO` | `servicesList: List<ServiceAdminDTO>`<br>`matchingServices: List<ServiceAdminDTO>`<br>`slotLookupResult: SlotCapacityWarningDTO`<br>`updatedSlotState: SlotOverrideDTO` | `alt [searchOrFilterMode == "Search"]` / `[searchOrFilterMode == "Filter"]`<br>`opt [toggleCapacityRequested]` (updates `ServiceSlotOverride.isManuallyFull` and reflects immediately on customer catalog) |
| **Owner-Only Service Add, Update, and Remove/Archive** (`R-5.2b`, `FR-AC-03`) | `:Owner`, `:System` | `createService(serviceInput: ServiceInputDTO): ServiceAdminDTO`<br>`updateService(serviceId: String, serviceInput: ServiceInputDTO): ServiceAdminDTO`<br>`removeOrArchiveService(serviceId: String, archiveIfActiveBookingsExist: Boolean): ServiceRemovalDTO` | `createdService: ServiceAdminDTO`<br>`updatedService: ServiceAdminDTO`<br>`removalOutcome: ServiceRemovalDTO` | `alt [actorRole != "Owner"]` (rejects access)<br>`alt [hasActiveBookings and not archiveIfActiveBookingsExist]` (returns error)<br>`[hasActiveBookings and archiveIfActiveBookingsExist]` (sets `Service.isArchived = true` and writes `AuditLog`)<br>`[not hasActiveBookings]` (deletes `Service` and writes `AuditLog`) |

### 5.2 Manage Inquiries (`R-5.4a` Customer and `R-5.4b` Owner/Staff)

| SSD Scenario and R-5 Branch | Actor and Participants | `:System` and `:API` Signatures | Return Payload Variables | Combined Fragment Guards and Loop Variables |
| --- | --- | --- | --- | --- |
| **Customer FAQ Lookup and Inquiry Submission** (`R-5.4a`, `FR-IQ-01`, `FR-IQ-02`) | `:Customer`, `:System`, `:API` | `getFaqEntries(): List<FaqEntryDTO>`<br>`submitCustomerInquiry(senderEmail: String, subject: String, messageBody: String, customerId: String): InquiryConfirmationDTO`<br>`:System -) :API: sendStaffInquiryAlert(inquiryId: String, senderEmail: String, subject: String)`<br>`:System -) :API: sendCustomerInquiryReceipt(senderEmail: String, inquiryId: String, expectedReplyWindow: String)` | `faqList: List<FaqEntryDTO>`<br>`inquiryReceipt: InquiryConfirmationDTO` | `opt [browseFaqFirst]` (`loop [checkAnotherFaq]`)<br>`alt [areInquiryFieldsValid and isEmailFormatValid]` (saves `Inquiry` with `status = "Pending"`, dispatches `:API` receipt stating expected reply time without `S5.1` reply-speed claims) |
| **Customer Post-Trip Review Submission** (`FR-IQ-03`) | `:Customer`, `:System` | `submitPostTripReview(bookingId: String, serviceId: String, rating: Int, commentText: String, photoUrl: String, experienceDate: Date): ReviewDTO` | `reviewConfirmation: ReviewDTO` | `alt [booking.status == "Done" and booking.customerId == actorUserId]` |
| **Owner and Staff Inquiry Inspection, Assignment, Response, Closure, and Deletion** (`R-5.4b`, `NFR-REL-03`) | `:Owner` or `:Staff`, `:System`, `:API` | `getInquiriesList(): List<InquirySummaryDTO>`<br>`openInquiryDetails(inquiryId: String): InquiryDetailDTO`<br>`assignInquiryStaff(inquiryId: String, assignedStaffId: String): InquiryDetailDTO`<br>`respondToInquiry(inquiryId: String, responseBody: String): InquiryReplyStatusDTO`<br>`:System -) :API: sendInquiryReplyEmail(recipientEmail: String, subject: String, responseBody: String)`<br>`retryInquiryReplyEmail(inquiryId: String): InquiryReplyStatusDTO`<br>`closeInquiry(inquiryId: String): InquiryDetailDTO`<br>`deleteInquiry(inquiryId: String, confirmUnansweredDelete: Boolean): OperationStatusDTO` | `inquiries: List<InquirySummaryDTO>`<br>`inquiryDetail: InquiryDetailDTO` (sets `isRead = true`)<br>`assignmentResult: InquiryDetailDTO`<br>`replyDispatchResult: InquiryReplyStatusDTO`<br>`closureResult: InquiryDetailDTO`<br>`deletionResult: OperationStatusDTO` | `alt [action == "Assign"]` (logs `AuditLog`)<br>`[action == "Respond"]` (`opt [emailDispatchStatus == "Failed" and retryEmail]` logs `EmailDispatchLog`)<br>`[action == "Close"]` (sets `status = "Closed"` and logs `AuditLog`)<br>`[action == "Delete"]` (`alt [actorRole == "Owner"]` with `opt [inquiry.status != "Answered"]` warning) |

---

## 6. Aligned SSD Plan for Manage Booking

### 6.1 Customer Booking Intake, Pending Management, Payment Proof, and Confirmed Requests (`R-5.3a`)

| SSD Scenario and R-5 Branch | Actor and Participants | `:System` and `:API` Signatures | Return Payload Variables | Combined Fragment Guards and Loop Variables |
| --- | --- | --- | --- | --- |
| **Profile Contact Validation and Iterative Itinerary Builder** (`R-5.3a`, `FR-SC-03`, `FR-BK-01`) | `:Customer`, `:System` | `getCustomerBookingDashboard(customerId: String): CustomerBookingOverviewDTO`<br>`validateOrUpdateBookingContact(customerId: String, guestFullName: String, guestEmail: String, guestContactNumber: String): GuestContactDTO`<br>`addBookingItineraryItem(draftSessionId: String, serviceId: String, scheduledDate: Date, scheduledTime: String, paxCount: Int, roomTypeName: String, roomQuantity: Int, guestsPerRoom: Int): DraftItineraryDTO` | `customerBookings: CustomerBookingOverviewDTO`<br>`validatedContact: GuestContactDTO`<br>`currentItinerary: DraftItineraryDTO` | `loop [hasMissingContactDetails]`<br>`loop [itineraryAction == "AddAnotherItem"]`<br>`opt [itineraryAction == "Cancel" and confirmDiscard]` |
| **Price/Payment Summary Gate and Pending Booking Submission** (`R-5.3a`, `FR-BK-02`, `FR-PY-01`, `FR-UP-06` to `FR-UP-08`) | `:Customer`, `:System`, `:API` | `previewBookingSummaryAndPaymentTerms(draftSessionId: String): BookingPaymentSummaryDTO`<br>`submitBookingRequest(draftSessionId: String, hotelName: String, hotelAddress: String, hasReviewedPaymentTerms: Boolean): BookingDetailDTO`<br>`:System -) :API: sendBookingRequestAcknowledgment(guestEmail: String, bookingReference: String, estimatedReviewWindow: String, paymentMethodsSummary: String)` | `paymentPreview: BookingPaymentSummaryDTO`<br>`submittedBooking: BookingDetailDTO` | `alt [hasReviewedPaymentTerms and areRequiredFieldsComplete]` (creates `Booking` in `Pending` status, sets `depositRequired` and `depositAmount` if hotel item included, updates staff dashboard view per `FR-UP-07`, and dispatches `:API` acknowledgment per `FR-UP-06`, `FR-UP-08`, and `FR-PY-03`) |
| **Customer Pending Request Edit, Cancel, and Proof of Payment Upload** (`R-5.3a`, `FR-PY-02`) | `:Customer`, `:System` | `updatePendingBookingRequest(bookingId: String, updatedItems: List<BookingItemInputDTO>, totalPaxCount: Int): BookingDetailDTO`<br>`cancelPendingBookingRequest(bookingId: String, cancellationReason: String): BookingDetailDTO`<br>`uploadPaymentProof(bookingId: String, paymentChannel: String, proofFileUrl: String): PaymentVerificationDTO` | `updatedRequest: BookingDetailDTO`<br>`cancelledRequest: BookingDetailDTO`<br>`paymentProofRecord: PaymentVerificationDTO` | `alt [booking.status == "Pending"]` (updates staff table automatically per `FR-UP-07`)<br>`opt [uploadProofRequested]` (stores `proofFileUrl` without card/CVV data per `FR-PY-02` and `FR-PY-05`) |
| **Customer Confirmed Booking Reschedule or Cancellation Request** (`R-5.3a`) | `:Customer`, `:System`, `:API` | `submitBookingChangeRequest(bookingId: String, requestType: ChangeRequestType, requestedStartDate: Date, requestedTime: String, requestedPaxCount: Int, requestedServiceId: String, reasonText: String): BookingChangeRequestDTO`<br>`:System -) :API: sendStaffChangeRequestAlert(bookingReference: String, requestType: ChangeRequestType)` | `changeRequestResult: BookingChangeRequestDTO` | `alt [booking.status == "Confirmed" and confirmRequest]` (saves `BookingChangeRequest` with `status = "Pending"` while keeping confirmed `Booking` intact until reviewed) |

### 6.2 Owner and Staff Booking Dashboard, Approvals, Hotel Deposits, and Creation (`R-5.3b`)

| SSD Scenario and R-5 Branch | Actor and Participants | `:System` and `:API` Signatures | Return Payload Variables | Combined Fragment Guards and Loop Variables |
| --- | --- | --- | --- | --- |
| **Dashboard Retrieval, Search/Sort, Standby Tab, and 24-Hour Highlights** (`R-5.3b`, `FR-BK-04` to `FR-BK-08`, `FR-DB-01`, `FR-DB-02`) | `:Owner` or `:Staff`, `:System` | `getStaffBookingDashboard(searchQuery: String, sortBy: String, filterTab: String): StaffBookingDashboardDTO` | `bookingDashboard: StaffBookingDashboardDTO` (contains `bookings` with `isUpdatedWithin24Hours`, `hasIncompleteFields`, `daysWaiting`, and `isSupplierFollowUpOverdue`) | `opt [filterTab == "StandbyOrIncomplete"]` (orders by `createdAt` ascending per `FR-BK-07`) |
| **Pending Request Review: Approve, Reject, or Suggest Alternate Slot** (`R-5.3b`, `FR-UP-09`) | `:Owner` or `:Staff`, `:System`, `:API` | `approveBookingRequest(bookingId: String, changeRequestId: String): BookingDetailDTO`<br>`rejectBookingRequest(bookingId: String, changeRequestId: String, rejectionReason: String): BookingDetailDTO`<br>`suggestAlternativeSlot(bookingId: String, changeRequestId: String, suggestedDate: Date, suggestedTime: String, notes: String): BookingDetailDTO`<br>`:System -) :API: sendBookingDecisionEmail(guestEmail: String, bookingReference: String, decisionStatus: String, nextStepsDetails: String)` | `decisionOutcome: BookingDetailDTO`<br>`suggestionOutcome: BookingDetailDTO` | `alt [reviewAction == "SuggestSlot"]` (saves `suggestedDate`/`suggestedTime` on `BookingChangeRequest` and keeps `Pending`)<br>`[reviewAction == "Reject" and confirmRejection]` (sets `Rejected`, stores `rejectionReason`, sends `:API` email)<br>`[reviewAction == "Approve"]` (`alt [depositRequired]` sets `AwaitingDeposit` and holds slots, `[else]` sets `Confirmed`, sets `paymentStatus = "PaidOnArrival"` for cash-on-arrival items, writes `AuditLog`, sends `:API` outcome) |
| **Confirmed Booking Edit, Cancel, Completion, and Owner-Only Hotel Deposit Verification** (`R-5.3b`, `FR-PY-04`, `NFR-AUDIT-01`, `NFR-AUDIT-02`) | `:Owner` or `:Staff`, `:System`, `:API` | `updateConfirmedBooking(bookingId: String, updatedItems: List<BookingItemInputDTO>, totalPaxCount: Int): BookingDetailDTO`<br>`cancelConfirmedBooking(bookingId: String, cancellationReason: String): BookingDetailDTO`<br>`markBookingDone(bookingId: String): BookingDetailDTO`<br>`verifyHotelDepositProof(bookingId: String, paymentVerificationId: String, isProofValid: Boolean, verificationNotes: String): PaymentVerificationDTO`<br>`:System -) :API: sendBookingUpdateOrDepositEmail(guestEmail: String, bookingReference: String, updatedStatus: String, details: String)` | `updatedBooking: BookingDetailDTO`<br>`completedBooking: BookingDetailDTO`<br>`depositVerificationResult: PaymentVerificationDTO` | `alt [action == "Edit"]` (`[areDetailsValid and hasSlotCapacity]`)<br>`[action == "Cancel"]` (releases reserved slots)<br>`[action == "MarkDone"]` (`[isServiceCompleted]` sets `status = "Done"`)<br>`[action == "VerifyPayment"]` (`alt [depositRequired and actorRole == "Owner"]` sets `Verified`, `paymentStatus = "DepositVerified"`, `status = "Confirmed"`, or `Invalid` and keeps `AwaitingDeposit`, logs `verifiedByUserId` and `verifiedAt`) |
| **Staff/Owner Booking Creation on Behalf of Customer** (`R-5.3b`, `FR-BK-09`) | `:Owner` or `:Staff`, `:System`, `:API` | `createBookingOnBehalfOfCustomer(customerId: String, guestFullName: String, guestEmail: String, guestContactNumber: String, hotelName: String, hotelAddress: String, items: List<BookingItemInputDTO>, hasReviewedPaymentTerms: Boolean): BookingDetailDTO`<br>`:System -) :API: sendBookingRequestAcknowledgment(guestEmail: String, bookingReference: String, estimatedReviewWindow: String, paymentMethodsSummary: String)` | `createdBooking: BookingDetailDTO` | `loop [hasMoreItems]` (`[hasSufficientSlotCapacity]`)<br>`alt [areAllRequiredDetailsComplete and hasReviewedPaymentTerms]` (saves `Pending` booking with nullable `customerId` for walk-ins, writes `AuditLog`, dispatches `:API` acknowledgment) |

### 6.3 Batch Schedule Updates and Coast Guard Water-Activity Advisories (`R-5.3c`)

| SSD Scenario and R-5 Branch | Actor and Participants | `:System` and `:API` Signatures | Return Payload Variables | Combined Fragment Guards and Loop Variables |
| --- | --- | --- | --- | --- |
| **Checkbox Multi-Select Batch Status or Date Update** (`R-5.3c`, `FR-UP-01`, `FR-UP-02`) | `:Owner` or `:Staff`, `:System`, `:API` | `applyBatchBookingUpdate(selectedBookingIds: List<String>, newStatus: BookingStatus, newScheduledDate: Date): BatchUpdateOutcomeDTO`<br>`:System -) :API: sendBatchBookingUpdateNotifications(affectedBookings: List<BookingNotificationDTO>, updateSummary: String)` | `batchUpdateResult: BatchUpdateOutcomeDTO` | `alt [not selectedBookingIds.isEmpty()]` (updates all selected `Booking` records in one action, writes `AuditLog`, dispatches one `:API` broadcast batch) |
| **Weather-Cancelled Date Lookup and Coast Guard Water-Activity Advisory Broadcast** (`R-5.3c`, `FR-UP-03`, `FR-UP-04`, `FR-CX-01`, `FR-CX-03`) | `:Owner` or `:Staff`, `:System`, `:API` | `findBookingsAffectedByWeatherDates(cancelledStartDate: Date, cancelledEndDate: Date): List<BookingSummaryDTO>`<br>`createAndBroadcastCoastGuardAdvisory(title: String, affectedServiceIds: List<String>, affectedStartDate: Date, affectedEndDate: Date, preserveNonWaterPackageItems: Boolean, advisoryNotes: String): WeatherAdvisoryOutcomeDTO`<br>`:System -) :API: sendCoastGuardAdvisoryBroadcast(advisoryId: String, affectedRecipients: List<BookingNotificationDTO>, itineraryOptionsText: String)` | `highlightedBookings: List<BookingSummaryDTO>`<br>`advisoryBroadcastResult: WeatherAdvisoryOutcomeDTO` | `opt [preserveNonWaterPackageItems]` (marks water `BookingItem` rows `SuspendedByAdvisory` while keeping transfer, hotel, and land `BookingItem` rows `Active` per `FR-CX-03`, and sets `refundStatus = "PendingReview"`) |
| **Advisory Refund Label Tracking, Mandatory Resolution, and Owner Grouped Counts** (`R-5.3c`, `FR-CX-02`, `FR-CX-04`, `FR-DB-03`) | `:Owner` or `:Staff`, `:System` | `updateAdvisoryBookingResolution(advisoryId: String, bookingId: String, resolutionStatus: BookingStatus, refundStatus: RefundStatus): AdvisoryBookingDTO`<br>`getOwnerAdvisoryDashboardSummary(advisoryId: String): AdvisoryDashboardCountsDTO` | `resolvedAdvisoryBooking: AdvisoryBookingDTO`<br>`advisoryGroupCounts: AdvisoryDashboardCountsDTO` (`rescheduledCount`, `refundedCount`, `unresolvedCount`) | `alt [resolutionStatus in ["Rescheduled", "Refunded", "Cancelled"]]` (prevents `Confirmed` state per `FR-CX-04` and updates `refundStatus` label without automated refund math per `S13.2`) |

---

## 7. Cross-Artifact Verification, Operation Contracts, and Guard-Rail Audit

### 7.1 Consolidated ERD-to-SSD Alignment Matrix

| SSD Operation Signature | Participant Flow | Target ERD Entities and Columns | R-5 Ref | Requirements Trace |
| --- | --- | --- | --- | --- |
| `registerCustomerAccount(...)` / `verifyRegistrationOtp(...)` | `:Customer -> :System -) :API` | `User` (`role="Customer"`, `isEmailVerified`), `OtpToken` (`purpose="RegistrationVerify"`) | `R-5.1a` | `FR-AC-03`, `NFR-SEC-04`, `NFR-REL-03` |
| `authenticateUser(...)` / `authenticateStaffOrOwner(...)` / `verifyTwoFactorOtp(...)` | `:Customer` / `:Owner` / `:Staff -> :System -) :API` | `User` (`failedLoginAttempts`, `lockoutUntil`, `isFirstLoginVerified`), `OtpToken`, `UserSession`, `AuditLog` (`AuthFailedLogin`) | `R-5.1a`, `R-5.1b` | `FR-AC-01`, `FR-AC-03`, `NFR-SEC-04` |
| `requestPasswordResetOtp(...)` / `resetAccountPassword(...)` | All Actors `-> :System -) :API` | `User` (`passwordHash`), `OtpToken` (`purpose="PasswordReset"`), `UserSession` (`isRevoked`) | `R-5.1a`, `R-5.1b` | `FR-AC-02`, `NFR-SEC-04` |
| `getServiceCatalog()` / `filterServiceCatalog(...)` / `checkServiceSlotAvailability(...)` | `:Customer -> :System` | `Service` (`category`, `basePrice`, `durationMinutes`, `ageSuitability`, `maxCapacityPerSlot`, `isArchived`), `ServiceImage`, `ServiceSlotOverride`, `BookingItem` | `R-5.2a` | `FR-SC-01`, `FR-SC-02`, `FR-SC-04`, `FR-SC-07`, `FR-IQ-04` |
| `lookupSlotCapacity(...)` / `toggleSlotCapacity(...)` | `:Owner` / `:Staff -> :System` | `Service` (`maxCapacityPerSlot`), `ServiceSlotOverride` (`isManuallyFull`, `updatedByUserId`), `BookingItem` | `R-5.2b` | `FR-SC-05`, `FR-SC-06`, `FR-SC-07` |
| `createService(...)` / `updateService(...)` / `removeOrArchiveService(...)` | `:Owner -> :System` | `Service` (`isArchived`, `updatedByUserId`), `ServiceImage`, `AuditLog` (`ServiceCreate`, `ServiceUpdate`, `ServiceArchive`, `ServiceDelete`) | `R-5.2b` | `FR-AC-03`, `FR-SC-01` |
| `addBookingItineraryItem(...)` / `previewBookingSummaryAndPaymentTerms(...)` / `submitBookingRequest(...)` | `:Customer -> :System -) :API` | `Booking` (`status="Pending"`, `totalAmount`, `depositRequired`, `depositAmount`, `hotelName`, `hotelAddress`, `lastActivityUpdatedAt`), `BookingItem` (`roomQuantity`, `guestsPerRoom`), `EmailDispatchLog` | `R-5.3a` | `FR-SC-03`, `FR-BK-01` to `FR-BK-03`, `FR-BK-05`, `FR-PY-01`, `FR-PY-03`, `FR-UP-06` to `FR-UP-08` |
| `uploadPaymentProof(...)` / `submitBookingChangeRequest(...)` | `:Customer -> :System -) :API` | `PaymentVerification` (`proofFileUrl`, `paymentChannel`), `BookingChangeRequest` (`requestType`, `requestedTime`, `status="Pending"`) | `R-5.3a` | `FR-PY-02`, `FR-PY-05`, `NFR-PRIV-02` |
| `getStaffBookingDashboard(...)` / `approveBookingRequest(...)` / `rejectBookingRequest(...)` / `suggestAlternativeSlot(...)` | `:Owner` / `:Staff -> :System -) :API` | `Booking` (`status`, `depositStatus`, `paymentStatus`, `hasIncompleteFields`, `supplierFollowUpDueAt`, `lastActivityUpdatedAt`), `BookingChangeRequest` (`suggestedDate`, `suggestedTime`, `rejectionReason`), `AuditLog` | `R-5.3b` | `FR-BK-04` to `FR-BK-08`, `FR-UP-05`, `FR-UP-09`, `FR-DB-01`, `FR-DB-02`, `NFR-AUDIT-01` |
| `verifyHotelDepositProof(...)` | `:Owner -> :System -) :API` | `PaymentVerification` (`verificationStatus`, `verifiedByUserId`, `verifiedAt`), `Booking` (`depositStatus`, `paymentStatus`, `status="Confirmed"`), `AuditLog` | `R-5.3b` | `FR-PY-04`, `FR-PY-05`, `FR-AC-04`, `NFR-AUDIT-02` |
| `createBookingOnBehalfOfCustomer(...)` / `updateConfirmedBooking(...)` / `markBookingDone(...)` | `:Owner` / `:Staff -> :System -) :API` | `Booking` (`customerId` nullable, `createdByUserId`, `status="Done"`, `lastActivityUpdatedAt`), `BookingItem`, `AuditLog` | `R-5.3b` | `FR-BK-09`, `NFR-AUDIT-01` |
| `applyBatchBookingUpdate(...)` / `createAndBroadcastCoastGuardAdvisory(...)` / `updateAdvisoryBookingResolution(...)` | `:Owner` / `:Staff -> :System -) :API` | `WeatherAdvisory`, `WeatherAdvisoryBooking` (`preservesNonWaterItems`, `resolutionStatus`), `Booking` (`status`, `refundStatus`), `BookingItem` (`itemStatus`), `AuditLog` | `R-5.3c` | `FR-UP-01` to `FR-UP-04`, `FR-CX-01` to `FR-CX-04`, `FR-DB-03` |
| `getFaqEntries()` / `submitCustomerInquiry(...)` / `submitPostTripReview(...)` | `:Customer -> :System -) :API` | `FaqEntry`, `Inquiry` (`status="Pending"`), `CustomerReview`, `EmailDispatchLog` | `R-5.4a` | `FR-IQ-01`, `FR-IQ-02`, `FR-IQ-03`, `NFR-REL-03` |
| `openInquiryDetails(...)` / `assignInquiryStaff(...)` / `respondToInquiry(...)` / `closeInquiry(...)` / `deleteInquiry(...)` | `:Owner` / `:Staff -> :System -) :API` | `Inquiry` (`isRead`, `assignedStaffId`, `responseBody`, `status`), `EmailDispatchLog`, `AuditLog` | `R-5.4b` | `FR-AC-03`, `NFR-REL-03` |
| `updateCustomerAccount(...)` / `deleteCustomerAccount(...)` | `:Customer -> :System -) :API` | `User`, `OtpToken`, `UserSession`, `AuditLog` (`actorUserId=null`, `isActorAnonymized=true`, `actorDisplayLabel="Deleted Customer"`) | `R-5.5a` | `FR-AC-03`, `FR-AC-04` |
| `updateOwnerPersonalAccount(...)` / `registerStaffAccount(...)` / `deleteStaffAccount(...)` / `updateStaffPersonalAccount(...)` | `:Owner` / `:Staff -> :System -) :API` | `User`, `OtpToken`, `UserSession` (`isRevoked=true`), `AuditLog`, `EmailDispatchLog` | `R-5.5b`, `R-5.5c` | `FR-AC-03`, `NFR-SEC-04` |
| `getStaffAuditLogs(...)` / `exportStaffAuditLogs(...)` | `:Owner -> :System` | `AuditLog` (`auditLogId`, `actorRole`, `actionType`, `targetEntityId`, `createdAt`) | `R-5.6` | `FR-AC-03`, `NFR-AUDIT-01`, `NFR-AUDIT-02` |

### 7.2 Larman-Style Operation Contracts for Key `:System` Operations

1. **`submitBookingRequest(draftSessionId: String, hotelName: String, hotelAddress: String, hasReviewedPaymentTerms: Boolean): BookingDetailDTO`**
   * **Preconditions:** Customer is authenticated with `UserRole == "Customer"`, contact details (`guestFullName`, `guestEmail`, `guestContactNumber`) are complete, `draftSessionId` contains at least one valid `BookingItem`, and `hasReviewedPaymentTerms` is `true`.
   * **Postconditions:** A `Booking` instance was created with `status = "Pending"`, `depositRequired` and `depositAmount` computed if a hotel item exists, `lastActivityUpdatedAt` set to current timestamp, and `hasIncompleteFields` evaluated. Associated `BookingItem` instances were persisted with `itemStatus = "Active"`. An asynchronous reservation and acknowledgment dispatch was queued to `:API` and logged in `EmailDispatchLog`.

2. **`approveBookingRequest(bookingId: String, changeRequestId: String): BookingDetailDTO`**
   * **Preconditions:** Actor is authenticated with `UserRole` in `["Owner", "Staff"]`, target `Booking` (or `BookingChangeRequest`) exists in `Pending` status, and requested slots have sufficient remaining capacity.
   * **Postconditions:** If `depositRequired` is `false`, `Booking.status` was updated to `"Confirmed"`, `Booking.paymentStatus` was set to `"PaidOnArrival"` for arrival-paid items, and slot availability reflected the confirmed pax count. If `depositRequired` is `true`, `Booking.status` was updated to `"AwaitingDeposit"`, `Booking.depositStatus` was set to `"AwaitingDeposit"`, `Booking.paymentStatus` was set to `"AwaitingDeposit"`, and rooms/slots were held. An `AuditLog` entry (`BookingStatusChange`) was recorded with `actorUserId` and timestamp, and an approval outcome email was dispatched to `:API`.

3. **`verifyHotelDepositProof(bookingId: String, paymentVerificationId: String, isProofValid: Boolean, verificationNotes: String): PaymentVerificationDTO`**
   * **Preconditions:** Actor is authenticated with `UserRole == "Owner"` (`R-5.3b`), and `Booking.depositStatus` is `"AwaitingDeposit"` or `"ProofSubmitted"`.
   * **Postconditions:** `PaymentVerification.verificationStatus` was set to `"Verified"` (when `isProofValid` is `true`) or `"Invalid"` (when `false`), with `verifiedByUserId` and `verifiedAt` recorded (`NFR-AUDIT-02`). When valid, `Booking.depositStatus` was updated to `"Verified"`, `Booking.paymentStatus` was updated to `"DepositVerified"`, and `Booking.status` transitioned to `"Confirmed"`. An `AuditLog` entry (`DepositVerify`) was created and a notification was dispatched to `:API`.

4. **`createAndBroadcastCoastGuardAdvisory(title: String, affectedServiceIds: List<String>, affectedStartDate: Date, affectedEndDate: Date, preserveNonWaterPackageItems: Boolean, advisoryNotes: String): WeatherAdvisoryOutcomeDTO`**
   * **Preconditions:** Actor is authenticated with `UserRole` in `["Owner", "Staff"]`, and at least one water-activity `Service` and valid date range were supplied.
   * **Postconditions:** A `WeatherAdvisory` instance was created. Matching `Booking` records containing affected water activities within `[affectedStartDate, affectedEndDate]` were linked via `WeatherAdvisoryBooking` with `preservesNonWaterItems = true`. Affected water `BookingItem` records were marked `"SuspendedByAdvisory"` while hotel, airport transfer, and land `BookingItem` records remained `"Active"`, and `Booking.refundStatus` was set to `"PendingReview"`. A single-click broadcast notification was dispatched to `:API` for all affected guests, and an `AuditLog` entry (`AdvisoryBroadcast`) was recorded.

5. **`toggleSlotCapacity(serviceId: String, slotDate: Date, slotTime: String, isManuallyFull: Boolean): SlotOverrideDTO`**
   * **Preconditions:** Actor is authenticated with `UserRole` in `["Owner", "Staff"]`, and `serviceId` references a non-archived `Service`.
   * **Postconditions:** A `ServiceSlotOverride` record for `(serviceId, slotDate, slotTime)` was created or updated with `isManuallyFull` and `updatedByUserId`, immediately updating the read-only capacity badge exposed to `:Customer`.

6. **`deleteCustomerAccount(userId: String, confirmDeletion: Boolean): DeletionOutcomeDTO`**
   * **Preconditions:** Actor is authenticated as `:Customer` matching `userId`, `confirmDeletion` is `true`, and the customer has zero `Booking` records in `Pending`, `AwaitingDeposit`, or `Confirmed` status.
   * **Postconditions:** All `AuditLog` records referencing `userId` had `actorDisplayLabel` overwritten to `"Deleted Customer"`, `isActorAnonymized` set to `true`, and `actorUserId` set to `null`. Active `UserSession` records were revoked and the `User` personal record was deleted.

### 7.3 Critical Architectural Rules and Deliverable Compliance Audit

* **Referential Integrity on Account Deletion (`R-5.5a` vs `R-5.5b`):** Deleting a Customer account anonymizes `AuditLog` entries via `ON DELETE SET NULL` on `AuditLog.actorUserId` rather than cascade-deleting audit trails. Deleting a Staff account is blocked via `ON DELETE RESTRICT` when `Inquiry.assignedStaffId` or active bookings reference that staff member, preserving historical audit accountability (`NFR-AUDIT-01`, `NFR-AUDIT-02`).
* **Service Archival vs Hard Deletion (`R-5.2b`):** Because `BookingItem.serviceId` enforces `ON DELETE RESTRICT`, services with existing bookings use soft-archival (`Service.isArchived = true`) instead of physical deletion.
* **Confirmed Booking Mutation Isolation (`R-5.3a` and `R-5.3b`):** Customer edits to `Pending` bookings update `Booking` and `BookingItem` directly, whereas customer edits or cancellations on `Confirmed` bookings write to `BookingChangeRequest` (with structured `suggestedDate` and `suggestedTime` support for staff counter-proposals) so the confirmed reservation stays intact until approved.
* **Black-Box SSD Purity and Client A Anonymization:** Every operation signature belongs strictly to `:System` or `:API`, with zero UI event names, controller classes, or database table lifelines, and all schema descriptions, operation contracts, and traceability tables refer exclusively to **Client A**.
* **Guard-Rail and Formatting Enforcement:** `S5.1` (reply-speed framing), `S4.2` (app-switching framing), `S13.2` (automated refund amount math), and `S9.5` (interactive preset cancellation reply buttons) are excluded, and all prose, tables, and bullet points use commas, colons, and periods exclusively with zero em dashes and zero semicolons.