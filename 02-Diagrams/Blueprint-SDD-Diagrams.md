# Blueprint for the SDD diagrams, swimlane and detailed use case

**What this file is.** Blueprints for the two SDD diagrams the group is splitting: the **swimlane diagrams** and the **detailed use case diagram**. Each has Mermaid code that renders in Obsidian, plus the written specification so it can be redrawn correctly in draw.io.

> **Who owns these is unresolved.** The class notes say the final SDD diagrams are "SA and Devs", and Ed is a Dev. **Confirm with the PM before starting**, so work is not duplicated.

---

> **November 15, 2026 model change.** Actors are now **Customer**, **Owner**, and **Staff**, and `Admin` is retired. The **six main functions** are Login, Manage Services, Manage Booking, Manage Inquiries, Manage Account, and Manage Logs. Manage Payments leaves the use case model. **Section 1 and section 3 are current. Section 2 is retained for its flow content but every Admin lane is stale** until the detailed use case is approved. The generated detailed use case is `D2.1-DetailedUseCaseDiagram.md`.

## 1. How many, exactly

| Diagram | Rule from class | Count |
|---|---|---|
| **Swimlane** | Process flow, **one per main function**, one lane per actor | **6** under the November 15 model, one for each of Login, Manage Services, Manage Booking, Manage Inquiries, Manage Account, and Manage Logs |
| **Detailed use case** | *"Need lang isa. But you need to create all main functions, and combine into one diagram."* | **1** deliverable with four pages, a Combined page and one page per actor, six main functions with their subfunctions |

**Why the count changed.** The earlier version said four swimlanes because it followed the old four-function sketch. SRS section 5.1 has five main functions, and the November 15 model has six. The swimlane count follows the current model. The detailed use case stays one combined diagram, as the class rule says.

### What already exists

| Diagram | Status |
|---|---|
| Swimlane, Manage Booking | **Exists, needs changes.** `../04-SDD/SDD1 Grp4 - 3ITE-Swimlane Diagram.drawio.png`. Lanes are Customer, System, API, Admin. The title says Manage Bookings |
| Swimlane, Login, Manage Services, Manage Inquiries, Manage Payments | **Missing** |
| Detailed use case, Manage Services | **Exists, partial.** Shows Add, Remove, Update, View Services with Extends and Includes. Uses Admin and covers one function |
| Detailed use case | **APPROVED, November 16, 2026.** `D2.1-DetailedUseCaseDiagram.md` covers all six functions across four pages with the Customer, Owner, and Staff actors. A main function includes a View first and the other subfunctions extend that View |

---

## 2. Swimlane diagrams

> **Stale under the November 15 model.** The flow content below is still useful, but every lane named **Admin** must become **Customer**, **Owner**, or **Staff** when the swimlanes are drawn. The swimlanes are blocked until the detailed use case is approved. Section 1 and section 3 are current.

**The rules.** One per main function. One lane for each actor involved. The SRS actors are **Customer** and **Admin**. Admin covers both the owner and the staff for now, so the existing Admin lane in the Manage Booking swimlane is correct and can be kept. System and API lanes are allowed because they carry system work and email. In a later phase, Admin splits into separate Staff and Owner lanes.

**Why a combined Admin lane is acceptable.** Both roles approve bookings and verify payments. If the professor requires one lane per role, split the lane and duplicate the shared steps. Do not put an action in a lane for a role that cannot perform it.

### 2.1 Swimlane, Login

```mermaid
flowchart TD
    subgraph A[Customer / Admin]
        A1[Enter username or email]
        A2[Enter password]
        A3[Click the login button]
        A4[Enter the registered email]
        A5[Enter the one-time passcode]
        A6{Resend the passcode?}
        A7[Enter a new password]
        A8[Confirm the new password]
    end
    subgraph S[System]
        S1{Are the credentials valid?}
        S2[Display Invalid credentials]
        S3[Log the failed attempt]
        S4{Recover the password?}
        S5[Generate a one-time passcode]
        S6{Is the passcode correct and unexpired?}
        S7[Display the password rule that failed]
        S8[Save the password as a salted hash]
        S9[Load the dashboard for the role]
        S10{Do the passwords match and meet the rules?}
    end
    subgraph P[API]
        P1[Send the passcode by email]
    end
    Start([Start]) --> A1 --> A2 --> A3 --> S1
    S1 -->|no| S2 --> S3 --> S4
    S4 -->|no| A1
    S4 -->|yes| A4 --> S5 --> P1 --> A5 --> S6
    S6 -->|no| A6
    A6 -->|yes| S5
    A6 -->|no| A5
    S6 -->|yes| A7 --> A8 --> S10
    S10 -->|no| S7 --> A7
    S10 -->|yes| S8 --> A1
    S1 -->|yes| S9 --> End([End])
```

