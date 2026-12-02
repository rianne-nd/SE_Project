# D3 Entity Relationship Diagram (from the unified blueprint)

**Render.** Open this file in Obsidian and the block below draws itself, or paste it into mermaid.live.

**Provenance.** Extracted verbatim from `../../04-SDD/unified_erd_and_ssd_blueprint.md` section 3 on December 2, 2026. This is the team's proposed data design for Figure D3.

**Audit status.** The blueprint redesigns the approved SRS section 6 data dictionary (Account becomes User, Provider is demoted to a text field, the Manifest entity is dropped, Slot becomes dynamic). The divergences, holes, and decision list live in `../../04-SDD/BLUEPRINT-HOLES-AND-RECONCILIATION.md`. Do not submit this as Figure D3 until the team reconciles those.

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
