> **Actor note, November 14, 2026.** This brief predates the actor decision and still names Staff and Owner separately. The flows in `R5-Steps-For-Aurora.md` are authoritative and use **Customer and Admin**, where Admin covers both the owner and the staff for now. Read this file for the drawing conventions only.

# Figure R-5 Activity Diagram, brief for Ed and Aurora

> **Superseded for the current flow.** This brief was written before the SRS was finalized. The reviewed R-5 blueprint is `R5-Steps-For-Aurora.md`. It covers five functions and ten canvases, adds Manage Payments, and corrects the bar rule. Use this file for the narrative format, the symbol definitions, and the practical drawing steps, not for the diagram count.

**Assignment:** Figure R-5, Activity diagram.
**Pair:** Ed and Aurora.
**Where it goes:** the SRS document, in the requirements modelling section.

> **One thing to confirm first.** The R-numbering is not in any file in this folder, so the exact slot of R-5 is your group's document outline, not something I can verify. Everything below assumes R-5 is the **activity diagram figure**, which is what you were told. Ask your PM for the SRS outline so you know what R-1, R-2, and R-4 are.

---

## 1. What your deliverable actually is

You are not writing a section of prose. You are producing **one or more diagrams plus the short narrative under each one**.

| You produce | Where it goes |
|---|---|
| The activity diagram image, drawn in draw.io | Inserted at Figure R-5 |
| A figure caption | Under the image |
| A short narrative, 1 to 3 paragraphs per diagram | Below the caption |

The professor asked for the narrative explicitly, for the SDD: *"Diagrams must include brief narratives to support it."* The same expectation applies here. A diagram dropped in with no explanation loses marks.

---

## 2. What an activity diagram has to show

An activity diagram is a **flowchart of a process**. It answers "what happens, in what order, and what happens when something goes wrong". The lesson lists the required elements.

| Element | Symbol | What it is |
|---|---|---|
| **Initial state** | Filled black circle | Where the flow starts |
| **Action or activity** | Rounded rectangle | A step someone takes |
| **Decision** | Diamond | A branch based on a condition |
| **Guard** | Label on the arrow, for example `[yes]`, `[no]`, `[sufficient slots]` | Which path each outcome takes |
| **Fork and join** | Thick horizontal bar | Steps that run in parallel, then wait for each other |
| **Final state** | Filled circle with a ring | Where the flow ends |
| **Swimlane** | Vertical band with an actor name | Who is responsible for each step |

**The minimum standard.** Every diagram needs an initial state, a final state, at least one decision with guarded branches, and named actors if more than one party is involved.

---

## 3. What you should draw for this project

**The course rule changes the answer.** From the PM's weekly notes, **one activity diagram per function**, not one for the whole system. The SRS has **five main functions including Login**. The current plan draws **ten canvases**, because four functions have a customer side and a staff side, and Manage Booking has one more for the batch and advisory flow.

**The current flow is in `R5-Steps-For-Aurora.md`.** That file is the authoritative list of what to draw, with the pre and post conditions, the Mermaid source, and the requirement trace for every canvas. The table below is the function-level summary.

| # | Function | Canvases | Actor |
|---|---|---|---|
| 1 | Login | R-5.1 | Customer, Admin |
| 2 | Manage Services | R-5.2a Customer, R-5.2b Admin | Customer, Admin |
| 3 | Manage Booking | R-5.3a Customer, R-5.3b Admin, R-5.3c Batch and Advisory | Customer, Admin |
| 4 | Manage Inquiries | R-5.4a Customer, R-5.4b Admin | Customer, Admin |
| 5 | Manage Payments | R-5.5a Customer, R-5.5b Admin | Customer, Admin |

**Two canvases exist, eight are new.** Login and Booking Customer Side exist and need the additions listed in `R5-Steps-For-Aurora.md` section 11.

### The two flows that must appear inside Manage Booking

The strongest experiment in the whole Validation Board supports the cancellation flow. Do not leave it out because it is complex. The current plan gives it one canvas, **R-5.3c**, together with the batch schedule update.

- **Mass cancellation and Coast Guard advisory.** Advisory received, staff open the advisory section, select the affected service and date range, system lists affected bookings, staff choose reschedule, refund, or cancel, apply in bulk, email all affected guests
- **Incomplete booking follow-up.** Booking saved, decision "required fields complete", if no then mark incomplete and list on the incomplete tab sorted by days waiting, staff follow up, complete the record

The incomplete follow-up is a decision branch in **R-5.3b**. The batch and advisory flows are the separate canvas that the earlier draft allowed for a flow too large to read inside the parent.

### The two UML restrictions that catch people out

**1. No intersections.** In a plain flowchart two arrows can meet at one point. **In UML they cannot.** Where two flows converge, use a fork bar and a join bar.

```text
   WRONG                          RIGHT
   ----+----                     -----+-----
       |                              |
       v                          [ fork bar ]
   +-------+                           |
   | next  |                     +-----+-----+
   +-------+                     |           |
                                 v           v
                              +-----+    +-----+
                              |  A  |    |  B  |
                              +-----+    +-----+
                                 |           |
                              +--+-----------+
                              [ join bar ]
```

