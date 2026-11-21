# Validation Board, status and feedback check

> The board's own instruction: start here, brainstorm with stickies, then pull them over to the right to start an experiment.

**Status:** **Finalized and submitted.** The final left side is `ValidationBoard_Final_LeftSide.md`. The final right side exists as the two rendered images. The canvas transcription is an earlier work in progress and is not the content.

**The recording is delivered. The project has moved on to the diagrams, the SRS, and the SDD.**

## Authoritative files

| File | What it holds | Authority |
|---|---|---|
| `validation_board_current_state.md` | **THE SUBMITTED BOARD, TRANSCRIBED.** The authoritative transcription of the four final board slides, added November 18, 2026 | **Authoritative** |
| `ValidationBoard_Final_Slide1.png` to `_Slide4.png` | **The four submitted board slides**, board-named copies of the recovered figures `figure-2.png` to `figure-5.png`, canonical in `../03-SRS/BA-Working/figures/` | **Authoritative** |
| `ValidationBoard_Final_LeftSide.md` | **FINAL LEFT SIDE, as submitted.** Problems, solutions, and assumptions for Owner, Staff, and Customer | **Authoritative** |
| `ValidationBoard_Final_RightSide_1.png` and `_2.png` | **FINAL RIGHT SIDE, rendered images.** Experiments 1 to 5 with results and the learning column | **Authoritative** |
| `ValidationBoard-Final-Board.png` | **The whole board, rendered.** Both sides on one image | **Authoritative** |
| `ValidationBoard-Transcription.md` | **The whole board as searchable markdown.** Every problem, solution, assumption, experiment, result, and learning | **Authoritative**, read this instead of the images |
| `archive/ValidationBoard-Draft-LeftSide.md` | The previous left side revision. Superseded by the final file | Archived |
| `archive/ValidationBoard-Draft-RightSide.md` | The right side work-in-progress. Its experiment detail is folded into the transcription | Archived |
| `Flow of Script.md` | The recording script and part assignments | Authoritative for the presentation |
| `VB_ProfFeedback.md` | The professor's feedback on the **previous** submission, plus reporting rules | A checklist. The drafts are meant to already satisfy it |
| `archive/ValidationBoard-Canvas-WorkInProgress.md` | Transcription of the canvas as it stood mid-session | Archived, not content |
| `DEV1-Script-Brief.md` | Brief and draft script for DEV1, covering P13 and P3 | Working notes |

**Direction of travel:** the drafts are right, the canvas caught up. If the canvas and a draft disagree, **the final files are correct**.

**Folder layout.** Live files sit at the top level of this folder. Superseded material sits in `archive/`. Four intermediate board snapshots taken during the November 16 session are `archive/ValidationBoard-Snapshot-1.png` to `-3.png`. **No file is deleted**, so anything archived can be restored.

---

## What the final board contains

| Role | Problems | Assumptions | Experiments |
|---|---|---|---|
| Owner | 4 | 11 | 3 (Experiments 3, 10, and part of 2) |
| Staff | 4 | 12 | 4 (Experiments 4, 5, 11, 12) |
| Customer | 5 | 15 | 5 (Experiments 1, 6, 7, 8, 9) |
| **Total** | **13** | **38** | **12** |

### Owner
**Problems:** P1, P2, P7, P13
**Assumptions:** A1.1, A1.2, A1.3, A2.1, A2.2, A2.3, A7.1, A7.2, A13.1, A13.2, A13.3
**Solutions:** S1.1, S1.2, S1.3, S2.1, S2.2, S2.3, S7.1, S7.2, S13.1, S13.2, S13.3

### Staff
**Problems:** P3, P4, P8, P9
**Assumptions:** A3.1, A3.2, A4.1, A4.2, A8.1, A8.2, A9.1, A9.2, A9.3
**Riskiest list only:** A8.3, A8.4, A9.5
**Solutions:** S3.1, S3.2, S4.1, S4.2 (pivoted), S8.1, S8.2, S8.3, S8.4, S8.5, S9.1, S9.2, S9.3, S9.5

