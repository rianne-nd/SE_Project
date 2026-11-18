# System Requirements Specification Sheet

**Project.** The Client A booking and coordination system.

**Course.** Software Engineering 1 and 2, Group 4, 3-IT3, University of Santo Tomas.

**Client.** Client A, a family-run travel and tours business in Boracay.

**Document version.** 1.0, November 16, 2026.

**Canonical facts.** The project's `SRS.md` is the source of every requirement in this document. Where this document and `SRS.md` disagree, `SRS.md` wins.

**Anonymization.** The client is Client A throughout. No real business name, personal name, account number, or page link appears in this document or in any figure it cites.

---

## 1. Introduction

This section specifies the functional and operational requirements for the proposed web-based booking and coordination system for Client A. It presents the existing bottlenecks, the underlying operational issues, and the stakeholder insights that support the move to a centralized digital platform.

### 1.1 Project Purpose

Client A operates as a local family-owned travel agency in Boracay, serving as an operational intermediary between travelling guests and accredited local service providers. The agency coordinates transfers, water sports, land activities, and hotel accommodations. Customer inquiries arrive through Facebook, Messenger, and TikTok, but the internal booking and coordination work relies entirely on manual tools.

Staff currently record booking details across physical whiteboards, paper records, and separate messaging threads. Cross-referencing those sources is slow and error prone, and it breaks down when inquiry volumes rise during peak season or when a weather advisory forces mass rescheduling.

The owner stated the problem directly:

> One of the tasks that can take a lot of time is communicating with different people and checking information repeatedly.

A fishbone analysis was used to trace the causes. Under **Methods**, the agency has no written standard procedure for the booking lifecycle. Under **Machines**, the documentation tools are fragmented and do not synchronize. Under **Measurements**, booking tallies disagree because cancellations are not deducted and secondary channels are excluded. Under **Man**, personnel compensate with habits such as photographing the board and re-asking guests for details they have already given. All four branches point to one root cause, which is the absence of a central record.

**Beneficiaries and stakeholders.** The owner, the staff who handle online inquiries and coordination, and the guests who book through the business. The system is also intended to reduce the coordination burden placed on partner service providers.

**Interviews.** The team interviewed the owner and the staff, and surveyed customers. The findings are summarized in Appendix 6.1, and the full material is held in the project's interview records.

![Figure R-1. Fishbone diagram](../02-Diagrams/SRS/Fishbone-Diagram-Final-Full.png)

### 1.2 Project Scope

The objective is a web-based system that supports service browsing, booking management, inquiry handling, and operational coordination for Client A. It replaces the cross-referencing of whiteboards, paper records, and chat threads with one searchable cloud ledger.

**What the system does.** Customers browse an online service catalog with read-only slot availability badges, move through a guided booking flow with a visible progress indicator, and see an itemized cost summary with the accepted payment methods before confirming. A submitted booking request produces an acknowledgment email. Staff and the owner work from a centralized searchable ledger, look up slot availability, toggle a slot to full when a provider reports it, track incomplete bookings, and send one broadcast to every guest affected by a cancellation.

**Measurable objectives.**

| Objective | Traced to |
|---|---|
| A booking lookup by guest name, date, or pax returns results in under 2 seconds | NFR-PERF-01 |
| An Admin user records a new booking in under 2 minutes | NFR-USA-01 |
| A batch status change for 10 bookings completes in under 1 minute | NFR-USA-02 |
| A batch action on up to 50 bookings completes within 10 seconds with visible progress | NFR-PERF-04 |
| One notification reaches every affected guest without opening each booking | FR-UP-02 |

**Out of scope.** Payments are settled outside the system in cash, by GCash, or by bank transfer. The system records payment status and stores proof-of-payment files, and it does not process a card transaction and does not store card data. Providers do not work inside the system. Driver scheduling, payroll, and general accounting are out of scope.

![Figure R-2. Validation Board](../Validation-Board/ValidationBoard-Final-Board.png)

## 2. Overall description

This section describes what the system can do and the requirements it must meet.

### 2.1 Project perspective

The system serves three user accounts. **Customer** books and manages their own arrangements. **Owner** runs the business and holds the highest privilege. **Staff** handle inquiries, bookings, and coordination.

Every account signs in through one entry point, **Authenticate Access**. Login is a subfunction of Authenticate Access rather than a separate function, and so are account creation and password recovery. The six main functions are:

| # | Main function | What it covers |
|---|---|---|
| 1 | Authenticate Access | Login, account creation, and password recovery, all reached through one entry point |
| 2 | Manage Services | The service catalog, and availability lookup and capacity |
| 3 | Manage Booking | Booking requests, bookings, and batch schedule changes |
| 4 | Manage Inquiries | Customer questions, and the staff reply |
| 5 | Manage Account | A user's own account, and staff accounts for the owner |
| 6 | Manage Logs | The staff activity log, for the owner |

