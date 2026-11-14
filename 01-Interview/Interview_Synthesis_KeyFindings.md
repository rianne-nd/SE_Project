# Interview Synthesis and Key Findings
## SE1 Group 4 | Client A (Boracay travel and tours) | Initial Interview

**Source:** Interview transcript, first meeting. Client representative is one of the owners of the family business.
**Purpose of this document:** Consolidate everything the interview produced, separate fact from inference, and list what is still missing before requirements analysis begins.

**Note on naming.** The transcript contains the client's real business name and personal names. Everything below uses Client A for the business and refers to the owner only as the client, per the activity requirement to anonymize client information.

---

## 1. Executive summary

Client A is a small family-run travel and tours agency in Boracay acting as a **middleman between guests and accredited service providers**. They sell airport transfers, water sports, land activities, and hotel accommodations, but the actual tours are operated by partner providers such as Thomas Watersports and Shingley Tours.

**The single most important finding:** the client themselves stated that a centralized booking system would be useful, and they described the core pain as **communicating with different people and checking information repeatedly**. This is not an analyst inference. The client said it unprompted.

**The most important business rule discovered:** Client A **does not collect down payments** for services and water sports. Payment happens on arrival or before the activity. This is a deliberate differentiator built around scam risk and reputation, and it has major implications for the system design.

**The biggest gap discovered:** the owner plans to **monetize next** (percentage or markup), but he explicitly deferred explaining the revenue model to a future meeting. That is a requirements gap that will affect billing and reporting.

---

## 2. Business profile

| Attribute | Detail |
|---|---|
| Nature | Family-run travel and tours agency, acting as a booking intermediary |
| Location | Boracay, based on the island |
| Started by | One of the owners, from several years of tourism and tour guiding experience |
| Growth to date | Guest recommendations, social media, partnerships with accredited and authorized service providers |
| Target market | Primarily local guests, from different places around the Philippines |
| Services | Airport transfers (Caticlan to Boracay, round trip), water sports, land activities, hotel accommodations |
| Key partners | Thomas Watersports and Shingley Tours, described as loyal and long-standing |
| Team size | Three people managing inquiries, plus guides and staff, counted as roughly six people total by the owner |
| Reputation claim | 100 percent recommended rating on their page, and no reported bad review incidents |

**Strategic self-description.** The owner described the business twice as the middleman: "Guest, kami, and then execute yung job." He also stated the business is "not about the money" but about delivering activities and services. This is a positioning claim, not a verified fact, but it shapes how they want to be described.

---

## 3. Current process, end to end

This is the reconstructed flow from the interview. Where the client described things informally, the analyst reading is marked.

**Step 1. Inquiry.** Guests reach them mainly through Facebook, Messenger, and TikTok. They also run a daily live session on TikTok called Boracay Live at 5 p.m. The owner also monitors Facebook pages.

**Step 2. Present offerings.** Once a guest inquires, the business lists what they can avail: hotel, airport transfer, water sports, and land activities. The owner said this part is "automated" because once a guest chats, the full list appears. *Analyst reading: this likely means a saved auto-reply or a standard posted list, not a real system. Worth confirming.*

**Step 3. Check availability.** The business contacts the service provider directly. This is done **manually**, either by physically visiting the provider's table at the watersports area or by calling the provider's secretaries. The owner described this as "very trackable."

**Step 4. Confirm with the guest.** Details are settled with the guest on what, when, and where.

**Step 5. Confirm with the provider again.** After the guest confirms, the business coordinates with the provider once more.

**Step 6. Booking is recorded.** Recorded in Excel, calendars, and on physical boards. The owner described putting dates on a board with guest counts, such as 7 pax or 5 pax, and the activity they will do.

**Step 7. Payment.** No down payment for services and water sports. Payment is collected on arrival, or before the activity begins, at the watersports area before the guest signs.

**Step 8. Documentation.** A guest list or manifest is prepared for tours with multiple guests. Each guest writes their name, age, sex, origin, and hotel.

**Step 9. Execution.** The provider operates the activity. The business coordinates.

**Step 10. Service delivered.** The provider runs the tour. *The interview did not cover what happens after this point.*

---

## 4. Key findings, in priority order

Each finding lists what the client said and what it means for the system. This is the section to build requirements from.

### Finding 1. The client confirmed the pain himself

**What was said:** "One of the tasks that can take a lot of [time] is communicating with different people and checking information repeatedly."

**What it means:** The pain is **repeated verification and multi-party communication**, not booking volume alone. Any system you propose must reduce the number of times the same availability question is asked and answered.

**Requirements impact:** High. This is your core justification.

### Finding 2. The client asked for a centralized system

**What was said:** "This one [is the] reason why we [think] having a centralized bookings system would be useful for that business."

