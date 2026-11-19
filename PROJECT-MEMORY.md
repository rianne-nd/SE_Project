# PROJECT MEMORY

**Purpose of this file:** portable context for this project, written to be pasted into any AI tool if you switch between assistants. It is the single source of truth for the project's facts, evidence, assumptions, and current state.

**How to use it:** paste this file's contents at the start of a new conversation with any AI tool. It gives that tool the same background this project has accumulated, so you do not re-explain from scratch.

**How to keep it current:** when a decision is made, a fact changes, or an experiment finishes, update the relevant section here. Treat this file as authoritative above everything else.

**Last updated:** after the Module 7 lesson on the Software Test Plan was documented, and the STP work area, the master checklist, and the root README were added.

---

## 1. Ground rules for any AI tool reading this

These are project rules, not preferences. Do not violate them.

1. **Anonymize the client.** Always refer to the business as **Client A**. Never write the real business name, the owner's name, account numbers, or page links in anything intended for submission.
2. **Do not invent client statements.** If something is not in the evidence list in section 6, mark it as an inference, not a fact.
3. **AI use is restricted by the course.** AI may be used **only** for grammar checking and for checking whether an interview question is leading or open-ended. Question content, scoring, and selection are the group's own work. The client gave written consent for AI to help organize and summarize transcripts, on condition that information stays accurate and guest privacy is protected.
4. **No em dashes and no semicolons** in deliverable prose.
5. **Client consent exists and is documented.** It is recorded in `01-Interview/FollowUpQuestions_AndAnswers.md`, section 1. Do not remove that section.
6. **Every assumption must attach to a problem.** An assumption that explains none of the four Staff problems does not belong on the board. Either find its problem, or justify a new problem.

---

## 1b. Definitions the team works by

These came from the PM and the SA during the Validation Board stage. They decide what goes where on the board.

### Fact vs assumption

| Term | Meaning | Where it goes |
|---|---|---|
| **Fact** | We are sure it is true. Confirmed by the client or by survey data | The **Problem** row |
| **Assumption** | We treat it as true, but there is no concrete proof | The **Assumption** row |
| **Riskiest assumption** | An assumption with little to no evidence behind it | The **Riskiest Assumption** row, and it needs an experiment |

**PM's formulation:** *"Iba kasi ang fact sa assumption. Sa fact, sure na tayo totoo siya. An assumption in itself is something that we consider as true or a statement that doesn't have concrete proof, evidence or certainty."*

**PM on how risk is graded:** *"The level of riskiness of one assumption is based on how much evidence or data we have to defend or back it up... our riskiest assumptions are ones that we have little to no evidence na totoo."*

### The test to apply to any row

1. **Could this be false?** If no, it is a fact. Move it to the Problem.
2. **Which problem does it explain?** If none, it does not belong, or a new problem is needed.
3. **Can you test it?** If no, you cannot write a success criterion.

### Solution mapping rule

**Solutions answer assumptions, not problems.** Each assumption gets its own solution, worded specifically enough to name the assumption it answers.

**PM's example:** *"For Solution 8 and A8.1-8.3, what I see we can do is to be more specific sa solution."* The PM then gave three separate solutions for three assumptions, even though two of them use the same validation mechanism.

### PM's illustrative example, worth remembering

| | |
|---|---|
| **Problem** | The PM is absent |
| **Risky assumption** | Groupmates are not prepared to cover the report |
| **Solution** | A pre-recorded video |
| **Experiment result** | The BA was already prepared, so the assumption was **wrong** |
| **Consequence** | The pre-recorded video was **not needed** |

**The lesson:** experiment first on a risky assumption, because a wrong assumption makes the solution useless.

**Counter-example:** the non-risky version, *"nobody will lead the activity,"* needed no experiment because there was context to support it.

---

## 2. Project snapshot

| Item | Detail |
|---|---|
| Course | Software Engineering 1 (SE 1), continuing into SE 2 |
| School | University of Santo Tomas |
| Group | Group 4, eight members |
| Roles | Project Manager, one Systems Analyst, one Business Analyst, three Developers, two QA |
| Client | Client A, family-run travel and tours business in Boracay |
| Areas in scope | Operations and Process. Two areas, maximum three. |
| Timeline | Spans SE 1 and SE 2, through next year |
| Current phase | Design. SRS written, version 1.0, figures in progress. SDD partly drawn. STP taught in Module 7 and next to write. The use case model changed on November 15, 2026 and the SRS revision is pending |
| Next milestone | Finish the SRS and SDD figures, write the STP per SE Manual Appendix D, then the SE1 proposal defense |

---

## 3. The business

Client A is a **booking intermediary** in Boracay. They sit between guests and accredited activity providers. The owner describes the business as the **middleman**.

**Services sold:** airport transfers (Caticlan to Boracay, round trip), water sports, land activities, hotel accommodations.

**Providers:** three partner providers for water sports, two for land activities, one hotel partner. Most have **no formal contracts**, working relationship only. Two named partners are Thomas Watersports and Shingley Tours.

**Target market:** primarily local guests from around the Philippines, reached through Facebook, Messenger, and TikTok.

**Marketing:** the owner and his father run TikTok Lives, including a daily live session around 5 p.m. called Boracay Live, plus Facebook content.

**Team:** six people directly working with the business, including the owner. Two hold two roles each. Three manage online inquiries. Guides and activity execution are separate from booking and coordination.

**Current tools:** physical booking board, pen-and-paper calendars, Excel, Facebook, Messenger, TikTok, group chats, phone calls, and physical visits to provider tables. No single system of record.

**The board records:** guest name, date, number of guests, activity, schedule, payment status, and other details. The owner keeps **digital backups** of board information in messages and records.

**Documentation:** a paper manifest per tour, recording name, age, sex, origin, and hotel.

**Payment:** no down payment for services and water sports. Cash is preferred, with GCash, bank transfer, and card accepted. **Hotels require fifty percent upfront.** Payment for services is collected on arrival or at the activity area before signing.

**Why no deposits:** protection against scam risk. The owner has seen agencies collect money and become unreachable.

**Availability:** no fixed schedule or capacity from providers. It must be checked by contacting them each time, because schedules and capacity change.

**Disruptions:** a Philippine Coast Guard memorandum can suspend operations for a date range. Affected bookings are rescheduled or refunded, and because no prepayment was collected, no refund obligation arises.

---

## 4. The core problem

The owner stated the pain directly and unprompted:

> "One of the tasks that can take a lot of time is communicating with different people and checking information repeatedly."

> "This one is the reason why we think having a centralized bookings system would be useful for that business."

> "I would digitize the booking and scheduling process so everything is organized in one place."

> "Instead of checking the board, messages, and notes separately, we could see the booking details in one place."

**The situation in one line:** booking information is consistent but fragmented across messages, notes, and a board, so finding it and confirming it costs staff time and causes repeated questions to guests.

---

## 5. What the client asked for

The owner is willing to adopt a digital system and stated it would help "especially when we have many bookings." He asked the group to prepare a step-by-step structure and timeline for the next meeting. He deferred the **revenue model** to a future meeting, mentioning percentage or markup with an example of 500 with 200 for them.

---

## 6. Evidence: what the client actually said

Use these as facts. Anything not listed here is an inference.

### From the initial interview

| Statement | Supports |
|---|---|
| "communicating with different people and checking information repeatedly" | Core pain |
| "having a centralized bookings system would be useful" | Project justification |
| "Pupunta namin sila sa table. Sa Watersports area. Or tatawagan namin yung mga secretaries." | Availability checked physically or by phone |
| "meron kaming boards, naglalagay kami dun" | Board is the operational view |
| "we don't have a minimum" | Confirms a non-requirement |
| "hindi kami tumatanggap ng down payment" | Payment rule |
| "50% before mag-book" for hotels | Two payment models coexist |
| "malaking bagay si cash" and scam concerns | Cash preference is a risk decision |
| "very important sa amin yun na meron kaming guest list or manifest" | Manifest is the key artifact |
| "pwede namin siyang i-reschedule or i-refund ahead of time" on Coast Guard memos | Disruption rule |
| "I first check what part of the booking they want to change. Then, I check availability" | Change procedure |
| "hindi pa siya nangyayari" on double booking | He denies double bookings |
| "Iba yung nag-hahandle ng bookings, iba namang yung execute ng activities" | Two internal groups |

### From the follow-up interview

| Statement | Supports |
|---|---|
| "the guest's name, date, number of guests, activity, schedule, payment status" | Board fields |
| "I'm open to it... a digital system would make things easier" | Willingness to adopt |
| "we could see the booking details in one place. It would also save time and reduce mistakes." | He articulates the benefit himself |
| "we keep copies... through our digital messages and records" | **Digital backups already exist** |
| "sometimes ask the same information again to confirm it" | Duplicate re-entry |
| "One task that takes a lot of unnecessary time is organizing booking and guest information from different messages" | Fragmentation confirmed |
| "I have to search through conversations to find names, schedules, payments, and changes" | Retrieval cost |
| "Payment records, guest information, contact details... should only be accessible to authorized people" | Stated privacy requirement |
| "We usually need to contact the service providers to check availability because schedules and capacity can change" | Availability cannot be cached |
| "We contact the affected service providers one by one" | Sequential coordination bottleneck |
| "Sometimes it can be difficult to find old information. We usually search through our messages or ask the staff who handled the booking." | Retrieval, and it is occasional, not constant |
| "We don't have formal contracts with all of our providers." | Relationship-based partnerships |
| "We usually look for another available provider case-by-case" | Ad hoc fallback |
| "we share updates through our group chat" | Current change propagation |
| "No, we haven't experienced any serious miscommunication" | **He denies staff miscommunication** |
| "No, we haven't experienced that. We always confirm the details with the service provider" | **He denies board-versus-chat conflict** |
| "we divide the inquiries among the available staff" | Peak workload handling |
| "another can continue assisting the guest using the information shared in the conversation" | Handoff works from chat |
| "3 partner providers for water sports, 2 for land activities, and 1 hotel partner" | Provider counts |
| "even walk-ins, depending on availability" | Providers absorb small bookings |

