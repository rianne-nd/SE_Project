# Software Requirements Specification

**Project:** Client A Booking and Coordination System
**Client:** Client A, a family-run travel and tours business in Boracay
**Course:** Software Engineering 1, 3-IT3
**Group:** Group 4

| Field | Detail |
|---|---|
| Document | Software Requirements Specification, version 1.0 |
| Status | Draft for team review |
| Basis | The finalized Validation Board, its twelve experiments, the client interview and follow-up, and six owner and staff survey responses |
| Companion documents | `../02-Diagrams/SRS/Fishbone-Final.md`, `../Validation-Board/ValidationBoard_Final_LeftSide.md`, the delivered Validation Board deck |

---

## 1. Introduction

### 1.1 Purpose

This document specifies what the system must do. It is written for three readers. The development team, who build from it. The client, who confirms it says what he asked for. And the instructor, who checks that every requirement is traceable to real evidence rather than to an assumption nobody tested.

Every functional requirement here traces to a problem the client described, an assumption the team tested, and where possible an experiment result. Requirements that failed their experiment are **not** in this document. They are listed in section 7.2 with the reason.

### 1.2 Scope

Client A is a booking intermediary. Guests reach the business through Facebook, Messenger, TikTok, and chat. The business finds accredited providers for airport transfers, water sports, land activities, and hotel accommodation, then coordinates the booking, the schedule, and the payment.

**The problem in one sentence.** One booking's information lives in four places, a physical board, a paper booking list or notebook, a calendar, and chat messages, so staff spend their time re-finding and re-confirming instead of coordinating.

**What the system will do.** It gives the business one booking record, an intake path that collects complete details the first time, availability and pricing the customer can see before confirming, and bulk actions for the cancellations that Coast Guard advisories cause several times a year.

**In scope**

| Area | Section |
|---|---|
| Service catalog and availability display | 3.3 |
| Booking intake, booking record, and verification | 3.4 |
| Schedule updates and customer notifications | 3.5 |
| Advisory handling, cancellation, and refund tracking | 3.6 |
| Pricing transparency and proof of payment | 3.7 |
| Inquiry acknowledgment and self-service information | 3.8 |
| Owner monitoring dashboards | 3.9 |

**Out of scope, and why**

| Excluded | Reason |
|---|---|
| Online payment processing | No deposit for services. Cash is collected on arrival. Stated by the client and confirmed by Experiment 10, which pivoted at 0 percent. The system records proof of payment, it does not process money |
| Automatic provider slot synchronization | Providers give no fixed schedule or capacity, so availability is confirmed with the provider each time. The client stated this |
| Provider-side login | No provider works inside the client's system. Coordination stays with client staff |
| Refund computation and issuance | Dropped after Experiment 10. Guests pay on arrival, so mass refunds do not exist in the workflow. Only refund tracking remains, as FR-CX-02 |
| Guest-facing mobile app | Customers already use Messenger. A responsive web catalog is enough for this phase |
| Financial accounting and reporting | The client asked for booking coordination, not books of account |

### 1.3 Definitions

| Term | Meaning |
|---|---|
| **Booking** | One guest or group's reservation for one or more activities, transfers, or hotel nights |
| **Itinerary** | The set of activities inside a single booking. A guest may buy several activities in one trip |
| **Pax** | Number of guests on a booking |
| **Manifest** | The paper document completed per tour. Records guest name, age, sex, origin, and hotel |
| **Provider** | A partner service provider. Three for water sports, two for land activities, one hotel partner |
| **Coast Guard advisory** | A Philippine Coast Guard memorandum suspending water operations for a date range. Occurred four or more times in the past year |
| **Slot** | A specific service, date, and time combination with a capacity |
| **Owner** | The business owner. Runs the business, manages the service catalog and the staff accounts, and sees all bookings, payment records, and the staff activity log |
| **Staff** | The staff who record bookings and coordinate with customers and providers. May view the catalog and look up availability, manage bookings and inquiries, and view and update their own account |
| **Admin** | **Retired.** The earlier single back-office actor, replaced by Owner and Staff on November 16, 2026. The name is kept so older files can still be read |
| **Proof of payment** | A screenshot or receipt a customer uploads to show payment was made |
| **Pivot** | An experiment outcome meaning the assumption was not supported, so the solution was dropped |
| **Persevere** | An experiment outcome meaning the assumption was supported, so the solution proceeds |

### 1.4 References

| Source | What it provides |
|---|---|
| `../Validation-Board/ValidationBoard_Final_LeftSide.md` | The 13 problems, their assumptions, and the solutions |
| The delivered Validation Board deck | The 12 experiments with results. Slide 15 states four pivots, five perseveres, three pending |
| `../01-Interview/InterviewTranscript.md` | The client's own words |
| `../01-Interview/FollowUpQuestions_AndAnswers.md` | Written follow-up answers, including AI consent |
| `../Validation-Board/Experiment_Booking Verification and Schedule Updates_Response.md` | Six owner and staff survey responses |
| `../Validation-Board/Experiment_Travel Booking Inquiry Experience Survey_Response.md` | Seven customer survey responses |
| `../02-Diagrams/SRS/Fishbone-Final.md` | The finalized cause and effect analysis |
| `../00-Lessons/SRS-Lessons/` | The requirements, use case, and activity diagram lessons |
| `../04-SDD/reference/AppendixC_Software design document.pdf` | The SDD structure this document feeds |

### 1.5 Document overview

Section 2 describes the business, the users, and the constraints. Section 3 lists the functional requirements, numbered and traced. Section 4 lists the non-functional requirements. Section 5 holds the models, the use case diagram, the use case descriptions, and the activity diagrams. Section 6 defines the data. Section 7 is the traceability matrix, including what was excluded and why. Section 8 is the validation checklist.

---

## 2. Overall Description

### 2.1 Product perspective

**The current process.** A guest sends an inquiry through Messenger, Facebook, or TikTok. A staff member answers, asks for the details needed for the booking, and contacts the provider to check availability. When the provider confirms, the staff member writes the booking on the physical board and the paper list, and notes the date on the calendar. Payment is collected in cash on arrival at the activity area, before the guest signs the manifest.

**Why that breaks.** Four record locations, none authoritative, all updated by hand. Survey data shows all six owner and staff respondents check both physical and digital records, and most check two to four sources per booking. Five of the six said reading and checking booking details was the slowest part of verification.

**Where the new system sits.** It becomes the single record. It does not replace Messenger as the way customers first reach the business, and it does not take over the provider relationship. It takes over the record, the retrieval, and the bulk coordination.

**Interface context**

| External element | Interaction |
|---|---|
| Customer, through a browser | Views the catalog, submits bookings, uploads proof of payment, receives email |
| The Owner and Staff, through a browser | Records, searches, updates, and coordinates bookings. Serves as both owner and staff for now |
| Email service | Sends acknowledgment, confirmation, and cancellation notices |
| Messaging platforms | Remain the entry channel. Details captured from a conversation are entered by staff |
| Provider | Contacted by staff as today. The system stores the provider assignment and the confirmation status |

### 2.2 User classes and characteristics

| User class | Description | Frequency | Technical ability |
|---|---|---|---|
| **Customer** | Local Philippine guests, mainly reached through social media, often on a mobile phone | Once per trip | Basic. Familiar with Messenger, not with booking systems |
| **Owner** | The business owner. Runs the business, manages the service catalog and the staff accounts, monitors all bookings and payments, and views the staff activity log | Daily, and on demand | Moderate. Already keeps digital backups of the board information, and asked for visibility without walking to the board |
| **Staff** | The staff who record bookings and coordinate with customers and providers | Hourly during operating hours | Basic to moderate. The survey shows staff want faster and more convenient tools, which contradicts the earlier assumption that they are not comfortable with digital records |

**Permission summary**

| Capability | Customer | Owner | Staff |
|---|---|---|---|
| Browse catalog and check availability | Yes | Yes | Yes |
| Create a booking request | Yes | Yes | Yes |
| See all bookings | Own only | Yes | Yes |
| Approve or reject a booking | No | Yes | Yes |
| Manage the service catalog | No | Yes | No |
| Record or update a booking, including one made on a customer's behalf | No | Yes | Yes |
| See payment and proof-of-payment records | Own only | Yes | No |
| Send batch or mass notifications | No | Yes | Yes |
| Manage advisories and cancellations | No | Yes | Yes |
| Register and manage staff accounts | No | Yes | No |
| View the staff activity log | No | Yes | No |

**Note on the owner only rules.** The client stated that only the owner manages the catalog and that payment records are restricted. Because Owner and Staff are now separate actors, those rules are enforced at the **actor level** and no account level flag is needed. Only the Owner manages the service catalog, registers and manages staff accounts, and views the logs, and only the Owner sees payment records. FR-AC-04 is enforced on the role.

### 2.3 Operating environment

