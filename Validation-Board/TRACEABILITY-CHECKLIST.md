# Validation Board traceability checklist

**What this file is.** The manual reference for checking whether a feature in the SRS or a diagram was made to fix or address a Validation Board problem, and for catching label breaks between the board and the SRS. Written November 18, 2026 after a full audit of the chain.

**The chain, and the file that holds each link.**

| Link | Where it lives |
|---|---|
| Problem P1 to P13, assumptions A, solutions S | `ValidationBoard-Transcription.md` in this folder, mirrored from `ValidationBoard_Final_LeftSide.md` |
| Problem to assumption to solution to experiment to result to requirement | `../03-SRS/TRACEABILITY-MAP.md` section 1, generated from `../03-SRS/SRS.md` section 7.1 |
| Excluded and deferred solutions | `../03-SRS/TRACEABILITY-MAP.md` section 2. **S5.1, S4.2, and S13.2 must never become features or test cases. S9.5 is deferred** |
| Requirement to use case | `../03-SRS/TRACEABILITY-MAP.md` section 4 |
| Requirement to R-5 activity canvas | `../03-SRS/TRACEABILITY-MAP.md` section 5 |
| The canvas itself | `../02-Diagrams/SRS/svg/` PNGs, with Mermaid transcriptions and connector tables in `../02-Diagrams/SRS/mermaid/` |
| SDD figures | `../04-SDD/`, D2.1 detailed use case, D2.2 swimlanes, D2.3 system sequence diagram |

**How to check one feature by hand.**

1. Find the feature's FR in `../03-SRS/REQUIREMENTS-INDEX.md` section 2.
2. Open `../03-SRS/TRACEABILITY-MAP.md` section 1 and find the row that ends in that FR. Read the problem, assumption, solution, and experiment.
3. Open the solution in `ValidationBoard-Transcription.md` section 2.3 and confirm the wording matches what the requirement builds. Check section 2 of the trace map first, in case the solution is excluded or deferred.
4. Check the use case in trace map section 4, then the canvas in section 5, then open the canvas PNG and confirm the step is drawn.
5. Check the SDD figure that realizes the function, D2.1 for the model, D2.2 and D2.3 for the drawn flows.
6. Tick the row here and date it.

---

## 1. The walk, problem by problem

Tick each row after you have walked it end to end. Canvas and SDD columns name the figures that should show the feature.

| Checked | Problem | Solutions on the board | Experiments and results | Requirements | Use case | R-5 canvas | SDD figure |
|---|---|---|---|---|---|---|---|
| [ ] | **P1** Owner cannot monitor coordination | S1.1, S1.2, S1.3 | none | FR-IQ-01, FR-DB-01, FR-DB-02 | UC-09, UC-04 | R-5.4a for FR-IQ-01, none yet for the dashboard pair | D2.1 |
| [ ] | **P2** Manual verification takes long | S2.1, S2.2, S2.3 | exp 2 on A2.1, 100 percent persevere | FR-BK-03, FR-BK-05, FR-BK-06 | UC-06, UC-03 | R-5.3a, R-5.3b | D2.1 |
| [ ] | **P3** Handwritten records verify slowly | S3.1, S3.2 | exp 5 on A3.1, **pending** | FR-BK-04, FR-SC-05 | UC-06, UC-10 | R-5.3b, R-5.2b | D2.1 |
| [ ] | **P4** Schedule change monitoring | S4.1, S4.2 excluded | exp 4 on A4.2, pivot | FR-BK-08 | UC-07 | R-5.3b | D2.1 |
| [ ] | **P5** Manual replies, slow service | S5.1 excluded, S5.2, S5.3 | exp 1 pivot, exp 9 on A5.2 persevere | FR-BK-01, FR-IQ-02 | UC-03, UC-09 | R-5.3a, R-5.4a | D2.1 |
| [ ] | **P6** Hard to navigate social media | S6.1, S6.2, S6.3, S6.4 | exp 7 on A6.1, **pending** | FR-SC-01, FR-SC-03, FR-IQ-03, FR-SC-02 | UC-02, UC-09 | R-5.2a, R-5.3a, R-5.4a | D2.1 |
| [ ] | **P7** Mass cancellation re-coordination | S7.1, S7.2 | exp 3 on A7.1, persevere | FR-UP-04, FR-UP-05 | UC-08, UC-07 | R-5.3c, FR-UP-05 not drawn | D2.1 |
| [ ] | **P8** Following up missing details | S8.1, S8.2 | exp 11, persevere, **assumption conflict open, see section 3** | FR-BK-05, FR-BK-07 | UC-03, UC-06 | R-5.3a, R-5.3b | D2.1 |
| [ ] | **P9** Identifying and notifying affected guests | S9.1, S9.2, S9.3, S9.5 deferred | exp 12 on A9.5, pivot | FR-UP-01, FR-UP-03, FR-UP-02 | UC-08, UC-07 | R-5.3c | D2.1 |
| [ ] | **P10** Payment methods and proof of payment | S10.1, S10.2, S10.3 | exp 6 on A10.2 **pending**, exp 8 on A10.3 persevere | FR-PY-03, FR-PY-02, FR-BK-02, FR-PY-01 | UC-05 | R-5.3a, R-5.3b | D2.1 |
| [ ] | **P11** Asked for the same details twice | S11.1, S11.2 | none | FR-UP-06, FR-UP-07 | UC-03 | R-5.3a | D2.1 |
| [ ] | **P12** Confirmation delays at peak | S12.1, S12.2, S12.3 | none | FR-SC-04, FR-SC-07, FR-UP-08, FR-SC-06 | UC-02, UC-03 | R-5.2a, R-5.2b, R-5.3a | D2.1 |
| [ ] | **P13** Refund tracking after cancellations | S13.1, S13.2 excluded, S13.3 | exp 10 on A13.2, pivot | FR-CX-02, FR-CX-01, FR-CX-03 | UC-08 | R-5.3c | D2.1 |

