# Experiment 3 — Intake Format Test

**Assigned to:** Edrianne John T. Puno
**Assumption tested:** A6.1 — Customers prefer self-service navigation to discover service information independently, rather than booking through chat. *(See the warning below. This experiment no longer tests preference.)*
**Customer:** Customer (Yellow)
**Problem:** P6 (revised) — The page offers two booking buttons that insert plain text, so guests type their details and staff must still ask for them.

---

## The observation that started this

A real interaction with the business page, captured as evidence:

| Time | What happened |
|---|---|
| 9:49 AM | The guest taps the "Island hopping with buffet lunch" button. It inserts: *"Island hopping with buffet lunch: Input the Date? ___ How many pax? ___"* |
| 10:28 AM | A staff member replies: *"Kindly input date and pax."* |

### Verified findings about the buttons

Only **two** buttons exist on the page:

- **Roundtrip Caticlan Airport Transfer:** *"Date of Flight? ___ How many pax? ___"*
- **Island hopping with buffet lunch:** *"Input the Date? ___ How many pax? ___"*

Both behave the same way. **They are message templates, not forms.**

- There is **no input field**. The button inserts plain text into the chat box.
- The guest must **type** the date and pax count manually.
- The page does **not** reply automatically. A human replies.
- The completed message arrives as **free text**, not as structured fields, so staff must read it and re-key it.

**What this means.** The buttons look like a structured entry point and behave like a prefilled message. The guest sets an expectation of submission, then still types everything, then waits for a human. In the captured case the guest sent both values, and staff still could not act on them, replying 39 minutes later for the same two things.

**Every other service has no button at all.** Water sports, land tours, and hotel bookings receive inquiries with no structure whatsoever.

---

## What this changes about the assumption

**A6.1 cannot be tested by this experiment as originally written.**

A6.1 says customers *prefer* self-service navigation over chat. If no self-service exists, guests have no choice to express a preference about. A preference cannot be measured between two options when only one exists.

**So this experiment tests the problem, not the preference.** That aligns with the board's own instruction: define the solution only after validating a problem worth solving.

| | Original intent | Revised |
|---|---|---|
| Question asked | Do guests prefer self-service? | Does the current intake format cost time and cause re-work? |
| What is measured | Stated preference | Clarification requests and re-keying |
| Assumption status | A6.1 cannot be validated this way | The intake format produces incomplete and repeated information |
| Evidence type | Opinion | Observable counts from real threads |

**Tell your group about this shift.** The experiment has moved from the Customer column toward an Operations finding. A6.1 may be better tested later by prototyping a real form and giving guests a genuine choice.

---

## Success Criterion

**If more than half of sampled inquiries require staff to ask for clarification of the date or the pax count, and staff re-key those details into the board or system, the current intake format is inefficient.**

This measures what actually happens in real conversations, with no reliance on anyone's opinion.

### Why the criterion changed

| Draft | Issue | Fix |
|---|---|---|
| "3/5 agree that using the app is more convenient than talking to agents" | Measured stated preference and named a solution that does not exist | Replaced with an observable count |
| "3/5 tried to find the information themselves before messaging" | Assumed guests start from a blank chat, but buttons already exist | Superseded by the button findings |
| Current version | Measures the intake failure directly, in clarifications and re-keying | — |

### Honest limitations to state in the write-up

1. **A preference cannot be validated when only one option exists.** Guests cannot express a preference for a self-service option that does not exist. This is a real limitation, not a failure.
2. **The audit is read-only observation.** It shows the current format costs time. It does not prove that a different design would fix it.
3. **The sample may not be representative** if threads are selected by the owner.

---

## Part A — The button test (free, mostly done)

Both buttons have now been checked. Confirm no others exist, and record the result.

| Service | Button exists? | Inserts fields? | Guest must type? | Automatic reply? | Time to human reply |
|---|---|---|---|---|---|
| Island hopping with buffet lunch | Yes | No, text only | Yes | No | 39 minutes |
| Roundtrip Caticlan Airport Transfer | Yes | No, text only | Yes | No | To confirm |
| Water sports, any | No | — | — | — | — |
| Land tour | No | — | — | — | — |
| Hotel booking | No | — | — | — | — |