![Figure R-3. Use case diagram](../02-Diagrams/SRS/svg/Grp4_UseCase-[UPDATED] 2.0 Use-Case.drawio.png)

### 2.2 User accounts and characteristics

The system has three user accounts. The table shows what each account is, how it is created, and what it may do.

| Account | What it is | How it is created | What it may do |
|---|---|---|---|
| **Customer** | A guest booking a service, arriving mainly from Facebook, Messenger, or TikTok on a mobile phone | Self-registration through **Create an Account**, or created by the Owner on the guest's behalf | Browse the catalog and availability badges, submit a booking request, view and update their own booking, create an inquiry, view and update their own account, and delete their account |
| **Owner** | The business owner, who runs the business and monitors bookings and payments | Created at system setup. Holds the highest privilege | Everything Staff may do, plus manage the service catalog, register and manage staff accounts, view the staff activity log, and see payment records and guest contact details |
| **Staff** | The staff who answer online inquiries, record bookings, and coordinate with providers and guests | Created by the Owner through **Register Staff Account** | View the catalog and look up availability, record and update bookings, approve or reject a booking request, respond to an inquiry, and view and update their own account |

**Actor interaction.** A customer never sees another customer's record. Staff and the Owner share the booking ledger. Only the Owner reaches Manage Logs and the staff account management inside Manage Account. Every account is created once and signs in through Authenticate Access thereafter.

**Permissions.** Access is enforced on the server for every request, not by hiding interface elements. Payment records, guest contact details, and proof-of-payment files are restricted to the Owner. A customer sees only their own booking and payment status.

### 2.3 Project functions

The process flow is documented as **twelve activity canvases across the six main functions**, because a customer flow and a staff flow share almost no steps. The canvases are:

| Canvas | Function | Side |
|---|---|---|
| R-5.1a | Authenticate Access | Customer |
| R-5.1b | Authenticate Access | Owner and Staff |
| R-5.2a | Manage Services | Customer |
| R-5.2b | Manage Services | Owner and Staff |
| R-5.3a | Manage Booking | Customer |
| R-5.3b | Manage Booking | Owner and Staff |
| R-5.3c | Manage Booking | Batch change and weather advisory |
| R-5.4a | Manage Inquiries | Customer |
| R-5.4b | Manage Inquiries | Owner and Staff |
| R-5.5a | Manage Account | Customer |
| R-5.5b | Manage Account | Owner and Staff |
| R-5.6 | Manage Logs | Owner |

Each canvas carries a precondition, a postcondition, and a trace to the requirements it serves.

**Figure R-5. Activity diagrams, twelve canvases.**

![R-5.1a-AuthenticateAccess-Customer](../02-Diagrams/SRS/svg/R-5.1a-AuthenticateAccess-Customer.png)

![R-5.1b-AuthenticateAccess-OwnerStaff](../02-Diagrams/SRS/svg/R-5.1b-AuthenticateAccess-OwnerStaff.png)

![R-5.2a-ManageServicesCustomerSide](../02-Diagrams/SRS/svg/R-5.2a-ManageServicesCustomerSide.png)

![R-5.2b-ManageServicesOwnerAndStaffSide](../02-Diagrams/SRS/svg/R-5.2b-ManageServicesOwnerAndStaffSide.png)

![R-5.3a-ManageBookingCustomerSide](../02-Diagrams/SRS/svg/R-5.3a-ManageBookingCustomerSide.png)

![R-5.3b-ManageBookingOwnerAndStaffSide](../02-Diagrams/SRS/svg/R-5.3b-ManageBookingOwnerAndStaffSide.png)

![R-5.3c-ManageBookingBatchChangeAndAdvisor](../02-Diagrams/SRS/svg/R-5.3c-ManageBookingBatchChangeAndAdvisor.png)

![R-5.4a-ManageInquiriesCustomerSide](../02-Diagrams/SRS/svg/R-5.4a-ManageInquiriesCustomerSide.png)

![R-5.4b-ManageInquiriesOwnerAndStaffSide](../02-Diagrams/SRS/svg/R-5.4b-ManageInquiriesOwnerAndStaffSide.png)

![R-5.5a-ManageAccountCustomerSide](../02-Diagrams/SRS/svg/R-5.5a-ManageAccountCustomerSide.png)

![R-5.5b-ManageAccountOwnerAndStaffSide](../02-Diagrams/SRS/svg/R-5.5b-ManageAccountOwnerAndStaffSide.png)

![R-5.6-ManageLogsOwner](../02-Diagrams/SRS/svg/R-5.6-ManageLogsOwner.png)


### 2.4 Operating environment

