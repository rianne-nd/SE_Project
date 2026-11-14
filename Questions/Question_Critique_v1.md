# Critique of Group 4's Interview Questions
## Client A (Boracay-based travel and tours) | Areas: Operations and Process

**Purpose of this document:** a hard review of the six main questions and six probes, done before the initial interview, because these answers become the foundation of the SRS. It identifies what is strong, what is broken, and what is missing entirely.

**Verdict in one line:** the questions are *competent but thin*. They are open and neutral as required, and they will produce usable narration — but they cover only about half of Operations and Process, and two of the six are structurally flawed enough that they will produce muddled answers.

---

## 1. Question-by-question critique

### Q1 — "Can you walk us through how a tour package or itinerary is created when a guest wants to book a tour?"

**Strengths.** Genuinely open, evidence-seeking, and the best question in the set. The phrase "walk us through" reliably produces a narrated sequence, which is exactly what you need to model a process. It targets Process core activity.

**Weakness 1 — two processes in one question.** "Tour package" and "itinerary" are being treated as synonyms. They are not. A *package* is a sellable product (a predefined combination with a price); an *itinerary* is the hour-by-hour plan for one booking. A client will answer about whichever one they assume you mean, and you will not know which. This is the kind of ambiguity that produces an SRS that models the wrong thing.

**Weakness 2 — it skips the step before creation.** In a tours business the real work starts *before* a package exists: the guest asks for something, the operator checks whether it is even possible. Your probe covers availability — good — but nothing covers **where the content of a package comes from**: existing templates, operator catalogs, past itineraries reused, or built fresh every time. If they build fresh every time, that is a major requirement; if they reuse templates, that is a different requirement. You cannot tell which today.

**Weakness 3 — "when a guest wants to book a tour" understates the trigger.** In this business the trigger is usually a chat message, often after hours, often with incomplete information. The question implies a clean handover into a booking process that may not exist.

**Suggested tightening:**
> "Can you walk us through what happens from the moment a guest asks about a tour until the itinerary is finalized and sent to them?"
> Probe: "Does an itinerary get built from scratch each time, or do you start from packages you have already made before?"

---

### Q2 — "How do you keep track of resources and services (guides, rooms, vehicles) that are available at any given time?"

**Strengths.** Directly targets the operational reality of a business that must not double-sell. The parenthetical is a good interviewer habit — it disambiguates the abstract word "resources" so the client answers about real objects. The probe (the double-booking incident) is the strongest single probe in the set: it asks for a concrete incident, which is exactly how you surface real failure points rather than opinions.

**Weakness 1 — it presumes one tracking mechanism.** The wording "how do you keep track" presumes a method exists. For an SME like this, availability is frequently known only from memory, a chat thread, or asking a driver directly. A client may answer "we just know," which reads as a useless answer but is actually a critical finding. The question should invite that answer rather than implicitly discourage it.

**Weakness 2 — three resource types likely tracked in three ways.** Rooms, vehicles, and guides are almost certainly not in one system. Rooms may be a spreadsheet or a booking site; vehicles may be a driver's chat group; guides may be a group chat. The single question flattens all three and will produce a blended answer. You will not know which resource type is the real pain point.

**Weakness 3 — "at any given time" is doing heavy lifting.** The interesting case is not steady state but the moment of change: when a booking arrives and something needs to be reserved. The question asks about a snapshot, not about the transaction that reserves.

**Suggested tightening:**
> "When a guest confirms a booking, how do you and your staff know whether the guide, vehicle, or room is still free — and how is it marked as taken?"
> Probe: "Walk us through the last time two guests were confirmed for the same resource. What happened, and what did you change afterward?"

---

### Q3 — "How do your tour packages handle different types of tourists (solo, joiners, groups)?"

**Strengths.** Open, neutral, and it targets a real segmentation problem. "How do your packages handle" keeps the focus on current practice.

**Weakness 1 — it imports the analyst's categories.** You supplied "solo, joiners, groups." Those may be your words, not the client's. Many Boracay operators segment by *nationality, budget, or booking channel* (walk-in vs. online vs. referral), or by *private vs. shared*, which is not the same as solo/joiner/group. If the client's mental model differs, the answer will be forced into your frame and you will have seeded a false requirement.

**Weakness 2 — "handle" is vague.** It could mean pricing, scheduling, capacity, or service quality. The probe partially rescues this by asking about customization, but the main question alone is under-specified.

**Weakness 3 — capped capacity is not addressed.** If a joiner tour only runs when a minimum number of guests sign up, that is a business rule with real system consequences (hold bookings, cancellation thresholds). Nothing in the set reaches it.

**Suggested tightening:**
> "How do you group or classify the guests who book with you, and how does each type change what you offer?"
> Probe: "Is there a minimum number of guests before a tour pushes through, and what do you do with bookings already taken if that number is not met?"