### Customer
**Problems:** P5, P6, P10, P11, P12
**Assumptions:** A5.1, A5.2, A5.3, A6.1, A6.2, A6.3, A6.4, A10.1, A10.2, A10.3, A11.1, A11.2, A12.1, A12.2, A12.3
**Solutions:** S5.1 (pivoted), S5.2, S5.3, S6.1, S6.2, S6.3, S6.4, S10.1, S10.2, S10.3, S11.1, S11.2, S12.1, S12.2, S12.3

---

## The twelve experiments

> **Artefact note, November 18, 2026.** The submitted board slides display **Experiments 1 to 5**, with extended learning stickies for Experiments 2 and 5. The twelve experiments tabled here are the working experiment record. The delivered deck presented all twelve, slide 15 lists four pivots, five perseveres, and three pending, and the SRS evidence chain in `../03-SRS/SRS.md` section 7.1 is built on them. Experiments 6 to 12 are not on the submitted board slides.

| # | Role | Problem | Assumption | Result |
|---|---|---|---|---|
| 1 | Customer | P5 | A5.1 | **0/5 PIVOT** |
| 2 | Owner/Staff | P2 | A2.1 | **100% PERSEVERE** |
| 3 | Owner | P7 | A7.1 | **PERSEVERE**, more than 6 bookings |
| 4 | Staff | P4 | A4.2 | **0/1 PIVOT** |
| 5 | Staff | P3 | A3.1 | **Blank** |
| 6 | Customer | P10 | A10.2 | **Blank** |
| 7 | Customer | P6 | A6.1 | **Blank** |
| 8 | Customer | P10 | A10.3 | **4/5 PERSEVERE** |
| 9 | Customer | P5.2 | A5.2 | **3/5 PERSEVERE** |
| 10 | Owner | P13 | A13.2 | **0% PIVOT** |
| 11 | Staff | P8 | A8.4 | **PERSEVERE** |
| 12 | Staff | P9 | A9.5 | **PIVOT** |

**Eight have results. Four are blank: 5, 6, and 7 in the results block, and the learning rows for 5, 6, and 7.** Only Experiment 8 has its learning filled in the second block.

---

## Professor feedback: is it addressed in the drafts?

The feedback was given on the **previous** submission. Here is a check of whether the current drafts satisfy each point.

| Correction | Applied? | Evidence in the draft |
|---|---|---|
| Experiment 2 result should read **100%**, not 50% | **Yes** | Result row reads "100% PERSEVERE!" |
| The Learning must explain **why** they answered that way, naming the fragments | **Partly** | The learning says respondents check "both paper books and digital records", and that reviewing physical records means checking boards or waiting for photos. Closer, but it still needs to name the two parallel records as the reason |
| A pivot at zero needs **no solution** | **Yes** | Experiments 1, 4, and 10 have blank solution cells |
| Every solution must say **what is inside it** | **Yes** | S2.1 lists customer names, booking details, services, assigned providers, confirmation status. S7.1 and S10.3 also have contents |
| Two assumptions cannot **share one solution** | **Yes** | The left side now has S8.1 through S8.5 and S9.1 through S9.5 as separate entries |
| Spoken order: **problem, assumption, experiment, result, learning, solution** | **Yes** | `Flow of Script.md` follows this cycle |
| Correct the record elsewhere | **Yes** | The "Currently sa Experiments" line lists the tested assumptions |

**The one that still needs work is Experiment 2's learning.** Write it as: the business keeps two parallel records, a physical board used both to record bookings and to send information to external providers, and a digital record that is only chat messages. Both have to be updated separately, and that duplication is why verification takes time. That answers the professor's "what are the fragments?" question directly.

---

## Remaining issues in the final drafts

These are real and still present in the two draft files.

### 1. A13.1 contradicts itself, in the same file

**Still present in the finalized left side.** Verified against `ValidationBoard_Final_LeftSide.md`.