| Element | Requirement |
|---|---|
| Access | Web browser. No installation for customers |
| Device | Mobile-first for customers. Desktop for staff and owner |
| Browsers | Current Chrome, Safari, and Android or iOS mobile browsers |
| Connectivity | Assumes intermittent mobile data for customers. Staff work from the office or on the ground |
| Hosting | Cloud-hosted application and database, reachable from Boracay |
| Email | An outbound email service for acknowledgments, confirmations, and cancellations |

### 2.4 Constraints

| Constraint | Source |
|---|---|
| **No online payment gateway.** Cash on arrival. No deposit for services, 50 percent for hotels only | Client statement, confirmed by Experiment 10 |
| **Do not store card numbers** | The business takes no card payment. Storing card data adds risk it does not need |
| **Availability is confirmed manually with providers** | The client stated providers give no fixed schedule or capacity |
| **Data Privacy Act compliance** | The client consented in writing to the use of interview material, conditional on accuracy and guest privacy. RA 10173 applies |
| **Payment records restricted** | Client stated that payment, guest, and contact information should be visible only to authorized people |
| **Peak-season load** | Bookings concentrate in peak season. The system must not degrade in a way that loses records |
| **English interface** | The business and customers speak English and Filipino. The interface is English in this phase |

### 2.5 Assumptions and dependencies

Each assumption below is a design risk, not a client fact. Each is stated so it can be challenged.

| ID | Assumption | Risk if wrong |
|---|---|---|
| **AS-01** | Email is an acceptable notification channel for customers | The solutions name email, but customers reach the business through Messenger. If they do not read email, acknowledgment and cancellation notices will not be seen. **This is the largest open assumption in the document** |
| **AS-02** | Staff will keep the provider capacity toggle current during peak season | FR-SC-06 depends on an the Owner or Staff user tapping the toggle when a provider reports a slot full. If the toggle is not kept current, the displayed availability is wrong |
| **AS-03** | A single booking record can replace the physical board | The physical board is also used to communicate with providers. If providers need to see the board, a parallel artefact may survive |
| **AS-04** | Guests will accept entering details in a form after inquiring in chat | Experiment 9 supported the underlying need, since 3 of 5 customers said unclear details were the main frustration. It did not test the form itself |
| **AS-05** | Three customer-facing experiments remain pending, on P3, P10, and P6 | Requirements built on untested assumptions may prove unnecessary. They are marked Should or Could and are the first candidates for cutting |
| **AS-06** | One owner or staff member is the reference user for speed targets | Workload figures were not collected, so performance targets assume a single-user scenario |

**Dependencies**

| Dependency | Detail |
|---|---|
| Email service availability | Six requirements in sections 3.5 and 3.7 depend on outbound email or the chosen notification channel |
| Provider cooperation | The capacity toggle and slot lookup depend on staff learning capacity from providers by phone or chat |
| No provider system integration | Nothing requires a provider to expose a schedule or an API |

---

## 3. Functional Requirements

### 3.1 Identification scheme

Each requirement has an identifier, a module prefix, a priority, and a source.

| Priority | Meaning |
|---|---|
| **Must** | Validated by a persevere experiment, or stated directly by the client. The system is not acceptable without it |
| **Should** | Supported by client statements or survey data, but not validated by a completed experiment. Expected in the first release |
| **Could** | Weak or partial evidence. Build only if time allows |

Module prefixes: **AC** access, **SC** service catalog, **BK** booking intake and records, **UP** schedule updates and notifications, **CX** cancellation and advisory, **PY** payments and refunds, **IQ** inquiries, **DB** dashboards.

**Important.** These eight module prefixes are a way of grouping requirements. They are **not** the main functions of the use case diagram. The course limits the use case diagram to **5 main functions including Login**, so section 5.1 maps these eight modules onto five main functions. Do not put eight use cases on the diagram.

The **Source** column names the Validation Board item and, where relevant, the experiment.

### 3.2 Access control (AC)

| ID | Requirement | Priority | Source |
|---|---|---|---|
| **FR-AC-01** | The system shall let a registered user log in with an email address or username and a password. On invalid credentials it shall show an error and offer password recovery | Must | Use case Login. Login activity diagram |
| **FR-AC-02** | The system shall let a user recover a forgotten password by entering their email, receiving a one-time passcode by email, entering that passcode, and then setting a new password | Should | Login activity diagram, recovery flow |
| **FR-AC-03** | The system shall assign every user one role, Customer, Owner, or Staff, and shall enforce the permissions in section 2.2 on every action and every screen | Must | Client statement that payment and guest records must be restricted. Constraint in 2.4 |
| **FR-AC-04** | The system shall restrict payment records, guest contact details, and proof-of-payment files to the Owner and Staff, and within them to the Owner. A customer shall see only their own booking and payment status | Must | Client stated privacy requirement. RA 10173 |

### 3.3 Service catalog and availability (SC)

| ID | Requirement | Priority | Source |
|---|---|---|---|
| **FR-SC-01** | The system shall present a catalog of bookable services with name, category, description, inclusions, duration, price, and representative images. Categories are airport transfer, water sports, land activities, and hotel accommodation | Should | P6 to A6.1 to S6.1. **Experiment 7 pending** |
| **FR-SC-02** | The system shall let a customer filter the catalog by budget range, duration, and age suitability | Could | P6 to A6.4 to S6.4 |
| **FR-SC-03** | The system shall guide the customer through booking as an ordered sequence of steps with a visible progress indicator, so the customer can always tell how many steps remain | Should | P6 to A6.2 to S6.2 |
| **FR-SC-04** | The system shall display slot availability against each service and date as a read-only badge, showing full, slots remaining, or available | Should | P12 to A12.1 to S12.1 |
| **FR-SC-05** | The system shall provide the Owner and Staff a slot lookup. They select an activity, then a date, time, and group size, and the system shows whether the slot is full, how many slots remain, and a warning when the remaining slots cannot accommodate the required pax | Should | P3 to A3.2 to S3.2 |
| **FR-SC-06** | The system shall provide the Owner and Staff a capacity toggle per service, date, and time. When toggled full, the customer-facing catalog shall show that slot as fully booked | Should | P12 to A12.3 to S12.3 |
| **FR-SC-07** | The system shall keep availability figures derived from confirmed bookings, so that a booking reduces the remaining slot count without a staff member editing it by hand | Should | P12 to A12.1. Supports FR-SC-04 |

### 3.4 Booking intake and records (BK)

| ID | Requirement | Priority | Source |
|---|---|---|---|
| **FR-BK-01** | The system shall provide a customer booking form that collects the chosen service, preferred date, number of guests, name, email, and contact number before the customer can submit | Must | P5 to A5.2 to S5.2. **Experiment 9, 3 of 5 persevere** |
| **FR-BK-02** | The system shall present the total price and the accepted payment methods before the customer confirms, and shall not accept a submission until the customer has seen them | Must | P10 to A10.3 to S10.3. **Experiment 8, 4 of 5 persevere** |
| **FR-BK-03** | The system shall maintain a single booking record holding, at minimum, guest name, contact details, travel dates, services chosen, assigned service provider, confirmation status, payment status, and pax. This record is the authoritative source for a booking | Must | P2 to A2.1 to S2.1. **Experiment 2, 100 percent persevere** |
| **FR-BK-04** | The system shall let staff search and sort the booking record by guest name, date, and pax | Must | P3 to A3.1 to S3.1. **Experiment 5 pending**, but this is the direct replacement for the physical board and the survey names reading and checking as the slowest step |
| **FR-BK-05** | The system shall require designated fields when a booking is created or edited, so a booking cannot be saved with the required guest details missing | Should | P8 to A8.1 to S8.1 |
| **FR-BK-06** | The system shall highlight incomplete fields in the staff booking view, for example a missing hotel name or pax count, so staff can see gaps at a glance | Should | P2 to A2.3 to S2.3 |
| **FR-BK-07** | The system shall provide a dashboard tab listing bookings that are incomplete or on standby, sorted by how many days the customer has been waiting, so the oldest are visible first | Must | P8 to A8.2 to S8.2. **Experiment 11, persevere** |
| **FR-BK-08** | The system shall mark a booking that was updated in the previous 24 hours with a visible indicator, so staff notice changes made by another staff member | Should | P4 to A4.1 to S4.1 |
| **FR-BK-09** | The system shall let staff record a booking on behalf of a customer who inquired through chat, using the same form and the same validation as the customer-facing path | Must | P4 to A4.1. Client process: staff record most bookings |

### 3.5 Schedule updates and notifications (UP)

