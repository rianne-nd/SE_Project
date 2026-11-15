# Corrections and completion notes for the SRS draft

**For:** the Business Analyst
**From:** the project assistant, at the team's request
**Date:** November 16, 2026
**Subject:** the draft in this folder, `SRS-Draft-BA.md`

This note lists what to change and what is still missing, in priority order. The draft is about a quarter complete. Sections 1 and 1.1 and 1.2 are written and read well. Everything from 2.2 onward is still the template text.

---

## 1. Fix before this can be submitted

### 1.1 The real business name is in the document

The draft names the client directly. The project's standing rule is **Client A only**. Replace every instance.

- Section 1.1, first paragraph
- Section 1.2, the sentence beginning "Historically, Boracay Jade has relied on manual workflows"
- Section 1.2, "the customers of Boracay Jade"
- **The fishbone image itself**, `figures/figure-1.png`, which carries the business name in its subtitle

Every other file in the project already uses Client A.

### 1.2 Figure numbering

| In the draft | Should be |
|---|---|
| Figure R-1, Fishbone diagram | Figure R-1, Fishbone diagram, unchanged |
| Four images captioned Javelin Board, numbered R-2, R-3, R-4, R-5 | **One** figure, Figure R-2, Validation Board |
| Figure R-6, Use case diagram | **Figure R-3**, Use case diagram |
| Figure R-, Activity diagram | Figure R-5, Activity diagram |

The template's own list is R-1 Fishbone, R-2 Javelin Board, R-3 Use case, R-5 Activity, R-6 system block, R-7 system integration. The draft puts four board images where one belongs.

---

## 2. Sections that are still empty

| Section | State | What it needs |
|---|---|---|
| 2.1 Project perspective | Figure only | Prose naming the three actors and the six main functions |
| 2.2 User accounts and characteristics | **Empty table and the placeholder Explain customer** | The three accounts, Customer, Owner, and Staff, with how each is created and what each may do |
| 2.3 Project functions | Empty | The ten activity canvases, and Figure R-5 |
| 2.4 Operating environment | Template text only | **Table R-1, the 45 functional requirements, and Table R-2, the 30 non-functional requirements** |
| 2.5, 2.5.1, 2.5.2 | Template text only | The constraints, the risk register, and the assumptions and dependencies |
| 2.6 User documentation | Template text only | Training, and the manuals |
| 3.1 to 3.4 | Template text only | The four interface sections |
| 4 System features | Template text only | One subsection per functional requirement |
| 5 Business rules | Template text only | The rules from the interview synthesis |
| 6.1 Appendices | Intro only | The transcripts |

---

## 3. Content that needs a team decision

- **Full-capacity toggles** in 1.2 maps to FR-SC-06. That requirement was reopened when Owner and Staff were separated again. Confirm who may toggle a slot.
- **Live, color-coded slot availability badges** is S12.1. Confirm it is in scope.
- The draft says the board documents **thirteen** problems. The final board shows thirteen, so the number is right. Check it against the archived board after the cleanup.

---

## 4. A stray note in the guide

`SRS-Professor-Template.md` still contains the personal note "Idudulo k na langch". Harmless in a template, but keep it out of the submission.

---

## 5. What the assembled document does differently

`../SRS-Document.md` is the assembled version, built from `../SRS.md` as the fact hub. It keeps the template's structure, fills every section, and anonymizes the client. Treat it as an example of what the finished document can look like, then accept or reject each part.