The system runs in a modern browser and needs no client installation. It is hosted so that the owner, the staff, and customers can reach it from any device. Customers reach it on mobile data, so the catalog and booking form are sized for a mobile connection.

**Table R-1. Functional requirements.** 45 in total, across 8 modules. The full evidence chain for each is held in the project's traceability map.

| ID | Priority | Requirement |
|---|---|---|
| **Access control** |  |  |
| **FR-AC-01** | Must | The system shall let a registered user log in with an email address or username and a password. On invalid credentials it shall show an error and offer password recovery |
| **FR-AC-02** | Should | The system shall let a user recover a forgotten password by entering their email, receiving a one-time passcode by email, entering that passcode, and then setting a new password |
| **FR-AC-03** | Must | The system shall assign every user one role, Customer, Owner, or Staff, and shall enforce the permissions in section 2.2 on every action and every screen |
| **FR-AC-04** | Must | The system shall restrict payment records, guest contact details, and proof-of-payment files to the Owner and Staff, and within them to the Owner. A customer shall see only their own booking and payment status |
| **Service catalog and availability** |  |  |
| **FR-SC-01** | Should | The system shall present a catalog of bookable services with name, category, description, inclusions, duration, price, and representative images. Categories are airport transfer, water sports, land activities, and hotel accommodation |
| **FR-SC-02** | Could | The system shall let a customer filter the catalog by budget range, duration, and age suitability |
| **FR-SC-03** | Should | The system shall guide the customer through booking as an ordered sequence of steps with a visible progress indicator, so the customer can always tell how many steps remain |
| **FR-SC-04** | Should | The system shall display slot availability against each service and date as a read-only badge, showing full, slots remaining, or available |
| **FR-SC-05** | Should | The system shall provide the Owner and Staff a slot lookup. They select an activity, then a date, time, and group size, and the system shows whether the slot is full, how many slots remain, and a warning when the remaining slots cannot accommodate the required pax |
| **FR-SC-06** | Should | The system shall provide the Owner and Staff a capacity toggle per service, date, and time. When toggled full, the customer-facing catalog shall show that slot as fully booked |
| **FR-SC-07** | Should | The system shall keep availability figures derived from confirmed bookings, so that a booking reduces the remaining slot count without a staff member editing it by hand |
| **Booking intake and records** |  |  |
| **FR-BK-01** | Must | The system shall provide a customer booking form that collects the chosen service, preferred date, number of guests, name, email, and contact number before the customer can submit |
| **FR-BK-02** | Must | The system shall present the total price and the accepted payment methods before the customer confirms, and shall not accept a submission until the customer has seen them |
| **FR-BK-03** | Must | The system shall maintain a single booking record holding, at minimum, guest name, contact details, travel dates, services chosen, assigned service provider, confirmation status, payment status, and pax. This record is the authoritative source for a booking |
| **FR-BK-04** | Must | The system shall let staff search and sort the booking record by guest name, date, and pax |
| **FR-BK-05** | Should | The system shall require designated fields when a booking is created or edited, so a booking cannot be saved with the required guest details missing |
| **FR-BK-06** | Should | The system shall highlight incomplete fields in the staff booking view, for example a missing hotel name or pax count, so staff can see gaps at a glance |
| **FR-BK-07** | Must | The system shall provide a dashboard tab listing bookings that are incomplete or on standby, sorted by how many days the customer has been waiting, so the oldest are visible first |
| **FR-BK-08** | Should | The system shall mark a booking that was updated in the previous 24 hours with a visible indicator, so staff notice changes made by another staff member |
| **FR-BK-09** | Must | The system shall let staff record a booking on behalf of a customer who inquired through chat, using the same form and the same validation as the customer-facing path |
| **Schedule updates and notifications** |  |  |
| **FR-UP-01** | Must | The system shall let staff select multiple bookings with checkboxes and change their status, or move them to a new date, in one action |
| **FR-UP-02** | Must | The system shall send one notification to every guest whose booking is affected by a selected change, without the staff member opening each booking |
| **FR-UP-03** | Should | The system shall let staff enter one or more cancelled dates caused by a weather suspension. The system shall identify every affected booking and email those customers, offering the option to change their itinerary |
| **FR-UP-04** | Must | The system shall let staff tag bookings by date and send a single-click broadcast to all of them during a Coast Guard advisory |
| **FR-UP-05** | Should | The system shall remind staff to follow up with a supplier when requested alternative arrangements remain unconfirmed after one business day |
| **FR-UP-06** | Should | The system shall email a reservation acknowledgment to the customer summarizing the details saved for staff processing |
| **FR-UP-07** | Should | The system shall update the staff-side booking table automatically when a customer submits, reschedules, or cancels, so staff do not re-enter it |
| **FR-UP-08** | Should | The system shall email a booking request acknowledgment stating that the request is under review, with an estimated time for the confirmation |
| **FR-UP-09** | Must | The system shall email the customer after staff approve or reject a booking request, stating the outcome and the next step |
| **Cancellation and advisory** |  |  |
| **FR-CX-01** | Must | The system shall provide an advisory management section where staff select the water activities and the date range named in a Coast Guard advisory. The system shall then highlight every affected booking at the top of the booking list |
| **FR-CX-02** | Must | The system shall record a refund status against a booking, using the values Pending Review, Approved, Processing, and Completed, so staff can tell whether a refund is still open or already settled |
| **FR-CX-03** | Must | The system shall let staff mark an advisory as affecting a package itinerary, so that transfers, hotel nights, and unaffected land activities are not wrongly cancelled alongside the water activity |
| **FR-CX-04** | Should | The system shall prevent a booking from remaining in a confirmed state after its slot is covered by an advisory, and shall require staff to resolve it to rescheduled, refunded, or cancelled |
| **Payments and refunds** |  |  |
| **FR-PY-01** | Must | The system shall provide a payment summary for a booking listing the price breakdown, the total, and the accepted payment methods before confirmation |
| **FR-PY-02** | Should | The system shall provide a form where a customer uploads proof of payment, an image or PDF, against their booking |
| **FR-PY-03** | Should | The system shall send a confirmation email that states the payment methods and where to submit proof of payment |
| **FR-PY-04** | Should | The system shall let staff mark proof of payment as received and verified, with the verifying staff member and the timestamp recorded |
| **FR-PY-05** | Must | The system shall not process card payments, hold card data, or require a deposit for services. Hotel bookings may record the 50 percent deposit as a payment status only |
| **Inquiries and communication** |  |  |
| **FR-IQ-01** | Should | The system shall send an automatic acknowledgment when a customer inquiry or booking request is received, stating that the message arrived and when a reply can be expected |
| **FR-IQ-02** | Could | The system shall present a frequently asked questions section covering common booking questions, so a customer can get an answer without waiting for staff |
| **FR-IQ-03** | Could | The system shall let a customer with a completed booking submit a rating, a photo, and the date of the experience |
| **FR-IQ-04** | Should | The system shall present the catalog information in a form that works on a mobile screen without horizontal scrolling |
| **Dashboards and monitoring** |  |  |
| **FR-DB-01** | Must | The system shall provide the owner a dashboard showing the confirmation status of every booking and the follow-ups still pending |
| **FR-DB-02** | Should | The system shall show the owner a colour-coded badge on each booking indicating how long it has been pending supplier confirmation, so a lagging booking is visible without opening it |
| **FR-DB-03** | Should | The system shall show the owner the bookings affected by an active advisory as a single grouped view, with counts of how many are rescheduled, refunded, or unresolved |