**What it means:** The client is pre-sold on the concept. You will not need to justify centralization.

**Caution:** Do not treat this as validation of a specific design. He endorsed the concept, not a feature set.

**Requirements impact:** High, as framing.

### Finding 3. Availability checking is physical and manual

**What was said:** "Pupunta namin sila sa table. Sa Watersports area. Or tatawagan namin yung mga tatawag ditong mga secretaries."

**What it means:** Availability is not stored anywhere. It is obtained by walking to a provider's table or phoning a secretary, every time.

**Requirements impact:** High. This is the strongest automation candidate identified in the interview, and it is the concrete form of Finding 1.

### Finding 4. Records live on boards, calendars, and Excel

**What was said:** "Mas nagp-put kami dun [place dates in calendars], meron kaming boards, naglalagay kami dun."

**What it means:** There are at least three record locations, possibly maintained in parallel. The board appears to be the operational view, with guest counts per date.

**Requirements impact:** High. Sets the current-state baseline and defines what you are replacing.

### Finding 5. No minimum booking, and the reasoning matters

**What was said:** "Even though isa, dalawa, tatlo, we don't have a minimum. As long as Shingle Tours is still operating, every day yan."

**What it means:** The business accepts single-person bookings because the provider operates daily regardless. There is **no minimum participant rule to enforce**, which removes a rule you might otherwise have designed for.

**Also said:** "Hindi tayo pwedeng maging judgmental." The owner refuses to turn away small bookings because a single guest may be high-value.

**Requirements impact:** Medium. Confirms a non-requirement, which is equally useful.

### Finding 6. The no-down-payment policy, which is a deliberate business rule

**What was said:** "Our privilege is hindi kami naniningil... hindi po kami tumatanggap ng down payment." For hotels, 50 percent down payment is required.

**What it means:** There are **two different payment models inside one business**. Services and water sports collect nothing upfront. Hotel accommodations require a 50 percent deposit.

**Why they do it:** To avoid liability and refund disputes. If a provider suddenly stops offering refunds, the business would be the one holding the guest's money.

**Requirements impact:** High. This splits your payment module into two paths and is not something you would have guessed.

### Finding 7. Cash is the preferred channel, and it is a risk decision

**What was said:** "Mas mahalaga si cash... kapag nag-GCash na sa'yo or nag-bank transfer ahead of time, nako, mayayari yun. Wala ka ng habol dun."

**What it means:** The preference for cash is driven by scam avoidance in the local market, not by convenience. GCash and bank transfer are accepted but treated as higher risk.

**Still tracked:** "We keep track of the payment and bookings... so we know which reservation have already been paid or still have outstanding balance."

**Requirements impact:** High. Payment method is not a neutral field. The system must support cash-first recording with outstanding balance tracking.

### Finding 8. A manifest is the key operational document

**What was said:** "Very important sa amin yun na meron kaming guest list or manifest." Each guest writes name, age, sex, origin, and hotel.

**What it means:** The manifest is handwritten or assembled per tour and is the traceability document used both before activities and before confirming accommodations.

**Requirements impact:** High. This is your primary data artifact and it is currently manual.

### Finding 9. Coast Guard memorandums override everything

**What was said:** "Kapag nagsabi siya or nagbigay sila ng memorandum na simula dito hanggang sa ganung araw ay hindi tayo mag-operate... yung bookings na yun ay pwede namin siyang i-reschedule or i-refund ahead of time."

**What it means:** There is an **external authority that can invalidate bookings on a date range**, and when it does, reschedule or refund follows automatically.

**Requirements impact:** High. This is a hard business rule with a mass-action consequence, since many bookings may be affected at once.

### Finding 10. The no-prepayment policy is what makes weather cancellation survivable

**What was said:** "Kaya mas mahalagang bagay na hindi pa nagpabayad sa amin si guest kasi hindi pa namin na-execute yung gagawin nila activity."

**What it means:** Findings 6 and 9 are linked. Because no money was collected, a Coast Guard cancellation creates no refund obligation and no failed transaction.

**Requirements impact:** High. Confirms that the payment model is intentionally coupled to the cancellation model.

### Finding 11. Changes are handled by checking three things

**What was said:** "I first check what part of the booking they want to change. Then, I check availability and coordinate with the service provider involved. And if the change affects the price, schedule, numbers of guests, or activity, I inform the client before confirming the change."

**What it means:** A clear change-handling procedure exists and is well articulated. The client can state it, which suggests it is consistent.

**Requirements impact:** Medium to high. This is close to a use case already.

### Finding 12. Multiple hotels give flexibility but the mechanism was not explained

**What was said:** "Hindi lang tayo naka-stick sa one accommodation... 'sorry, we have a cancelled guest, we have a cancelled booking.' So, internal, ano na lang yan, pag-uusapan namin."

