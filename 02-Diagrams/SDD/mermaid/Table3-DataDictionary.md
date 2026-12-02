# Table 3. Data Dictionary

**Source.** Derived from the working SRS (sections 2.2, 2.3, 4, and 5) and Figure D3. Entities are listed alphabetically. Each entity lists its stored attributes with types and descriptions, followed by the methods its module performs with their parameters. Method parameters are written as name: Type.

---

## Booking

| Attribute | Type | Description |
|---|---|---|
| booking_id | UUID | Primary key |
| booking_reference | VARCHAR(20), UNIQUE | The human readable reference given to the guest |
| customer_account_id | UUID, FK, NULL | The booking customer. Null when Staff or the Owner creates it on behalf of a walk in |
| created_by_account_id | UUID, FK | The Staff or Owner who created it, when applicable |
| guest_name, guest_email, guest_contact | VARCHAR | The guest contact snapshot |
| status | ENUM(Pending, Confirmed, Cancelled, Done, Rejected) | The booking lifecycle state |
| travel_start_date, travel_end_date | DATE | The booked dates |
| total_pax | INT | The total guests |
| total_price | DECIMAL(10,2) | The itemized total shown before confirmation |
| hotel_name, hotel_address | VARCHAR | The hotel fields for hotel bookings |
| room_type, room_quantity, guests_per_room | VARCHAR, INT | The hotel room details |
| deposit_required | BOOLEAN | True for hotel bookings, 50 percent |
| deposit_status | ENUM(None, AwaitingDeposit, Verified, Invalid) | The Owner verifies the deposit proof outside the system |
| cancellation_reason, rejection_reason | TEXT | The recorded reasons |
| last_updated_at | DATETIME | Drives the 24 hour update indicator |

**Methods.** create(itinerary: BookingDraft): Booking, update(details: BookingChanges): Booking, cancel(reason: String): void, markDone(): void, verifyDepositProof(proof: DepositProof): Boolean

## BookingItem

| Attribute | Type | Description |
|---|---|---|
| item_id | UUID | Primary key |
| booking_id | UUID, FK | The parent booking |
| service_id | UUID, FK | The booked service |
| scheduled_date, scheduled_time | DATE, TIME | When the activity runs |
| pax_count | INT | Guests for this item |
| room_quantity, guests_per_room | INT | Hotel items only |
| price | DECIMAL(10,2) | The item price |
| is_water_activity | BOOLEAN | Which items a Coast Guard advisory affects |

**Methods.** add(service: Service, date: Date, pax: Int): BookingItem, remove(): void

## ChangeRequest

| Attribute | Type | Description |
|---|---|---|
| request_id | UUID | Primary key |
| booking_id | UUID, FK | The confirmed booking being changed |
| customer_account_id | UUID, FK | Who requested it |
| request_type | ENUM(Modify, Cancel) | The request kind |
| reason | TEXT | The stated reason |
| requested_details | TEXT | The requested schedule, guest count, or service |
| status | ENUM(Pending, Approved, Rejected) | The review state |
| reviewed_by | UUID, FK | The Staff or Owner who reviewed it |

**Methods.** submit(request: ChangeRequestDraft): ChangeRequest, approve(): Booking, reject(reason: String): void

## EmailNotification

| Attribute | Type | Description |
|---|---|---|
| notification_id | UUID | Primary key |
| recipient_email | VARCHAR(255) | Where the email was sent |
| template_type | ENUM(Registration, Login2FA, PasswordReset, BookingAck, BookingStatus, InquiryAck, InquiryResponse) | Which flow sent it |
| related_entity, related_id | VARCHAR, UUID | The booking or inquiry it belongs to |
| status | ENUM(Sent, Failed) | Failed sends are recorded, never shown as success |
| retry_count, sent_at | INT, DATETIME | The retry handling |

**Methods.** send(): Boolean, recordFailure(error: String): void

## FaqEntry

| Attribute | Type | Description |
|---|---|---|
| faq_id | UUID | Primary key |
| question, answer | VARCHAR, TEXT | The published FAQ content |
| display_order | INT | The page order |
| is_published | BOOLEAN | Only published entries appear on the Contact page |

## Inquiry

| Attribute | Type | Description |
|---|---|---|
| inquiry_id | UUID | Primary key |
| email | VARCHAR(255) | The sender email, validated on submit |
| subject, message | VARCHAR, TEXT | The inquiry content |
| status | ENUM(Pending, Read, Answered, Closed) | The inquiry lifecycle |
| assigned_staff_account_id | UUID, FK | The Staff member assigned |
| response | TEXT | The saved and emailed response |
| created_at | DATETIME | Drives the acknowledgment |