| ID | Requirement | Priority | Source |
|---|---|---|---|
| **FR-UP-01** | The system shall let staff select multiple bookings with checkboxes and change their status, or move them to a new date, in one action | Must | P9 to A9.1 to S9.1 |
| **FR-UP-02** | The system shall send one notification to every guest whose booking is affected by a selected change, without the staff member opening each booking | Must | P9 to A9.3 to S9.3 |
| **FR-UP-03** | The system shall let staff enter one or more cancelled dates caused by a weather suspension. The system shall identify every affected booking and email those customers, offering the option to change their itinerary | Should | P9 to A9.2 to S9.2 |
| **FR-UP-04** | The system shall let staff tag bookings by date and send a single-click broadcast to all of them during a Coast Guard advisory | Must | P7 to A7.1 to S7.1. **Experiment 3, persevere, more than 6 bookings affected** |
| **FR-UP-05** | The system shall remind staff to follow up with a supplier when requested alternative arrangements remain unconfirmed after one business day | Should | P7 to A7.2 to S7.2 |
| **FR-UP-06** | The system shall email a reservation acknowledgment to the customer summarizing the details saved for staff processing | Should | P11 to A11.1 to S11.1 |
| **FR-UP-07** | The system shall update the staff-side booking table automatically when a customer submits, reschedules, or cancels, so staff do not re-enter it | Should | P11 to A11.2 to S11.2 |
| **FR-UP-08** | The system shall email a booking request acknowledgment stating that the request is under review, with an estimated time for the confirmation | Should | P12 to A12.2 to S12.2 |
| **FR-UP-09** | The system shall email the customer after staff approve or reject a booking request, stating the outcome and the next step | Must | Swimlane diagram: Send email notifying customer of booking status. Supports FR-BK-07 |

### 3.6 Cancellation and advisory (CX)

| ID | Requirement | Priority | Source |
|---|---|---|---|
| **FR-CX-01** | The system shall provide an advisory management section where staff select the water activities and the date range named in a Coast Guard advisory. The system shall then highlight every affected booking at the top of the booking list | Must | P13 to A13.3 to S13.3 |
| **FR-CX-02** | The system shall record a refund status against a booking, using the values Pending Review, Approved, Processing, and Completed, so staff can tell whether a refund is still open or already settled | Must | P13 to A13.1 to S13.1. **Experiment 10 pivoted on the mass-refund assumption**, so this tracks refunds rather than computes them |
| **FR-CX-03** | The system shall let staff mark an advisory as affecting a package itinerary, so that transfers, hotel nights, and unaffected land activities are not wrongly cancelled alongside the water activity | Must | P13 to A13.3. The client described untangling package itineraries as one of the costs |
| **FR-CX-04** | The system shall prevent a booking from remaining in a confirmed state after its slot is covered by an advisory, and shall require staff to resolve it to rescheduled, refunded, or cancelled | Should | P13 to A13.3. Supports FR-CX-01 |

### 3.7 Payments and refunds (PY)

| ID | Requirement | Priority | Source |
|---|---|---|---|
| **FR-PY-01** | The system shall provide a payment summary for a booking listing the price breakdown, the total, and the accepted payment methods before confirmation | Must | P10 to A10.3 to S10.3. **Experiment 8, 4 of 5 persevere** |
| **FR-PY-02** | The system shall provide a form where a customer uploads proof of payment, an image or PDF, against their booking | Should | P10 to A10.2 to S10.2. **Experiment 6 pending** |
| **FR-PY-03** | The system shall send a confirmation email that states the payment methods and where to submit proof of payment | Should | P10 to A10.1 to S10.1 |
| **FR-PY-04** | The system shall let staff mark proof of payment as received and verified, with the verifying staff member and the timestamp recorded | Should | P10 to A10.1. Client staff currently record cash collection by hand |
| **FR-PY-05** | The system shall not process card payments, hold card data, or require a deposit for services. Hotel bookings may record the 50 percent deposit as a payment status only | Must | Client statement. Constraint in 2.4. Confirmed by Experiment 10 |

### 3.8 Inquiries and communication (IQ)

| ID | Requirement | Priority | Source |
|---|---|---|---|
| **FR-IQ-01** | The system shall send an automatic acknowledgment when a customer inquiry or booking request is received, stating that the message arrived and when a reply can be expected | Should | P1 to A1.1 to S1.1 |
| **FR-IQ-02** | The system shall present a frequently asked questions section covering common booking questions, so a customer can get an answer without waiting for staff | Could | P5 to A5.3 to S5.3 |
| **FR-IQ-03** | The system shall let a customer with a completed booking submit a rating, a photo, and the date of the experience | Could | P6 to A6.3 to S6.3 |
| **FR-IQ-04** | The system shall present the catalog information in a form that works on a mobile screen without horizontal scrolling | Should | Customers reach the business on mobile through social media |

### 3.9 Dashboards and monitoring (DB)

| ID | Requirement | Priority | Source |
|---|---|---|---|
| **FR-DB-01** | The system shall provide the owner a dashboard showing the confirmation status of every booking and the follow-ups still pending | Must | P1 to A1.2 to S1.2 |
| **FR-DB-02** | The system shall show the owner a colour-coded badge on each booking indicating how long it has been pending supplier confirmation, so a lagging booking is visible without opening it | Should | P1 to A1.3 to S1.3 |
| **FR-DB-03** | The system shall show the owner the bookings affected by an active advisory as a single grouped view, with counts of how many are rescheduled, refunded, or unresolved | Should | P7 to A7.1. Supports FR-CX-01 and FR-CX-04 |

### 3.10 Requirement counts

| Module | Must | Should | Could | Total |
|---|---|---|---|---|
| AC access | 3 | 1 | 0 | 4 |
| SC catalog | 0 | 6 | 1 | 7 |
| BK booking | 6 | 3 | 0 | 9 |
| UP updates | 4 | 5 | 0 | 9 |
| CX cancellation | 3 | 1 | 0 | 4 |
| PY payments | 2 | 3 | 0 | 5 |
| IQ inquiries | 0 | 2 | 2 | 4 |
| DB dashboards | 1 | 2 | 0 | 3 |
| **Total** | **19** | **23** | **3** | **45** |

---

## 4. Non-Functional Requirements

The lesson notes that not every quality attribute applies to every system. Only the ones that matter to this client are listed, and each names why.

### 4.1 Performance

| ID | Requirement | Why |
|---|---|---|
| **NFR-PERF-01** | A booking lookup by guest name, date, or pax shall return results within 2 seconds for a record set of up to 10,000 bookings | Replaces a manual search that took 5 to 10 minutes. Experiment 5 criterion was under 1 minute, so 2 seconds leaves margin |
| **NFR-PERF-02** | Any page in the back-office interface shall become interactive within 3 seconds on a standard office connection | the Owner or Staff works while on the phone with customers. Waiting is what they complained about |
| **NFR-PERF-03** | The customer catalog and booking form shall load within 4 seconds on a 3G-equivalent mobile connection | Customers are on mobile data in Boracay |
| **NFR-PERF-04** | A batch action affecting up to 50 bookings shall complete within 10 seconds, and shall report progress while it runs | A mass cancellation can affect more than 10 bookings at once, and the survey reports coordination taking 1 to 3 hours |

### 4.2 Availability and reliability

| ID | Requirement | Why |
|---|---|---|
| **NFR-AVAIL-01** | The system shall be available 99 percent of the time between 6:00 and 22:00 Philippine time, and shall tolerate brief outages outside those hours | Bookings and inquiries arrive throughout the operating day |
| **NFR-REL-01** | No confirmed booking, payment record, or refund status shall be lost after a commit, including during a peak-season burst | Bookings are the business's revenue record |
| **NFR-REL-02** | The system shall keep a nightly backup with at least 30 days of retention | Replaces the digital backup the owner currently makes by hand |
| **NFR-REL-03** | An email send failure shall not block the booking operation. The system shall record the failure and retry, and staff shall see the failed notification | Six requirements depend on the notification channel. The booking must not be blocked by an email outage |

### 4.3 Security

| ID | Requirement | Why |
|---|---|---|
| **NFR-SEC-01** | Passwords shall be stored using a salted one-way hash, never in plain text | Basic practice |
| **NFR-SEC-02** | All traffic shall use TLS. Sessions shall expire after a period of inactivity | Customer contact details and payment records are in the system |
| **NFR-SEC-03** | Access shall be enforced server-side on every request, not only by hiding interface elements | A hidden button is not a permission |
| **NFR-SEC-04** | One-time passcodes for password recovery shall expire and shall be single-use | Prevents replay |

### 4.4 Privacy and data protection

| ID | Requirement | Why |
|---|---|---|
| **NFR-PRIV-01** | The system shall comply with the Data Privacy Act of 2012, RA 10173, including a stated purpose for collection, access limited to authorized roles, and a deletion path on request | The client consented in writing to the use of interview material conditional on guest privacy |
| **NFR-PRIV-02** | The system shall not store card numbers, CVV values, or full card data | No card payments are taken. Storing them adds risk with no benefit |
| **NFR-PRIV-03** | Guest names, contact details, and proof-of-payment files shall be visible only to the Owner or Staff, and to the customer who owns the booking | Client stated requirement |
| **NFR-PRIV-04** | Proof-of-payment files shall be stored in a location not reachable by a public URL, and served only through an authenticated request | A public link to a payment screenshot is a leak |
| **NFR-PRIV-05** | The manifest fields, name, age, sex, origin, and hotel, shall be exported only for tour operations | The manifest is the operational document. It should not become a general data export |

