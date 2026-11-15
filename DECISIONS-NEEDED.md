# Decisions before the SRS figures and the SDD

> **Status update, November 14, 2026.** Decision 1 is **DECIDED**: the owner and staff are one back-office actor named **Admin**, temporarily. This resolves Decisions 2 and 3 as well, because Admin covers both roles. Only Decision 4, on S9.5, is still open. The rows below are kept for the record.
>
> **Status update, November 15, 2026. Decision 1 is REVERSED.** The team adopted a new use case model. Actors are **Customer, Owner, and Staff**, and Admin is retired. This restores the three user classes in `03-SRS/SRS.md` section 2.2. Decisions 2 and 3 are open again under the new actor split. Four new decisions follow.

**What this file is.** A one-page brief for the group. Four decisions block the SRS figures and the SDD. Each decision has the current SRS wording, the options, the impact, and a recommendation.

**How to use it.** Read each decision. Pick an option. Record the choice, the recorder, and the date. Then update the SRS rows listed at the end.

**Meeting target.** 30 to 45 minutes. One recorder. The output is four checked boxes and four SRS edits.

**Why these four.** They change the actors, the use cases, or the cancellation flow. If the team draws the SRS figures and the SDD before deciding them, the diagrams will be redrawn.

---

## New decisions from the November 15 model change

These block the SRS revision and the approval of the detailed use case.

### Decision A: Manage Payments leaves the use case model

**What changed.** The updated use case diagram has no Manage Payments ellipse. It shows Login, Manage Services, Manage Booking, Manage Inquiries, Manage Account, and Manage Logs.

**Why it matters.** The SRS has FR-PY-01 to FR-PY-05 and two activity canvases, R-5.5a and R-5.5b, built on Manage Payments. Dropping the main function leaves those without a home in the use case model.

| Option | What it means | Consequence |
|---|---|---|
| **A. Drop it, current** | Remove Manage Payments as a main function and reach payments through Manage Booking | The five FRs and two canvases need remapping or retiring |
| **B. Restore it** | Add Manage Payments back, making seven main functions | Further over the class cap of five |
| **C. Fold it into Manage Booking** | Payment steps become Manage Booking subfunctions | Fewer functions, but the booking flow grows |

**Recommendation: A or C.** Keep the five payment requirements and decide whether they attach to Manage Booking or retire.

### Decision B: Six main functions against a cap of five

**What changed.** The weekly-notes rule caps main functions at five including Login. The updated diagram has six.

| Option | What it means | Consequence |
|---|---|---|
| **A. Accept six, current** | Record the deviation and proceed | Needs the PM to confirm before the defense |
| **B. Merge to five** | Combine Manage Account and Manage Logs, or fold Manage Logs into Manage Account | Keeps the cap, changes the diagram |
| **C. Count non-login only** | Treat the cap as five business functions plus Login | Needs the professor to confirm |

**Resolved, November 16, 2026.** Six is accepted. **The max-5 note belongs to Activity Diagrams, not the Use Case Diagram.** Login and registration are combined under Authenticate Access, so six mains are used and no seventh is added. Keep this justification ready in case the professor applies the rule to use case diagrams.

### Decision C: Register Account is new scope

**What changed.** The Customer legend adds Register Account under Login. The SRS has no registration requirement, and the earlier blueprint said registration is not in the SRS.

| Option | What it means | Consequence |
|---|---|---|
| **A. Add registration** | A new use case and a new requirement with evidence | New scope and new tests |
| **B. Remove the bubble** | Customer accounts are created by the Owner through Register Staff | No new scope, but the diagram changes |

**Recommendation: B unless the client confirmed self-registration.** Registration without evidence violates the no evidence no requirement rule.

### Decision D: Booking subfunction overlap. RESOLVED

**Resolved, November 16, 2026.** The approved diagrams keep View Booking Requests and View Bookings. A Customer creates a Booking Request, and Staff verify provider availability and confirm it into a Booking. Edit Booking is renamed **Update Booking** and the rename cascades to the Use Case Diagram. The Activity and Sequence diagrams must show Pending before Confirmed.

---

## Decision 1: Are Owner and Staff one back-office role or two? DECIDED, THEN REVERSED

**The question.** Do we keep Owner and Staff as two separate actors, or merge them into one back-office role?

**Why it matters now.** The actors determine the use case diagram, the swimlanes, the permission screens, and the SDD. A merge after drawing means a redraw.

**What the SRS says today.**

- Three user classes: Customer, Staff, Owner. Section 2.2.
- Staff: three of six staff handle online inquiries, record bookings, and coordinate with providers and guests.
- Owner: runs the business and monitors all bookings and all payments.
- The permission matrix separates them. Only the Owner manages the service catalog. Staff can see all bookings, approve or reject, see payment records, send batch notifications, and manage advisories.
- The old Admin role is retired.
- The client stated that payment and guest records must be restricted, and that only the owner manages the catalog. SRS section 5.1, change 1.
- Open decision 6 in SRS section 9.