---

### Q4 — "How do you currently collect information from guests when they book?"

**Strengths.** Clean, sufficiently open, and it targets the input side of the booking transaction. "Currently" keeps it anchored in present reality, which is correct. This is a good data-gathering question.

**Weakness 1 — "information" is unqualified.** You need to know *which fields*: name, contact, number of guests, date, hotel or pickup point, flight details, nationality, age, dietary needs. The probe partly addresses it, but the two together still leave you without a definitive field list.

**Weakness 2 — no channel question in this area.** The most important fact for the SRS is *where* this information arrives: Facebook, WhatsApp, Viber, a booking site, phone call, walk-in. Multi-channel capture is the single largest driver of requirements in a business like this, and it is not asked anywhere in the current set.

**Weakness 3 — no re-entry problem.** A guest who books two services (a transfer and a tour) will likely be asked for the same details twice. That duplication is a classic, highly-quotable problem you are currently not surfacing.

**Suggested tightening:**
> "When a guest books, what details do you ask for, and through which channels do they usually reach you?"
> Probe: "When the same guest books a second service, do you ask for those details again, or do you already have them somewhere?"

---

### Q5 — "How are itinerary changes, cancellations, supplier issues, or other feedback recorded and managed?"

**This is the weakest question in the set.** It has one genuine strength — it is the only question reaching exceptions at all — and three structural flaws.

**Flaw 1 — four distinct topics in one question.** Itinerary changes, cancellations, supplier issues, and feedback are four different processes with four different triggers, owners, and records. Asked as one list, the client will answer the first one or two and let the rest drop. This is the single most likely question to yield a partial answer that you mistakenly treat as complete.

**Flaw 2 — "recorded" and "managed" are being conflated.** These are separate information needs. *Recorded* is a data question (what is written down, where, by whom). *Managed* is a process and rules question (who decides, what is allowed, what the guest is told). Grouping them means you get a vague answer about neither.

**Flaw 3 — "other feedback" is a catch-all.** It signals that the question was assembled rather than chosen, and it invites a generic closing answer about customer service.

**Flaw 4 — cancellations and refunds are the highest-value exception in this business and get one word.** Deposits, refund policy, cut-off windows, and weather-driven cancellations all live here, and none of them can survive being the second item in a four-item list.

**Recommended action: split this into separate questions or keep one and move the rest to a dedicated exceptions interview.**

**Suggested split:**
> "When a guest cancels or asks to change a confirmed booking, what happens — and what are the rules on deposits and refunds?"
> Probe: "Can you give a recent example where a cancellation was handled badly or took a long time to settle?"

---

### Q6 — "What difficulties did you face in the past when a guest was booking?"

**Strengths.** Problems questions are legitimate evidence, and it is open.

**Weakness 1 — past tense and plural, which invites a list of complaints.** "Difficulties... in the past" typically returns a vague set: slow internet, difficult guests, peak season. Vague complaints do not convert into requirements. What converts is a single narrated incident with cause and consequence.

**Weakness 2 — the scope of "booking" is undefined.** They may not know whether you mean the inquiry, the payment, the confirmation, or the tour day. Different members of the team would answer differently, which will make your consolidated notes contradictory.

**Weakness 3 — position in the sequence.** This is a reflective question. It works far better as a **closing** question, after the client has walked through the process and is already thinking about it, than in the middle of the set.

**Suggested tightening (and reposition to last):**
> "Can you tell us about the most recent booking that did not go smoothly? Walk us through it from the guest's first message to how it ended."
> Probe: "What would have had to be different for that not to happen?"

**Note on methodology:** your Master Bank records that the probes were AI-assisted. This critique is a concrete example of why the activity restricts AI to grammar and leading-question checks. Q1 and Q5 are structurally flawed in ways a leading-question check cannot detect — an AI tool will confirm a question is *open* while it is simultaneously *compound*. Open and well-formed are not the same property, and only human review catches the gap.

---

## 2. Cross-cutting patterns across all six

These are more important than any individual fix, because they repeat.

| Pattern | Effect on the SRS |
|---|---|
| **Main questions carry too many jobs** (Q1, Q5). | You will document a blended process that nobody actually performs. |
| **Probes ask "what" where they should ask "walk us through the last time"** (Q3, Q4, Q6). | You get described policy instead of observed practice. Policy and practice differ, and the SRS needs practice. |
| **The analyst's vocabulary is being imported** into the client's process ("solo, joiners, groups", "resources"). | You risk modeling your assumptions rather than their business. |
| **The Process questions are all about booking.** | Actual service delivery, handoffs, and closure are effectively unasked (see section 4). |
| **Only one question reaches exceptions and rules** (Q5), and it does so weakly. | Business rules will be the thinnest part of your SRS unless you add a round. |
| **No money anywhere.** | Payments, deposits, refunds, and pricing are absent from all six questions. |