### 4.5 Usability

| ID | Requirement | Why |
|---|---|---|
| **NFR-USA-01** | A staff member shall be able to record a new booking in under 2 minutes with a standard set of details | The survey reports 5 to 10 minutes to log a single update. the Owner or Staff frustration was about mistakes and disorganization, so speed must not come at the cost of accuracy |
| **NFR-USA-02** | A staff member shall be able to complete a batch status change for 10 bookings in under 1 minute | The alternative is opening each booking individually |
| **NFR-USA-03** | The customer booking flow shall show the number of remaining steps at all times | From S6.2, the guided process with a progress indicator |
| **NFR-USA-04** | Error messages shall state what is wrong and what to do next, in plain language, not a code | Customers are not technical |
| **NFR-USA-05** | The interface shall be usable on a screen 360 pixels wide without horizontal scrolling | Common entry-level Android screen width |

### 4.6 Maintainability and portability

| ID | Requirement | Why |
|---|---|---|
| **NFR-MAINT-01** | The system shall be organised into modules named in section 3, so a change to one module does not require a change to another | The SRS is also the architecture input to the SDD |
| **NFR-MAINT-02** | Every requirement in this document shall be discoverable in the code by its identifier, for example in a comment or a test name | Traceability has to survive into the build |
| **NFR-PORT-01** | The system shall run in a modern browser on Windows, macOS, Android, and iOS with no client installation | The owner and staff may not all use the same device |
| **NFR-PORT-02** | The system shall not depend on a specific operating system or a single vendor for hosting | Avoids lock-in for a small business |

### 4.7 Scalability and auditability

| ID | Requirement | Why |
|---|---|---|
| **NFR-SCALE-01** | The system shall handle at least three times the current peak-season booking volume without a change to the data model | The client said volume concentrates in peak season, but exact figures were not collected |
| **NFR-SCALE-02** | The service catalog shall support growth in the number of services and providers without a schema change | The business adds activities and partners |
| **NFR-AUDIT-01** | Every status change on a booking shall record who made it and when | Replaces the manual step of logging who collected a payment, named on the fishbone Man branch |
| **NFR-AUDIT-02** | A proof-of-payment verification shall record the verifying staff member and the time | Payment disputes are otherwise unresolvable |

---

## 5. System Models

The lessons treat the models as part of the requirements, not as an afterthought. A requirement stated only in prose is harder to check and easier to misread. The models below are the requirements drawn.

### 5.1 Use case diagram

**The course rules for this diagram, given in class.** These are constraints, not choices.

| Rule | Detail |
|---|---|
| **Maximum main functions** | **5, including Login** |
| **Minimum main functions** | **3** |
| **Naming** | Every main function **starts with a verb** |
| **Subfunctions** | **Not on this diagram.** They are defined in the use case descriptions in the SDD |
| **Basis** | The Validation Board problems and the real actors |
| **What is not a function** | A webpage is not a function. "FAQ Page" is content |
| **Tool** | draw.io, using Actor and Use Case with the association arrow, or DIA offline |

**The older reference diagram** was `../02-Diagrams/UseCase_Activity.png`, removed from the repository on November 18, 2026. It was stale: two actors, the Owner or Staff and Customer, and four use cases. The current model is `../02-Diagrams/SRS/svg/Grp4_UseCase-[UPDATED] 2.0 Use-Case.drawio.png`.

**Three changes this SRS makes.**

1. **Owner and Staff are separate actors.** The earlier single back-office actor, the Owner or Staff, is retired. The client's restriction is enforced at the actor level, so only the Owner manages the catalog, the staff accounts, and the logs, and only the Owner sees payment records.
2. **A fifth main function is added, Manage Payments**, because the client collects cash and logs it by hand, and the fishbone names that as a manual step. Four is below the maximum of five, so there is room.
3. **The side notes that list subfunctions are removed**, because the course rule keeps subfunctions off this diagram and puts them in the SDD.

### The six main functions

| # | Main function, verb first | Actor | Requirements it covers | Modules folded in |
|---|---|---|---|---|
| 1 | **Authenticate Access** | Customer, Owner, Staff | FR-AC-01 to FR-AC-04 | AC |
| 2 | **Manage Services** | Customer, Owner, Staff | FR-SC-01, FR-SC-02, FR-SC-04 to FR-SC-07, FR-IQ-04 | SC, plus FR-IQ-04 |
| 3 | **Manage Booking** | Customer, Owner, Staff | FR-SC-03, FR-SC-07, FR-BK-01 to FR-BK-09, FR-UP-01 to FR-UP-09, FR-CX-01 to FR-CX-04, FR-DB-01 to FR-DB-03, FR-PY-01 to FR-PY-05 | BK, UP, CX, DB, PY, plus FR-SC-03 and FR-SC-07 from SC |
| 4 | **Manage Inquiries** | Customer, Owner, Staff | FR-IQ-01 to FR-IQ-03 | IQ |
| 5 | **Manage Account** | Customer, Owner, Staff | FR-AC-03, FR-AC-04 | AC |
| 6 | **Manage Logs** | Owner | **No numbered requirement yet** | none |

**Login and account creation are combined under Authenticate Access**, so six functions fit the same allowance as five. **Manage Payments is folded into Manage Booking**, because the payment steps already live inside that flow. **Manage Logs carries no numbered requirement yet**, and that is a coverage gap to close before the STP is written.

**FR-IQ-04 keeps its IQ identifier because of where it was first logged, but it is a catalog presentation requirement.** It appears in the Manage Services row because UC-02 and R-5.2a carry it.

**FR-SC-03 keeps its SC identifier but sits in the Manage Booking row.** It is the ordered booking sequence, and UC-03 and R-5.3a carry it.

**FR-SC-07 appears in both the Manage Services and Manage Booking rows.** The derived count is displayed in Manage Services and changed by a confirmed booking in Manage Booking.

**Why Manage Booking absorbs four modules.** Schedule updates, cancellations, advisories, and dashboards are all actions taken **on a booking**. Putting them on the diagram as separate main functions would exceed the limit and would also split one actor's job across five bubbles. They are subfunctions of Manage Booking, which is exactly where the SDD's extended use case diagram will show them.

### Diagram, in text

```
   +-------------+                                  +------------------+
   |  Customer   |----------------------------------| Login            |
   +-------------+                                  +------------------+
          |                                         +------------------+
          |-----------------------------------------| Manage Services  |
          |                                         +------------------+
          |                                         +------------------+
          |-----------------------------------------| Manage Booking   |
          |                                         +------------------+
          |                                         +------------------+
          |-----------------------------------------| Manage Inquiries |
          |                                         +------------------+
          |                                         +------------------+
          |-----------------------------------------| Manage Payments  |
          |                                         +------------------+
   +-------------+
   |    the Owner or Staff    |  to all five. Covers both owner and staff for now
   +-------------+
```

**Association rules to follow when drawing it.**

- One association line from an actor to each main function that actor can perform
- No arrows between use cases on this diagram. Include and extend belong in the SDD
- If an actor performs only one function, keep the line, but do not create a separate actor to avoid a line
- Three actors is the limit before the diagram looks complex, so do not add provider or system actors here

### What belongs in the SDD instead

| Content | Why it is not here |
|---|---|
| Subfunctions such as Add Service, Remove Service, Update Service, View Service | The course places subfunctions in the extended use case diagram and the use case descriptions in the SDD |
| Include and extend relationships | SDD only. The existing `../04-SDD/SDD1 Grp4 - 3ITE-Detailed Use-Case Diagram.drawio.png` already demonstrates the arrows. It needs the actor rename and the other four functions |
| Use case descriptions | The course places them in the SDD. Section 5.2 below is a working draft kept here for continuity, and should move to the SDD |

### 5.2 Use case descriptions

The lesson says a use case answers who the actor is, what their goal is, what must be true before it starts, what happens in the main flow, what could vary, and what is true at the end. Each description below follows that order.

#### UC-01 Login and access

| Field | Detail |
|---|---|
| **Actor** | Customer, Owner, Staff |
| **Goal** | Get into the system with the correct permissions |
| **Preconditions** | The user has an account. The user is on the login page |
| **Trigger** | The user opens the system, or a session expires |
| **Main flow** | 1. User enters email or username and password. 2. System validates the credentials. 3. System sends a 2FA code to the user's email. 4. User enters the 2FA code. 5. System verifies the code and loads the dashboard for that user's role. 6. Postcondition, the user can access the permitted functions |
| **Extensions** | 1a. Credentials invalid, system shows an error, increments the failed attempt count, and offers password recovery. 1b. After three failed attempts, a cooldown timer locks further attempts until it finishes. 1c. User chooses recovery, enters email, receives a one-time passcode, enters it, sets a new password, then returns to step 1. 1d. Passcode wrong or expired, system shows an error and allows a resend |
| **Postconditions** | An authenticated session with a role. Failed attempts are logged |