**What it means:** If one hotel is full, they move the guest to another. The owner hinted at an informal arrangement with hotels, possibly using cancelled slots.

**Analyst flag:** This is **potentially sensitive** and was not fully explained. Do not assume the mechanism. Ask in a follow-up.

**Requirements impact:** Medium, but needs clarification before you model it.

### Finding 13. Collection of guest information is standardized

**What was said:** Guest names, number of guests, preferred date, preferred activity or package, preferred time, hotel accommodation, contact information, and special requests. Additional information may be required depending on the service provider.

**What it means:** You now have a **definite field list**, which is more than most of your questions produced.

**Requirements impact:** High. This is your data model input.

### Finding 14. Speed of reply is a stated service standard

**What was said:** "Dapat ang guest ay ma-replyan natin muna." And: "Hindi tayo pwede na pag nag-chat ka, or nag-inquire ka, hayaan kita nang on-blank."

**What it means:** Never leaving a guest unanswered is an explicit value. This implies a response-time expectation worth quantifying.

**Requirements impact:** Medium. Suggests a notification or queue requirement, but the acceptable response time is unknown.

### Finding 15. The revenue model is deliberately withheld

**What was said:** "Paano kami kumikita? Siguro, maybe in next meeting natin, pag-uusapan natin siya... So, pwede kami percentage, or pwede markup kami. So, for example, 500 at kami 200, so we have 700."

**What it means:** The owner sketched both options and deferred the decision.

**Requirements impact:** High as a gap. Billing, pricing, and reporting cannot be specified until this is settled.

### Finding 16. There is a two-group internal structure

**What was said:** "Iba yung nag-hahandle ng bookings, iba namang yung mga naman yung execute ng activities. So, si bookings, coordinate, and then execute ng tao." Three people manage inquiries. Roughly six people total.

**What it means:** You finally have actors. Two functional groups, booking and coordination versus activity execution, plus guides.

**Requirements impact:** High. This is your user role input, and the interview never asked about it directly. It came out by accident at the end.

---

## 5. Business rules discovered

These are candidate rules for your SRS. Each is stated as the client described it.

| # | Rule | Source | Confidence |
|---|---|---|---|
| R1 | No down payment for services and water sports | Client statement | High |
| R2 | Hotel accommodations require 50 percent down payment before booking | Client statement | High |
| R3 | Payment for services is collected on arrival or before the activity, at the activity area before signing | Client statement | High |
| R4 | Cash is the preferred channel, with GCash and bank transfer accepted | Client statement | High |
| R5 | No minimum number of participants | Client statement | High |
| R6 | A Coast Guard memorandum suspends operations for a date range, and affected bookings are rescheduled or refunded | Client statement | High |
| R7 | Round trip airport transfer is sold as a single booking, Caticlan to Boracay and back | Client statement | High |
| R8 | Group sizes are categorized into ranges: 1 to 4, 5 to 7, 5 to 10, 11 to 16, labelled small, medium, large | Client statement, ranges partly unclear | Medium |
| R9 | Changes affecting price, schedule, guest count, or activity must be confirmed with the guest before proceeding | Client statement | High |
| R10 | Bookings and payments are tracked so unpaid reservations and outstanding balances are known | Client statement | High |
| R11 | Guests must be answered, and inquiries must not be left unattended | Client statement | Medium, no threshold given |

**Note on R8.** The client stated overlapping ranges, "5 to 7" and "5 to 10." These are almost certainly a slip. Confirm the actual ranges before using them.

---

## 6. Data and documents identified

**Captured at booking:** guest names, number of guests, preferred date, preferred activity or package, preferred time, hotel accommodation, contact information, special requests.

**Possibly required per provider:** additional information depending on the service provider. Not specified.

**Created during a booking:** booking details, guest information, schedules, confirmations, payment records, information communicated to the service provider.

**The manifest:** name, age, sex, origin, hotel.

**Current storage locations:** Excel, calendars, physical boards, digital messages, and conversation.

**Not established:** whether any of these are standardized templates, who maintains each one, or how long records are kept.

---

## 7. Current tools and systems

| Tool | Use | Source |
|---|---|---|
| Facebook and Messenger | Inquiries and communication | Client statement |
| TikTok, including a daily live at 5 p.m. called Boracay Live | Marketing and reach | Client statement |
| Excel | Tracking bookings and payments | Client statement |
| Calendars | Scheduling dates | Client statement |
| Physical boards | Dates and guest counts per day | Client statement |
| Phone calls to provider secretaries | Availability checking | Client statement |
| Physical visits to provider tables | Availability checking | Client statement |
| Paper manifest | Guest recording on activity day | Client statement |
| GCash and bank transfer | Payment channels | Client statement |

**There is no single system of record.** This is the central finding for your current-state analysis.