| Field | Content |
|---|---|
| **Lanes** | Customer / Admin, System, API |
| **Precondition** | The user is on the login page and has an existing account |
| **Postcondition** | An authenticated session with the role loaded, or a new password saved. Failed attempts are logged |

**Lane note.** All three actors follow the same flow, so they share one lane. The role is loaded at the end. If the professor requires one lane per actor, duplicate the actor steps in three lanes.

### 2.2 Swimlane, Manage Services

```mermaid
flowchart TD
    subgraph O[Admin]
        O1[Open Manage Services]
        O2{Which task?}
        O3[Enter the service details]
        O4[Set price, inclusions, duration, and age]
        O5[Assign the provider]
        O6[Save the service]
        O7[Select an existing service]
        O8[Update the fields]
        O9[Save the changes]
        O10[Select the service to remove]
        O11[Archive the service]
        O12[Choose the service, date, and time]
        O13[Set the slots and capacity]
        O14[Toggle the slot to full]
    end
    subgraph S[System]
        S1[Validate the required fields]
        S2{Has existing bookings?}
        S3[Delete the service]
        S4[Update the catalog and availability]
        S5[Show the service list]
        S6[Display full, slots remaining, or a pax warning]
    end
        T1[Open the slot lookup]
        T2[Choose activity, date, time, and group size]
    subgraph C[Customer]
        C1[View the catalog and the availability badge]
    end
    Start([Start]) --> D0{Which side?}
    D0 -->|Admin| O1 --> O2
    D0 -->|Admin lookup| T1
    T1 --> T2 --> S6
    D0 -->|Customer| C1
    O2 -->|add| O3 --> O4 --> O5 --> O6 --> S1
    O2 -->|edit| O7 --> O8 --> O9 --> S1
    O2 -->|remove| O10 --> S2
    S2 -->|yes| O11 --> S4
    S2 -->|no| S3 --> S4
    O2 -->|set capacity| O12 --> O13 --> O14 --> S4
    O2 -->|view| S5
    S1 --> S4
    S4 --> End([End])
    S5 --> End
    S6 --> End
    C1 --> End
```

| Field | Content |
|---|---|
| **Lanes** | Admin, Customer, System |
| **Precondition** | Admin is logged in. The account may be owner level or staff level |
| **Postcondition** | The catalog and availability reflect what the business sells, or Admin has the availability answer it needed |

**Permission note.** The capacity toggle now belongs to Admin, which resolves the earlier FR-SC-06 contradiction. At the account level, only the owner flag should be able to add, edit, or remove services. Label the toggle step so that distinction is visible.

**No API lane.** This flow sends no email.

### 2.3 Swimlane, Manage Booking

**Status: exists, needs changes.** `../04-SDD/SDD1 Grp4 - 3ITE-Swimlane Diagram.drawio.png`. It already covers request, approval, rejection, status update, and customer notification.

**Changes before reuse.**

| Change | Why |
|---|---|
| Rename the title to **Manage Booking** | SRS section 5.1 uses the singular |
| Replace the **Admin** lane with **Admin**, or split it | SRS actors are Customer, Admin |
| Add **number of guests** after the contact number | FR-BK-01 |
| Add the **total price and payment methods** before the confirm decision | FR-BK-02 |
| Add the **required-field check** after submit | FR-BK-05 |
| Add the **saved details and estimated confirmation time** to the acknowledgment | FR-UP-06, FR-UP-08 |
| Put both emails in the **API** lane, or state why one is in System | The API lane is for email sending |
| Keep the approval and rejection branches joined before the outcome email | One outcome, one message |

**Checks from the class rule.**

| Check | Why |
|---|---|
| Every message from an actor goes to System, not to another actor | This is the rule the sequence diagram will inherit |
| The approval and rejection branches both rejoin before the notification | Otherwise the flow has an end with no path back |
| The API lane is used only for email sending | Do not invent API calls the system does not make |
| No provider lane | Providers are contacted by staff, and no provider works inside the system |

### 2.4 Swimlane, Manage Inquiries