| Where | Wording |
|---|---|
| Left side, assumptions column | "Refund details are recorded separately, making it **difficult** to track whether refunds are still pending or have already been completed" |
| Left side, riskiest assumptions table | "Refund details are recorded separately, making it **possible** to track pending refunds" |

**These are opposites.** The first one is correct, because it describes a problem. The riskiest table says the opposite, that tracking is easy, which would mean there is no problem at all.

**Fix:** change the riskiest table to "difficult".

### 2. A placeholder joke is still in the final draft

In the right side draft, the **Experiment 6** solution cell reads:

> "S10.2 AUTO HHAHAHAHAHAH"

**Remove it.** It would be visible if anyone reads the board during the recording, and it undermines an otherwise careful board.

### 3. Both drafts contain broken characters

The two draft files contain mojibake, where quotation marks and dashes were saved in the wrong encoding.

Examples found in the right side draft: `â€œ` where a quote should be, and `5â€“10` where "5 to 10" should be.

**Fix:** replace them before rendering the board or pasting into the presentation. Otherwise it reads as corrupted text.

### 4. Experiments 5, 6, and 7 have blank results and learnings

The results row shows values for Experiments 1 through 4 and 8 through 12, but the block holding 5 to 8 only has a value for Experiment 8.

**Two options:** run the three experiments and fill them in, or present those problems without an experiment and say so. Do not leave an empty row that looks forgotten.

### 5. The "Currently sa Experiments" line is out of date

It lists eight assumptions: A5.1, A2.1, A7.1, A4.2, A3.1, A10.2, A6.1, A10.3.

Twelve experiments exist. The line is missing **A5.2, A13.2, A8.4, and A9.5**.

### 6. Three assumptions appear only in the riskiest table

A8.3, A8.4, and A9.5 are in the riskiest assumptions table but not in the Staff assumptions column. A reader tracing the logic will not find them where they expect.

**Fix:** either add them to the column or accept that they are recorded only as risky.

### 7. P4 still states a solution

The left side says: *"I need a more streamlined way to monitor and update schedule changes."*

That is what the team wants to build, not what is wrong. **The script already uses the better formulation:** *"I have to copy confirmed schedule changes from chat messages into the booking record manually."*

**Decide which one appears on the board**, and make the script match. If the script reads the better version while the board shows the weak one, the mismatch is audible.

### 8. A5.3 means opposite things in two files

| File | Meaning |
|---|---|
| Left side draft | Customers submit inquiries outside working hours **expecting to wait** until the next working day |
| Script | Customers expect to submit outside hours **without waiting** for staff to come online |

**Pick one and make both agree.**

---

## What I had wrong before

Recorded so the record is accurate.

| Earlier claim | Correct position |
|---|---|
| "The canvas is authoritative" | **Backwards.** The drafts are final. The canvas is behind |
| "Experiment 7 pairs P6 with S10.2" | **Wrong.** The columns map correctly. Experiment 6 is P10 with S10.2, Experiment 7 is P6 with S6.1. The joke text sits in Experiment 6's cell |
| "Six disagreements between canvas and drafts" | Most were just the canvas being behind. The real remaining issues are the eight above |

---

## Action list before recording

**Must fix**

- [ ] A13.1: change "possible" to "difficult" in the riskiest table
- [ ] Delete "AUTO HHAHAHAHAHAH"
- [ ] Clean the broken characters in both drafts
- [ ] Decide what to do about Experiments 5, 6, and 7 having no results
- [ ] Decide P4's board wording, then make the script match
- [ ] Reconcile A5.3 between the left side and the script

**Professor's outstanding point**

- [ ] Rewrite Experiment 2's Learning to name the two parallel records

**Housekeeping**

- [ ] Update the "Currently sa Experiments" line to twelve assumptions
- [ ] Add A8.3, A8.4, A9.5 to the Staff assumptions column, or note why not
- [ ] Assemble the canvas fully from the drafts before recording, since the canvas currently lags behind