**Table R-2. Non-functional requirements.** 30 in total. Each names why it matters.

| ID | Requirement | Why it matters |
|---|---|---|
| **Performance** |  |  |
| **NFR-PERF-01** | A booking lookup by guest name, date, or pax shall return results within 2 seconds for a record set of up to 10,000 bookings | Replaces a manual search that took 5 to 10 minutes. Experiment 5 criterion was under 1 minute, so 2 seconds leaves margin |
| **NFR-PERF-02** | Any page in the back-office interface shall become interactive within 3 seconds on a standard office connection | the Owner or Staff works while on the phone with customers. Waiting is what they complained about |
| **NFR-PERF-03** | The customer catalog and booking form shall load within 4 seconds on a 3G-equivalent mobile connection | Customers are on mobile data in Boracay |
| **NFR-PERF-04** | A batch action affecting up to 50 bookings shall complete within 10 seconds, and shall report progress while it runs | A mass cancellation can affect more than 10 bookings at once, and the survey reports coordination taking 1 to 3 hours |
| **Availability and reliability** |  |  |
| **NFR-AVAIL-01** | The system shall be available 99 percent of the time between 6:00 and 22:00 Philippine time, and shall tolerate brief outages outside those hours | Bookings and inquiries arrive throughout the operating day |
| **NFR-REL-01** | No confirmed booking, payment record, or refund status shall be lost after a commit, including during a peak-season burst | Bookings are the business's revenue record |
| **NFR-REL-02** | The system shall keep a nightly backup with at least 30 days of retention | Replaces the digital backup the owner currently makes by hand |
| **NFR-REL-03** | An email send failure shall not block the booking operation. The system shall record the failure and retry, and staff shall see the failed notification | Six requirements depend on the notification channel. The booking must not be blocked by an email outage |
| **Security** |  |  |
| **NFR-SEC-01** | Passwords shall be stored using a salted one-way hash, never in plain text | Basic practice |
| **NFR-SEC-02** | All traffic shall use TLS. Sessions shall expire after a period of inactivity | Customer contact details and payment records are in the system |
| **NFR-SEC-03** | Access shall be enforced server-side on every request, not only by hiding interface elements | A hidden button is not a permission |
| **NFR-SEC-04** | One-time passcodes for password recovery shall expire and shall be single-use | Prevents replay |
| **Privacy and data protection** |  |  |
| **NFR-PRIV-01** | The system shall comply with the Data Privacy Act of 2012, RA 10173, including a stated purpose for collection, access limited to authorized roles, and a deletion path on request | The client consented in writing to the use of interview material conditional on guest privacy |
| **NFR-PRIV-02** | The system shall not store card numbers, CVV values, or full card data | No card payments are taken. Storing them adds risk with no benefit |
| **NFR-PRIV-03** | Guest names, contact details, and proof-of-payment files shall be visible only to the Owner or Staff, and to the customer who owns the booking | Client stated requirement |
| **NFR-PRIV-04** | Proof-of-payment files shall be stored in a location not reachable by a public URL, and served only through an authenticated request | A public link to a payment screenshot is a leak |
| **NFR-PRIV-05** | The manifest fields, name, age, sex, origin, and hotel, shall be exported only for tour operations | The manifest is the operational document. It should not become a general data export |
| **Usability** |  |  |
| **NFR-USA-01** | A staff member shall be able to record a new booking in under 2 minutes with a standard set of details | The survey reports 5 to 10 minutes to log a single update. the Owner or Staff frustration was about mistakes and disorganization, so speed must not come at the cost of accuracy |
| **NFR-USA-02** | A staff member shall be able to complete a batch status change for 10 bookings in under 1 minute | The alternative is opening each booking individually |
| **NFR-USA-03** | The customer booking flow shall show the number of remaining steps at all times | From S6.2, the guided process with a progress indicator |
| **NFR-USA-04** | Error messages shall state what is wrong and what to do next, in plain language, not a code | Customers are not technical |
| **NFR-USA-05** | The interface shall be usable on a screen 360 pixels wide without horizontal scrolling | Common entry-level Android screen width |
| **Maintainability and portability** |  |  |
| **NFR-MAINT-01** | The system shall be organised into modules named in section 3, so a change to one module does not require a change to another | The SRS is also the architecture input to the SDD |
| **NFR-MAINT-02** | Every requirement in this document shall be discoverable in the code by its identifier, for example in a comment or a test name | Traceability has to survive into the build |
| **NFR-PORT-01** | The system shall run in a modern browser on Windows, macOS, Android, and iOS with no client installation | The owner and staff may not all use the same device |
| **NFR-PORT-02** | The system shall not depend on a specific operating system or a single vendor for hosting | Avoids lock-in for a small business |
| **Scalability and auditability** |  |  |
| **NFR-SCALE-01** | The system shall handle at least three times the current peak-season booking volume without a change to the data model | The client said volume concentrates in peak season, but exact figures were not collected |
| **NFR-SCALE-02** | The service catalog shall support growth in the number of services and providers without a schema change | The business adds activities and partners |
| **NFR-AUDIT-01** | Every status change on a booking shall record who made it and when | Replaces the manual step of logging who collected a payment, named on the fishbone Man branch |
| **NFR-AUDIT-02** | A proof-of-payment verification shall record the verifying staff member and the time | Payment disputes are otherwise unresolvable |

