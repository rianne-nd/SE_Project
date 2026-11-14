# Initial Interview Guide
## SE1 Group 4 | Client A (Boracay travel and tours) | Areas: Operations and Process

**How to use this document.** Section 2 is your ask list. Read the main question exactly as written, then use the probe when the first answer is thin. Section 3 is a bank of thirty extra questions you can pull from if a topic needs more depth. Section 4 lists the five highest value additions. Section 5 is the test to apply before asking anything off script. Section 6 explains what this set still misses.

---

## 1. Before you start

**Opening script (30 seconds).**
> "Thank you for making time for us. We are Group 4 from Software Engineering 1. We are studying how your business works today, not selling anything. We will ask about your operations and your booking process, so we can understand what you do step by step. There are no wrong answers. If we ask something unclear, please tell us and we will rephrase it. Is it alright if we take notes?"

**Ground rules for everyone asking:**
- Ask the main question once, then stop talking. Silence gets you more than a follow-up.
- Never propose a system, a feature, or an app during the interview. If they ask "should we have an app for that," answer "that is exactly what we are here to find out, but first tell us how you handle it now."
- When an answer is general, ask for the most recent example.
- Write down their exact words for tools and documents. "The notebook" or "our GCash" are findings, not small talk.
- Note where two answers disagree. Different staff describing the same process differently is one of the best findings you can bring to the SRS.

**Timing.** Aim for 45 to 60 minutes. Spend roughly 20 minutes on Process, 15 on Operations, and keep 10 minutes for the closing question plus anything you need to follow up.

---

## 2. The questions, in order, with what to expect

### OPENING (warm up, 2 minutes)

> "Can you give us a broad view of your whole team, and what does each group of people do, like drivers and guides?"

**Why here.** It is the easiest question to answer and it gets them talking. It also gives you the actors for your SRS, which the rest of your set does not cover.

**Expected answer.** A list of groups. Something like "we have our drivers, our guides, and then the office handles bookings."

**Watch for.** Whether they mention office staff or owners at all. Most will jump straight to drivers and guides.

**Follow-up if they only name drivers and guides:**
> "Aside from those groups, who else is involved in a booking or a tour?"

---

### PROCESS 1 (4 minutes)

**Main:** "What physical or digital documents, such as vouchers, guest manifests, daily schedules, or receipts, are created during a booking, and how do they move between team members?"

**Probe:** "How do tour coordinators or boat and van operators access these documents on the day of the tour, and what problems arise if guest details on these forms change at the last minute?"

**Expected answer.** For a business this size, expect a mix. A notebook or a spreadsheet for bookings, screenshots sent through Messenger or Viber, receipts given in person, and a printed or messaged list for the driver. Expect them to say documents "just get sent" rather than following a formal route.

**Watch for.**
- Whether any document is printed at all.
- Whether the driver or boat operator gets a written list or just a chat message.
- What happens when a guest count changes after the list was sent.

**High value if they say it.** "If a guest changes, we have to message everyone again." That is a handoff failure and it belongs in your SRS.

**Additional questions if the answer is thin:**
- "When a booking changes after you have already sent the details out, how does everyone who received the old version find out?"
- "Has a driver ever arrived for the wrong pickup or the wrong guest count, and what had gone wrong on your side?"
- "Who is responsible for keeping those documents current, and what happens if that person is busy?"

**A note on why the change question matters.** If a guest count changes and the driver still has the old list, you have discovered that changes do not reach the people already holding the information. That is a system requirement, since a booking system exists partly to push updates to everyone at once. The driver arriving at the wrong pickup is not the point. The breakdown that caused it is.

---

### PROCESS 2 (4 minutes)

**Main:** "Once a booking is confirmed, how does the guest find out what to do, when and where to go on the day of the tour?"

**Probe:** "What do guests most often ask again or get wrong, and what do you do about that?"

**Expected answer.** They send the details through chat, sometimes with a screenshot or a copy pasted message. Expect them to say guests usually ask the same few things, such as what time to be at the lobby or whether the pickup is at the hotel or the jetty port.