**Group additions recorded here, November 17, 2026.** The approved login activity diagrams, R-5.1a and R-5.1b, add a 2FA code at every login and a cooldown after three failed attempts. The team approved both, and neither has a numbered FR yet, the same situation as Manage Logs. The 2FA code is the one-time passcode that FR-AC-02 and NFR-SEC-04 already describe. Extension 1d still requires a resend offer after a wrong or expired passcode, which the drawings do not show yet, so the drawings need that branch on the next re-export.

#### UC-02 Browse the service catalog and check availability

| Field | Detail |
|---|---|
| **Actor** | Customer, Owner, Staff |
| **Goal** | Find a service and know whether it is available |
| **Preconditions** | None for viewing. Session not required |
| **Trigger** | The user opens the catalog |
| **Main flow** | 1. System lists services by category. 2. User opens a service. 3. System shows description, inclusions, duration, price, payment methods, and availability badges. 4. User optionally filters by budget, duration, or age suitability |
| **Extensions** | 3a. A slot is full, the badge reads fully booked and the user cannot select it. 3b. Remaining slots cannot accommodate the pax, the system shows a warning before the user proceeds |
| **Postconditions** | The user knows what is available and at what price |

#### UC-03 Create a booking request

| Field | Detail |
|---|---|
| **Actor** | Customer, Owner, Staff |
| **Goal** | Submit a complete booking request |
| **Preconditions** | UC-02 completed, a service and slot chosen |
| **Trigger** | The user chooses to book |
| **Main flow** | 1. System shows the guided form with a progress indicator. 2. User enters name, email, contact number, pax. 3. User chooses activity and timeslot. 4. System confirms the slot has capacity. 5. User reviews the itinerary and the price breakdown with payment methods. 6. User submits. 7. System saves the booking as pending, uploads it to the staff record, and emails an acknowledgment with the estimated confirmation time |
| **Extensions** | 4a. Slot has insufficient capacity, the system offers the next available slot or another date. 6a. A required field is missing, the system blocks submission and names the field. 7a. The acknowledgment email fails, the booking is still saved and staff see the failed notification |
| **Postconditions** | A booking exists in pending status. The customer has an acknowledgment. the Owner or Staff can see it in the booking record and the incomplete-bookings tab |

#### UC-04 Review and approve a booking

| Field | Detail |
|---|---|
| **Actor** | Owner and Staff |
| **Goal** | Confirm that a booking can proceed |
| **Preconditions** | A pending booking exists |
| **Trigger** | the Owner or Staff opens the pending list or the incomplete-bookings tab |
| **Main flow** | 1. the Owner or Staff opens the booking. 2. System shows all recorded details and any missing fields. 3. the Owner or Staff contacts the provider to confirm capacity. 4. the Owner or Staff marks approved. 5. System sets the status to confirmed and emails the customer with the outcome and next step |
| **Extensions** | 2a. Fields are missing, staff contact the customer and complete the record first. 3a. Provider cannot accommodate, staff reject or propose another slot. 5a. Email fails, status change is kept and the failure is shown |
| **Postconditions** | Booking is confirmed or rejected. The customer has been told. The audit log records the decision and who made it |

#### UC-05 Submit and verify proof of payment

| Field | Detail |
|---|---|
| **Actor** | Customer, Owner, Staff |
| **Goal** | Record that payment was made, without the system processing money |
| **Preconditions** | The booking is confirmed |
| **Trigger** | The customer pays by bank transfer, GCash, or cash and needs to prove it |
| **Main flow** | 1. Customer opens the payment section of their booking. 2. System shows the amount due, the methods, and where to submit proof. 3. Customer uploads an image or PDF. 4. System stores the file privately against the booking. 5. the Owner or Staff reviews and marks it verified. 6. System records the verifying the Owner or Staff user and the timestamp |
| **Extensions** | 3a. The file type or size is rejected, the system says why. 5a. Proof is unclear, staff mark it rejected with a reason and ask again |
| **Postconditions** | Payment status is recorded with provenance. No card data is stored |

#### UC-06 Record and update booking details

| Field | Detail |
|---|---|
| **Actor** | Owner and Staff |
| **Goal** | Keep the booking record correct after a change |
| **Preconditions** | The booking exists. the Owner or Staff is logged in |
| **Trigger** | A customer sends a change in chat, or details arrive late |
| **Main flow** | 1. the Owner or Staff searches the booking record by name, date, or pax. 2. the Owner or Staff opens the booking. 3. the Owner or Staff edits the changed field, service, date, or pax. 4. System validates required fields. 5. System saves and shows a 24-hour updated indicator on the row. 6. System writes an audit entry with the the Owner or Staff user and the time |
| **Extensions** | 1a. No matching booking, staff create a new record. 4a. A required field is still empty, the system saves the booking as incomplete and lists it on the incomplete-bookings tab |
| **Postconditions** | One authoritative record. No second entry anywhere |

#### UC-07 Handle a schedule change

| Field | Detail |
|---|---|
| **Actor** | Owner and Staff |
| **Goal** | Move one or many bookings to a new date and tell everyone affected |
| **Preconditions** | The affected bookings exist |
| **Trigger** | A provider reports a schedule change, or the customer asks for one |
| **Main flow** | 1. the Owner or Staff selects the bookings with checkboxes. 2. the Owner or Staff chooses the new date or status. 3. System shows the affected list before saving. 4. the Owner or Staff confirms. 5. System applies the change to all selected bookings in one action. 6. System emails every affected guest. 7. System records the change and the actor |
| **Extensions** | 4a. the Owner or Staff cancels, nothing is changed. 6a. An email fails, the change stays and the failure is listed |
| **Postconditions** | All selected bookings reflect the new date. All affected guests have been notified |

#### UC-08 Handle a mass cancellation or advisory

| Field | Detail |
|---|---|
| **Actor** | Owner and Staff |
| **Goal** | Deal with one Coast Guard advisory affecting many bookings |
| **Preconditions** | The advisory has been issued |
| **Trigger** | A Philippine Coast Guard memorandum suspends water operations for a date range |
| **Main flow** | 1. the Owner or Staff opens the advisory section. 2. the Owner or Staff selects the water activities and the date range from the advisory. 3. System lists every affected booking, marking transfers and hotel nights separately. 4. the Owner or Staff chooses the action, reschedule, refund, or cancel. 5. System applies the action to the selected bookings. 6. System emails each affected guest. 7. System sets the refund status where a refund applies |
| **Extensions** | 3a. No bookings are affected, the system says so. 4a. Some bookings need a different action, staff resolve them one at a time. 6a. Email failure is recorded and shown |
| **Postconditions** | Every affected booking has a resolved state. Guests have been told. Refund status is recorded |

#### UC-09 Send an inquiry and get an acknowledgment

| Field | Detail |
|---|---|
| **Actor** | Customer |
| **Goal** | Get a fast answer that the message arrived, and help themselves if possible |
| **Preconditions** | None |
| **Trigger** | The customer has a question before booking |
| **Main flow** | 1. Customer opens the inquiry form or the FAQ. 2. If the FAQ answers it, the customer stops. 3. Otherwise the customer submits a question with contact details. 4. System sends an automatic acknowledgment with the expected reply time. 5. the Owner or Staff answers |
| **Extensions** | 4a. The customer asked an after-hours question, the acknowledgment states when staff will reply |
| **Postconditions** | The customer knows the message arrived. the Owner or Staff has the inquiry |

#### UC-10 Manage services and slots

| Field | Detail |
|---|---|
| **Actor** | Owner and Staff |
| **Goal** | Keep the catalog and availability correct |
| **Preconditions** | the Owner or Staff is logged in |
| **Trigger** | A new activity is offered, a price changes, or a provider reports a slot full |
| **Main flow** | 1. the Owner or Staff opens Manage Services. 2. the Owner or Staff adds, edits, or removes a service. 3. the Owner or Staff sets price, inclusions, duration, and age suitability. 4. the Owner or Staff sets slots and capacity per date. 5. the Owner or Staff toggles a slot to full when a provider reports it. 6. the Owner or Staff looks up whether a slot can take the requested pax. 7. System updates the customer-facing catalog |
| **Extensions** | 2a. A service has existing bookings, the system refuses to delete it and offers to archive it instead. 5a. The toggle would make a confirmed booking invalid, the system lists the affected bookings before applying |
| **Postconditions** | The catalog matches what the business actually sells |

### 5.3 Activity diagrams

**The course rule.** **One activity diagram per function.** Not one for the whole system. The diagram starts at the **precondition** and ends at the **postcondition**, shows the subfunctions, the process flow, and every decision, and uses a **sync bar** where two processes run simultaneously.