```mermaid
flowchart TD
    subgraph C[Customer]
        C1[Open the inquiry form or FAQ]
        C2[Read the FAQ]
        C2A{Does the FAQ answer the question?}
        C3[Submit the inquiry]
        C4[Receive the acknowledgment]
        C5[Receive the reply]
    end
    subgraph S[System]
        S1[Show the FAQ entries]
        S2[Queue the inquiry for staff]
        S3[Record the conversion]
        S4[Close the inquiry]
    end
    subgraph P[API]
        P1[Send the automatic acknowledgment]
        P2[Send the reply]
    end
    subgraph T[Admin]
        T1[Open the inquiry queue]
        T2[Review the question]
        T3{Can staff answer now?}
        T4[Gather the details from the provider]
        T5[Reply to the customer]
        T6{Does this become a booking?}
        T7[Convert the inquiry into a booking request]
    end
    Start([Start]) --> C1 --> S1 --> C2 --> C2A
    C2A -->|yes| End1([End answered from the FAQ])
    C2A -->|no| C3 --> S2
    S2 --> P1 --> C4
    S2 --> T1 --> T2 --> T3
    T3 -->|no| T4 --> T3
    T3 -->|yes| T5
    T5 --> P2 --> C5
    T5 --> T6
    T6 -->|yes| T7 --> S3 --> End2([End converted])
    T6 -->|no| S4 --> End3([End closed])
```

| Field | Content |
|---|---|
| **Lanes** | Customer, System, API, Admin |
| **Precondition** | None for an inquiry. A customer may inquire without an account |
| **Postcondition** | The inquiry is answered and closed, or converted to a booking request |

**Trace note.** The staff reply itself has no FR. UC-09 step 5 carries it. See SRS section 8.1 and `../03-SRS/R5-Steps-For-Aurora.md` section 9.

### 2.5 Swimlane, Manage Payments

```mermaid
flowchart TD
    subgraph C[Customer]
        C1[Open the confirmed booking]
        C2[Open the payment section]
        C3[View the price breakdown, total, and payment methods]
        C4[Pay outside the system]
        C5[Upload proof as an image or PDF]
        C6[See Waiting for verification]
        C7{Submit a new proof?}
    end
    subgraph S[System]
        S1[Show the amount due, methods, and upload link]
        S2{Is the file type and size accepted?}
        S3[Display the accepted formats and the reason]
        S4[Store the file privately]
        S5[Update the payment status]
        S6[Record the verifier and the timestamp]
        S7[Show the rejection reason]
    end
    subgraph T[Admin]
        T1[Open the payment queue]
        T2[Select the booking]
        T3[View the amount due and the proof]
        T4{Is the proof clear and correct?}
        T5[Reject the proof with a reason]
        T6[Verify the payment]
    end
    Start([Start]) --> C1 --> C2 --> S1 --> C3 --> C4 --> C5 --> S2
    S2 -->|no| S3 --> C5
    S2 -->|yes| S4 --> C6 --> T1 --> T2 --> T3 --> T4
    T4 -->|no| T5 --> S7 --> C7
    C7 -->|yes| C5
    C7 -->|no| End2([End rejected])
    T4 -->|yes| T6 --> S5 --> S6 --> End1([End verified])
```

| Field | Content |
|---|---|
| **Lanes** | Customer, System, Admin |
| **Precondition** | The booking is confirmed and has an amount due |
| **Postcondition** | The payment is verified, or the proof is rejected with a reason. The verifier and the timestamp are recorded |

**No API lane.** The confirmation email in FR-PY-03 is the entry point. It is sent by the booking flow. If the team wants a separate payment email, add an API lane and show the send.

**Privacy note.** The proof is stored privately under NFR-PRIV-04. No card data is stored under FR-PY-05.

---

## 3. Detailed use case diagram, one combined

> **APPROVED, November 16, 2026.** The generated deliverable is `D2.1-DetailedUseCaseDiagram.md`, with the source at `drawio/D2.1-DetailedUseCaseDiagram.drawio`, **four pages: Combined, Customer, Owner, and Staff**. Regenerate with `python 02-Diagrams/tools/build_d21.py`. **The Mermaid sketch below is superseded** by the generated pages and is kept only for the arrow direction rules.

### 3.1 What the generated diagram contains

| Item | Value |
|---|---|
| Pages | Combined, Customer, Owner, and Staff |
| Actors | Customer, Owner, Staff |
| Main functions | Authenticate Access, Manage Services, Manage Booking, Manage Inquiries, Manage Account, Manage Logs |
| Login | A subfunction of Authenticate Access |
| Combined page | 40 bubbles, 11 includes, 23 extends, 16 associations |
| Customer page | 24 bubbles, 9 includes, 10 extends, 5 associations |
| Owner page | 31 bubbles, 10 includes, 15 extends, 6 associations |
| Staff page | 24 bubbles, 8 includes, 11 extends, 5 associations |
| Style | Plain drawio default. White fill, black outline, black text |

**The nesting rule.** A main function includes a View first. The other subfunctions extend that View, not the main function. A subfunction may carry its own subfunctions.