### Observed directly, not stated by the client

| Observation | What it shows |
|---|---|
| A guest tapped the "Island hopping with buffet lunch" button on the page. It inserted *"Island hopping with buffet lunch: Input the Date? ___ How many pax? ___"* at 9:49 AM. No automatic reply followed. At 10:28 AM a staff member replied *"Kindly input date and pax."* | The guest sent both values and staff still could not act on them. Strongest evidence for P6, and it also supports the duplicate re-entry finding. |

**Verified detail on the buttons.** Only **two** buttons exist, and both are message templates rather than forms. They are:

- **Roundtrip Caticlan Airport Transfer:** *"Date of Flight? ___ How many pax? ___"*
- **Island hopping with buffet lunch:** *"Input the Date? ___ How many pax? ___"*

Neither has an input field. The button inserts plain text into the chat box, the guest types the answers manually, no automatic reply follows, and the details arrive as free text that staff must interpret and re-key. Every other service has no button at all.

**Consequence for A6.1.** Customers cannot express a preference for self-service that does not exist, so Experiment 3 tests the **intake problem** rather than a preference. The experiment should be described as an Operations-style finding, and A6.1 is better tested later by prototyping a real form.

### From the initial interview, on guest affordability

> "di namin afford mag private. Di namin afford mag bayad ng buong banka, which is mahal"

Indicates price, not only convenience, drives guest choice of shared activities.

---

## 6b. The survey responses (six total)

Two forms were sent. The owner and staff form received **six responses**, three Owner and three Staff. The customer form received seven. Two responses arrived on 10/7 and four more on 10/13.

### What the additional responses changed

| Finding | First two responses | All six |
|---|---|---|
| Sources per booking | 4 or more | **Mode is 2** |
| Apps open per update | 4 or more | **2** |
| Coordination time for a batch cancellation | 1 to 3 hours | **Under 30 minutes** |
| Bookings affected per batch | More than 10 | **6 to 10** |
| Difficulty locating information | 1 of 5 | **1 of 5** |
| Records checked | Physical and digital | **Physical and digital** |
| **Incomplete details cause callbacks** | 2 of 2 | **6 of 6** |

### The two consequences

1. **The scattered-records theory is weaker than first claimed.** All six rated locating information as difficulty 1, and two said multiple sources made verification **faster**. Only one of six named handwritten records as a difficulty.
2. **The callback problem is unanimous.** All six named the same delay cause: `Having to message the customer back to clarify incomplete details`.

### Where the records physically live

| Location | Named by |
|---|---|
| Physical board | All six |
| Paper booking list or notebook | Four |
| Calendar | Two |
| Customer chats and messages | All six |

**Source:** the survey option `Physical board, Paper booking list, form, or notebook, Calendar, Customer chats or messages`

### What the customer survey showed, and how it conflicts

| Question | Result |
|---|---|
| Satisfaction with reply speed | 4 of 7 said satisfied or very satisfied. One wrote *"I have no frustrations, I am fine with waiting"* |
| Preferred reply method | *"A manual reply from a person"* was most common at 3 of 7. Only 2 chose an automated response |
| Most common frustration | *"Delayed planning, or losing a booking slot while waiting"* |

**This contradicts two Customer assumptions:** A5.1 (customers dislike waiting for manual replies) and A6.1 (customers prefer self-service). **Flag to the BA team.**

### Files

- `Rick's Excel Response - Sheet1.csv` holds the first two owner/staff responses and the customer responses
- `Booking Verification Process Assessment - Owner and Staff (Responses) - Form Responses 1.csv` holds all six owner/staff responses

---

## 7. Current problems, assumptions, and solutions

**Board status, updated November 18, 2026.** The submitted board is the four final slides, transcribed in `Validation-Board/validation_board_current_state.md` and copied there as `ValidationBoard_Final_Slide1.png` to `_Slide4.png`. They display 13 problems and Experiments 1 to 5. The working chain records 12 experiments, presented in the delivered deck, and remains the evidence base of the SRS. The drafts below are superseded and live in `Validation-Board/archive/`.

| Version | Scope | Status |
|---|---|---|
| **The submitted slides** | 13 problems, Experiments 1 to 5 with results and learning | **Final and authoritative.** Transcribed in `validation_board_current_state.md` |
| **The working record** | 13 problems, 38 assumptions, 12 experiments | **The deck presented it.** `ValidationBoard-Transcription.md` section 3, drafts in `archive/` |
| **The canvas** | 13 problems, 30 assumptions, 15 solutions, 5 experiments | **Behind.** `archive/ValidationBoard-Canvas-WorkInProgress.md` is a transcription of the canvas mid assembly |

### Where the canvas still lags the final drafts

These are not faults in the drafts. They are things the canvas has not caught up on yet.

| Item | Canvas, behind | Draft, final |
|---|---|---|
| Staff P3 | "difficult to keep track of schedule changes between chats/on-ground guides" | "verifying takes time because some records are handwritten" |
| Staff A3.1 | "retrieving details requires cross-referencing multiple channels" | "handwritten records cannot be searched by name or date" |
| Staff A4.3 | present, "staff not proficient in using digital methods" | removed, because the survey contradicts it |
| Staff P4 | "I need a more streamlined way to monitor and update schedule changes" | still states a solution. Listed under the remaining issues |
| Owner A13.1 | "making it **possible** to track pending refunds" | also "possible" in the riskiest table. This one is a real fault in the draft |
| Experiments | 5 documented | 12 |

**One of these is a real draft fault, not just canvas lag:** A13.1 appears with "difficult" in the assumptions column and "possible" in the riskiest table, both inside the final left side draft.

### Owner - 4 problems

| Problem | Statement |
|---|---|
| **P1** | "I find it challenging to monitor all the ongoing coordination between clients and service providers." |
| **P2** | "We spend a considerable amount of time manually verifying customer booking details." |
| **P7** | "I spend a lot of time re-coordinating bookings affected by the same cancellation notice." |
| **P13** | "I find it difficult to track and process refunds for guests affected by sudden cancellations due to Coast Guard advisories." |

**Owner assumptions**

| ID | Assumption |
|---|---|
| A1.1 | Inquiry response times correlate with a customer's likelihood to complete a purchase |
| A1.2 | The owner checks individual supplier conversations to determine a booking's confirmation status |
| A1.3 | The owner cannot tell from a booking list whether a booking is lagging, because supplier updates only appear in chats between particular staff and suppliers |
| A2.1 | The time required to verify bookings is directly tied to decentralized and paper-based record-keeping |
| A2.2 | Staff manually check whether selected services, travel dates, and guest counts match the customer's request |
| A2.3 | The owner or staff manually double-check every booking detail before passing information to providers |
| A7.1 | One cancellation notice affects multiple bookings, and re-coordinating them requires re-finding information for each |
| A7.2 | The owner must wait for providers to confirm alternative arrangements before finalizing changes with guests |
| A13.1 | Refund details are recorded separately, making it difficult to track whether refunds are pending or completed |
| A13.2 | Staff must check each affected booking individually to determine the amount paid and refund due |
| A13.3 | Staff spend unnecessary time untangling package itineraries (transfers, hotels, water sports) to see which water activities a Coast Guard advisory affects |

### Staff - 4 problems

| Problem | Statement |
|---|---|
| **P3** | "Verifying a booking takes time because some records are handwritten and must be checked one by one." |
| **P4** | "I have to copy confirmed schedule changes from chat messages into the booking record manually." |
| **P8** | "I have to follow up with customers for missing details, which delays the booking process." |
| **P9** | "I find it difficult to identify and notify all customers affected by the same cancellation notice." |

**Staff assumptions**