---

## 3. Self-check against the activity's three tests

| Test | Result |
|---|---|
| **Open** (not yes/no) | **Pass.** All six are open. Q2 and Q4 could be answered with a sentence, but none invite a bare yes/no. |
| **Neutral** (no assumed solution) | **Pass.** No question presupposes software or a feature. Q3 is the mild exception — it presupposes the client's segmentation categories. |
| **Actionable** (helps model process, rules, data, scope) | **Mixed.** Q1, Q2, Q4 are actionable. Q3 is actionable only after rewording. Q5 is actionable only if split. Q6 returns opinions unless tightened to an incident. |

---

## 4. Coverage map against the activity's own focus areas

Your reference document lists these Operations and Process sub-areas. This is where the six questions actually land.

| Sub-area | Covered? | Where |
|---|---|---|
| Operations — Organization | Partial | Q3 touches guest types, but nothing establishes structure or who does what |
| Operations — Staffing / roles | **No** | Not asked anywhere |
| Operations — Suppliers / partners | **No** | Only appears as a clause inside Q5 |
| Operations — Capacity / resources | **Yes** | Q2, the strongest coverage in the set |
| Operations — Demand / volume | **No** | Not asked anywhere |
| Operations — Tools / current systems | **No** | Not asked anywhere |
| Operations — Reporting | **No** | Not asked anywhere |
| Process — Booking / inquiry | **Yes** | Q1, Q4 |
| Process — Payment / deposits | **No** | Not asked anywhere |
| Process — Itinerary building | Partial | Q1, ambiguously |
| Process — Scheduling | Partial | Only via Q1's probe on availability |
| Process — Service delivery (the tour day) | **No** | Not asked anywhere |
| Process — Handoffs | **No** | Not asked anywhere |
| Process — Exceptions / rules | Weak | Q5 only |
| Process — Closure / confirmation | **No** | Not asked anywhere |

**Coverage: roughly 4 of 16 sub-areas well covered, 4 partially, 8 untouched.**

The most serious omissions for an SRS are **payment**, **tools/current systems**, **service delivery**, **handoffs**, and **staffing** — each of which generates hard requirements rather than background color.

---

## 5. Missing question areas, ranked by impact on your SRS

Ranked by how much each gap will hurt in the second half of your project.

**Critical — add these (they create functional requirements):**

1. **Payment and deposits.** How is payment taken (cash, transfer, e-wallet), when is a deposit required, how is a balance tracked, what happens on refunds. Nothing in the current set touches money, and an SRS for a booking business without payment requirements is incomplete on its face.
2. **Guest communication and confirmation.** How a guest learns their booking is confirmed and what to do on the day. Given that inquiries arrive through chat apps, this is likely the biggest source of rework and misunderstanding.
3. **Service day execution.** Who the guests are handed to, what the driver or guide receives, and how completion is confirmed. This is the operational heart of a tours business and is currently unasked.

**High — add these (they constrain and validate the design):**

4. **Current tools and records.** What they use today (chat apps, spreadsheets, notebooks, booking platforms) and where the single source of truth lives, if anywhere. This directly shapes migration and interface requirements.
5. **Staffing and roles.** Who does what, who approves, who covers. Without this, your actors and permissions in the SRS will be guesswork.
6. **Weather and disruption handling.** Monsoon and sea conditions are not edge cases in Boracay, they are routine. This deserves its own question rather than a mention.
7. **Volume and peak patterns.** Booking counts, peak season shape, lead time. Needed for capacity and non-functional requirements.

**Medium — worth one question if time allows:**

8. **Regulatory and compliance obligations.** Environmental fees, boat and guide accreditation, guest manifests, any local government reporting. Often mandatory in Boracay and frequently the source of non-negotiable requirements.
9. **Reports and information needs.** What the owner needs to know to run the business, and what they currently cannot see.
10. **Growth and constraints.** What limits the business from taking more guests, which frames scope realistically.

---

## 6. Recommended action

**Do not discard the set.** Q1, Q2, and Q4 are good and should stay with light tightening. Q3 needs rewording. Q5 needs splitting. Q6 should be repositioned to close the interview.

**The real risk is coverage, not quality.** Six questions cannot cover two areas to SRS depth. For the initial interview this is acceptable — the stated goal is to understand the client, not to specify the system. But plan a **second interview round** focused on the gaps in section 5, and treat items 1–3 there as mandatory, because payment, guest communication, and service-day execution will otherwise be missing from your requirements.

**One structural suggestion:** keep a short "open items" list after the interview mapping each unanswered sub-area from section 4. That list becomes the agenda for interview two and evidence of thoroughness in your documentation.