**Watch for.**
- Whether the confirmation is a standard message or typed fresh every time. Typed fresh means inconsistent information and more errors.
- Whether anything is sent automatically or everything is manual.
- What the guest is told when the booking changes.

**High value if they say it.** "We always get asked what time the pickup is, even though we already told them." That is a communication requirement, and it may be the strongest single finding you take home.

**Additional questions if the answer is thin:**
- "Is that message the same for every guest, or do you type it out fresh each booking?"
- "Do guests ever arrive with the wrong time or the wrong meeting point, and when that happens, what usually went wrong on your side?"
- "Who sends that confirmation, and what happens if that person is busy when a booking comes in?"

**A note on why the templating question matters.** If they type the confirmation fresh every booking, the information varies between guests, staff time is spent rewriting the same message, and mistakes in times and meeting points become inevitable. That answer tells you directly whether you need reusable booking messages, so it leads to an actual screen in your system.

---

### PROCESS 3 (4 minutes)

**Main:** "If a client has cancelled their booking, what rules determine whether they are eligible for a full refund?"

**Probe:** "What alternatives or remedies do you offer if they don't get a full refund?"

**Expected answer.** Expect a rule based on how far in advance they cancelled and whether the supplier already charged them. A common answer is a full refund if cancelled well ahead, and no refund or partial refund if close to the date. They may mention that weather cancellations are treated differently.

**Watch for.**
- Whether the rule is actually written anywhere or only in the owner's head.
- Whether the supplier's own policy flows through to the guest.
- How long a refund takes to process, and through which channel.

**High value if they say it.** "It depends on the boat operator." That means the client's refund rule is inherited from a partner, which is a dependency worth documenting.

**Note on sensitivity.** Money questions can feel intrusive. If they get guarded, move to the probe and ask about the guest's experience rather than the amounts.

**Additional questions if the answer is thin:**
- "Does the rule change depending on how much they already paid?"
- "Who decides when a refund is granted outside the usual rule?"
- "How do you record that a refund was given?"

---

### OPERATIONS 1 (4 minutes)

**Main:** "How do you keep track of resources and services (guides, rooms, vehicles) that are available at any given time?"

**Probe:** "Was there a time when a resource or service was double-booked, or confirmed to two guests at once? Can you walk us through what happened and how it was resolved?"

**Expected answer.** Expect that availability lives in one or two people's heads, plus a notebook or spreadsheet. They may say they "just know" who is free. Rooms may be tracked separately from vehicles and guides.

**Watch for.**
- Whether there is one source of truth or three separate ones.
- What happens when the person who "just knows" is not around.
- How a slot gets marked as taken.

**High value if they say it.** "I am the one who remembers." That is a single point of failure and a strong argument for your system.

**Additional questions if the answer is thin:**
- "If you are away for a day, how does someone else know what is free?"
- "How quickly does a slot become available again after a cancellation?"
- "Have you ever had to turn a guest away because you could not confirm availability in time?"

---

### OPERATIONS 2 (4 minutes)

**Main:** "How do you make sure everything for a client's trip, like tours and activities, is properly arranged before they travel?"

**Probe:** "What do you usually do if you notice that one part of the trip has a scheduling conflict or a problem before the client leaves?"

**Expected answer.** Expect an informal check, often the night before or the morning of. They may message the operators to confirm, then check the booking list.

**Watch for.**
- Whether this check is a fixed routine or happens only when someone remembers.
- Who performs it.
- Whether a problem found here gets written down anywhere.

**High value if they say it.** "Sometimes we only find out the day itself." That means the current check fails, which is a problem your SRS can address.

**Additional questions if the answer is thin:**
- "How often does a problem only surface on the day of the tour?"
- "Who is responsible for that check, and what happens if that person is busy?"
- "Have you ever had to cancel or move a tour after the guest had already arrived?"

---

### OPERATIONS 3 (4 minutes)

**Main:** "What is your policy on deposits or down payments before confirming a booking?"

**Probe:** "What payment channels do you accept (cash, GCash, bank transfer, card), and how do you manage these records?"

**Expected answer.** Expect a partial deposit, often a percentage or a fixed amount per person, with the balance on arrival. Expect GCash and cash, sometimes a bank transfer. Records are likely screenshots kept in the chat thread.