| ID | Assumption |
|---|---|
| A3.1 | Handwritten records cannot be searched by name or date, so each must be read thoroughly to find it |
| A3.2 | Manual verification becomes significantly delayed and error-prone during peak seasons because physical boards and chat searches become bottlenecks |
| A4.1 | Nothing automatically moves a chat update into the booking record |
| A4.2 | Navigating between multiple digital applications increases the time it takes staff to record a customer's booking |
| A8.1 | Information provided in the booking conversation is often incomplete, so staff must ask the customer again before the booking can proceed |
| A8.2 | Staff lose track of pending bookings because incomplete inquiries get buried under new messages in Messenger |
| **A8.3** | The delay comes from waiting on the customer rather than from staff work. *(In the experiments and riskiest table, but missing from the left side's assumptions column)* |
| **A8.4** | The delay in logging bookings happens because staff send incomplete requests that do not ask for all necessary details upfront. *(In the experiments and riskiest table, but missing from the left side's assumptions column)* |
| A9.1 | There is no option to update all affected bookings at once |
| A9.2 | Time handling mass cancellation or rescheduling scales with the number of guests affected |
| A9.3 | The time in a mass cancellation is spent messaging each guest, not updating the bookings |
| **A9.5** | A one-way cancellation notice will not reduce staff workload because affected guests immediately reply with follow-up requests. *(In the experiments and riskiest table, but missing from the left side's assumptions column)* |

### Customer - 5 problems

| Problem | Statement |
|---|---|
| **P5** | "I currently rely on manual replies when I reach out, rather than receiving automated responses." |
| **P6** | "I find it challenging to navigate their social media platform and locate complete information about the services." |
| **P10** | "I have difficulty finding which payment methods I can use and how to submit my proof of payment before confirming a booking." |
| **P11** | "I am asked repeatedly to provide the exact same booking details multiple times during the booking process." |
| **P12** | "I experience delays in getting my bookings or activity availability confirmed during peak hours or busy seasons." |

**Customer assumptions**

| ID | Assumption |
|---|---|
| A5.1 | Customers do not find waiting for manual replies helpful because they rely on automated replies |
| A5.2 | Customers must wait for staff to tell them which details to provide before their inquiry can be processed |
| A5.3 | Customers submit inquiries outside standard operating hours. **Wording conflicts between the left side and the script. See issue 6.** |
| A6.1 | Customers prefer to navigate services on their own rather than inquire through chat |
| A6.2 | Customers cannot easily identify the steps needed to book after finding a service |
| A6.3 | Customers doubt the authenticity of activities shown in static social media posts without verified customer photos or itinerary previews |
| A6.4 | Customers struggle to evaluate suitability because relevant information is scattered or omitted in social media posts |
| A10.1 | Booking information does not clearly explain where customers should submit proof of payment |
| A10.2 | Customers are willing to upload proof of payment through an automated confirmation form rather than send it through chat |
| A10.3 | Customers want to know how much to expect and what payment methods are available before confirming |
| A11.1 | Customers expect their details to be recorded and used immediately upon confirmation, without providing them again later |
| A11.2 | Customers experience booking delays because staff manually transfer information between records |
| A12.1 | Customers find waiting for schedule updates inconvenient and expect real-time availability |
| A12.2 | Customers may abandon the booking or switch to a competitor if confirmation takes too long |
| A12.3 | Customers assume agencies have direct automated visibility into providers' live slot capacity |

### Solutions

| ID | Solution |
|---|---|
| S1.1 | Automatic inquiry acknowledgment informing customers their message was received |
| S1.2 | Dashboard showing booking confirmation status and pending follow-ups |
| S1.3 | Colour-coded indicator badge showing how long a booking has been pending supplier confirmation |
| S2.1 | Searchable Cloud Ledger with customer names, booking details, services, assigned providers, and confirmation status |
| S2.2 | Standardized booking form capturing services, travel dates, and guest counts |
| S2.3 | Admin view filter highlighting incomplete fields such as hotel name or pax count |
| S3.1 | Digital booking record searchable and sortable by guest name, date, and pax |
| S3.2 | Booking slot lookup tool showing availability status, available slots, and a warning when slots are insufficient for the required pax |
| S4.1 | Booking entry with structured fields, so updates are written once into one record |
| S4.2 | **PIVOT.** No solution kept |
| S5.1 | **PIVOT.** No solution kept |
| S5.2 | Online inquiry form requiring service, preferred date, guest count, and contact details before submission |
| S5.3 | FAQ section answering common booking questions without waiting for staff |
| S6.1 | Online Service Catalog for available services and activities |
| S6.2 | Guided booking process with clear steps and a progress indicator |
| S6.3 | Review section for completed bookings with ratings, photos, and dates |
| S6.4 | Activity filters by budget, duration, and age suitability |
| S7.1 | Mass Broadcast Messaging: tag bookings by date to send single-click bulk notifications to all affected guests |
| S7.2 | Reminder alerting staff to follow up with a supplier when alternative arrangements remain unconfirmed after one business day |
| S8.1 | Entry form containing all required guest information fields before an itinerary can be created |
| S8.2 | Dashboard tab for incomplete bookings showing how many days a customer has been on standby |
| S8.4 | Inquiry template for staff to copy and paste, ensuring all required details are requested in a single message |
| S9.1 | Dashboard feature with checkboxes to select multiple bookings and change status or shift dates at once |
| S9.2 | Option to inform all customers affected by weather suspensions by entering cancelled dates, with an email offering itinerary changes |
| S9.3 | Batch notification by email sending the change to all affected guests |
| S9.5 | Interactive cancellation message with preset reply options. **Note says do not include in the VB PPT.** |
| S10.1 | Confirmation email with payment instructions and where to submit proof of payment |
| S10.2 | Form-based payment upload page |
| S10.3 | Booking cost summary showing the price breakdown, total, and accepted payment methods before confirmation |
| S11.1 | Reservation acknowledgment email summarizing customer details saved for staff processing |
| S11.2 | Automatically update the staff-side booking table when customers book, reschedule, or cancel |
| S12.1 | Read-only live slot availability with colour-coded badges in the service catalog |
| S12.2 | Email confirming a booking request is being reviewed, with an estimated response time |
| S12.3 | Full capacity toggle in the admin dashboard that updates the customer-facing catalog when a provider reports a slot is full |

### Riskiest assumptions

| Column | Assumption |
|---|---|
| OWNER | **A13.1** Refund details are recorded separately, making it difficult to track whether refunds are pending or completed |
| STAFF | **A8.4** The delay in logging bookings happens because staff send incomplete requests that do not ask for all necessary details upfront |
| STAFF | **A9.5** A one-way cancellation notice will not reduce staff workload because affected guests reply with follow-up requests |
| STAFF | **A8.3** The delay comes from waiting on the customer rather than from staff work |
| CUSTOMER | *(empty - needs filling)* |

### Known issues on the board

Ten issues are listed in `Validation-Board/ValidationBoard.md` under "Issues to fix before recording." The most serious:

1. **A13.1 contradicts itself.** The riskiest table says "making it **possible** to track pending refunds" while the assumptions column says "making it **difficult** to track." Fix the riskiest table.
2. **A8.3, A8.4, and A9.5 are used but not listed** in the left side's assumptions column.
3. **Experiment 7 pairs P6 with S10.2**, a payment upload page that belongs to P10. Should be S6.1.
4. **A placeholder joke, "S10.2 AUTO HHAHAHAHAHAH," is still in Experiment 7.** Remove before recording.
5. **A5.3 says opposite things** in the left side and the script.
6. **P4 has two wordings.** The left side still says "I need a more streamlined way," which states a solution. The script uses the better problem wording.

---

## 8. The experiments

**Two counts exist.**

| Version | Experiments | Status |
|---|---|---|
| **Final** | **12 total: 4 pivots, 5 perseveres, 3 pending** | Confirmed by slide 15 of the delivered deck |
| Right side draft | 12 | Matches the final |
| Canvas transcription | 5 documented | Behind, mid assembly |
| Rendered right side images | 5 columns visible | **Partial screenshots**, not the whole board |

**Twelve is final.** The rendered images only show part of the board.

### Outcomes

| Outcome | Experiments |
|---|---|
| Pivots | 1, 4, 10, 12 |
| Perseveres | 2, 3, 8, 9, 11 |
| Pending | 5, 6, 7 |

**The three pending experiments are presented as standard flow in the deck.** P3 and P6 have no experiment slide, and the P10 second assumption is omitted.

### The twelve, from the final draft

| # | Area | Problem | Riskiest assumption | Success criterion | Result |
|---|---|---|---|---|---|
| 1 | Customer | P5 | A5.1 | 3 of 5 customers wait over 24 hours | **0/5 PIVOT** |
| 2 | Owner/Staff | P2 | A2.1 | 50% of last month's records opened | **100% PERSEVERE** |
| 3 | Owner | P7 | A7.1 | Last event affected over 5 bookings, or took over an hour | **PERSEVERE** |
| 4 | Staff | P4 | A4.2 | Over 15 minutes to transfer one update | **0/1 PIVOT** |
| 5 | Staff | P3 | A3.1 | Reduce search time from 5 to 10 minutes to under 1 minute | **Blank** |
| 6 | Customer | P10 | A10.2 | 3 of 5 use the upload form instead of chat | Pending |
| 7 | Customer | P6 | A6.1 | 3 of 5 submit through a Google Form without asking pricing in chat | Pending |
| 8 | Customer | P10 | A10.3 | 3 of 5 want immediate prices and total cost | **4/5 PERSEVERE** |
| 9 | Customer | P5.2 | A5.2 | 3 of 5 say unclear trip details are their main pain point | **3/5 PERSEVERE** |
| 10 | Owner | P13 | A13.2 | 50% of affected bookings needed manual refund computation | **0% PIVOT** |
| 11 | Staff | P8 | A8.4 | Back-and-forth messaging time drops at least 50% | **PERSEVERE** |
| 12 | Staff | P9 | A9.5 | Time to trigger notification and log guest choices versus manual | **PIVOT** |

### What each result taught

| # | Learning |
|---|---|
| 1 | Customer frustration is driven by unclear trip information, not wait times. Most replies arrive within an hour |
| 2 | 100% of respondents always check both paper and digital records, examining two to four sources. Fragmented record-keeping delays verification and can cause details to be missed. Reviewing physical records takes longer because staff must visit the board or wait for a photo |
| 3 | Coast Guard advisories happen 4 or more times a year. Manually messaging guests and processing refunds is the main bottleneck |
| 4 | Task duration is not a bottleneck. Staff frustration comes from manual booking mistakes and disorganization, not time spent |
| 5 | Pending |
| 6 | Pending |
| 7 | Pending |
| 8 | Cost transparency helps customers budget. Hidden fees cause hesitation and delays. A price breakdown pushes customers to proceed. Clear payment instructions remove confusion |
| 9 | Missing upfront information forces repeated follow-up messages, slowing planning. Frustration comes from indirect answers and missing core details, not wait times |
| 10 | Guests pay cash on arrival at the activity area. Mass refunds do not exist in their workflow, so refund handling is a non-issue |
| 11 | Customers get a reply in under an hour, so wait time is not the main issue. The delay in logging comes from staff sending incomplete requests and waiting for the customer to supply missing details |
| 12 | Staff said finding each booking's details and messaging each guest takes 1 to 3 hours. A one-way notice will not reduce workload because affected guests immediately reply with follow-up questions |

### The four pivots, in plain terms

| Experiment | Pivoted because | What replaced it |
|---|---|---|
| 1, A5.1 | Customers wait under an hour, not 24 hours | A5.2: the problem is unclear information, not speed |
| 4, A4.2 | Task duration is not the bottleneck | Nothing. P4 was marked PIVOT with no solution kept |
| 10, A13.2 | Mass refunds do not exist in the workflow | Nothing. Refund tracking dropped as a problem area |
| 12, A9.5 | Guests reply with their own requests, so a one-way notice saves little | S9.5 was dropped from the presentation by the team's own note |

### Dropped: Experiment A

**Was:** Staff re-ask customers for information already provided, because they cannot confirm what is on file without searching multiple threads.

**Dropped because:** testing it required reading private conversations between the business and its guests. The team judged that requesting access to guest conversations was not proportionate for an undergraduate study.

**Suggested write-up line:** "Experiment A was dropped because testing it required reading private conversations between the business and its guests. The team judged that requesting access to guest conversations was not proportionate for an undergraduate study, and Experiment C measures the same underlying problem without requiring any guest data."

### Known issues with the experiments

1. **Experiment 7 pairs P6 with S10.2**, a payment upload page that belongs to P10. Should be S6.1.
2. **"S10.2 AUTO HHAHAHAHAHAH"** is still in Experiment 7's solution cell. Remove before recording.
3. **The "Currently sa Experiments" line lists only eight assumptions** (A5.1, A2.1, A7.1, A4.2, A3.1, A10.2, A6.1, A10.3). It is missing A5.2, A13.2, A8.4, and A9.5.
4. **Experiments 5, 6, and 7 have no Result or Learning recorded.**
5. **Experiment 9's problem, P5.2, is a list of survey answer options**, not a client problem statement. Reword it.
6. **Experiment 4's criterion says "over 15 minutes,"** but the survey mode was 5 to 10 minutes. The pivot came from the task-duration finding.

---

## 8b. The forms

| Form | Tests | Who answers | File |
|---|---|---|---|
| Reply time | A5.1 | Past guests | `Form-1-Corrected-AppsScript.gs` |
| Mass cancellation | A8 | Owner | `Experiment-B-Cancellation-Audit.gs` |
| Scattered storage | A9 | Owner and staff | `Experiment-C-Storage-Audit.gs` |
| Owner/staff process form | A2.1, A4.2, and part of A9 | Owner and staff | Built by the group, not stored in this folder |

**Deleted:** `Validation-Forms-AppsScript.gs` held three forms. One duplicated the reply-time form, one covered the dropped Experiment A, and one became the Experiment B file.

### Two forms cover the same ground, so pick one

The mass cancellation questions exist in two places: the standalone `Experiment-B-Cancellation-Audit.gs`, and a proposed Section 6 insertion into the owner/staff form. **Do not send both.** Recommendation: keep the standalone form, so each experiment's evidence stays clearly identified.

### Privacy consent wording in use

The shorter version supplied by the team, applied to both forms built here:

> In compliance with the Data Privacy Act of 2012 (RA 10173), your responses will be collected strictly for academic research in an undergraduate software engineering project focusing on cancellation and rescheduling workflows. Please do not submit guest names, contact information, or payment details.
>
> All responses remain confidential, will be stored securely, and will be anonymized in all reports, referencing your business only as a generic travel agency. Data will be accessed solely by the research team and deleted at the end of the school year. Participation is voluntary, and you may request data deletion at any time by contacting [email]. By submitting this form, you consent to the collection and processing of your responses for this study.

The contact email sits in a single constant at the top of each script file.

### Form design rules to keep

- Do not use the words **easy, convenient, faster, better, or prefer** in a question. Each one hands the respondent the expected answer.
- Ask what happened, not what the respondent would like.
- Set the success criterion **before** sending the form.
- Turn off automatic email collection if responses should be anonymous.
- Both internal forms instruct respondents not to include guest names, contact info, or payment amounts. This protects the guest privacy condition the client set.

### Open question about the owner/staff form

The form asks respondents to identify as Owner or Staff, but currently every question is shown to both roles regardless. Options:

1. Keep one form and use conditional routing, so each role skips questions they cannot answer.
2. Keep one form, ask everyone everything, and treat **disagreement between roles as a finding**. The owner may believe finding old bookings is easy while staff find it very difficult, and that gap is itself evidence.
3. Remove the role question. **Not recommended**, since the role data is useful for interpretation.

Whichever is chosen, add a **"Not applicable to my role"** option to role-specific questions rather than forcing a guess.

---

## 8c. Fishbone diagram - FINAL

**Status: finished.** The group finalized a four-branch diagram. It is transcribed in `02-Diagrams/SRS/Fishbone-Final.md`, with the image beside it.

### The head, meaning the effect being analysed

> **Inefficiency in recording and referencing booking records**

Note the change. The earlier working head was "fragmented and scattered records and information between different forms of documentation and platforms of communication". The final head is broader and names the **outcome**, which is better, because it says what the inefficiency costs rather than just describing the storage.

### The four branches

| Branch | Main causes |
|---|---|
| **Methods** | Informal and vaguely defined policies between staff, customers, and providers. No single written or defined procedure for handling a booking, from inquiry to confirmation |
| **Machines** | Use of multiple platforms in recording booking details. Online chat platforms do not synchronize automatically with other tracking records |
| **Man** | Delayed recordings of booking information. Disconnect between staff during customer handoffs. Reliance on photo-based information and manual verification habits |
| **Measurements** | Vague operational performance metrics, split into discrepancy in booking totals and reliance on self-curated testimonial data |

**Only four of the six Ms are used.** Materials and Environment are omitted. For a records and information problem that is defensible, since Methods, Machines, and Measurements carry the weight, but it should be a deliberate choice on the record.

### Detail in the finalized Methods branch

The group replaced the earlier 8-cause draft with two main causes and their sub-factors:

**1.1 Informal and vaguely defined policies between staff, customers, and service-providers**
- Policies on payments, with no actual consequence in last-minute cancellation or rescheduling
- Defined policies on work distribution among staff, meaning "whoever is available" or "whoever can take this job/customer"
- Agreements with service providers, where there are no legally binding contracts, and last-minute changes happen on booked activities

**1.2 No single written or defined procedure for handling a booking, from inquiry to confirmation**
- Staff record details into multiple media and formats: board, calendar, messaging apps
- Unclear whether a written procedure exists
- Unclear whether a booking record exists to track changes. Changes are kept and passed around the group chat
- Looking for old information is difficult, so staff search conversations or ask whoever handled the booking

### Three issues in the final diagram

1. **The client's real business name appears in the Methods branch.** It reads "between Boracay Jade and their partner service providers". Every other document uses Client A. **Fix the diagram source before the SRS or SDD includes it.**
2. **A working note is still in the diagram.** The box reads "Unclear if they have a written procedure... (Remove if meron naman kasi sabi nila lang 'Very basic lang')". Decide whether the client has a procedure. If he said they do, in even basic form, that block should come out, because leaving it in asserts something the client denied.
3. **The Methods branch no longer carries evidence labels.** The earlier draft tagged every factor as `[SAID]`, `[OBSERVED]`, or `[INFERRED]`. The final diagram dropped that. For the SRS you will need to reconstruct which factors are stated and which are inferred.

### Evidence labelling convention, still worth keeping

| Label | Meaning |
|---|---|
| **[SAID]** | The client said it directly, quoted word for word |
| **[OBSERVED]** | Seen in a real interaction, with a timestamp |
| **[INFERRED]** | A reasonable conclusion, but the client did not state it |

**The earlier Methods draft is now superseded.** `Validation-Board/Fishbone-Methods-Branch.md` is kept only for its evidence labels and its three 5 Whys chains, which the final diagram does not include.

---

## 8c2. The delivered presentation deck

**File:** `Validation-Board/Validation Board Presentation - Group 4.pptx`. Nineteen slides.

This is the clearest single summary of the final board narrative, and it settles two open questions.

### What it says

| Slide | Content |
|---|---|
| 1 | Title. **Says "Client: Boracay Jade", which is the real business name** |
| 2 | Team and roles |
| 3 | Background and method: one booking lives in four places, whiteboard, paper log, calendar, Messenger chat. Fact versus assumption. Perceive versus pivot |
| 4 | Overview: 13 problems, Owner 4, Staff 4, Customer 5 |
| 5 | Owner P1 and P2. P2 carries Experiment 2 |
| 6 | Owner P7, Experiment 3. Result more than 6 bookings, PERSEVERE |
| 7 | Owner P13, Experiment 10. A13.2, 0 percent, PIVOT. **S13.2 explicitly dropped**, S13.1 and S13.3 kept |
| 8 | Staff P3, **standard flow, no experiment** |
| 9 | Staff P4, Experiment 4. 0 of 1, PIVOT. Kept solution listed as **A4.1/S4.1 structured-field booking entry** |
| 10 | Staff P8 Experiment 11, P9 Experiment 12 |
| 11 | Customer P5. **Experiment 1 on P5.1 and Experiment 9 on P5.2** |
| 12 | Customer P6, **standard flow, no experiment** |
| 13 | Customer P10, Experiment 8. 4 of 5, PERSEVERE |
| 14 | Customer P11 and P12, both standard flow |
| 15 | **Experiment summary: 12 total, 4 pivots, 5 perseveres, 3 pending** |
| 16 | Key learnings: pivots saved us from building unneeded features. Fragmentation is the real issue |
| 17 | Conclusion: 13 problems, 12 experiments, evidence-backed solutions ready to become requirements |
| 18 | Next steps: SWOT, Fishbone, SRS in SE 2 |
| 19 | Thank you |

### What slide 15 settles

**Twelve experiments is final.** The twenty eighth note that the rendered right side image shows only five columns was a partial screenshot, not the whole board.

| Outcome | Experiments |
|---|---|
| **Pivots, 4** | 1, 4, 10, 12 |
| **Perseveres, 5** | 2, 3, 8, 9, 11 |
| **Pending, 3** | 5, 6, 7 |

**The three pending experiments are presented as standard flow instead.** P3 (Experiment 5) and P6 (Experiment 7) are both "STANDARD FLOW" slides, and P10's second assumption (Experiment 6) does not appear. That is a defensible choice, but the board still shows them as blank rows, so the deck and the board tell slightly different stories.

### The S4.1 conflict the deck reveals

| Source | What S4.1 is |
|---|---|
| **Final left side** | A visual indicator, a red dot and a highlight, marking bookings updated in the past 24 hours |
| **Slide 9 of the deck** | A structured-field booking entry, written once |

**These are different features.** The left side version matches the revised A4.1, which is about staff overlooking updates buried in messages. The deck version matches the *older* A4.1, which was about recording dates across multiple methods.

**So the left side is probably the newer, correct one, and slide 9 is stale.** Confirm with the team, because the SRS will encode whichever is right.

### Anonymization

**Slide 1 says "Client: Boracay Jade".** Combined with the same name in the fishbone Methods branch, the real business name appears in two deliverables. Every other document uses Client A.

---

## 8d. The recording presentation

**Deliverable:** a 45-minute individual video recording of the Validation Board.

**Format:** business attire, UST Zoom background, on Zoom or Google Meet. Decide one platform for uniformity across the team.

**Script:** `Validation-Board/Flow of Script.md`. Authoritative.

### Part assignments

| Part | Owner |
|---|---|
| Introduction | PM |
| P1, P2 | PM |
| P7 | BA |
| P13 | DEV1 |
| P3 | DEV1 |
| P4 | QA1 |
| P8, P9 | DEV2 |
| P5, P6 | DEV3 |
| P10 | QA2 |
| P11, P12 | SA |
| Outro | SA |

### How the script is structured

Each problem gets the same cycle:

1. State the problem
2. State an assumption
3. State the solution for that assumption
4. Say "back to problem"
5. Repeat for the next assumption

**Where an experiment exists**, the script inserts the criterion, the result, and the learning before naming the solution. Four experiments pivoted, and the script says so explicitly with "No solution because PIVOT."

### Structure worth keeping

- **Scope clarification where it matters.** For P2, the script notes the scope covers both owner and staff.
- **Pivots are stated, not hidden.** A pivot is a result, not a failure. Four of the twelve experiments pivoted, and each has a learning.
- **"Back to problem"** keeps the listener oriented. Do not drop it.

### Risks in the current script

| Risk | Detail |
|---|---|
| A placeholder joke | The right side draft says "S10.2 AUTO HHAHAHAHAHAH" in the Experiment 6 solution cell. Remove it before rendering the board |
| Two problems have no experiment | P11 and P12 are presented without a test. That is fine, but a viewer may ask why they were not tested. Have an answer ready |
| Two P4 wordings | The left side draft says "I need a more streamlined way", which states a solution. The script says "I have to copy confirmed schedule changes manually". Pick one and make both agree |
| Empty Results | Experiments 5, 6, and 7 have no result or learning. If those problems are presented, the script must not promise a result that does not exist |
| A5.3 says opposite things | The script says customers expect to submit **without waiting**. The left side says they expect **to wait**. Decide before recording |
| Broken characters | Both drafts contain mojibake, for example `â€œ` where a quote should be. Clean before rendering |

**Correction to an earlier note in this file:** an earlier version claimed "Experiment 7 pairs P6 with S10.2". That was wrong. The columns map correctly: Experiment 6 is P10 with S10.2, and Experiment 7 is P6 with S6.1. No fix is needed there.

---

## 8e. Professor feedback and corrections

Source: `Validation-Board/VB_ProfFeedback.md`.

**Important framing:** the feedback was given on the **previous** submission. The two current drafts were written **after** it, so most of the corrections are already applied. Treat the feedback as a checklist to verify, not a list of outstanding faults.

### Compliance check

| Correction | Applied in the final drafts? |
|---|---|
| Experiment 2 result should read 100 percent | **Yes.** Result row reads "100% PERSEVERE!" |
| Learnings must explain why, naming the fragments | **Partly.** Still needs the two parallel records named explicitly |
| A pivot at zero needs no solution | **Yes.** Experiments 1, 4, and 10 have blank solution cells |
| Every solution must state its contents | **Yes.** S2.1, S7.1, and S10.3 all list what they contain |
| Two assumptions cannot share one solution | **Yes.** The left side now has S8.1 to S8.5 and S9.1 to S9.5 as separate entries |
| Spoken order: problem, assumption, experiment, result, learning, solution | **Yes.** `Flow of Script.md` follows this cycle |

**The one still open is Experiment 2's learning.**

### Deadline and logistics

| Item | Detail |
|---|---|
| Deadline | **October 26, 11:59 PM** |
| Length | 45 minutes maximum, no minimum |
| Platform | Zoom or Google Meet, all members visible |
| Identity | Full names displayed, UST email |
| Camera and mic | On for every reporter |
| Attire | Business attire as seen on camera |
| Individual recording | Allowed, but the PM stitches it into one file |
| Speed | Do not use 2x speed to fit the limit |
| Grading | 85% group, 15% individual AVP |

### The four substantive corrections

**1. The Experiment 2 result must read 100 percent.**

> "Lagay niyo rito 50% yong records, pero 6 out of 6. So lagay niyo 100%."

Six of six respondents opened both physical and digital records. The criterion mentioned 50 percent, but the finding is 100 percent. State the finding, not the old target.

**2. Every Learning must answer "why did they answer that way".**

> "Ang unang tanong na kailangan niyo sagutin: bakit ganyan yung sagot nila? ... So when you mention fragmented, at kaya tinanong ko, 'Ano ba yung fragments?'"

The professor pressed on the word "fragmented" and asked what the fragments were. The answer, given in the meeting: the business keeps a **physical board** used both to record bookings and to send information to external providers, and a **digital record that is only chat messages**. Both must be updated separately. That duplication is the learning, not the word "manually".

**Action:** rewrite Experiment 2's learning to name the two parallel records.

**3. A pivot with nobody affected needs no solution.**

> "Pwede naman tayong maglagay ng solution pag pivot, but only if may sense siya... it doesn't make sense for you to make a solution kasi walang affected."

Applies to Experiment 1 (0 of 5), Experiment 4 (0 of 1), and Experiment 10 (0 percent). If a result had been 2 of 5 or 3 of 5, a solution would be defensible. At zero, leave it blank and say why.

**4. Two assumptions cannot share one solution.**

> "Hindi pwede yon. Kasi kailangan lahat specific talaga siya... ibig sabihin generic masyado yung assumption mo."

This challenges the grouped entries on the canvas: **S8.2 to 8.4** and **S9.1 to 9.2**. Either split them into one specific solution per assumption, or narrow the assumptions until they are distinct.

### Two more requirements

**Every solution must say what is inside it.**

> "Basta ilagay niyo na lang siya 'Searchable cloud ledger,' tapos ano yung laman? Para alam nung front-end developer mo ano yung lalabas sa screens."

So each solution needs a short contents line naming screens and data fields.

**Presentation order is fixed.**

> "Basta dapat sunod-sunod: problem, assumption, solution."

Where an experiment exists: problem, assumption, experiment, result, learning, solution. Do not present all assumptions first and then all solutions.

---

## 9. Ranked findings for the SRS

Highest value first. These now include what the experiments proved.

1. **The client asked for the system himself.** No justification needed for centralization.
2. **Fragmentation, not inaccuracy, is the problem.** All six respondents check both paper and digital records, two to four sources each, and this delays verification.
3. **Customers do not care about reply speed.** Both A5.1 and A9.5 pivoted on this. Most replies arrive within an hour. Frustration comes from **unclear trip information**, not waiting.
4. **Customers do care about cost transparency.** A10.3 persevered at 4 of 5. Hidden fees and unclear payment methods cause hesitation and delays.
5. **Task duration is not the bottleneck for staff.** A4.2 pivoted. Frustration comes from manual booking mistakes and disorganization, not time spent.
6. **Mass cancellations are real but refunds are not.** Coast Guard advisories happen 4 or more times a year. But guests pay cash on arrival, so mass refunds do not exist in the workflow. A13.2 pivoted at 0%.
7. **A one-way cancellation notice will not solve the workload.** Guests reply with their own follow-up requests, so messaging time stays.
8. **Two payment models coexist.** No deposit for services, fifty percent for hotels.
9. **The no-deposit policy is a scam-risk decision**, and it removes refund liability on Coast Guard cancellations.
10. **The manifest is the key operational document**, currently paper.
11. **Digital backups already exist**, so the problem is consolidation, not digitization.
12. **Restricted access for payment records is a stated requirement.**

---

## 10. Open items

| # | Open item | Why it matters |
|---|---|---|
| 1 | **The recording presentation.** Script is drafted in `Flow of Script.md`, parts are assigned across the team | This is the next deliverable |
| 2 | **Ten board issues** listed in `Validation-Board/ValidationBoard.md` | Several would be visible to a grader, including a placeholder joke and a mismatched solution |
| 3 | **Four experiments without results:** 5, 6, 7, and 9's latter half | A board with empty Result and Learning rows looks unfinished |
| 4 | **The Customer riskiest assumption** is still blank | Every other column has one |
| 5 | **Revenue model.** Percentage or markup? | Blocks billing, pricing, and reporting |
| 6 | **Volume figures.** Bookings per week or month? | Needed for non-functional requirements |
| 7 | **Group size ranges.** He said both "5 to 7" and "5 to 10", which overlap | Pricing rules depend on it |
| 8 | **A photo or template of the board** | Requested and offered, not yet received |
| 9 | **The hotel fallback arrangement** | He hinted at an informal cancelled-guest arrangement. Handle carefully. |
| 10 | **Guest confirmation.** How does the guest learn what to do on tour day? | Not yet covered |
| 11 | **After the tour.** Any follow-up or feedback? | Not yet covered |

### Validation Board cleanup, pending

**Deadline: October 26, 11:59 PM.**

**Blocking the recording. These are faults in the final drafts:**

- **Fix A13.1.** The assumptions column says "difficult" and the riskiest table says "possible". Both are in the final left side draft. Change the riskiest table to "difficult".
- **Delete "AUTO HHAHAHAHAHAH"** from the Experiment 6 solution cell in the right side draft.
- **Clean the broken characters** in both drafts, for example `â€œ` where a quote should be.
- **Decide what to do about Experiments 5, 6, and 7.** Their result and learning rows are blank.
- **Decide P4's board wording.** The draft says "I need a more streamlined way", which states a solution. The script uses the better version.
- **Reconcile A5.3** between the left side draft and the script. They say opposite things.

**From the professor, still open:**

- Rewrite Experiment 2's Learning to name the two parallel records: the physical board used for recording and provider communication, and the digital record that is only chat messages.

**Housekeeping:**

- Update the "Currently sa Experiments" line to twelve assumptions. It lists eight and is missing A5.2, A13.2, A8.4, and A9.5.
- Add A8.3, A8.4, and A9.5 to the Staff assumptions column, since they currently appear only in the riskiest table.
- Assemble the canvas from the drafts. The canvas currently lags behind.
- Confirm no Vespa template cells remain on the canvas.
- Reword A2.1 to remove "paper-based", since digital backups already exist.
- Note next to Staff P3 that only 1 of 6 respondents confirmed it, if the handwritten version is kept.
- **Fishbone:** factor 2.4 in the Methods branch is inaccurate. The guest tapped the button but never typed the values, so staff asking again was correct. Reword to the real observed issue.
- **Fishbone:** assign owners for the remaining five branches.

**Now resolved, kept for the record:**

- ~~Fix Experiment 3's assumption reference from A5.1 to A6.1~~ - done
- ~~Add A4.2 to the assumption list~~ - done
- ~~Give Experiment 2 a measurable success criterion~~ - done
- ~~Reconcile P3 with the client's denial~~ - done, P3 uses the handwritten-records version
- ~~Reach the minimum of five experiments~~ - done. Twelve exist
- ~~Complete the left side~~ - done
- ~~Answer the professor's feedback~~ - mostly done in the drafts. Only Experiment 2's learning remains

---

## 11. Decision log

| Decision | Reason |
|---|---|
| Areas are Operations and Process | Required two areas, these best match the business |
| Client anonymized as Client A | Course requirement |
| Document flow and handoffs included in the shortlist | Highest scoring questions at 100 |
| No-down-payment rule treated as a first-class business rule | Two payment models exist and both need modeling |
| A5.1 marked as riskiest assumption | It is the least validated and the most damaging if false |
| Providers excluded from system scope | They have their own processes and will not adopt a new tool |
| Real payment processing excluded | Scam sensitivity makes it high risk and low value for a student project |
| Column 3 retired, replaced by mass cancellation and scattered storage | The original column could not test a preference when only one option exists |
| Experiment A dropped | Testing it required reading private guest conversations, which was not proportionate |
| Mass cancellation kept as a mass event, not a single cancellation | It is what the client described, and it needs a bulk action rather than ordinary editing |
| Validation Forms script deleted | It contained a duplicate form, a dropped experiment's form, and a superseded form |
| Role question kept on the owner/staff form | Role data is useful for interpreting answers, and owner-versus-staff disagreement is itself a finding |

---

## 12. Candidate project scope

An internal **Booking Operations System** for staff and the owner.

**In scope**
- Inquiry intake with required fields: guest name, headcount, date, activity, time, hotel, contact, special requests
- Booking record with status: inquiry, confirmed, paid, completed, cancelled
- Provider and activity catalog, with the three water sports, two land, and one hotel provider
- Availability check log per provider and date, with timestamps and who checked
- Manifest generation from booking data
- Payment status honoring the no-deposit rule and the hotel deposit rule
- Coordination log for changes and disruptions

**Out of scope**
- Guest-facing booking site, unless A11 validates
- Online payments
- Provider-side logins
- GPS or live dispatch
- Financial accounting

**Build order:** booking record, then provider catalog, then availability tracking, then manifest, then payment status, then reporting.

---

## 12b. The next phase: diagrams, SRS, SDD

### The SRS is written

Files: `03-SRS/SRS.md` and `03-SRS/SRS-Reasoning-and-Guide.md`.

| Item | Result |
|---|---|
| Structure | 9 sections: introduction, overall description, functional requirements, non-functional requirements, system models, data requirements, traceability, validation, open decisions |
| Functional requirements | 45, across 8 modules named AC, SC, BK, UP, CX, PY, IQ, DB |
| Priority split | 19 Must, 23 Should, 3 Could |
| Non-functional requirements | 30, each with a stated reason |
| Use cases | 10 described, in the lesson format, actor, goal, preconditions, main flow, extensions, postconditions |
| Data entities | 17, with a first-cut data dictionary |
| Excluded or deferred | 4: S5.1, S4.2, and S13.2 are excluded because their experiments pivoted. S9.5 is deferred, not deleted |

**The governing rule:** problem, then assumption, then experiment, then result, then requirement. A requirement whose experiment pivoted does not exist.

### The seven open decisions

| # | Decision | Blocks |
|---|---|---|
| 1 | Notification channel: email, Messenger, or both | The largest assumption in the SRS, AS-01. Four requirement groups depend on it |
| 2 | Whether S4.1 is the red-dot indicator or the structured-field entry | FR-BK-08 and the SDD screen design |
| 3 | Whether S9.5 is built | The cancellation flow |
| 4 | Whether to run Experiments 5, 6, 7 | FR-BK-04, FR-PY-02, the catalog requirements |
| 5 | Peak-season booking volume | NFR-SCALE-01, NFR-PERF-01 |
| 6 | Owner and staff as one role or two | The permission model in SRS section 2.2 |
| 7 | The real business name still in the fishbone and the deck | Every document inheriting those artifacts |

### The SDD, next

Template: `04-SDD/reference/AppendixC_Software design document.pdf`. It requires eight figures.

| SDD figure | Source already available |
|---|---|
| D2.1 Detailed use case | SRS 5.1 and the ten use cases in 5.2 |
| D2.2 Swimlane | SRS 5.3 for the flows, and one of five swimlanes already exists in `04-SDD` |
| D2.3 System sequence diagram | Derivable from the use case main flows |
| D2.4.x Subsystem sequence diagrams | The eight SRS module prefixes suggest the subsystems |
| D3 E-R diagram | The 17 entities in SRS 6.1 and 6.2 |
| Table 3 Data dictionary | SRS 6.2, first cut |
| D4 Class diagram | Derivable from entities plus behaviour |
| 5.2 Screen mockups | Derivable from use cases plus the permission matrix |

---



### Standing rules carried forward

**Problem, then assumption, then experiment, then result, then requirement, then design.**

1. **A requirement whose experiment pivoted should not exist.** Four pivoted: 1, 4, 10, 12. The SRS excluded S5.1, S4.2, and S13.2 for that reason. S9.5 is deferred until its assumption is restated.
2. **A requirement with no problem behind it is a feature nobody asked for.** If a section feels empty, say so rather than inventing content.
3. **The experiment count is settled.** Twelve total, four pivots, five perseveres, three pending. Slide 15 of the delivered deck is authoritative. Do not trace requirements to the three pending experiments.
4. **Solutions must name their contents**, so the front-end developer knows what is on the screen and the back-end developer knows what is in the database. This carries into the SRS data requirements and the SDD data design.
5. **Fix the real business name in the fishbone and the deck.** Both documents that follow will inherit it.

---

## 12d. Course rules for diagrams, from the PM's weekly notes

**Source:** `Weekly Notes.pdf`, the PM's per meeting record. Extracted into `00-Lessons/Diagram-Rules-From-Weekly-Notes.md`. These are constraints given in class.

### SRS scope

| Rule | Detail |
|---|---|
| SRS models | Only the **use case diagram** and the **activity diagram** |
| Functional requirement | A requirement about the project's **functions or features and how they work** |
| Non-functional requirement | Something that **supports the FR to work properly**. You **choose** which apply |
| NFR examples given | Security, such as stopping shoulder surfing on the front end and encrypting the password in the database. Reliability, such as password rules. Efficiency, such as 2FA |
| Standing instruction | **You do not need every NFR.** Choose the ones that matter |

### Use case diagram

| Rule | Detail |
|---|---|
| Main functions | **Maximum 5, INCLUDING Login. Minimum 3** |
| Naming | Every main function **starts with a verb** |
| Subfunctions | **Not on the SRS diagram.** They go in the use case description in the SDD |
| Actors | If actors perform the same function, consider combining, because many actors makes the system look complex |
| Not a function | A webpage is not a function. "FAQ Page" is content |
| Tool | draw.io with Actor and Use Case plus the association arrow, or DIA offline |

### Activity diagram

| Rule | Detail |
|---|---|
| Count | **One diagram per function** |
| Start and end | The **precondition** is the initial state, the **postcondition** is the final state |
| Content | Subfunctions, process flow, every decision |
| Sync bar | Used when two processes run simultaneously |
| UML restriction | Two processes may **not** meet at one point. Use a sync bar, not a crossing arrow |

### SDD diagrams

| Figure | Rule |
|---|---|
| Detailed use case | Main functions plus subfunctions. **Includes** means part of the function. **Extends** means an optional subsequence. The subfunction points to the main function. Class example, Forgot Password extends Login, Email Verification includes under Forgot Password, Register Account extends Login |
| Swimlane | Process flow, **one per main function**, one lane per actor |
| System sequence diagram | Actor to system only. **Reference is the swimlane.** Broken lifelines, solid timelines. **Alt**, **loop**, **opt** frames. One per main function. Include Actors, System, API. Use the general form after the colon, `:SE1` not `3ITE:SE1`. Use off page connectors when long |
| ERD | **Crow's Foot** notation, attributes shown, **primary key underlined** |
| Database diagram | Required in SE1B |
| Data dictionary | Item, parameter, type, for example Username, `String(20)` |
| Class diagram | **One** only. Three rows, name, attributes, methods. **No Crow's Foot. No dark filled arrow. No non filled arrow** |
| Mockups | Balsamiq, Figma, or Canva. **Not interactive** in SE1. In SE2 they become screenshots of working pages |

### Week 12 in class assignment

| Work | Assigned to |
|---|---|
| Detailed use case diagram, one Login plus one main function with subfunctions, covering all | **SA group** |
| Swimlane diagram, one main function with actor and system interactions | **BA group** |
| The final SDD diagrams, covering system architecture, decomposition description, data design, and user interface | **SA and Devs** |

### What this changed in our documents

| Document | Change |
|---|---|
| `03-SRS/SRS.md` section 3.1 | Added the note that the eight FR modules are **not** the use case main functions |
| `03-SRS/SRS.md` section 5.1 | Rewritten. Defines **five** main functions including Login, names them with verbs, and maps all eight modules onto them |
| `03-SRS/SRS.md` section 5.3 | Rewritten. Activity diagrams are **one per function**, so five functions, drawn as **twelve canvases** (R-5.1 split into R-5.1a and R-5.1b on November 17, 2026) with a customer side and a staff side, and the UML no intersection rule is stated |
| `03-SRS/Ed-R5-Activity-Diagram-Brief.md` | Superseded for the flow by `03-SRS/R5-Steps-For-Aurora.md`, which is the reviewed blueprint. R-5 is **five functions and ten canvases**. Two exist, eight to draw |
| `PROJECT-TIMELINE.md` | The class rules added to stages 6 and 7 |

---

## 12e. The Software Test Plan and the SE2 map, from Module 7

**Taught November 13, 2026.** Full lesson notes in `00-Lessons/Lesson_STP.md`. The STP is the **fourth and last SE1 document**, after the SPMP, SRS, and SDD. The manual template is **Appendix D** of SE Manual VER3_2026. The class note said "Appendix B", the manual says D. Confirm with the professor.

### What the STP must define

| Section | Content |
|---|---|
| 1.1 Test items | From the SRS and the SDD. High level down to units and modules. All functional and non-functional requirements need test cases, all main functions and subfunctions at minimum |
| 1.2 Test approach | Master Test Plan: manual testing as the strategy, the testing levels, environment, pre- and post-conditions, test cases. Waterfall-shaped: alpha, then beta, then system test |
| 1.2 Acceptance Test Plan | UAT scope, RTM mapping, acceptance criteria, regression procedures, the basis for the Project Sign-Off |
| 2.1 Features to be tested | The same items as 1.1 from the **user's point of view**. 1.1 and 2.1 differ mainly in point of view |
| 2.2 Item pass or fail criteria | Alpha: expected result equals actual. Beta: Likert scale. System: Defect Detection Rate and Software Maturity Index |
| 2.3 Test deliverables | All tables of test cases. SE2 adds the Software Test Document, design specs, tool output, executed cases |
| RTM | Mentioned in the SE1 STP, **built in SE2**. Monitored by the PM and BA, actively managed by the SA and BA. Maps SRS requirement to SDD model to test case ID |

### The testing phases

| Phase | Who | When | What it checks |
|---|---|---|---|
| Alpha, unit and integration | QAs | Pre-deployment, locally hosted | The code, per unit, module, submodule, then across modules |
| Beta | End users | Post-deployment, live, minimum two weeks | The experience, through Likert-scale questionnaires |
| System test | QA and team | Last | Regression, then DRE and SMI |
| Maintenance | Team | SE2 weeks 15 to 17 | That fixes and patches introduce no new defects |

**Regression loop:** beta finds an error, QA returns it to the developer, the developer recodes, QA retests.

**Test case anatomy.** One case, one table. One case can hold multiple scenarios, like login matching, not matching, and missing fields. Fields: test steps, test data, expected result at the last action, actual result, status, post-condition, dependencies. Minimum one test case per main function for SE1. The SE1 STP is mainly narrative.

### The SE2 timetable, manual Table 3

| Week | Work |
|---|---|
| 1 | Accepted project documents presented. Coding begins |
| 2 to 5 | Coding and testing |
| 6 | Finalize the SDD and the Software Test Document |
| 7 | Project defense, the prelim. Prototype locally hosted only |
| 8 | Revisions |
| 9 | Deployment: installation and training |
| 10 to 14 | Deployment to end users. UAT in weeks 13 to 14 |
| 15 to 17 | Maintenance, then final deliverables |

**Deployment pipeline:** installation and training 3 to 4 days, deployment and use 2 to 3 weeks, UAT 1 to 2 weeks, maintenance 1 to 2 weeks. The system goes online only after the signed Project Deployment Form.

**Final deliverables, Appendix F:** signed sign-off sheet, UAT checklist, output reports and screenshots, UAT survey results, photo proof of the signing, FP and SMI and DRE computations, the manuals, one full PDF, and the source code ZIP.

### What this changes for us

1. The STP's test items come from our SRS and SDD. The main functions are the top level of the list. Under the November 15 model there are six, pending the SRS revision.
2. SRS section 7 is the seed for the SE2 RTM.
3. Pivoted solutions never become test cases. S5.1, S4.2, and S13.2 stay excluded. S9.5 stays out until its assumption is restated and tested.
4. The open SRS decisions block test cases. The notification channel, S4.1, S9.5, the three pending experiments, and the role split need answers first.
5. The work is tracked item by item in `PROJECT-CHECKLIST.md`.

---

## 12f. Actor decision, Admin covers Owner and Staff

> **REVERSED, November 15, 2026.** The team adopted a new use case model. Actors are **Customer, Owner, and Staff**, and Admin is retired. See section 12h below and `DECISIONS-NEEDED.md`. The text under this heading is kept for the record and no longer describes the current model.

**Decided November 14, 2026. Temporary.**

The team decided the owner and the staff remain **one back-office actor, named Admin**, for now. The split into separate Owner and Staff actors returns in a later phase.

**Why Admin and not a new name.** The original use case and swimlane diagrams already used Admin. Reusing it keeps the existing PNGs close to valid and shrinks the redraw work.

**How the client's restriction survives.** The rule that only the owner manages the catalog, and the rule that payment records are restricted, move from the **actor level** to the **account level**. An Admin account carries an owner level or staff level flag, and FR-AC-04 is enforced on that flag. The diagrams show one actor. The permission check still uses two levels.

**What this closed.**

| Item | Status |
|---|---|
| Open decision 6, one back-office role or two | **Closed.** One role, Admin, for now |
| FR-SC-06 versus the section 2.2 matrix | **Closed.** The capacity toggle and the catalog both belong to Admin |
| FR-SC-05 and the UC-10 actor | **Closed.** UC-10 names Admin and includes the slot lookup at step 6 |

**What it did not close.** S9.5 stays deferred. The notification channel, the S4.1 meaning, experiments 5, 6, and 7, peak volume, and the real business name are still open.

**Where the Validation Board still says Owner and Staff.** That is correct. The board records the problems under Owner and Staff columns as historical evidence. Do not rewrite the board to say Admin. The board is evidence, the SRS is the design.

**Where the change landed.** `03-SRS/SRS.md` sections 1.3, 2.1, 2.2, 2.5, 3, 5.1, 5.2, 5.3, 6.2, 8.1, and 9. `03-SRS/R5-Steps-For-Aurora.md`. `02-Diagrams/Blueprint-SRS-Diagrams.md`. `02-Diagrams/Blueprint-SDD-Diagrams.md`. `03-SRS/AGENTS.md`. `DECISIONS-NEEDED.md`. `HANDOFF-TO-NEXT-HARNESS.md`. `03-SRS/CHANGELOG.md`.

**Counts unchanged.** FR 45, NFR 30, UC 10, entities 17. The validator prints PASS.

---

## 12g. Version control and the Mermaid source

**Repository:** https://github.com/rianne-nd/SE_Project, **private**. Added November 15, 2026.

**Two records of history.** The git log is line by line. `CHANGELOG.md` at the root is the narrative, one entry per session. `03-SRS/CHANGELOG.md` is the detailed SRS history.

**Do not make the repository public** without scrubbing the client's real business name. It appears in the interview transcript, the delivered presentation, and the fishbone images. Every other document uses Client A.

### Where the diagrams live

| Path | Contents |
|---|---|
| `02-Diagrams/MERMAID-DIAGRAMS.md` | **All twelve diagrams as Mermaid in one file.** Renders in Obsidian. The entry point |
| `02-Diagrams/SRS/mermaid/` | One file per SRS canvas, each with a table of every connector and its guard |
| `02-Diagrams/SRS/mermaid/mmd/` | Raw `.mmd`, for mermaid.live |
| `02-Diagrams/SRS/drawio/` | Editable SRS source, the submission format |
| `02-Diagrams/SRS/svg/` | Preview exports |
| `02-Diagrams/SDD/` | The SDD figures with the same three format folders, moved from `04-SDD` on November 18, 2026 |
| `02-Diagrams/tools/` | The generators. `build_r5.py` and `build_r3.py` |

**The Mermaid is the source.** The drawio and svg are output. If a diagram is wrong, fix the Mermaid in `R5-Steps-For-Aurora.md` and rerun the generator. Do not hand-edit the generated files, because the next regeneration overwrites them.

**Update, November 19, 2026.** The redrawn canvases R-5.1a, R-5.1b, R-5.3a, R-5.3b, and R-5.5a are hand-transcribed in `02-Diagrams/SRS/mermaid/`, and their flows are recorded in `R5-Steps-For-Aurora.md`. Do not rerun `build_mermaid_index.py`: it cannot parse their Mermaid forms and would overwrite the transcriptions. For those five, the transcription file is the record. The drawio and PNG re-exports are pending.

**Counts.** 209 connectors, 29 decisions. Node overlaps zero. Four connectors still share a segment, documented in `02-Diagrams/README.md`.

---

## 12h. The new use case model, November 15, 2026

> **Pending SRS revision.** `03-SRS/SRS.md` and its generated indexes still describe the earlier five-function, Customer-and-Admin model. They are deliberately unchanged until the detailed use case is approved.

**Actors.** Customer, Owner, and Staff. `Admin` is retired. This restores the three user classes in `SRS.md` section 2.2.

**Six main functions.** Authenticate Access, Manage Services, Manage Booking, Manage Inquiries, Manage Account, and Manage Logs. **Login is a subfunction of Authenticate Access**, not a main function. The max-5 note in the weekly notes belongs to Activity Diagrams, and that justification is recorded.

**Manage Payments leaves the use case model.** Its five requirements, FR-PY-01 to FR-PY-05, and its two canvases, R-5.5a and R-5.5b, stay in the SRS and are an open decision.

**Register Account is added** for the Customer. It has no SRS requirement yet, so it is an open decision.

**Six functions exceeds the class cap** of five including Login. The team accepted the deviation and it is recorded as an open item.

**The strict diagram order.**

1. Use case diagram, the foundation.
2. Detailed use case, finalized from the use case diagram.
3. Activity diagrams, started only after the detailed use case. Two deadlines.
4. Swimlane diagrams, after the activity diagrams.

**The detailed use case D2.1 is APPROVED, November 16, 2026.** The approved artifacts are three per-actor PNGs in `02-Diagrams/SDD/svg/`, Customer, Owner, and Staff. `02-Diagrams/SDD/drawio/D2.1-DetailedUseCaseDiagram.drawio` regenerates them as **four pages: Combined, Customer, Owner, and Staff**, with the transcription `02-Diagrams/SDD/mermaid/D2.1-DetailedUseCaseDiagram.md`. Regenerate with `python 02-Diagrams/tools/build_d21.py`. A main function includes a View first and the other subfunctions extend that View, so the pages run several levels deep.

**Naming, November 16, 2026.** Use Update Booking, not Edit Booking. Use Verify Email, not Authenticate User or Validate Credentials. Use Forgot Password across all three actors. A Customer creates a Booking Request and Staff confirm it into a Booking, with Pending before Confirmed.

---

## 13. File map

| Path | Contents |
|---|---|
| `README.md` | The front door. Project summary, folder map, status snapshot, standing rules |
| `PROJECT-INDEX.md` | Root map of the whole folder |
| `PROJECT-CHECKLIST.md` | What is done and what is next, phase by phase, through the SE2 sign-off |
| `PROJECT-MEMORY.md` | This file. Portable context, including the team's working definitions and the survey findings |
| `01-Interview/InterviewTranscript.md` | Cleaned, speaker-labeled initial interview. **Note the filename is InterviewTranscript, not Transcript** |
| `01-Interview/FollowUpQuestions_AndAnswers.md` | Written follow-up with the client, including consent |
| `01-Interview/Interview_Synthesis_KeyFindings.md` | Full synthesis of the initial interview |
| `Validation-Board/ValidationBoard_Final_LeftSide.md` | **FINAL LEFT SIDE, as submitted.** The revised version. Differs from the draft in three ways: S4.1 replaced with the visual indicator solution, A4.1 reworded to overlooked updates, and the S9.5 exclusion note removed |
| `Validation-Board/archive/ValidationBoard-Draft-LeftSide.md` | The previous left side revision. Superseded by the final file above |
| `Validation-Board/archive/ValidationBoard-Draft-RightSide.md` | The right side content. Twelve experiments with criteria, results, and learnings. The working record |
| `Validation-Board/validation_board_current_state.md` | **THE SUBMITTED BOARD, TRANSCRIBED.** The four final slides as markdown. Experiments 1 to 5 |
| `Validation-Board/ValidationBoard_Final_Slide1.png` to `_Slide4.png` | The four submitted board slides, copies of the recovered figures |
| `Validation-Board/ValidationBoard_Final_RightSide_1.png` | **FINAL RIGHT SIDE, rendered.** Experiments 1 to 5 in the board layout |
| `Validation-Board/ValidationBoard_Final_RightSide_2.png` | **FINAL RIGHT SIDE, rendered detail.** Shows the Learning column for Experiments 2 and 5 |
| `02-Diagrams/SRS/Fishbone-Final.md` | **FINAL FISHBONE, transcribed.** Effect, four branches, every sub-cause, the gap analysis, and the anonymization issue |
| `02-Diagrams/` | Diagram working area, split into `SRS/` and `SDD/` figure sets on November 18, 2026, each with mermaid, svg, and drawio folders |
| `03-SRS/` | The SRS, version 1.0, its reasoning guide, and the R-5 activity diagram handoff files |
| `04-SDD/` | SDD working area: the lessons guide, course readings, and the AppendixC template. The figures moved to `02-Diagrams/SDD/` |
| `05-STP/` | STP working area. The Appendix D structure mapped to our project. The document is not started |
| `Validation-Board/ActualValidationBoard.md` | **Work in progress, behind the drafts.** Transcription of the canvas mid assembly. 13 problems, 30 assumptions, 5 experiments. Do not treat as content |
| `Validation-Board/VB_ProfFeedback.md` | The professor's feedback on the **previous** submission, plus the recording logistics. Use as a checklist, since the drafts already address most of it |
| `Validation-Board/Flow of Script.md` | **Authoritative script.** The recording presentation flow with part assignments |
| `Validation-Board/ValidationBoard.md` | Consolidated status, the professor-feedback compliance check, and the remaining draft issues |
| `Validation-Board/DEV1-Script-Brief.md` | Brief and draft script for DEV1, covering P13 and P3 |
| `Validation-Board/ValidationBoard_Template.md` | Blank Javelin template |
| `Validation-Board/README-Forms.md` | Index of which forms are live, their success criteria, and which are retired |
| `Validation-Board/Form-1-Corrected-AppsScript.gs` | Apps Script for the customer reply-time form |
| `Validation-Board/Experiment-B-Cancellation-Audit.gs` | Apps Script for the mass cancellation form |
| `Validation-Board/Experiment-C-Storage-Audit.gs` | Apps Script for the scattered storage form |
| `Validation-Board/Experiment-3-Intake-Format.md` | The intake-format experiment and the booking-button findings |
| `Validation-Board/Experiment_Booking Verification and Schedule Updates_Response.md` | Full survey responses for the owner and staff booking verification form |
| `Validation-Board/Experiment_Travel Booking Inquiry Experience Survey_Response.md` | Full survey responses for the customer inquiry form |
| `Validation-Board/Fishbone-Methods-Branch.md` | The Methods branch of the Fishbone diagram |
| `Questions/Interview_Questions_Scoring_Matrix.xlsx` | Question bank with scores, consensus, and shortlist |
| `00-Lessons/` | Activity brief, lesson material, fishbone lessons, and the three AI responsibility lessons |
| `00-Lessons/Diagram-Rules-From-Weekly-Notes.md` | **The course rules for the SRS and SDD diagrams**, extracted from the PM's weekly notes |
| `00-Lessons/Lesson_STP.md` | **The Module 7 lesson on the Software Test Plan.** Testing phases, STP sections, test case anatomy, the RTM |
| `tools/` | The workbook generator scripts, the permission diagnostic report, and `fix_memory.py` |
