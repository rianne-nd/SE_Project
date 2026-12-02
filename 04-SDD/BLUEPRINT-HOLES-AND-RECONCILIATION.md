# Blueprint Holes and Reconciliation, unified ERD and SSD blueprint

**What this file is.** The audit of `unified_erd_and_ssd_blueprint.md` against the approved SRS section 6 data dictionary (17 entities) and the course diagram rules. Written December 2, 2026. The blueprint is strong work: every attribute carries SQL types, nullability, and defaults, and every entity traces to requirements. But it is a **redesign of the approved SRS data layer**, and the divergences below need the team's decision before its ERD becomes Figure D3.

---

## 1. Divergences from the approved SRS section 6

| # | Divergence | SRS section 6 | Blueprint | Verdict for the team |
|---|---|---|---|---|
| 1 | **Provider and ServiceProvider entities dropped.** Provider tracking becomes a free-text string, `Service.assignedProvider VARCHAR(150)` | Provider and ServiceProvider are modeled entities. The client named 3 water sports, 2 land, and 1 hotel partners, and staff contact providers constantly | No provider entity anywhere. Bookings link straight to services | **Hole.** Restoring a Provider entity keeps the partnership facts the client gave. Accepting the string loses them. Decide consciously |
| 2 | **Manifest entity dropped.** Per-guest manifest rows have no home | Manifest stores name, age, sex, origin, and hotel per guest per tour, and NFR-PRIV-05 requires manifest export for tour operations | Booking carries ONE guest snapshot. BookingItem carries pax counts only. A five-guest booking cannot produce its manifest | **Hole.** Add a per-guest child of Booking (BookingGuest or ManifestEntry) or the system cannot satisfy NFR-PRIV-05 |
| 3 | **Notification entity dropped** | Notification carries types ACK, CONFIRMATION, CANCELLATION, REMINDER tied to bookings | EmailDispatchLog records dispatch attempts, which is infrastructure, not the domain notification | Defensible, but flag. The SRS notification types are not modeled |
| 4 | **Account and Customer merged into User**, with guest contact snapshots moved onto Booking | Account and Customer are separate entities, Customer nullable for walk-ins | One User table with a role enum. Booking carries guestFullName, guestEmail, guestContactNumber, and a nullable customerId for walk-ins (FR-BK-09) | Defensible redesign. Flag for approval |
| 5 | **Slot table dropped.** Capacity becomes dynamic | Slot stores per service, date, and time capacity | ServiceSlotOverride stores manual toggles, and availability is computed from BookingItem pax sums | Smarter, no stale counters. Flag for approval |
| 6 | **Payment, ProofOfPayment, and Refund consolidated** into PaymentVerification plus Booking.refundStatus | Three entities modeled | One verification entity, refund state as a booking attribute | Defensible. Flag for approval |
| 7 | **Advisory and AdvisoryImpact renamed** WeatherAdvisory and WeatherAdvisoryBooking | Two entities modeled | Renamed, plus a JSON column, WeatherAdvisory.affectedServiceIdsJson, holding the affected service ids as text | Mostly a rename, but the JSON column is a denormalization flag. A WeatherAdvisoryService junction keeps integrity |
| 8 | **AuditEntry renamed AuditLog**, with richer actor attribution | AuditEntry modeled | AuditLog adds actorDisplayLabel and isActorAnonymized, which is what makes R-5.5a customer deletion work | Improvement. Keep |

## 2. New entities the SRS never modeled, all legitimately backed

- **OtpToken.** Backs the 2FA, registration, first-login, password reset, and email change OTP loops, NFR-SEC-04
- **UserSession.** Backs the session revocation on password change in R-5.5b and R-5.5c
- **ServiceImage.** Backs FR-SC-01 representative images
- **FaqEntry.** Backs FR-IQ-02 and the R-5.4a FAQ branch
- **CustomerReview.** Backs FR-IQ-03, rating, photo, and experience date per completed booking
- **BookingChangeRequest.** Backs the R-5.3a change request flow on confirmed bookings
- **EmailDispatchLog.** Backs NFR-REL-03, the non-blocking email dispatch with retries

## 3. Naming drift in the group guide

- The guide says the drawio file is named `SDD1 Grp4 - 3-IT3`. Every existing SDD file uses `SDD1 Grp4 - 3ITE-`. Align on 3ITE before anyone creates a mismatched file

## 4. What is strong, keep as is

- Full SQL types, nullability, and defaults on every attribute
- Status separation on Booking. Status, depositStatus, paymentStatus, and refundStatus never overwrite each other
- NFR-AUDIT-01 and NFR-AUDIT-02 fully modeled, with actor attribution and the anonymization path for customer deletion
- NFR-REL-03 modeled with a dispatch log, retry count, and error message
- FR-CX-03 package preservation modeled with BookingItem.isWaterActivity and WeatherAdvisoryBooking.preservesNonWaterItems
- FR-BK-09 walk-ins modeled with a nullable Booking.customerId
- The referential integrity table with ON DELETE rules per relationship

## 5. Decision list for the team

1. Approve the redesign, or reconcile the ERD back to the SRS section 6 entity names. The professor grades the SRS data dictionary and the D3 ERD together, so they must agree
2. Provider. Restore the entity, or consciously accept the free-text string
3. Manifest. Add a per-guest child table. Today the system cannot produce the tour manifest
4. affectedServiceIdsJson. Replace with a WeatherAdvisoryService junction, or accept
5. Drawio file naming. 3-IT3 or 3ITE, pick one