**2. The start and end come from the conditions.** The initial circle is the **precondition**. The final circle is the **postcondition**. Not a guess about where the flow seems to begin.

**The existing Login diagram does this correctly.** Read it as your reference:

> Precondition, must be in the login page, must have an existing account. Postcondition, can access user dashboard.

### Already drawn, reuse these

| Diagram | File | Covers |
|---|---|---|
| Manage Booking, customer side | `../02-Diagrams/SRS/svg/Activitydiagram_Grp4 - 3ITE-Booking.drawio.png` | Create request, details, choose activity, choose timeslot, capacity decision, add to itinerary, repeat, review, submit, fork to email and staff records |
| Login and password recovery | `../02-Diagrams/SRS/svg/Activitydiagram_Grp4 - 3ITE-Login.drawio.png` | Login, invalid credentials, recover password, OTP, new password |
| Manage Booking, swimlane | `../04-SDD/SDD1 Grp4 - 3ITE-Swimlane Diagram.drawio.png` | Customer, System, API, and Admin lanes, approve or reject. Admin is correct for now. **This is an SDD diagram, not R-5**, but it is the source for your staff-side flow |

## 4. What the narrative must say

The narrative is not a restatement of the diagram. It explains **why the flow is shaped that way**, and where the requirement behind it came from.

Use this shape for each diagram, three short paragraphs:

**Paragraph 1, what the process is and who is in it.**
> "This diagram models how a booking moves from a customer request to a confirmed reservation. Three parties are involved: the customer, the system, and staff."

**Paragraph 2, the decisions and their meaning.**
> "The flow has two decision points. The first checks whether all required guest details are present. This exists because six of six survey respondents named incomplete details as the reason they have to message the customer back. The second checks whether the provider has confirmed capacity, because the client stated that provider schedules change and availability must be confirmed each time."

**Paragraph 3, the requirement it satisfies.**
> "This diagram satisfies FR-BK-05, FR-BK-07, and FR-UP-09, and models use case UC-04."

**Why this matters.** The third paragraph is what connects the diagram to the Validation Board. Without it, the diagram is decoration. With it, the diagram is evidence. Every narrative should name at least one FR identifier from `SRS.md`.

---

## 5. Practical steps

1. **Get the SRS outline from your PM.** Confirm what R-1 through R-5 actually are, so your figure goes in the right slot.
2. **Open the two existing diagrams in draw.io.** Do not start from a blank canvas. One already has the right style, dark background and rounded boxes.
3. **Draw R-5.3b and R-5.3c first.** They carry the two strongest findings and they establish the visual style.
4. **Draw the Payments pair next.** R-5.5a and R-5.5b are short and they close a whole main function.
5. **Draw the Services and Inquiries canvases last.** They are simpler and shorter.
6. **Write the narrative for each one as you finish it**, not at the end. You will have the reasoning fresh.
7. **Export each as PNG at a readable size.** Do not screenshot at low resolution. The text has to be legible when printed.
8. **Keep the `.drawio` source next to the PNG** in `02-Diagrams/` or `04-SDD/`, so the diagram can be edited later.

---

## 6. Naming

Use this pattern so nothing gets confused with the SDD diagrams. Name each file after its canvas ID.

```
R5-3b-Booking-Admin.drawio
R5-3b-Booking-Admin.png
```

The ten IDs are R5-1, R5-2a, R5-2b, R5-3a, R5-3b, R5-3c, R5-4a, R5-4b, R5-5a, and R5-5b. Each one gets a `.drawio` source and a `.png` export.

Save them in `02-Diagrams/`. The professor's numbering in the SRS document points to them, so the file names should match the figure number.

---

## 7. Checklist before you hand it in

- [ ] Confirmed with the PM what Figure R-5 is, and which figures R-1 to R-4 are
- [ ] Every diagram has an initial state and a final state
- [ ] Every decision has a guard on every outgoing arrow, for example `[yes]` and `[no]`
- [ ] No lanes or grouping boxes. The narrative names the actor for each action
- [ ] Alternative choices use a diamond, not a bar
- [ ] Forks and joins are used where steps genuinely run in parallel, not just for decoration
- [ ] Every diagram has a caption
- [ ] Every diagram has a narrative that names at least one FR identifier
- [ ] Text is legible at print size
- [ ] The `.drawio` source is saved beside the PNG
- [ ] The diagrams agree with the existing Booking and Login diagrams, same symbols, same style
- [ ] No real business name appears in any label. Use Client A

---

## 8. What to ask your team

| Question | Who |
|---|---|
| What are R-1, R-2, and R-4, and which section does R-5 sit in? | PM |
| Who owns the use case diagram at R-3, and will the actor names match mine? | Nae and Rick |
| Do the side labels use the SRS actor names, Customer and Admin? | PM |
| Which diagrams already exist that I should reuse rather than redraw? | Aurora, then the team |
| Is the SRS a Google Doc or Markdown, and how do I insert the figures? | PM |