### 2.5 Design and implementation constraints

The system is delivered as a web application in the Waterfall sequence the course requires. The constraints below shape the design.

- **Hosting.** Locally hosted for the project defense. The system goes online only after the signed deployment form.
- **Payments.** Settlement happens outside the system. No card data is captured or stored.
- **Notification channel.** Email is used for acknowledgments, cancellation notices, and password recovery. The channel choice is an open decision because customers reach the business mainly through Messenger.
- **Provider capacity.** Providers do not work inside the system and most have no formal contract. Availability is maintained by staff.
- **Volume.** Peak-season volume was not measured. Performance targets assume the current single-user pattern.
- **Privacy.** The Data Privacy Act of 2012, RA 10173, applies. Records are collected for a stated purpose, access is limited by role, and a deletion path exists on request.

#### 2.5.1 Risk assessment

| # | Risk | Effect | Treatment |
|---|---|---|---|
| RK-01 | Customers may not read email | Acknowledgment and cancellation notices go unseen | Confirm the channel, or add an in-app notice alongside email |
| RK-02 | Staff may not keep the capacity toggle current during peak season | Displayed availability becomes wrong | Make the toggle prominent, and derive availability from confirmed bookings wherever possible |
| RK-03 | A parallel artefact may survive the physical board | Two records of truth | Confirm whether providers need a board, and if so generate it from the system |
| RK-04 | Customers may resist entering details in a form after inquiring in chat | The intake path is bypassed | Keep the form short, and keep the staff-recorded path supported |
| RK-05 | Three customer-facing experiments remain pending | Requirements built on untested assumptions may be unnecessary | Keep those items at Should or Could priority, and retire them first if scope must shrink |
| RK-06 | Peak-season volume was never measured | Performance targets may be wrong | Re-measure once the system is live, and treat the three-times figure as an assumption |
| RK-07 | The client's real name could leak into a deliverable | Privacy breach | Anonymize every artefact, including figures, and keep the repository private |

