# D3 Entity Relationship Diagram

**Render.** Open in Obsidian or paste into mermaid.live. Crow's foot notation; PK is the first attribute marked PK.

**Provenance.** Built December 2, 2026 from the working SRS (sections 2.2, 2.3, 4, and 5) and the Table 3 data dictionary in this folder. This supersedes the earlier blueprint draft, which modeled a different requirement set.

```mermaid
erDiagram
    USER_ACCOUNT ||--o{ BOOKING : "books as Customer"
    USER_ACCOUNT ||--o{ BOOKING : "created by Staff or Owner"
    USER_ACCOUNT ||--o{ OTP_CODE : "receives"
    USER_ACCOUNT ||--o{ STAFF_ACTIVITY_LOG : "performs"
    USER_ACCOUNT ||--o{ INQUIRY : "assigned to"
    USER_ACCOUNT ||--o{ CHANGE_REQUEST : "requests"
    SERVICE ||--o{ SERVICE_IMAGE : "has"
    SERVICE ||--o{ SLOT_AVAILABILITY : "offers"
    SERVICE ||--o{ BOOKING_ITEM : "booked as"
    BOOKING ||--|{ BOOKING_ITEM : "contains"
    BOOKING ||--o{ CHANGE_REQUEST : "receives"

    USER_ACCOUNT {
        uuid account_id PK
        string role
        string full_name
        string email UK
        string contact_number
        string password_hash
        boolean email_verified
        string status
        datetime created_at
        datetime updated_at
    }
    OTP_CODE {
        uuid otp_id PK
        uuid account_id FK
        string email
        string purpose
        string code_hash
        datetime expires_at
        datetime consumed_at
    }
    SERVICE {
        uuid service_id PK
        string name
        string category
        text description
        int duration_minutes
        decimal price
        string inclusions
        string age_suitability
        int max_capacity_per_slot
        string assigned_provider
        boolean is_published
        boolean is_archived
    }
    SERVICE_IMAGE {
        uuid image_id PK
        uuid service_id FK
        string image_url
        int display_order
    }
    SLOT_AVAILABILITY {
        uuid slot_id PK
        uuid service_id FK
        date slot_date
        string time_slot
        string status
        int remaining_capacity
        uuid updated_by FK
    }
    BOOKING {
        uuid booking_id PK
        string booking_reference UK
        uuid customer_account_id FK
        uuid created_by_account_id FK
        string guest_name
        string guest_email
        string guest_contact
        string status
        date travel_start_date
        date travel_end_date
        int total_pax
        decimal total_price
        string hotel_name
        string room_type
        int room_quantity
        int guests_per_room
        boolean deposit_required
        string deposit_status
        text cancellation_reason
        text rejection_reason
        datetime last_updated_at
    }
    BOOKING_ITEM {
        uuid item_id PK
        uuid booking_id FK
        uuid service_id FK
        date scheduled_date
        string scheduled_time
        int pax_count
        int room_quantity
        int guests_per_room
        decimal price
        boolean is_water_activity
    }
    CHANGE_REQUEST {
        uuid request_id PK
        uuid booking_id FK
        uuid customer_account_id FK
        string request_type
        text reason
        string status
        uuid reviewed_by FK
    }
    INQUIRY {
        uuid inquiry_id PK
        string email
        string subject
        text message
        string status
        boolean is_read
        uuid assigned_staff_account_id FK
        text response
    }
    FAQ_ENTRY {
        uuid faq_id PK
        string question
        text answer
        int display_order
        boolean is_published
    }
    STAFF_ACTIVITY_LOG {
        uuid log_id PK
        uuid account_id FK
        string action
        string entity
        uuid entity_id
        text details
        datetime created_at
    }
    EMAIL_NOTIFICATION {
        uuid notification_id PK
        string recipient_email
        string template_type
        string related_entity
        uuid related_id
        string status
        int retry_count
    }
```