**One restriction that catches people out.** In UML two processes may **not** meet at a single point. In a plain flowchart they can. If two flows converge, use a fork and a join bar, not a crossing arrow.

**So this project needs six activity diagrams**, one for each main function in section 5.1. The plan draws **twelve canvases**, because four functions have a customer side and a back-office side, Manage Booking has one more for the batch and advisory flow, Manage Logs is a single canvas, and Authenticate Access is drawn as two per-actor canvases, R-5.1a and R-5.1b. The blueprint is `R5-Steps-For-Aurora.md`, and the drawn set is in `../02-Diagrams/svg`.

| # | Function | Canvases | Status |
|---|---|---|---|
| 1 | **Authenticate Access** | R-5.1a Customer side, R-5.1b Owner and Staff side | **Approved and drawn by the group, November 17, 2026.** Login with a 2FA code at every login, account creation for the Customer, password recovery, and a cooldown after three failed attempts |
| 2 | **Manage Services** | R-5.2a Customer side, R-5.2b Owner and Staff side | **Generated.** The back-office canvas covers add, edit, remove, view, the slot lookup, and the capacity toggle |
| 3 | **Manage Booking** | R-5.3a Customer side, R-5.3b Owner and Staff side, R-5.3c Batch and Advisory | **Generated.** A request stays Pending until staff confirm it into a Booking. Payment proof upload and verification sit inside the back-office canvas |
| 4 | **Manage Inquiries** | R-5.4a Customer side, R-5.4b Owner and Staff side | **Generated** |
| 5 | **Manage Account** | R-5.5a Customer side, R-5.5b Owner and Staff side | **Generated.** Replaces the retired Manage Payments pair |
| 6 | **Manage Logs** | R-5.6 Owner | **Generated.** Owner only |

**Manage Payments is retired as a function.** FR-PY-01 to FR-PY-05 stay numbered and now trace to Manage Booking through R-5.3a and R-5.3b.

**The existing Booking diagram already meets the structural standard.** It has a precondition, a postcondition, two decisions with guarded branches, a fork to the email and the staff record, and a join. `R5-Steps-For-Aurora.md` section 11 lists the four content additions it still needs. Use its structure as the template for the other canvases.

**The canvases are assigned as Figure R-5.** See `R5-Steps-For-Aurora.md` for the flow, the pre and post conditions, the Mermaid source, and the requirement trace for each one. The Authenticate Access pair is drawn and approved. The remaining canvases are still to be drawn in draw.io.

### Branches inside the six functions that must not be dropped

| Flow | Where it lives | Closes |
|---|---|---|
| Mass cancellation and advisory handling | R-5.3c, the advisory branch | FR-CX-01 to FR-CX-04, FR-UP-03, FR-UP-04, FR-DB-03, UC-08 |
| Batch schedule update | R-5.3c, the schedule-change branch | FR-UP-01, FR-UP-02, UC-07 |
| Proof-of-payment verification | R-5.5b, the whole canvas | FR-PY-04, UC-05 |
| Incomplete booking detection | R-5.3b, the completeness decision | FR-BK-05 to FR-BK-07 |

**The batch and advisory flows share one canvas, R-5.3c. Proof verification is the whole of R-5.5b, and incomplete booking detection is a decision branch in R-5.3b.** Confirm with the PM if a separate canvas is preferred for any of them. A separate canvas is acceptable if the flow is large enough to be unreadable inside the parent function.

### 5.4 Model gaps carried forward to the SDD

The SDD template in `../04-SDD/reference/AppendixC_Software design document.pdf` asks for models this SRS does not include, because they belong to design rather than requirements. They are listed here so the handover is explicit.

| SDD figure | Required by | Status |
|---|---|---|
| Figure D2.1 Detailed use case with dependences and inclusions | SDD section 2a | Partly exists, Manage Services only. One of five functions |
| Figure D2.2 Swimlane diagram | SDD section 2a | One of five exists, Manage Booking. The existing file still uses the Owner or Staff and needs the actor split |
| Figure D2.3 System sequence diagram | SDD section 2b | **Missing** |
| Figure D2.4.x Subsystem sequence diagrams | SDD section 2b | **Missing** |
| Figure D3 E-R diagram | SDD section 3a | **Missing.** Section 6.1 lists the entities it must contain |
| Table 3 Data dictionary | SDD section 3b | **Missing.** Section 6.2 is a first cut |
| Figure D4 Class diagram | SDD section 4 | **Missing** |
| Screen mockups | SDD section 5.2 | **Missing** |

---

## 6. Data Requirements

### 6.1 Entities

| Entity | Purpose |
|---|---|
| **Account** | A login identity and its role |
| **Customer** | A guest who books, with contact details |
| **Provider** | A partner service provider |
| **Service** | A sellable activity, transfer, or hotel night |
| **ServiceProvider** | Which provider delivers which service |
| **Slot** | A service on a date and time, with capacity |
| **Booking** | A guest's reservation, the central record |
| **ItineraryItem** | One service inside a booking, with pax |
| **Payment** | One payment recorded against a booking, with method and verified state |
| **ProofOfPayment** | An uploaded file tied to a payment |
| **Refund** | A refund status tied to a booking |
| **Inquiry** | A customer question that is not yet a booking |
| **Advisory** | A Coast Guard advisory with a date range and affected services |
| **AdvisoryImpact** | Which services and bookings an advisory covers |
| **Notification** | One outbound message, its channel, recipient, and outcome |
| **AuditEntry** | One status change, who made it, and when |
| **Manifest** | The per-tour guest document, name, age, sex, origin, hotel |

### 6.2 Data dictionary, first cut

| Entity | Attribute | Type | Description |
|---|---|---|---|
| Account | account_id | UUID | Primary key |
| Account | email | String, unique | Login identity |
| Account | password_hash | String | Salted hash, never plain text |
| Account | role | Enum | CUSTOMER, STAFF, OWNER |
| Account | is_active | Boolean | Disabled accounts cannot log in |
| Customer | customer_id | UUID | Primary key |
| Customer | full_name | String | Guest name |
| Customer | email | String | Contact email, used for notices |
| Customer | phone | String | Contact number |
| Customer | account_id | UUID, nullable | Set when the guest has an account |
| Provider | provider_id | UUID | Primary key |
| Provider | name | String | Provider business name |
| Provider | contact_name | String | Person staff call |
| Provider | contact_phone | String | Phone |
| Provider | category | Enum | WATER_SPORTS, LAND_ACTIVITY, HOTEL |
| Service | service_id | UUID | Primary key |
| Service | name | String | Display name |
| Service | category | Enum | TRANSFER, WATER_SPORTS, LAND_ACTIVITY, HOTEL |
| Service | description | Text | What is included |
| Service | duration_minutes | Integer | For filters |
| Service | price | Decimal | Base price |
| Service | age_min, age_max | Integer | For age filter |
| Service | is_active | Boolean | Archived rather than deleted |
| ServiceProvider | service_id, provider_id | UUID pair | Which provider delivers it |
| Slot | slot_id | UUID | Primary key |
| Slot | service_id | UUID | Foreign key |
| Slot | slot_date | Date | Date of the slot |
| Slot | start_time | Time | Start time |
| Slot | capacity | Integer | Maximum pax |
| Slot | booked_count | Integer | Derived from confirmed bookings |
| Slot | is_manually_full | Boolean | Set by the capacity toggle |
| Booking | booking_id | UUID | Primary key |
| Booking | booking_ref | String, unique | Human-readable reference given to the guest |
| Booking | customer_id | UUID | Foreign key |
| Booking | booking_status | Enum | PENDING, CONFIRMED, REJECTED, RESCHEDULED, CANCELLED |
| Booking | payment_status | Enum | UNPAID, PROOF_SUBMITTED, VERIFIED, PAID_ON_ARRIVAL |
| Booking | confirmation_status | Enum | PENDING_SUPPLIER, CONFIRMED, FAILED |
| Booking | travel_start_date | Date | Trip start |
| Booking | travel_end_date | Date | Trip end |
| Booking | total_amount | Decimal | Sum of itinerary items |
| Booking | incomplete_since | DateTime, nullable | Set when a required field is missing |
| Booking | updated_at | DateTime | Drives the 24-hour indicator |
| Booking | created_by | UUID | Account that created it |
| ItineraryItem | item_id | UUID | Primary key |
| ItineraryItem | booking_id | UUID | Foreign key |
| ItineraryItem | service_id | UUID | Foreign key |
| ItineraryItem | slot_id | UUID, nullable | Null for open-date services |
| ItineraryItem | pax | Integer | Guests on this item |
| ItineraryItem | unit_price | Decimal | Price captured at booking time |
| Payment | payment_id | UUID | Primary key |
| Payment | booking_id | UUID | Foreign key |
| Payment | method | Enum | CASH, GCASH, BANK_TRANSFER, CARD_ON_SITE |
| Payment | amount | Decimal | Amount received |
| Payment | payment_status | Enum | PENDING, VERIFIED, REJECTED |
| Payment | verified_by | UUID, nullable | the Owner account |
| Payment | verified_at | DateTime, nullable | When verified |
| ProofOfPayment | proof_id | UUID | Primary key |
| ProofOfPayment | payment_id | UUID | Foreign key |
| ProofOfPayment | file_path | String | Private storage reference |
| ProofOfPayment | file_type | String | Image or PDF |
| ProofOfPayment | uploaded_at | DateTime | Upload time |
| Refund | refund_id | UUID | Primary key |
| Refund | booking_id | UUID | Foreign key, one active refund per booking |
| Refund | refund_status | Enum | PENDING_REVIEW, APPROVED, PROCESSING, COMPLETED |
| Refund | reason | Text | Advisory reference or other |
| Refund | updated_at | DateTime | Last status change |
| Inquiry | inquiry_id | UUID | Primary key |
| Inquiry | customer_name | String | Name given in the inquiry |
| Inquiry | contact | String | Email or phone |
| Inquiry | channel | Enum | MESSENGER, FACEBOOK, TIKTOK, FORM, OTHER |
| Inquiry | message | Text | The question |
| Inquiry | inquiry_status | Enum | NEW, ANSWERED, CONVERTED, CLOSED |
| Inquiry | assigned_to | UUID, nullable | an Owner or Staff account |
| Advisory | advisory_id | UUID | Primary key |
| Advisory | agency | String | Philippine Coast Guard |
| Advisory | start_date, end_date | Date | Suspended range |
| Advisory | description | Text | Advisory reference |
| AdvisoryImpact | advisory_id, service_id | UUID pair | Which services are suspended |
| AdvisoryImpact | booking_id | UUID, nullable | Bookings confirmed as affected |
| Notification | notification_id | UUID | Primary key |
| Notification | booking_id | UUID, nullable | Related booking |
| Notification | recipient | String | Email address |
| Notification | notification_type | Enum | ACK, CONFIRMATION, CANCELLATION, REMINDER |
| Notification | send_status | Enum | QUEUED, SENT, FAILED |
| Notification | sent_at | DateTime | When attempted |
| AuditEntry | audit_id | UUID | Primary key |
| AuditEntry | entity | String | Table name |
| AuditEntry | entity_id | UUID | Row affected |
| AuditEntry | action | Enum | CREATE, UPDATE, STATUS_CHANGE, DELETE |
| AuditEntry | actor_account_id | UUID | Who did it |
| AuditEntry | changed_at | DateTime | When |
| Manifest | manifest_id | UUID | Primary key |
| Manifest | tour_date | Date | Date of tour |
| Manifest | booking_id | UUID | Foreign key |
| Manifest | guest_name, age, sex, origin, hotel | Mixed | The paper manifest fields |