#### 2.5.2 Assumptions and dependencies

| # | Assumption | Why it matters |
|---|---|---|
| AS-01 | Email is an acceptable notification channel | Many requirements depend on the notification channel |
| AS-02 | Staff keep the provider capacity toggle current | FR-SC-06 depends on it |
| AS-03 | A single booking record can replace the physical board | If not, a parallel artefact survives |
| AS-04 | Guests accept a form after inquiring in chat | The intake path depends on it |
| AS-05 | Three customer-facing experiments remain pending | Requirements on untested assumptions may prove unnecessary |
| AS-06 | One owner or staff member is the reference user for speed targets | Workload figures were not collected |

**Dependencies.** The system depends on an email provider for notifications, on browser support for the customer side, and on staff discipline for provider capacity. No dependency is placed on a provider's internal system, because most providers have no formal contract and no integration capability.

### 2.6 User documentation

Three audiences need documentation. The Owner and Staff need a **user manual** covering the ledger, the booking lifecycle, the availability and capacity controls, the batch tools, and the reports. They also need an **installation and configuration guide**. Customers need only the interface itself, supported by plain-language help text inside the booking flow.

Training is delivered as a short hands-on session with the Owner and Staff before deployment, followed by a two-week live use period before user acceptance testing. The expected outcome is that staff can record a booking and run a batch notification without assistance.

## 3. External Interface Requirements

### 3.1 User interfaces

The interface is a responsive web application with two faces. The **customer face** carries the service catalog with availability badges, the guided booking steps, the inquiry form, and the customer's own account. The **back-office face** carries the booking ledger, the availability and capacity controls, the incomplete-booking view, the inquiry queue, the batch notification tools, the staff account management, and the activity log.

Both faces are usable on a screen 360 pixels wide without horizontal scrolling. The booking flow always shows how many steps remain. Error messages state what is wrong and what to do next, in plain language.

### 3.2 Hardware interfaces

The system uses no special hardware. It runs in a browser on an ordinary desktop, laptop, tablet, or phone. Proof-of-payment and manifest files are uploaded from the user's own device.

**Figure R-6. System block diagram.** Not yet drawn.

### 3.3 Software interfaces

The business has no existing system to integrate with, so no system-to-system interface is required. The external software dependencies are an **email service** for acknowledgments, cancellation notices, and one-time passcodes, and the **hosting and database** platform. Neither is an integration with a client-owned system.

**Figure R-7. System integration diagram.** Not yet drawn.

### 3.4 Communication interfaces

The system is **online** and reachable from a browser over HTTPS. All traffic uses TLS and sessions expire after inactivity. A customer needs only a browser and an internet connection. The staff need the same, plus an email inbox for password recovery. No client installation, no virtual private network, and no dedicated line is required.

## 4. System features

This section explains the system requirements by module. Every requirement carries an identifier that is discoverable in the code and the test cases, so traceability survives into the build.

### 4.1 Access control

| ID | Priority | Requirement |
|---|---|---|
| **FR-AC-01** | Must | The system shall let a registered user log in with an email address or username and a password. On invalid credentials it shall show an error and offer password recovery |
| **FR-AC-02** | Should | The system shall let a user recover a forgotten password by entering their email, receiving a one-time passcode by email, entering that passcode, and then setting a new password |
| **FR-AC-03** | Must | The system shall assign every user one role, Customer, Owner, or Staff, and shall enforce the permissions in section 2.2 on every action and every screen |
| **FR-AC-04** | Must | The system shall restrict payment records, guest contact details, and proof-of-payment files to the Owner and Staff, and within them to the Owner. A customer shall see only their own booking and payment status |

### 4.2 Service catalog and availability