**Watch for.**
- Whether the deposit is a fixed rule or decided case by case.
- Whether unpaid balances get followed up, and how.
- How a payment is matched to the correct booking.

**High value if they say it.** "We check the screenshots when they arrive." That means payment confirmation is manual and tied to a chat thread.

**Additional questions if the answer is thin:**
- "How do you know a deposit has been paid before you confirm the slot?"
- "What happens if a guest pays but does not send proof?"
- "Who handles the unpaid balances, and how do they track who still owes?"

---

### CLOSING (5 minutes, reflective)

**Main:** "What difficulties did you face in the past when a guest was booking?"

**Probe:** "How was this difficulty handled or resolved?"

**Expected answer.** This is where they open up. Expect peak season chaos, guests messaging at all hours, double entries, missed messages, and last minute changes. They may also mention guests who do not show up.

**Watch for.** This is your best chance to hear the real pain points, so let them talk and do not interrupt.

**If the answer is general, tighten it:**
> "Can you tell us about the most recent booking that did not go smoothly, and walk us through it?"

**Additional questions if the answer is thin:**
- "What would have had to be different for that not to happen?"
- "How often does that happen in a busy month?"
- "What did you change afterward, if anything?"

---

## 3. Additional questions to broaden your coverage

The rule for using any of these: **before you ask it, ask yourself what changes in what we build if they answer it.** If the answer would not change anything you design, it is a curiosity, not a requirement, and you should skip it. That test is why the weaker follow-ups from earlier drafts were removed.

Three of these are already part of your asked set, so they are marked as a reminder rather than a new ask.

### A. Team, authority, and decisions (your biggest gap)

1. "Who is on your team, and what does each group of people handle?" *(already your opener)*
2. "When something is outside the normal booking, such as a reschedule or a refund, how is that decided?" *(already in your set)*
3. "Who can say yes to a guest when it means changing the price or the schedule?"
4. "When the person who usually decides is not around, what do staff do?" *(already in your set)*
5. "Who trained the staff on how bookings are handled, and is the process written down anywhere?"

### B. Where bookings come from and how they are handled

6. "Where do bookings usually come from, for example Messenger, referrals, walk ins, or a booking site?"
7. "Which of those channels causes the most work to sort out?"
8. "What does a guest usually send you first, and what are you still missing at that point?"
9. "How many messages does it usually take before a booking is confirmed?"
10. "What do you do with an inquiry that never turns into a booking?"

### C. Records, changes, and information flow

11. "What do you use today to keep track of bookings, guests, and payments?"
12. "When a booking changes after you have already sent the details out, how does everyone who received the old version find out?"
13. "Do guests ever arrive with the wrong time or meeting point, and what usually went wrong on your side?"
14. "If you had to look up what a guest booked three months ago, where would you find it and how long would it take?"
15. "Is there any information you write down in more than one place?"

### D. Peak, volume, and capacity

16. "What does a busy month look like compared to a slow one, roughly how many bookings?"
17. "How far ahead do guests usually book?"
18. "What breaks first when you are at your busiest?"
19. "How many guests can you handle in a day before you have to start turning people away?"
20. "What is the biggest limitation on taking on more guests?"

### E. Money

21. "How do you know a deposit has been paid before you confirm a slot?"
22. "Who handles guests who still owe a balance, and how do they track it?"
23. "How do you record that a payment was received, and where does that record live?"
24. "What happens when a guest disputes a charge?"

### F. After the tour

25. "How do you know a tour was completed and matched what the guest booked?"
26. "What happens after the tour ends, and is there any follow up with the guest?"
27. "How do you find out a guest was unhappy, and what happens next?"
28. "Do guests usually come back and book again, and how would you know?"

### G. Change and the future

29. "What is changing most in the business right now?"
30. "If your bookings doubled next season, what would you need to change first?"

### Generic follow-ups, for any answer that stays vague

**For any answer that stays general:**
- "Can you give us a recent example?"
- "Walk us through the last time that happened."
- "Who was involved in that?"

**For process answers:**
- "What happens next after that step?"
- "Who takes over at that point?"
- "Is there any step that happens only sometimes?"

