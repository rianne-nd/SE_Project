# Blueprint for the SRS diagrams, use case and activity

> **The reviewed R-5 blueprint is `../03-SRS/R5-Steps-For-Aurora.md`.** It is authoritative for the activity flows, the canvas count, the pre and post conditions, and the requirement traces. This file keeps the use case diagram and the drawing convention. It does not restate the activity steps, because the earlier version of this file did that for four functions and no Manage Payments, and those steps are now out of date.

**What this file is.** The use case diagram for Figure R-3, the drawing convention taken from the team's existing files, and the map of the ten activity canvases. The Mermaid renders in Obsidian. The submission still has to be redrawn in draw.io.

---

## 1. Who makes what

| Diagram | Owner | Type |
|---|---|---|
| **Figure R-3, use case diagram** | Nae and Rick | SRS |
| **Figure R-5, activity diagrams** | Ed and Aurora | SRS |
| Detailed use case | Not stated in what we have | SDD |
| Swimlane | Not confirmed. The class notes say the SDD diagrams are SA and Devs, which includes Ed | SDD |

The class rule is **one activity diagram per function**. The SRS defines **five** main functions, so there are five functions to cover. The team draws them as **ten canvases**, because four functions have a customer side and a staff side, and Manage Booking has one more for the batch and advisory flow. The canvas map is in section 5.

---

## 2. The five main functions

Everything below follows SRS section 5.1.

| # | Function | Verb first | Actors |
|---|---|---|---|
| 1 | **Login** | Yes | Customer, Admin |
| 2 | **Manage Services** | Yes | Customer, Admin |
| 3 | **Manage Booking** | Yes | Customer, Admin |
| 4 | **Manage Inquiries** | Yes | Customer, Admin |
| 5 | **Manage Payments** | Yes | Customer, Admin |

**Payments is a main function.** The earlier draft treated it as an optional subfunction of Manage Booking. The SRS keeps it separate because the client collects cash and logs it by hand, and because FR-PY-01 to FR-PY-05 need a home. Five is the maximum the class rule allows.

---

## 3. Figure R-3, use case diagram

**Owner:** Nae and Rick. Provided here so Ed and Aurora can check that the activity canvases agree with it.

**Rules to respect.** One diagram. Maximum 5 main functions including Login. Minimum 3. No subfunctions. Functions start with a verb. Actor to use case with an association line.

```mermaid
flowchart LR
    C([Customer]) --- UC1([Login])
    C --- UC2([Manage Services])
    C --- UC3([Manage Booking])
    C --- UC4([Manage Inquiries])
    C --- UC5([Manage Payments])

    A([Admin]) --- UC1
    A --- UC2
    A --- UC3
    A --- UC4
    A --- UC5
```

**Specification**

| Element | Detail |
|---|---|
| Actors | **Customer and Admin.** Two actors. Admin covers both the owner and the staff for now |
| Main functions | Five, which is the maximum |
| Login | Reached by both actors |
| Manage Services | Admin adds, edits, removes, sets capacity, and looks up a slot. Customer views the catalog |
| Manage Booking | Customer creates a request. Admin reviews, confirms, updates, and handles batch changes |
| Manage Inquiries | Customer asks and rates. Admin answers and can convert an inquiry into a booking |
| Manage Payments | Customer uploads proof of payment. Admin verifies or rejects it |
| Relationships between use cases | **None on this diagram.** Include and extend belong in the SDD |
| Subfunctions | **None on this diagram.** Add Service and View Service belong in the detailed use case |

**Common mistake.** Do not draw Add Service, Edit Service, and View Service as separate bubbles. That would put ten or more use cases on a diagram limited to five main functions.

---

## 4. The drawing convention, taken from the team's actual files

Read from `Activitydiagram_Grp4 - 3ITE-Login.drawio.png` and `Activitydiagram_Grp4 - 3ITE-Booking.drawio.png`.