**The proposal.** `drawio/D2.1-DetailedUseCase-Proposal.drawio` holds four pages, an expanded combined model and one page per actor. A suggestion only, not approved.

The full bubble list and connector table are in `D2.1-DetailedUseCaseDiagram.md`. Do not restate them here.

**The rule.** Main functions plus subfunctions. **Includes** means part of the function, drawn as a dashed arrow from the main function to the included use case. **Extends** means an optional subsequence, drawn as a dashed arrow from the extending use case **back to** the main function.

**The class example, which sets the pattern.** Login is the main function. Forgot Password **extends** Login. Email Verification **includes** under Forgot Password. Register Account **extends** Login. Email Verification **includes** under Register Account.

**What this project takes from the example.** The arrow pattern only. **Register Account is now drawn**, because the November 15 diagram lists it under Customer. It still has no SRS requirement, so it is an open decision. Do not treat it as settled scope.

```mermaid
flowchart LR
    C([Customer])
    S([Admin])
    O([Admin])

    subgraph MAIN[Main functions]
        M1([Login])
        M2([Manage Services])
        M3([Manage Booking])
        M4([Manage Inquiries])
        M5([Manage Payments])
    end

    subgraph LOG[Login subfunctions]
        L1([Forgot Password])
        L2([Verify One-Time Passcode])
    end

    subgraph SVC[Manage Services subfunctions]
        V1([Add Service])
        V2([Update Service])
        V3([Remove Service])
        V4([View Service])
    end

    subgraph BKG[Manage Booking subfunctions]
        B1([Create Booking])
        B2([Approve Booking])
        B3([Update Booking])
        B4([Batch Change Schedule])
        B5([Handle Cancellation])
    end

    subgraph INQ[Manage Inquiries subfunctions]
        I1([View FAQ])
        I2([Add Inquiry])
        I3([Reply Inquiry])
        I4([Submit Rating])
    end

    subgraph PAY[Manage Payments subfunctions]
        P1([View Payment Summary])
        P2([Submit Proof of Payment])
        P3([Verify Payment])
        P4([Reject Proof of Payment])
    end

    C --- M1
    S --- M1
    O --- M1
    C --- M2
    S --- M2
    O --- M2
    C --- M3
    S --- M3
    O --- M3
    C --- M4
    S --- M4
    C --- M5
    S --- M5
    O --- M5

    L1 -.->|extends| M1
    M1 -.->|includes| L2
    L1 -.->|includes| L2

    M2 -.->|includes| V4
    V1 -.->|extends| M2
    V2 -.->|extends| M2
    V3 -.->|extends| M2

    M3 -.->|includes| B1
    B2 -.->|extends| M3
    B3 -.->|extends| M3
    B4 -.->|extends| M3
    B5 -.->|extends| M3

    M4 -.->|includes| I2
    M4 -.->|includes| I1
    I3 -.->|extends| M4
    I4 -.->|extends| M4

    M5 -.->|includes| P1
    M5 -.->|includes| P2
    M5 -.->|includes| P3
    P4 -.->|extends| M5
```

**Actor associations.** These follow the November 15 model. Owner reaches all six functions. Customer and Staff reach five, all but Manage Logs. At the account level, only the owner manages the catalog, the staff accounts, and the logs.

**Arrow direction rules, the part people get wrong.**

| Relationship | Arrow goes | Meaning |
|---|---|---|
| **Includes** | **Main function** to the **subfunction** | The main function needs this to work |
| **Extends** | **Subfunction** to the **main function** | This is an optional path of the main function |

**Do not use Crow's Foot, a filled arrow, or a hollow arrow here.** Those are for the class diagram. Use only dashed arrows labelled extends or includes.

---

## 4. Checklist before submitting the SDD diagrams

- [ ] Six swimlanes under the current model
- [ ] Every swimlane uses Customer, Owner, and Staff. Admin is retired
- [ ] Every swimlane has a lane for each actor involved, and nothing in a lane the actor cannot do
- [ ] Every message from an actor goes to System, not to another actor
- [ ] The API lane is used only for email sending
- [ ] **One** detailed use case diagram, combining all six main functions
- [ ] Includes arrows point from main function to subfunction
- [ ] Extends arrows point from subfunction back to main function
- [ ] Register Account is drawn, because the updated diagram shows it. Confirm whether it becomes a requirement
- [ ] Owner is associated with all six functions. Customer and Staff are associated with five, all but Manage Logs
- [ ] Every main function on the diagram belongs to the current model. The SRS use case diagram is not redrawn yet
- [ ] Lane names match the current model. The SRS still says Admin until the revision
- [ ] The `.drawio` source is beside every `.png`
- [ ] No real business name in any label