### 6.3 Data rules

| Rule | Reason |
|---|---|
| A booking shall always reference exactly one customer | Prevents orphan bookings |
| A confirmed booking shall always reference a slot with capacity | Prevents overbooking |
| `booked_count` shall be derived from confirmed and rescheduled bookings, never typed by hand | Removes a manual step and a source of drift |
| A payment shall never store card data | Constraint in 2.4 |
| A proof of payment shall never be publicly reachable | NFR-PRIV-04 |
| A refund shall reference the advisory that caused it | Explains why the refund exists |
| A booking shall be archived, not deleted, once it has a payment | Keeps the financial trail |
| A service with existing bookings shall be archived, not deleted | Keeps historical bookings valid |
| Every status change shall write an audit entry in the same transaction | NFR-AUDIT-01 |

---

## 7. Traceability

### 7.1 Problem to requirement

Every requirement below comes from a problem the client described. The chain is problem, assumption, experiment, result, requirement.

| Problem | Assumption | Solution | Experiment | Result | Requirement |
|---|---|---|---|---|---|
| **P1** Owner cannot monitor coordination | A1.1 | S1.1 | none | none | FR-IQ-01 |
| P1 | A1.2 | S1.2 | none | none | FR-DB-01 |
| P1 | A1.3 | S1.3 | none | none | FR-DB-02 |
| **P2** Time spent verifying | A2.1 | S2.1 | 2 | **100% persevere** | FR-BK-03 |
| P2 | A2.2 | S2.2 | none | none | FR-BK-05 |
| P2 | A2.3 | S2.3 | none | none | FR-BK-06 |
| **P7** Mass cancellation coordination | A7.1 | S7.1 | 3 | **persevere** | FR-UP-04 |
| P7 | A7.2 | S7.2 | none | none | FR-UP-05 |
| **P13** Refund tracking | A13.1 | S13.1 | none | none | FR-CX-02 |
| P13 | A13.2 | S13.2 | 10 | **0%, pivot** | **excluded**, see 7.2 |
| P13 | A13.3 | S13.3 | none | none | FR-CX-01, FR-CX-03 |
| **P3** Verification slow, handwritten | A3.1 | S3.1 | 5 | **pending** | FR-BK-04 |
| P3 | A3.2 | S3.2 | none | none | FR-SC-05 |
| **P4** Schedule change monitoring | A4.1 | S4.1 | none | none | FR-BK-08 |
| P4 | A4.2 | S4.2 | 4 | **0 of 1, pivot** | **excluded**, see 7.2 |
| **P8** Follow up for missing details | A8.1 | S8.1 | none | none | FR-BK-05 |
| P8 | A8.2 | S8.2 | 11 | **persevere** | FR-BK-07 |
| **P9** Identify and notify affected guests | A9.1 | S9.1 | none | none | FR-UP-01 |
| P9 | A9.2 | S9.2 | none | none | FR-UP-03 |
| P9 | A9.3 | S9.3 | none | none | FR-UP-02 |
| P9 | A9.5 | S9.5 | 12 | **pivot** | **deferred**, see 7.2 |
| **P5** Relies on manual replies | A5.1 | S5.1 | 1 | **0 of 5, pivot** | **excluded**, see 7.2 |
| P5 | A5.2 | S5.2 | 9 | **3 of 5 persevere** | FR-BK-01 |
| P5 | A5.3 | S5.3 | none | none | FR-IQ-02 |
| **P6** Hard to navigate social media | A6.1 | S6.1 | 7 | **pending** | FR-SC-01 |
| P6 | A6.2 | S6.2 | none | none | FR-SC-03 |
| P6 | A6.3 | S6.3 | none | none | FR-IQ-03 |
| P6 | A6.4 | S6.4 | none | none | FR-SC-02 |
| **P10** Payment methods and proof | A10.1 | S10.1 | none | none | FR-PY-03 |
| P10 | A10.2 | S10.2 | 6 | **pending** | FR-PY-02 |
| P10 | A10.3 | S10.3 | 8 | **4 of 5 persevere** | FR-BK-02, FR-PY-01 |
| **P11** Asked for the same details | A11.1 | S11.1 | none | none | FR-UP-06 |
| P11 | A11.2 | S11.2 | none | none | FR-UP-07 |
| **P12** Delays at peak | A12.1 | S12.1 | none | none | FR-SC-04, FR-SC-07 |
| P12 | A12.2 | S12.2 | none | none | FR-UP-08 |
| P12 | A12.3 | S12.3 | none | none | FR-SC-06 |

### 7.2 What was excluded, and why

**This is the most important table in the document.** A requirement that failed its experiment is a feature the business does not need. Keeping it would repeat the mistake the professor warned about.

| Excluded | Experiment | Result | What the data showed | What replaced it |
|---|---|---|---|---|
| **S5.1** Automatic inquiry acknowledgment as a reply-speed fix | 1 on A5.1 | 0 of 5, **pivot** | No customer waited over 24 hours. Most replies arrive within an hour. Frustration is about unclear information, not speed | FR-IQ-01 stays, but as an acknowledgment for clarity, not for speed. FR-BK-01 addresses the real complaint |
| **S4.2** A single designated record to reduce app switching | 4 on A4.2 | 0 of 1, **pivot** | Task duration is not the bottleneck. Switching apps did not cost more than 15 minutes | Nothing. The problem was reframed as overlooked updates, which FR-BK-08 addresses |
| **S13.2** Refund summary and computation | 10 on A13.2 | 0 percent, **pivot** | Guests pay cash on arrival. Mass refunds do not exist in the workflow | FR-CX-02 tracks refund status. It does not compute amounts |
| **S9.5** Interactive cancellation message with preset replies | 12 on A9.5 | **pivot** | The assumption read that a one-way notice would not help because guests reply with follow-ups. The pivot shows the opposite: bulk notification alone is enough | FR-UP-01 and FR-UP-02 carry the bulk action. S9.5 is **deferred, not deleted**. Confirm the experiment direction with the team before building it |