**Options.**

| Option | What it means | Consequence |
|---|---|---|
| **A. Two roles, current** | Owner and Staff remain separate | Matches the client's restriction. More precise permissions. More lanes and screens to draw |
| **B. One back-office role** | Merge Owner and Staff into one role | Simpler diagram and screens. Contradicts the client's restriction. Weakens FR-AC-04. Needs a new actor name and a rewrite of section 2.2, the use cases, and the diagrams |

**Recommendation: A, two roles.** The client's restriction is direct evidence. The permission matrix already exists. The cost is more lanes, not more uncertainty.

**If A.** No SRS change. Keep section 2.2, the R-3 blueprint, and the SDD five-lane plan.

**If B.** Rewrite section 2.2, the actor labels in every use case, the R-3 blueprint, the R-5 canvas titles, and the SDD lanes. Record the reason in section 8.1.

**Team choice:** [x] **B, one role. Actor name Admin. Temporary, the split returns in a later phase**  [ ] A, two roles

**Recorder:** Team  **Date:** November 14, 2026. **Status: DECIDED.**

---

## Decision 2: Who can toggle a slot to full? RESOLVED BY DECISION 1

**The question.** Can Staff toggle a slot to full, or is that Owner-only?

**Why it matters now.** The answer changes the services swimlane, the capacity toggle screen, the permission matrix, FR-SC-06, and AS-02.

**What the SRS says today.**

- FR-SC-06: "The system shall provide staff and owner a capacity toggle per service, date, and time. When toggled full, the customer-facing catalog shall show that slot as fully booked." Priority Should.
- Section 2.2: "Manage the service catalog: Customer No, Staff No, Owner Yes."
- UC-10 actor: Owner only. Step 5 says the Owner toggles a slot to full when a provider reports it.
- AS-02: "Staff will keep the provider capacity toggle current during peak season. FR-SC-06 depends on a staff member tapping the toggle when a provider reports a slot full. If they forget, the displayed availability is wrong."
- The conflict is recorded in SRS section 8.1 and TRACEABILITY-MAP section 8.

**Options.**

| Option | What it means | Consequence |
|---|---|---|
| **A. Owner only** | Remove Staff from FR-SC-06. Only the Owner toggles | Consistent with the catalog rule. But AS-02 is wrong, and Staff cannot keep availability current during peak season |
| **B. Staff and Owner, toggle only** | Staff may toggle a slot to full, but cannot add, edit, or remove services | Preserves AS-02 and the peak-season workflow. Catalog content stays Owner-only. Needs a narrow exception in section 2.2 and UC-10 |
| **C. Staff request, Owner approves** | Staff asks the Owner to toggle | Adds a workflow and a notification that are not in the SRS. Not recommended for SE1 |

**Recommendation: B, Staff and Owner for the toggle only.** The client's peak-season problem is about availability, not catalog content. AS-02 assumes Staff will tap the toggle. The narrow exception keeps the catalog content restriction intact.

**If A.** Edit FR-SC-06 to remove Staff. Rewrite AS-02. Remove the Staff capacity step from R-5.2b and the SDD swimlane. Update section 2.2 to say Staff cannot toggle.

**If B.** Edit section 2.2 to "Manage the service catalog: Owner yes, Staff capacity toggle only." Add Staff to UC-10 and to step 5. Keep FR-SC-06. Keep the Staff toggle in R-5.2b and the SDD swimlane.

**Team choice:** [ ] A, Owner only  [ ] B, Staff and Owner for the toggle only  [ ] C, request and approve

**Recorder:** ____________________  **Date:** ____________

---

## Decision 3: Which use case owns the staff slot lookup? RESOLVED BY DECISION 1

**The question.** Does FR-SC-05 belong to UC-10 Manage services and slots, or UC-02 Browse catalog?

**Why it matters now.** The detailed use case and the swimlane need a clear owner. Right now FR-SC-05 maps to UC-10, but UC-10's actor is Owner only and the flow has no Staff lookup.

**What the SRS says today.**

- FR-SC-05: Staff select an activity, date, time, and group size. The system shows whether the slot is full, how many slots remain, and a warning when the remaining slots cannot accommodate the required pax. Priority Should.
- UC-10: Actor Owner. The flow is add, edit, remove, set price, set slots and capacity, toggle full, and update the catalog. No Staff lookup.
- UC-02 Browse catalog: includes Staff and availability, but is written from the customer's view.
- SRS 7.4 maps FR-SC-05 to UC-10.
- R-5.2b shows Staff performing the lookup.
- The conflict is recorded in SRS section 8.1 and TRACEABILITY-MAP section 8.

**Options.**