**Two requirements that serve two problems.** FR-BK-05 appears under P2 through S2.2 and under P8 through S8.1. That is allowed, because the board rule is that two assumptions cannot share one solution, not that one requirement cannot serve two problems. Note it when defending either row.

---

## 2. Counters, tick after every audit

- [ ] **13 problems** on the board, 4 Owner, 4 Staff, 5 Customer, and the transcription section 2.1 lists all 13.
- [ ] **38 assumptions**, 11 Owner, 12 Staff, 15 Customer, and the transcription section 2.4 lists them all, including A7.2 and A10.1 restored on November 18, 2026.
- [ ] **35 solutions** on the final left side, 11 Owner, 9 Staff, 15 Customer, and the transcription section 2.3 lists them all after the November 18 restoration.
- [ ] **3 excluded solutions**, S5.1, S4.2, S13.2, and 1 deferred, S9.5, and none of them appears as a feature, a canvas step, or a test case. Grep the canvases and the future STP for these IDs.
- [ ] **12 experiments**, 8 with results, 3 pending, experiments 5, 6, and 7, and 1 conflict open, experiment 11.
- [ ] **45 functional requirements**. 34 of them end a board chain in trace map section 1, 4 are the login set FR-AC-01 to FR-AC-04 from the class example and the client, and the remaining 7, FR-BK-09, FR-CX-04, FR-DB-03, FR-PY-04, FR-PY-05, FR-IQ-04, FR-UP-09, come from direct client statements or follow-ups. Check each of those 7 in `../03-SRS/SOURCES.md`.
- [ ] **12 activity canvases** cover the six functions. 4 requirements have no canvas by design, FR-BK-09, FR-UP-05, FR-DB-01, FR-DB-02, and each carries a pointer note in trace map section 5.
- [ ] **SDD figures**. D2.1 approved. D2.2 two of six swimlanes drawn. D2.3 the Login SSD drawn. D2.4 subsystem sequence diagrams are SE2. Narratives are still to be written under each figure.

---

## 3. Open items found by the November 18 audit

| # | Item | State | Where to act |
|---|---|---|---|
| 1 | **Experiment 11 assumption conflict.** The board says experiment 11 tested A8.4, staff send incomplete requests. The SRS chain says A8.2, pending bookings buried in chat, paired with S8.2. The final left side carries S8.1 and S8.2 but no S8.4, so the tested solution is part of the question | **Open.** Recorded in `../03-SRS/SRS.md` section 8.1 | Team confirms the assumption and the S8 solution, then corrects `../03-SRS/SRS.md` section 7.1 and regenerates the trace map |
| 2 | **Transcription was incomplete.** Its Staff solutions table listed only S8.4, and S9.1 to S9.3, S8.1, S8.2, S10.1, S11.2, A7.2, and A10.1 were missing | **Fixed, November 18, 2026.** The tables now mirror `ValidationBoard_Final_LeftSide.md` | None, but re-check after any board revision |
| 3 | **`ValidationBoard.md` overstates the left side.** Its Staff summary and the professor feedback table say the left side has S8.1 through S8.5. The final left side has S8.1 and S8.2 only | **Open.** Not fixed, because the file is a summary others may rely on | Team trims the summary to S8.1 and S8.2, or restores S8.3 to S8.5 onto the final left side if they were meant to be there |
| 4 | The Customer riskiest assumption cell on the board is empty | Known gap, recorded in the transcription section 5 | Team fills it or records why it stays empty |
| 5 | Experiments 5, 6, and 7 have no result and no learning | Known gap. Three requirements hang on them, see trace map section 3 for what is dropped if each fails | Team runs them or formally retires them |
| 6 | A13.1 is worded two ways on the board, difficult versus possible | Already recorded in `../03-SRS/SRS.md` section 8.1 | FR-CX-02 assumes difficult, which is the only version that justifies a requirement |
| 7 | **The submitted board slides display five experiments**, while the working chain and the delivered deck present twelve. Deck slide 15 was verified on November 18, 2026: four pivots, five perseveres, three pending | **Recorded, November 18, 2026** in `ValidationBoard.md`, `ValidationBoard-Transcription.md`, and `../03-SRS/SRS.md` section 8.1 | Team confirms whether the SRS header Basis row should name the deck rather than the board |

---

## 4. Labeling rules the chain follows

- Problems are **P plus a number**, assumptions **A plus problem dot sequence**, solutions **S plus problem dot sequence**. A solution whose experiment pivoted at zero keeps no solution cell on the board.
- The SRS requirement rows in section 3 name their evidence inline, for example P3 to A3.1, and the full walk sits in trace map section 1. When the two disagree, `SRS.md` wins and the mismatch is flagged.
- The three excluded solutions and the deferred S9.5 are fenced in trace map section 2 and in `../03-SRS/AGENTS.md` hard invariants. Any feature or test case that names one is a defect.
- Diagrams do not carry P or S labels on their nodes. The bridge is the FR identifier, which every canvas trace and every figure narrative names. That is deliberate, so the diagrams stay readable.