---

## 8. Stated problems and pain points

Directly from the client:

1. Communicating with different people and checking information repeatedly.
2. Availability must be verified physically or by phone, every time.
3. Information is handled through conversation and digital messages rather than a structured record.
4. Scam risk in the local market forces a cash-first policy and shaped their no-deposit rule.
5. Weather and low season cause mass cancellations and business losses across the industry.
6. Coordination must happen twice per booking, once before the guest confirms and once after.

**Inferred from the client's own framing, not stated as complaints:** multiple record locations, manual manifest assembly, and no centralized availability view.

---

## 9. What the client offered for the future

- He explicitly asked to discuss the revenue model, percentage versus markup, in the next meeting.
- He offered to walk the group through a step-by-step real example and a physical demonstration.
- He mentioned a topic he feels he did not answer and wants to cover: how they acquire guests, including walk-ins and sudden same-day bookings.
- He asked the group to prepare a step-by-step structure and a timeline for the project.
- He provided availability for meetings: Mondays to Thursdays at 12 noon, after lunch, at school or outside school.
- Project timeline confirmed: spans SE 1 and SE 2, through next year.

---

## 10. Gaps and what to ask next

Ranked by impact on your SRS.

### Critical, ask in the next meeting

1. **Revenue model.** Percentage or markup, and how it is calculated per service. The client raised this himself and deferred it.
2. **How changes are propagated.** If a booking changes, how do the driver, guide, and provider find out, and how does the board get updated.
3. **The hotel arrangement mechanism.** What happens when one hotel is full, and what the informal cancelled-guest arrangement with hotels actually is. Handle this carefully.
4. **Guest and provider record lifecycle.** How long records are kept, and whether anything is shared with providers digitally.
5. **Volume.** Roughly how many bookings per week or month, and the peak-to-slow ratio.

### High priority

6. **Team roles in detail.** Names of roles, who approves exceptions, and who covers absences. This surfaced only at the very end.
7. **The handoff between booking staff and activity executors.** What information moves between the two groups and in what form.
8. **Confirmation and guest instructions.** How the guest is told what to do and where to go, and what guests most often get wrong.
9. **Group size ranges.** Confirm the actual non-overlapping ranges and their pricing effect.
10. **Response time expectation.** How quickly a guest is expected to be answered, since speed is a stated value.
11. **Reporting needs.** What the owner wants to see monthly and cannot currently see.
12. **After the tour.** Whether anything happens post-tour, including feedback or repeat booking.

### Medium priority

13. **Cancellation and refund rules in detail.** Beyond the Coast Guard case, what the general policy is.
14. **No-shows and late arrivals.** Not covered.
15. **Competitor context.** Not covered and probably out of scope.
16. **Regulatory and accreditation details.** The client mentioned accredited providers but not what accreditation requires of the business.
17. **Data privacy handling.** The manifest collects age, sex, and origin. How is that stored and who sees it.

---

## 11. Interview conduct notes

Useful observations for improving the next interview.

**What worked.** The informal tone produced a lot of detail. The client volunteered the pain point and the centralized-system idea on his own, which happened because the questioning stayed open. The owner was willing and generous with his time.

**What to fix.**
- **The client talks in long tangents** and drifted into marketing stories and life advice. Several answers ended without addressing the question.
- **He deferred real content repeatedly** to "next meeting," including the revenue model and the walk-in process. That is now your agenda to pin down.
- **The interviewer's follow-up about resources and double booking** was answered with a claim of no double bookings ever, and the conversation moved on. That claim was not probed. It is worth a gentle second pass, since the owner also said they would not be able to avoid such a problem "sooner or later."
- **The team's own structure came up by accident** at the end, during the client's questions about your group. Consider asking about his team directly next time, since you now know he has one.
- **Some key operational content arrived as a byproduct** of the client offering "bonus" explanations rather than from the prepared questions.

**For the next meeting.** The client asked for a step-by-step structure and an introduction of the project. Prepare that before you meet, since he requested it twice. Also prepare the revenue-model questions, because he will expect them.

---

## 12. One-paragraph summary for the SRS introduction

Client A is a family-run travel and tours agency in Boracay that acts as a booking intermediary between guests and accredited service providers. It sells airport transfers, water sports, land activities, and hotel accommodations, with the actual activities operated by partner providers. The business receives inquiries mainly through Facebook, Messenger, and TikTok, verifies availability manually by visiting provider tables or phoning provider secretaries, and tracks bookings on Excel, calendars, and physical boards. Two payment models coexist, since services and water sports collect no down payment while hotel accommodations require fifty percent upfront. The client identified repeated communication and repeated information checking as their primary operational burden and stated that a centralized booking system would be useful. The current state relies on manual coordination, a paper manifest per tour, and no single system of record.