| ID | Priority | Requirement |
|---|---|---|
| **FR-SC-01** | Should | The system shall present a catalog of bookable services with name, category, description, inclusions, duration, price, and representative images. Categories are airport transfer, water sports, land activities, and hotel accommodation |
| **FR-SC-02** | Could | The system shall let a customer filter the catalog by budget range, duration, and age suitability |
| **FR-SC-03** | Should | The system shall guide the customer through booking as an ordered sequence of steps with a visible progress indicator, so the customer can always tell how many steps remain |
| **FR-SC-04** | Should | The system shall display slot availability against each service and date as a read-only badge, showing full, slots remaining, or available |
| **FR-SC-05** | Should | The system shall provide the Owner and Staff a slot lookup. They select an activity, then a date, time, and group size, and the system shows whether the slot is full, how many slots remain, and a warning when the remaining slots cannot accommodate the required pax |
| **FR-SC-06** | Should | The system shall provide the Owner and Staff a capacity toggle per service, date, and time. When toggled full, the customer-facing catalog shall show that slot as fully booked |
| **FR-SC-07** | Should | The system shall keep availability figures derived from confirmed bookings, so that a booking reduces the remaining slot count without a staff member editing it by hand |

### 4.3 Booking intake and records

| ID | Priority | Requirement |
|---|---|---|
| **FR-BK-01** | Must | The system shall provide a customer booking form that collects the chosen service, preferred date, number of guests, name, email, and contact number before the customer can submit |
| **FR-BK-02** | Must | The system shall present the total price and the accepted payment methods before the customer confirms, and shall not accept a submission until the customer has seen them |
| **FR-BK-03** | Must | The system shall maintain a single booking record holding, at minimum, guest name, contact details, travel dates, services chosen, assigned service provider, confirmation status, payment status, and pax. This record is the authoritative source for a booking |
| **FR-BK-04** | Must | The system shall let staff search and sort the booking record by guest name, date, and pax |
| **FR-BK-05** | Should | The system shall require designated fields when a booking is created or edited, so a booking cannot be saved with the required guest details missing |
| **FR-BK-06** | Should | The system shall highlight incomplete fields in the staff booking view, for example a missing hotel name or pax count, so staff can see gaps at a glance |
| **FR-BK-07** | Must | The system shall provide a dashboard tab listing bookings that are incomplete or on standby, sorted by how many days the customer has been waiting, so the oldest are visible first |
| **FR-BK-08** | Should | The system shall mark a booking that was updated in the previous 24 hours with a visible indicator, so staff notice changes made by another staff member |
| **FR-BK-09** | Must | The system shall let staff record a booking on behalf of a customer who inquired through chat, using the same form and the same validation as the customer-facing path |

### 4.4 Schedule updates and notifications

| ID | Priority | Requirement |
|---|---|---|
| **FR-UP-01** | Must | The system shall let staff select multiple bookings with checkboxes and change their status, or move them to a new date, in one action |
| **FR-UP-02** | Must | The system shall send one notification to every guest whose booking is affected by a selected change, without the staff member opening each booking |
| **FR-UP-03** | Should | The system shall let staff enter one or more cancelled dates caused by a weather suspension. The system shall identify every affected booking and email those customers, offering the option to change their itinerary |
| **FR-UP-04** | Must | The system shall let staff tag bookings by date and send a single-click broadcast to all of them during a Coast Guard advisory |
| **FR-UP-05** | Should | The system shall remind staff to follow up with a supplier when requested alternative arrangements remain unconfirmed after one business day |
| **FR-UP-06** | Should | The system shall email a reservation acknowledgment to the customer summarizing the details saved for staff processing |
| **FR-UP-07** | Should | The system shall update the staff-side booking table automatically when a customer submits, reschedules, or cancels, so staff do not re-enter it |
| **FR-UP-08** | Should | The system shall email a booking request acknowledgment stating that the request is under review, with an estimated time for the confirmation |
| **FR-UP-09** | Must | The system shall email the customer after staff approve or reject a booking request, stating the outcome and the next step |

### 4.5 Cancellation and advisory

| ID | Priority | Requirement |
|---|---|---|
| **FR-CX-01** | Must | The system shall provide an advisory management section where staff select the water activities and the date range named in a Coast Guard advisory. The system shall then highlight every affected booking at the top of the booking list |
| **FR-CX-02** | Must | The system shall record a refund status against a booking, using the values Pending Review, Approved, Processing, and Completed, so staff can tell whether a refund is still open or already settled |
| **FR-CX-03** | Must | The system shall let staff mark an advisory as affecting a package itinerary, so that transfers, hotel nights, and unaffected land activities are not wrongly cancelled alongside the water activity |
| **FR-CX-04** | Should | The system shall prevent a booking from remaining in a confirmed state after its slot is covered by an advisory, and shall require staff to resolve it to rescheduled, refunded, or cancelled |

### 4.6 Payments and refunds