| Option | What it means | Consequence |
|---|---|---|
| **A. Add Staff to UC-10** | UC-10 actors become Owner and Staff. Add a Staff lookup step | Matches R-5.2b. Keeps the lookup with slots. UC-10 becomes a two-actor use case |
| **B. Move FR-SC-05 to UC-02** | UC-02 owns the lookup. UC-10 stays Owner-only | Keeps UC-10 pure. But R-5.2b is titled "Manage Services, Owner and Staff Side," so the canvas and the use case would point to different places |
| **C. Leave the gap** | Record it and draw later | Blocks the detailed use case and the swimlane. Not recommended |

**Recommendation: A, add Staff to UC-10.** The lookup is a slot operation, and R-5.2b already shows it. UC-10 is the natural home.

**If A.** Edit the UC-10 actor to "Owner, Staff." Add a step: "Staff select an activity, date, time, and group size. The system shows full, slots remaining, or a pax warning." Keep the 7.4 mapping. Update the UC-10 goal to cover both catalog management and availability lookup.

**If B.** Move FR-SC-05 to UC-02 in section 7.4. Add the lookup to UC-02. Update the R-5.2b use case reference. Reword UC-10 to stay Owner-only.

**Team choice:** [ ] A, add Staff to UC-10  [ ] B, move FR-SC-05 to UC-02  [ ] C, leave the gap

**Recorder:** ____________________  **Date:** ____________

---

## Decision 4: Do we build S9.5, the interactive cancellation message?

**The question.** Do we build S9.5 in SE1, or keep it deferred?

**What S9.5 is.** An interactive cancellation message with preset reply options, Reschedule, Refund, or Alternate Activity, that automatically logs the guest's choice on the booking record.

**Why it matters now.** If we build it, the cancellation flow, R-5.3c, the SDD, and the test plan all grow. If we do not, FR-UP-01 and FR-UP-02 already carry the bulk notification.

**What the evidence says.**

- A9.5: "A one-way cancellation notice won't reduce staff workload because affected guests immediately reply with follow-up requests."
- Experiment 12 result: PIVOT.
- The assumption is phrased negatively, so the pivot is easy to misread. The SRS says the pivot shows the opposite, that bulk notification alone is enough.
- FR-UP-01 and FR-UP-02 carry the bulk action.
- SRS section 7.2: S9.5 is deferred, not deleted. If the team keeps it, A9.5 must be restated positively before the requirement can be traced.
- The Validation Board draft note says the team is dropping the assumption but keeping the solution as a possible future feature. It should not go into the Validation Board presentation.

**Options.**

| Option | What it means | Consequence |
|---|---|---|
| **A. Do not build it, current** | Keep S9.5 deferred. Use FR-UP-01 and FR-UP-02 for bulk notification | No new requirements, no new flow, no new tests. The cancellation flow stays simple |
| **B. Build it** | Restate A9.5 positively, run a new experiment or get a direct client statement, add a requirement, and add the preset reply step | More scope and more evidence work. Only do this if the client confirms the need |
| **C. Keep it as a future enhancement** | Do not build or test it. Mention it in the SDD or the open decisions as a future item | Same as A for SE1, with a clear note for SE2 |

**Recommendation: C, keep it as a future enhancement.** The experiment pivoted, the assumption is negatively phrased, and there is no positive evidence to build it now. Do not spend SE1 scope on it.

**If A or C.** No SRS requirement change. Keep section 7.2 and open decision 3. If C, add one sentence to the SDD or the future-work note.

**If B.** Restate A9.5 positively. Run a new experiment or get a direct client statement. Add a requirement, likely FR-CX-05 or a new FR-UP. Add the preset reply step to R-5.3c and the SDD. Update the test plan.

**Team choice:** [ ] A, do not build  [ ] B, build it  [ ] C, keep as a future enhancement

**Recorder:** ____________________  **Date:** ____________

---

## Summary sheet

| # | Decision | Recommendation | Team choice |
|---|---|---|---|
| 1 | Owner and Staff, one role or two | Two roles | **B. One role, named Admin, temporary** |
| 2 | Who can toggle a slot to full | Staff and Owner, toggle only | |
| 3 | Which use case owns the staff slot lookup | Add Staff to UC-10 | |
| 4 | Build S9.5 or not | Keep it as a future enhancement | |

---

## After the meeting

1. Record each choice in `03-SRS/SRS.md` section 8.1 or section 9.
2. Update the affected rows:
   - Decision 1: section 2.2, every use case actor, and the R-3 blueprint.
   - Decision 2: section 2.2, FR-SC-06, UC-10, and AS-02.
   - Decision 3: UC-10, section 7.4, and the R-5.2b use case reference.
   - Decision 4: section 7.2 and section 9.
3. Update `03-SRS/R5-Steps-For-Aurora.md` if a flow changes.
4. Update `02-Diagrams/Blueprint-SRS-Diagrams.md` if the actor map changes.
5. Run `python 03-SRS/tools/build_srs_index.py`.
6. Run `python 03-SRS/tools/validate_docs.py`.
7. Add an entry to `03-SRS/CHANGELOG.md`.

**Do not start the SRS figures until the four boxes above are checked.** The diagrams depend on these answers.

---

*End of decision brief.*