| Element | How the team does it |
|---|---|
| **Grouping** | **None.** No lanes, no subgraphs, no grouping boxes. One flow, top to bottom |
| **Title** | At the top of the canvas, naming the function and the side, for example **Manage Booking \| Customer Side** |
| **Precondition** | **Plain text above the start circle** |
| **Postcondition** | **Plain text beside or below the end circle** |
| **Start** | Filled black circle |
| **End** | Black circle with a ring inside |
| **Actions** | Rounded rectangles, each starting with a verb |
| **Decisions** | Diamonds, with a guard on every outgoing arrow, for example `yes` and `no` |
| **Alternative choices** | **Diamond with one guard per choice.** Not a bar |
| **Parallel work** | **Bar above and bar below**, for steps that genuinely run at the same time |
| **Loops** | An arrow travelling back up to the earlier action |

**The corrected rule on bars.** A bar means work that runs **simultaneously**. A menu of choices is a **decision**, even when it has six branches. The earlier version of this file used a bar for the five owner tasks in Manage Services. That was wrong, and the reviewed R-5 file corrects it.

**Why a function has more than one canvas.** The customer flow and the staff flow share almost no steps. Drawing both on one canvas would need lanes, which the team has ruled out, or produce a canvas nobody can read. Each pair is presented under one function caption with the sides as sub-figures.

**If the instructor asks** why one function has more than one canvas:

> "We split the function by actor side because the customer flow and the staff flow share almost no steps. The customer creates the request and staff approve it, so drawing both in one column made it unreadable."

---

## 5. The ten canvases and where their content lives

The flow, the pre and post conditions, the Mermaid source, and the requirement trace for each canvas are in **`../03-SRS/R5-Steps-For-Aurora.md`**. This table is the map.

| Function | Canvas | Actor | Status |
|---|---|---|---|
| Login | R-5.1 | Customer, Admin | Existing PNG. Add the passcode resend loop and the failed-attempt log |
| Manage Services | R-5.2a | Customer | To draw |
| Manage Services | R-5.2b | Admin | To draw |
| Manage Booking | R-5.3a | Customer | Existing PNG. Add pax, price and payment methods, required-field check, and saved details with the confirmation time |
| Manage Booking | R-5.3b | Admin | To draw |
| Manage Booking | R-5.3c | Admin | To draw. Batch schedule change and Coast Guard advisory |
| Manage Inquiries | R-5.4a | Customer | To draw |
| Manage Inquiries | R-5.4b | Admin | To draw |
| Manage Payments | R-5.5a | Customer | To draw |
| Manage Payments | R-5.5b | Admin | To draw |

**File names.** Use the canvas ID, for example `R5-3b-Booking-Admin.drawio` and the matching `.png`. Save both in `02-Diagrams/`.

---

## 6. Checklist before submitting R-5

- [ ] Precondition is written on the canvas, above the start circle
- [ ] Postcondition is written on the canvas, beside or below the end circle
- [ ] Title names the function and the side
- [ ] The side names an SRS actor, Customer or Admin
- [ ] No lanes or grouping boxes
- [ ] Start is a filled circle, end is a ringed circle
- [ ] Every action starts with a verb
- [ ] Every decision has a guard on every outgoing arrow
- [ ] Alternative choices use a diamond, not a bar
- [ ] Parallel work uses a fork bar and a join bar
- [ ] No crossing arrows
- [ ] Every diagram has a caption and a narrative that names at least one FR identifier
- [ ] Text is legible at print size
- [ ] The `.drawio` source sits beside every `.png`
- [ ] File names follow the canvas ID
- [ ] No real business name in any label

---

## 7. What is still open

| Question | Who decides |
|---|---|
| Is the ten-canvas presentation acceptable, or must each function be one canvas | PM, then the professor if needed |
| Is Owner a separate role from Staff, or one role with extra permissions. **Decided, one role named Admin for now** | PM |
| Which notification channel is used, email, Messenger, or both | PM and client |
| Is S9.5 built | Deferred, see SRS section 7.2 |