**Methods.** submit(inquiry: InquiryDraft): Inquiry, assign(staffId: UUID): void, respond(response: String): EmailNotification, close(): void, delete(): void

## OtpCode

| Attribute | Type | Description |
|---|---|---|
| otp_id | UUID | Primary key |
| account_id | UUID, FK | The account the code was sent to |
| email | VARCHAR(255) | The address the code was sent to |
| purpose | ENUM(Registration, Login2FA, PasswordReset, EmailChange) | Which flow requested the code |
| code_hash | VARCHAR(255) | Hashed code, never plain text |
| expires_at | DATETIME | Codes expire and cannot be reused |
| consumed_at | DATETIME, NULL | Set when the code is used |

**Methods.** validate(otpCode: String): Boolean, expire(): void

## Service

| Attribute | Type | Description |
|---|---|---|
| service_id | UUID | Primary key |
| name | VARCHAR(150) | The catalog name |
| category | ENUM(AirportTransfer, WaterSports, LandActivities, HotelAccommodation) | The catalog category used for filtering |
| description | TEXT | The full service description |
| duration_minutes | INT | The activity duration shown in the catalog |
| price | DECIMAL(10,2) | The displayed price per pax or per room |
| inclusions | TEXT | What the service includes |
| age_suitability | VARCHAR(50) | The age filter shown in the catalog |
| max_capacity_per_slot | INT | The maximum guests per date and time slot |
| assigned_provider | VARCHAR(150) | The partner provider recorded by the agency |
| is_published | BOOLEAN | Only published services appear in the public catalog |
| is_archived | BOOLEAN | Archived rather than deleted when bookings exist |

**Methods.** add(details: ServiceDraft): Service, update(details: ServiceChanges): Service, archive(): void, remove(): void

## ServiceImage

| Attribute | Type | Description |
|---|---|---|
| image_id | UUID | Primary key |
| service_id | UUID, FK | The service the image belongs to |
| image_url | VARCHAR(500) | The image location |
| display_order | INT | The catalog display order |

## SlotAvailability

| Attribute | Type | Description |
|---|---|---|
| slot_id | UUID | Primary key |
| service_id | UUID, FK | The service the slot belongs to |
| slot_date | DATE | The calendar date |
| time_slot | VARCHAR(50) | The time window |
| status | ENUM(Available, Full) | The manual toggle set by Staff or the Owner |
| remaining_capacity | INT | Derived from max capacity minus confirmed pax |
| updated_by | UUID, FK | Who last changed the status |

**Methods.** check(paxCount: Int): String, toggleFull(): void, toggleAvailable(): void

## StaffActivityLog

| Attribute | Type | Description |
|---|---|---|
| log_id | UUID | Primary key |
| account_id | UUID, FK | The Staff or Owner who acted |
| action | VARCHAR(50) | What was done, for example assignment, closure, deposit verification |
| entity, entity_id | VARCHAR, UUID | What the action touched |
| details | TEXT | The full details the Owner can open |
| created_at | DATETIME | When the action happened |

**Methods.** record(action: String, entity: String): LogEntry, viewDetails(logId: UUID): LogEntry, download(): File

## UserAccount

| Attribute | Type | Description |
|---|---|---|
| account_id | UUID | Primary key |
| role | ENUM(Customer, Staff, Owner) | Decides every permission in the system |
| full_name | VARCHAR(150) | The name shown across the system |
| email | VARCHAR(255), UNIQUE | Login identifier and OTP target |
| contact_number | VARCHAR(30) | Used for booking coordination |
| password_hash | VARCHAR(255) | Hashed password, never plain text |
| email_verified | BOOLEAN | Set by the registration or email change code |
| status | ENUM(Active, Deleted) | Deleted accounts keep their records anonymized |
| created_at, updated_at | DATETIME | Audit timestamps |

**Methods.** register(fullName: String, email: String, contactNumber: String, password: String): OtpChallenge, login(identifier: String, password: String): TwoFactorChallenge, verifyOtp(otpCode: String): AuthResult, requestPasswordReset(email: String): OtpChallenge, resetPassword(otpCode: String, newPassword: String): AuthResult, updateProfile(details: ProfileChanges): UserProfile, changePassword(currentPassword: String, newPassword: String): Boolean, deleteAccount(): Boolean