**Conclusion to state:** two of the services offered have a button, and neither button captures input. Every other service receives inquiries with no structure at all.

---

## Part B — The message audit

Ask the owner for access to a sample of recent inquiry threads, or ask him to run the counts.

**Sample:** 20 recent inquiries.

**Measure four things for each:**

1. Did the guest use a button?
2. Did the message include the date and the pax count clearly?
3. Did staff have to ask for clarification of either value?
4. Did staff write the details onto the board afterward?

| # | Used a button? | Date and pax complete? | Staff asked for clarification? | Re-keyed to board? |
|---|---|---|---|---|
| 1 | | | | |
| 2 | | | | |
| 3 | | | | |
| 4 | | | | |
| 5 | | | | |

**Tally**

- Inquiries needing clarification: ___ of 20
- Inquiries where staff re-keyed details: ___ of 20

**Decision**

- If more than 10 of 20 needed clarification → **the intake format is inefficient** → PERSEVERE on the problem
- If inquiries arrive complete and clear → **PIVOT**, the intake is not the bottleneck

---

## Part C — Optional customer questions

Include these only if you want to record how guests perceived the buttons. They are secondary now, because the primary finding is operational.

### Section 1 — Screening

**Q1. Have you booked a tour, activity, transfer, or hotel through this business before?**
- Yes
- No, but I have inquired
- No, not yet *(form ends here with a thank you)*

### Section 2 — The button

**Q2. The last time you inquired, did you tap the booking button or menu option on the page?**
- Yes
- No
- I did not notice one

**Q3. When you tapped it, what did you expect to happen?**
*Short text answer. This tests the expectation the button sets.*

**Q4. What actually happened next?**
- My details went through automatically
- I had to type my details myself
- Someone replied and asked me for the details again
- I was not sure what to do
- Other

### Section 3 — Friction

**Q5. After that, how many more messages did you need to finish your booking?**
- None, it was settled in one exchange
- One or two more
- Several more
- I gave up

**Q6. What is the most annoying part of booking through the page?**
*Long text answer. This is where unexpected findings come from. Do not offer suggested answers.*

---

## What this experiment cannot prove

1. **It cannot validate a preference.** No self-service exists for guests to compare against.
2. **It cannot prove causation.** The free-text format may be one of several causes of delay.
3. **It cannot prove demand.** It shows the current format costs time, not that guests want something different.
4. **The sample is not random** if the owner selects the threads.

---

## Recording sheet for verbal interviews

| # | Tapped a button? | What did they expect? | Details needed clarification? | Most annoying part, in their words |
|---|---|---|---|---|
| 1 | | | | |
| 2 | | | | |
| 3 | | | | |
| 4 | | | | |
| 5 | | | | |

---

## Board cells for Experiment 3

| Row | Content |
|---|---|
| **Customer** | Customer |
| **Problem** | P6 — the page offers two booking buttons that insert plain text, so guests type their details and staff must still ask for them |
| **Solution** | *(leave blank)* |
| **Riskiest Assumption** | A6.1 — customers prefer self-service navigation to discover service information independently, rather than booking through chat |
| **Success Criterion** | AUDIT: more than half of sampled inquiries require staff to ask for clarification of date or pax, and staff re-key the details afterward |
| **Result & Decision** | *(to be completed in the teacher meeting)* |
| **Learning** | *(to be completed in the teacher meeting)* |

**Note for the group.** A6.1 is still listed here, but this experiment no longer tests preference. Decide as a group whether to keep A6.1 attached or replace it with an assumption about the intake format producing incomplete data. Leaving an assumption that the experiment does not test is the same reference error already fixed in the other columns.

---

## Reminder on wording

Do not use these words in any question: **easy, convenient, faster, better, prefer**.

Each one hands the respondent your expected answer.

---

## Note on P6

The original wording was *"I find it challenging to navigate the platform and locate complete information about the services."* That assumed a platform existed.

The verified finding is narrower and better. Two buttons exist, they insert text rather than capturing input, and the details arrive as free text that staff must interpret and re-key. P6 is now phrased from that observed reality.