**For rules and decisions:**
- "Who decides that?"
- "Are there exceptions to that rule?"
- "Has anyone ever asked for an exception, and what did you do?"

**For problems:**
- "How often does that happen in a month?"
- "What does it cost you when it happens?"
- "What do you do to prevent it?"

---

## 4. My top five additions

If you get extra time beyond your six main questions, ask these five. They give the most coverage for the least time, and between them they close most of the gaps in your current set.

1. **"Where do bookings usually come from, and which channel causes the most work?"**
   Gives you your booking channels, which drive most of your interface requirements.
2. **"When a booking changes after you have sent the details out, how does everyone with the old version find out?"**
   Gives you your change propagation rule, which is a core feature of the system.
3. **"What do you use today to keep track of bookings, guests, and payments?"**
   Gives you your current tools, so you know what your system replaces or works alongside.
4. **"Who can say yes when it means changing the price or the schedule?"**
   Gives you your approval authority, which you currently have no data on at all.
5. **"What breaks first when you are at your busiest?"**
   Gives you your capacity limit and your priority problems.

---

## 5. The scope test for any question

This is the filter to apply to any question, including ones you improvise during the interview.

**Ask yourself: if the client answers this, what changes in what we build?**

- If the answer changes a screen, a rule, a record, or a permission, ask it.
- If the answer is only interesting context, note it and move on.

**Example.** This is why the emergency procedures question was dropped from your twelve. Emergency response is a human procedure, and you are not building an emergency coordination system, so the answer generates nothing you can build. It scored well on paper, but scoring well is not the same as being useful for a requirements interview.

**The exception worth keeping.** There is a version of that topic that does matter, and it is not about emergencies themselves:

> "When a tour gets cancelled at the last minute because of weather or a problem with the operator, how do you inform everyone booked on it, and who decides what happens to their payment?"

That question is about notification and refund rules, not emergency response, and those are things your system does need to support. If you want one disruption question, use this one instead.

---

## 6. What this set still leaves out

Be aware of these gaps during the interview. If time opens up, ask them. If not, they become your agenda for a second interview.

| Gap | Why it matters for your SRS | Ask if you can |
|---|---|---|
| **Who works there and who decides** | You have no actors or permissions. Without this, your use cases have unnamed users. | The opening warm up question partly covers who works there. Add "Who decides when something is outside the normal booking?" if a moment allows. |
| **Weather and disruption** | Monsoon and sea conditions are routine in Boracay, not edge cases. These drive cancellations and refunds. | "What happens to a tour when the weather turns bad, and who decides to cancel it?" |
| **Current tools and records** | You need to know what they use today, so you know what your system replaces or integrates with. | "What do you use today to keep bookings and guest details organized?" The document question may partly answer this. |
| **Regulatory requirements** | Environmental fees, boat and guide accreditation, and guest manifests are often mandatory and generate hard requirements. | "Are there permits, fees, or government requirements you handle for each tour or guest?" |
| **Reporting and monitoring** | You know they sell. You do not know what the owner needs to see to run the business. | "How do you know how the business is doing each month?" |
| **Booking channels** | Which channels bookings arrive through drives most of your interface requirements. | "Where do bookings usually come from, for example Messenger, referrals, walk ins?" |
| **Volume and peak numbers** | Needed for capacity planning and non functional requirements. | "Roughly how many bookings do you handle in a busy month compared to a slow one?" |

**If you can only add three, ask about staffing and decisions, weather disruption, and booking channels.** Those three unlock the most requirements.

---

## 7. What to do after the interview

1. **Consolidate within 24 hours** while memories are fresh. Merge each person's notes and note where two interviewers recorded different answers.
2. **Log every unanswered item** from section 6 as an open item. That list shows thoroughness in your documentation.
3. **Score the questions** in the workbook using the four criteria, then compare scores as a group.
4. **Keep the client as Client A** in everything you submit.
5. **Update the Master Bank Author column** with who actually wrote each probe, since several probes were written by a member other than the main question author.

**One last reminder.** Your activity only allows AI for grammar checking and for checking whether a question is leading or open ended. Everything you say in the interview and every question you improvise should be your own.