**One caution on S9.5.** The assumption is phrased negatively, so a pivot is easy to misread. If the team intends to keep S9.5, the assumption must be restated positively before the requirement can be traced. Until then it stays out of the numbered set.

### 7.3 Pending experiments and what they affect

Three experiments have no result. The requirements they support are marked Should and are the first to cut if time runs short.

| Experiment | Assumption | Affects | If the experiment fails |
|---|---|---|---|
| 5 | A3.1 | FR-BK-04, FR-SC-05 | The searchable record is still justified by survey data on verification time, so FR-BK-04 survives. FR-SC-05 is dropped |
| 6 | A10.2 | FR-PY-02 | Customers will keep sending proof through chat. The upload form is dropped and staff attach the screenshot instead |
| 7 | A6.1 | FR-SC-01, FR-SC-03, FR-SC-02 | Customers prefer asking in chat. The catalog stays as an information page but the guided self-service flow is cut |

### 7.4 Requirement to use case

| Use case | Requirements |
|---|---|
| UC-01 Login and access | FR-AC-01, FR-AC-02, FR-AC-03, FR-AC-04 |
| UC-02 Browse catalog | FR-SC-01, FR-SC-02, FR-SC-04, FR-SC-06, FR-IQ-04 |
| UC-03 Create booking request | FR-BK-01, FR-BK-02, FR-BK-05, FR-SC-03, FR-SC-07, FR-UP-06, FR-UP-07, FR-UP-08 |
| UC-04 Review and approve | FR-BK-06, FR-BK-07, FR-UP-09, FR-DB-01, FR-DB-02 |
| UC-05 Submit and verify proof of payment | FR-PY-01, FR-PY-02, FR-PY-03, FR-PY-04, FR-PY-05 |
| UC-06 Record and update booking | FR-BK-03, FR-BK-04, FR-BK-05, FR-BK-08, FR-BK-09 |
| UC-07 Handle a schedule change | FR-UP-01, FR-UP-02, FR-UP-05 |
| UC-08 Handle mass cancellation | FR-CX-01, FR-CX-02, FR-CX-03, FR-CX-04, FR-UP-03, FR-UP-04, FR-DB-03 |
| UC-09 Send inquiry | FR-IQ-01, FR-IQ-02, FR-IQ-03 |
| UC-10 Manage services and slots | FR-SC-05, FR-SC-06 |

---

## 8. Requirements Validation

The lesson lists the questions a requirements review should ask. Each is answered for this document.

| Validation question | Answer |
|---|---|
| Is each requirement consistent with the overall objective? | Yes. Every requirement serves one objective, one authoritative record for a booking, and removes a manual step the fishbone names |
| Are requirements at the proper level of abstraction? | Yes. Requirements state what, not how. Screen layout and table structure are left to the SDD |
| Is the requirement really necessary, or an add-on? | Each is traced to a problem in section 7.1. The three Could requirements are explicit add-ons, marked IQ-02, IQ-03, and SC-02 |
| Is each requirement bounded and unambiguous? | Each names a specific action and a specific actor. NFRs carry a number and a unit |
| Does each requirement have attribution? | Yes. The Source column in section 3 names the problem, assumption, solution, and experiment |
| Do any requirements conflict? | See the conflict list below |
| Is each requirement achievable in the technical environment? | Yes. No requirement depends on a provider API, which the client said does not exist |
| Is each requirement testable? | Yes. Each has a stated behaviour or a measurable target. Section 8.2 gives the test method |
| Does the model reflect information, function, and behaviour? | Information in section 6, function in section 3, behaviour in the use cases and activity diagrams in section 5 |
| Is the model partitioned to expose detail progressively? | Yes. User classes, then modules, then requirements, then use cases, then data |

### 8.1 Known conflicts to resolve

| Conflict | Detail | Recommendation |
|---|---|---|
| **Email versus Messenger** | Six requirements depend on the notification channel, and five name email explicitly. The client's customers reach the business through Messenger. The customer survey shows social media messaging is the main channel | Confirm with the client whether customers will read email, or add a Messenger channel. This is the largest open assumption, AS-01 |
| **S4.1 is two different features** | The final left side defines S4.1 as a red-dot indicator for updates in the last 24 hours. The delivered deck slide 9 defines it as a structured-field booking entry | The left side matches the revised A4.1, so FR-BK-08 follows the left side. Confirm which one the team intends |
| **A13.1 says the opposite of itself** | The assumptions column says refund tracking is difficult, the riskiest table says it is possible | FR-CX-02 assumes it is difficult, which is the only version that justifies a requirement |
| **S9.5 direction** | Experiment 12 pivoted on a negatively phrased assumption | Deferred until the team restates A9.5 positively |
| **Experiment 11 assumption** | The board records experiment 11 on P8 as testing A8.4, staff send incomplete requests. The SRS evidence chain records it as A8.2, pending bookings buried in chat, paired with S8.2. The final left side carries S8.1 and S8.2 but no S8.4 | The board is the evidence, so the chain should follow it. Confirm with the team which assumption and which S8 solution experiment 11 tested, then correct section 7.1 |
| **Owner and Staff split, decided** | The team decided on November 16, 2026 that **Owner and Staff are separate actors** and the Owner or Staff is retired. This supersedes the earlier one-actor decision | **Resolved.** The client's restriction is enforced at the actor level. Section 2.2 holds the updated permission matrix. FR-SC-05, FR-SC-06, and UC-10 name the Owner and Staff |
| **FR-SC-05 and UC-10 actors, resolved** | FR-SC-05 gives Staff a slot lookup while UC-10 named only the Owner | **Resolved by the split.** Both FR-SC-05 and UC-10 name the Owner and Staff, and the lookup is at step 6 |
| **Canvas set changed November 29, 2026** | The redrawn activity diagram set splits Manage Account into three canvases, R-5.5a Customer, R-5.5b Owner, and R-5.5c Staff, and contains no batch and advisory canvas, retiring R-5.3c. Nine requirements traced to R-5.3c, FR-UP-01 to FR-UP-04, FR-CX-01 to FR-CX-04, and FR-DB-03, currently have no canvas | The team confirms whether the batch and advisory flow merged into R-5.3b or the canvas returns, then corrects section 7.1 and regenerates the trace map |
| **Board versus deck experiment count** | The four submitted board slides, transcribed in `../Validation-Board/validation_board_current_state.md`, display Experiments 1 to 5, with extended learning stickies for Experiments 2 and 5. Experiments 6 to 12 are not on the submitted board slides. The delivered deck presented the twelve: slide 15 lists four pivots, five perseveres, and three pending, verified against the deck on November 18, 2026 | The evidence chain in section 7.1 stays as written. Confirm whether the Basis row in the document header should name the delivered deck, which carries the twelve experiments, rather than the board |

### 8.2 Test method per requirement

| Requirement class | How it will be accepted |
|---|---|
| Access control | A customer attempting a staff action is refused server-side, not only hidden in the interface |
| Catalog and availability | A booking reduces the remaining slot count without staff editing it. A manual toggle shows fully booked on the customer side |
| Booking intake | A booking submitted with a missing required field is refused and the field is named. A complete booking appears in the staff record within 2 seconds |
| Search and retrieval | A lookup by name, date, or pax returns in under 2 seconds on a seeded 10,000-booking set |
| Batch and mass cancellation | A batch action on 10 bookings completes in under 1 minute and every affected guest receives exactly one notification |
| Payments | An uploaded proof is not reachable by direct public URL. A verification records the staff member and the timestamp |
| Notifications | A failed send does not block the booking operation, and the failure is visible to staff |
| Audit | Every status change produces one audit entry with the actor and the time |
| Privacy | A staff account cannot see another staff member's login secrets. A customer sees only their own booking and payment status |

---

## 9. Open decisions for the team

| # | Decision | Blocks |
|---|---|---|
| 1 | Notification channel, email, Messenger, or both | FR-UP-02, FR-UP-03, FR-UP-06, FR-UP-08, FR-UP-09, FR-PY-03, and the whole of AS-01 |
| 2 | Whether S4.1 is the red-dot indicator or the structured-field entry | FR-BK-08, and the SDD screen design |
| 3 | Whether S9.5 is built. Recommended, keep it deferred as a future enhancement | FR-CX-01 scope and the cancellation flow |
| 4 | Whether to run Experiments 5, 6, and 7 | FR-BK-04, FR-PY-02, and the catalog requirements |
| 5 | Actual peak-season booking volume | NFR-SCALE-01, NFR-PERF-01, and the SDD load assumptions |
| 6 | **Decided.** The owner and staff are **one back-office actor, the Owner or Staff**, for now. The split returns in a later phase. The client's restriction is preserved as an account level permission flag, not a separate actor | Closed. Recorded in section 2.2 and section 8.1 |
| 7 | The real business name still appears in the fishbone and the deck | Every document that inherits either artifact |

---

*End of Software Requirements Specification, version 1.0.*
