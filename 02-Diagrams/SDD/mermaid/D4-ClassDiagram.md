# D4 Class Diagram

**Render.** Open in Obsidian or paste into mermaid.live.

**Provenance.** Built December 2, 2026 from the working SRS and the Table 3 data dictionary in this folder. Each class carries its stored attributes and the operations its module performs. This supersedes the earlier blueprint draft.

```mermaid
classDiagram
    class UserAccount {
        +UUID accountId
        +String role
        +String fullName
        +String email
        +String contactNumber
        +String passwordHash
        +Boolean emailVerified
        +String status
        +register(fullName, email, contactNumber, password) OtpChallenge
        +login(identifier, password) TwoFactorChallenge
        +verifyOtp(otpCode) AuthResult
        +requestPasswordReset(email) OtpChallenge
        +resetPassword(otpCode, newPassword) AuthResult
        +updateProfile(details) UserProfile
        +changePassword(currentPassword, newPassword) Boolean
        +deleteAccount() Boolean
    }
    class OtpCode {
        +UUID otpId
        +UUID accountId
        +String email
        +String purpose
        +String codeHash
        +DateTime expiresAt
        +DateTime consumedAt
        +validate(otpCode) Boolean
        +expire()
    }
    class Service {
        +UUID serviceId
        +String name
        +String category
        +String description
        +Int durationMinutes
        +Decimal price
        +String inclusions
        +String ageSuitability
        +Int maxCapacityPerSlot
        +String assignedProvider
        +Boolean isPublished
        +Boolean isArchived
        +add(details) Service
        +update(details) Service
        +archive()
        +remove()
    }
    class ServiceImage {
        +UUID imageId
        +UUID serviceId
        +String imageUrl
        +Int displayOrder
    }
    class SlotAvailability {
        +UUID slotId
        +UUID serviceId
        +Date slotDate
        +String timeSlot
        +String status
        +Int remainingCapacity
        +check(paxCount) String
        +toggleFull()
        +toggleAvailable()
    }
    class Booking {
        +UUID bookingId
        +String bookingReference
        +UUID customerAccountId
        +UUID createdByAccountId
        +String guestName
        +String guestEmail
        +String guestContact
        +String status
        +Date travelStartDate
        +Date travelEndDate
        +Int totalPax
        +Decimal totalPrice
        +String hotelName
        +String roomType
        +Int roomQuantity
        +Int guestsPerRoom
        +Boolean depositRequired
        +String depositStatus
        +String cancellationReason
        +String rejectionReason
        +DateTime lastUpdatedAt
        +create(itinerary) Booking
        +update(details) Booking
        +cancel(reason)
        +markDone()
        +verifyDepositProof(proof) Boolean
    }
    class BookingItem {
        +UUID itemId
        +UUID bookingId
        +UUID serviceId
        +Date scheduledDate
        +String scheduledTime
        +Int paxCount
        +Int roomQuantity
        +Int guestsPerRoom
        +Decimal price
        +Boolean isWaterActivity
        +add(service, date, pax) BookingItem
        +remove()
    }
    class ChangeRequest {
        +UUID requestId
        +UUID bookingId
        +UUID customerAccountId
        +String requestType
        +Text reason
        +String status
        +UUID reviewedBy
        +submit(request) ChangeRequest
        +approve() Booking
        +reject(reason)
    }
    class Inquiry {
        +UUID inquiryId
        +String email
        +String subject
        +Text message
        +String status
        +Boolean isRead
        +UUID assignedStaffAccountId
        +Text response
        +submit(inquiry) Inquiry
        +assign(staffId)
        +respond(response) Email
        +close()
        +delete()
    }
    class FaqEntry {
        +UUID faqId
        +String question
        +Text answer
        +Int displayOrder
        +Boolean isPublished
    }
    class StaffActivityLog {
        +UUID logId
        +UUID accountId
        +String action
        +String entity
        +UUID entityId
        +Text details
        +DateTime createdAt
        +record(action, entity) LogEntry
        +viewDetails(logId) LogEntry
        +download() File
    }
    class EmailNotification {
        +UUID notificationId
        +String recipientEmail
        +String templateType
        +String relatedEntity
        +UUID relatedId
        +String status
        +Int retryCount
        +send() Boolean
        +recordFailure(error)
    }
    UserAccount "1" --> "0..*" Booking : books
    UserAccount "1" --> "0..*" ChangeRequest : requests
    UserAccount "1" --> "0..*" Inquiry : handled by
    UserAccount "1" --> "0..*" StaffActivityLog : performs
    UserAccount "1" --> "0..*" OtpCode : receives
    Service "1" --> "0..*" ServiceImage : has
    Service "1" --> "0..*" SlotAvailability : offers
    Service "1" --> "0..*" BookingItem : booked as
    Booking "1" *-- "1..*" BookingItem : contains
    Booking "1" --> "0..*" ChangeRequest : receives
```