| ID | Priority | Requirement |
|---|---|---|
| **FR-PY-01** | Must | The system shall provide a payment summary for a booking listing the price breakdown, the total, and the accepted payment methods before confirmation |
| **FR-PY-02** | Should | The system shall provide a form where a customer uploads proof of payment, an image or PDF, against their booking |
| **FR-PY-03** | Should | The system shall send a confirmation email that states the payment methods and where to submit proof of payment |
| **FR-PY-04** | Should | The system shall let staff mark proof of payment as received and verified, with the verifying staff member and the timestamp recorded |
| **FR-PY-05** | Must | The system shall not process card payments, hold card data, or require a deposit for services. Hotel bookings may record the 50 percent deposit as a payment status only |

### 4.7 Inquiries and communication

| ID | Priority | Requirement |
|---|---|---|
| **FR-IQ-01** | Should | The system shall send an automatic acknowledgment when a customer inquiry or booking request is received, stating that the message arrived and when a reply can be expected |
| **FR-IQ-02** | Could | The system shall present a frequently asked questions section covering common booking questions, so a customer can get an answer without waiting for staff |
| **FR-IQ-03** | Could | The system shall let a customer with a completed booking submit a rating, a photo, and the date of the experience |
| **FR-IQ-04** | Should | The system shall present the catalog information in a form that works on a mobile screen without horizontal scrolling |

### 4.8 Dashboards and monitoring

| ID | Priority | Requirement |
|---|---|---|
| **FR-DB-01** | Must | The system shall provide the owner a dashboard showing the confirmation status of every booking and the follow-ups still pending |
| **FR-DB-02** | Should | The system shall show the owner a colour-coded badge on each booking indicating how long it has been pending supplier confirmation, so a lagging booking is visible without opening it |
| **FR-DB-03** | Should | The system shall show the owner the bookings affected by an active advisory as a single grouped view, with counts of how many are rescheduled, refunded, or unresolved |

**NFR summary.** The 30 non-functional requirements are listed in full in Table R-2 and grouped there by quality attribute.

## 5. Business rules

These rules were stated by the client and constrain the system. Each is enforced or respected by the design.

| # | Rule | Where it lands |
|---|---|---|
| R1 | No down payment is required for services and water sports | Payment status may stay unpaid until the service date |
| R2 | Hotel accommodations require a 50 percent down payment before booking | The hotel branch of the booking flow |
| R3 | Payment for services is collected on arrival, or at the activity area before signing | Payment status is recorded, not processed |
| R4 | Cash is preferred, with GCash and bank transfer accepted | The cost summary lists the accepted methods |
| R5 | There is no minimum number of participants | No group-size floor in the booking form |
| R6 | A Coast Guard memorandum suspends operations for a date range, and affected bookings are rescheduled or refunded | The batch change and advisory flow |
| R7 | A round-trip airport transfer is sold as a single booking | The service catalog treats it as one item |
| R8 | Group sizes are categorized into ranges labelled small, medium, and large | Tiered pricing. The exact ranges still need confirmation |
| R9 | A change affecting price, schedule, guest count, or activity must be confirmed with the guest first | Confirmation precedes an update that changes money or dates |
| R10 | Bookings and payments are tracked so unpaid reservations and outstanding balances are known | The payment status fields and the payment queue |
| R11 | Guests must be answered, and inquiries must not be left unattended | The inquiry queue and the follow-up reminder |

**Note on R8.** The client gave overlapping ranges. The final ranges must be confirmed before tiered pricing is built.

## 6. Suggested Appendices

### 6.1 Interview transcripts

The team interviewed the owner and the staff, and surveyed customers. The material is held in the project's interview records, summarized as follows.

**Company overview.** A family-owned local travel agency and tour operator acting as an intermediary between guests and accredited service providers in Boracay. It serves solo travellers, joiners, families, and private groups, mainly local Filipino tourists, with around six members split between managing online inquiries and executing field activities.

**Current tools.** Facebook, Messenger, TikTok Live, and phone calls for communication and marketing. Physical whiteboards, manual calendars, and notebooks for tracking. Cash, GCash, and bank transfers, recorded manually on arrival. Handwritten manifests for guest logs.

**Current process.** Clients message or call to request itineraries and rates. Availability is verified manually by walking to provider counters or calling partner secretaries. There is no down payment for services, and payment is collected on site. Bookings affected by weather or a Coast Guard memorandum are rescheduled or cancelled, with no refund dispute because no advance fee was collected.

**Main problems.** Heavy reliance on manual coordination. No centralized booking record. Manual payment and record tracking. Weather and seasonal disruption requiring fast manual rescheduling.

**Desired features.** An online registration and inquiry form, a centralized scheduler with reminders, a flexible booking workflow with tiered pricing, and automated notifications with digital guest manifests.

---

**How this document was assembled.** It is generated by `03-SRS/tools/build_srs_document.py` from the project's fact hub. The requirement tables are read from the generated `REQUIREMENTS-INDEX.md`. Edit `SRS.md`, regenerate the indexes, then regenerate this document, so the three cannot drift apart.

