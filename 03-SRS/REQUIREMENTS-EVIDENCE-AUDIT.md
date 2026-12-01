# Requirements Evidence Audit

**What this file is.** A verification pass over all 45 functional requirements in `SRS.md` section 3. For each requirement it states where the evidence actually comes from, quotes or links the primary line, and flags every requirement that is inferred rather than stated. Built December 1, 2026 from the primary sources, not from the synthesis.

**Provenance classes, strongest first.**

1. **Board-tested.** The requirement realizes a solution the board pulled right, and the experiment has a recorded result. The chain runs client problem, to assumption, to solution, to experiment.
2. **Board-derived.** The requirement realizes a solution on the submitted board, with the experiment pending or the chain carrying no experiment. The board itself is interview-rooted, so these trace back to the client through the problems.
3. **Client statement.** The requirement formalizes something the client said directly, in the interview or the follow-up answers.
4. **Model-derived.** The requirement comes from the team's own diagrams or supports another requirement. It is a design inference, not a client or board statement. These are the flagged rows.
5. **Context-inferred.** The requirement generalizes a real client fact into a feature nobody asked for. The weakest evidence in the document. Flagged.

**Reading the anchors.** Board lines are the submitted board's transcription. Follow-up and Transcript lines are the client's own words. SRS lines are the requirement text. Every link jumps to the line.

---

## 1. Access control, AC

| ID | Provenance | Where it came from | Note |
|---|---|---|---|
| **FR-AC-01** Must | Model-derived | The approved use case model and the Login activity diagram. [SRS.md :208](SRS.md#L208) | **Inferred.** The client described the booking process but never stated login mechanics. The nearest client facts are role separation on the board, [Board :114](../Validation-Board/ValidationBoard-Transcription.md#L114), and the privacy restriction, [Follow-up :47](../01-Interview/FollowUpQuestions_AndAnswers.md#L47) |
| **FR-AC-02** Should | Model-derived | The team's recovery flow in the Login activity diagram. [SRS.md :209](SRS.md#L209) | **Inferred.** The client never described password recovery mechanics. The 2FA, resend, and cooldown additions are team additions recorded in UC-01 |
| **FR-AC-03** Must | Client statement | The privacy answer. "Payment records, guest information, contact details... should only be accessible to authorized people." [Follow-up :47](../01-Interview/FollowUpQuestions_AndAnswers.md#L47). Constraint at [SRS.md :210](SRS.md#L210) | Direct client statement. The role enum, Customer, Owner, Staff, is the team's implementation of it |
| **FR-AC-04** Must | Client statement, framed by the team | The same privacy answer, [Follow-up :47](../01-Interview/FollowUpQuestions_AndAnswers.md#L47). [SRS.md :211](SRS.md#L211) | The client stated the restriction. The RA 10173 citation is the team's legal framing, not a client statement |

## 2. Service catalog and availability, SC

| ID | Provenance | Where it came from | Note |
|---|---|---|---|
| **FR-SC-01** Should | Board-derived | P6, [Board :45](../Validation-Board/ValidationBoard-Transcription.md#L45), through A6.1 to S6.1, [Board :113](../Validation-Board/ValidationBoard-Transcription.md#L113). [SRS.md :217](SRS.md#L217) | Experiment 7 is pending, so the assumption is untested |
| **FR-SC-02** Could | Board-derived | P6, [Board :45](../Validation-Board/ValidationBoard-Transcription.md#L45), through A6.4 to S6.4, [Board :116](../Validation-Board/ValidationBoard-Transcription.md#L116). [SRS.md :218](SRS.md#L218) | S6.4 carries the canvas label correction, recorded in the transcription |
| **FR-SC-03** Should | Board-derived | P6, [Board :45](../Validation-Board/ValidationBoard-Transcription.md#L45), through A6.2 to S6.2, [Board :114](../Validation-Board/ValidationBoard-Transcription.md#L114). [SRS.md :219](SRS.md#L219) |  |
| **FR-SC-04** Should | Board-derived | P12, [Board :48](../Validation-Board/ValidationBoard-Transcription.md#L48), through A12.1 to S12.1, [Board :122](../Validation-Board/ValidationBoard-Transcription.md#L122). [SRS.md :220](SRS.md#L220) |  |
| **FR-SC-05** Should | Board-derived | P3, [Board :40](../Validation-Board/ValidationBoard-Transcription.md#L40), through A3.2 to S3.2, [Board :91](../Validation-Board/ValidationBoard-Transcription.md#L91). [SRS.md :221](SRS.md#L221) |  |
| **FR-SC-06** Should | Board-derived | P12, [Board :48](../Validation-Board/ValidationBoard-Transcription.md#L48), through A12.3 to S12.3, [Board :124](../Validation-Board/ValidationBoard-Transcription.md#L124). [SRS.md :222](SRS.md#L222) |  |
| **FR-SC-07** Should | Model-derived | Supports FR-SC-04, rooted in A12.1. [SRS.md :223](SRS.md#L223) | **Inferred.** The derived-availability rule is an engineering decision. No client or board statement says availability must be computed rather than entered |

## 3. Booking intake and records, BK

| ID | Provenance | Where it came from | Note |
|---|---|---|---|
| **FR-BK-01** Must | Board-tested | P5, [Board :44](../Validation-Board/ValidationBoard-Transcription.md#L44), through A5.2 to S5.2, [Board :111](../Validation-Board/ValidationBoard-Transcription.md#L111). Experiment 9, [Board :179](../Validation-Board/ValidationBoard-Transcription.md#L179), 3 of 5 persevere. [SRS.md :229](SRS.md#L229) |  |
| **FR-BK-02** Must | Board-tested | P10, [Board :46](../Validation-Board/ValidationBoard-Transcription.md#L46), through A10.3 to S10.3, [Board :119](../Validation-Board/ValidationBoard-Transcription.md#L119). Experiment 8, [Board :178](../Validation-Board/ValidationBoard-Transcription.md#L178), 4 of 5 persevere. [SRS.md :230](SRS.md#L230) |  |
| **FR-BK-03** Must | Board-tested | P2, [Board :37](../Validation-Board/ValidationBoard-Transcription.md#L37), through A2.1 to S2.1, [Board :77](../Validation-Board/ValidationBoard-Transcription.md#L77). Experiment 2, [Board :172](../Validation-Board/ValidationBoard-Transcription.md#L172), 100 percent persevere. [SRS.md :231](SRS.md#L231) |  |
| **FR-BK-04** Must | Board-derived | P3, [Board :40](../Validation-Board/ValidationBoard-Transcription.md#L40), through A3.1 to S3.1, [Board :90](../Validation-Board/ValidationBoard-Transcription.md#L90). [SRS.md :232](SRS.md#L232) | Experiment 5 is pending, so the assumption is untested |
| **FR-BK-05** Should | Board-derived | P8, [Board :42](../Validation-Board/ValidationBoard-Transcription.md#L42), through A8.1 to S8.1, [Board :93](../Validation-Board/ValidationBoard-Transcription.md#L93). [SRS.md :233](SRS.md#L233) | The experiment 11 conflict touches the A8 pair, recorded in SRS section 8.1 |
| **FR-BK-06** Should | Board-derived | P2, [Board :37](../Validation-Board/ValidationBoard-Transcription.md#L37), through A2.3 to S2.3. [SRS.md :234](SRS.md#L234) |  |
| **FR-BK-07** Must | Board-tested | P8, [Board :42](../Validation-Board/ValidationBoard-Transcription.md#L42), through A8.2 to S8.2, [Board :94](../Validation-Board/ValidationBoard-Transcription.md#L94). Experiment 11, [Board :181](../Validation-Board/ValidationBoard-Transcription.md#L181), persevere. [SRS.md :235](SRS.md#L235) | **Conflict.** The board says experiment 11 tested A8.4 with S8.4. Recorded in SRS section 8.1 for the team |
| **FR-BK-08** Should | Board-derived | P4, [Board :41](../Validation-Board/ValidationBoard-Transcription.md#L41), through A4.1 to S4.1, [Board :92](../Validation-Board/ValidationBoard-Transcription.md#L92). [SRS.md :236](SRS.md#L236) | **Conflict.** S4.1 exists in two versions, the red-dot indicator on the final left side and the structured-field entry on the deck. Recorded in SRS section 8.1 |
| **FR-BK-09** Must | Board-derived, plus a client process statement | P4, [Board :41](../Validation-Board/ValidationBoard-Transcription.md#L41), and the client process fact that staff record most bookings. [SRS.md :237](SRS.md#L237) | Deliberately canvas-less. Uses the same form and validation as FR-BK-01 |

## 4. Schedule updates and notifications, UP

| ID | Provenance | Where it came from | Note |
|---|---|---|---|
| **FR-UP-01** Must | Board-derived | P9, [Board :43](../Validation-Board/ValidationBoard-Transcription.md#L43), through A9.1 to S9.1, [Board :95](../Validation-Board/ValidationBoard-Transcription.md#L95). [SRS.md :243](SRS.md#L243) | Its canvas, the retired R-5.3c, is a pending team decision in SRS section 8.1 |
| **FR-UP-02** Must | Board-derived | P9, [Board :43](../Validation-Board/ValidationBoard-Transcription.md#L43), through A9.3 to S9.3, [Board :97](../Validation-Board/ValidationBoard-Transcription.md#L97). [SRS.md :244](SRS.md#L244) | Same canvas caveat |
| **FR-UP-03** Should | Board-derived | P9, [Board :43](../Validation-Board/ValidationBoard-Transcription.md#L43), through A9.2 to S9.2, [Board :96](../Validation-Board/ValidationBoard-Transcription.md#L96). [SRS.md :245](SRS.md#L245) | Same canvas caveat |
| **FR-UP-04** Must | Board-tested | P7, [Board :38](../Validation-Board/ValidationBoard-Transcription.md#L38), through A7.1 to S7.1, [Board :80](../Validation-Board/ValidationBoard-Transcription.md#L80). Experiment 3, [Board :173](../Validation-Board/ValidationBoard-Transcription.md#L173), persevere, more than 6 bookings affected. [SRS.md :246](SRS.md#L246) | Same canvas caveat |
| **FR-UP-05** Should | Board-derived | P7, [Board :38](../Validation-Board/ValidationBoard-Transcription.md#L38), through A7.2 to S7.2, [Board :81](../Validation-Board/ValidationBoard-Transcription.md#L81). [SRS.md :247](SRS.md#L247) | Deliberately canvas-less. See SRS UC-07 |
| **FR-UP-06** Should | Board-derived | P11, [Board :47](../Validation-Board/ValidationBoard-Transcription.md#L47), through A11.1 to S11.1, [Board :120](../Validation-Board/ValidationBoard-Transcription.md#L120). [SRS.md :248](SRS.md#L248) |  |
| **FR-UP-07** Should | Board-derived | P11, [Board :47](../Validation-Board/ValidationBoard-Transcription.md#L47), through A11.2 to S11.2, [Board :121](../Validation-Board/ValidationBoard-Transcription.md#L121). [SRS.md :249](SRS.md#L249) |  |
| **FR-UP-08** Should | Board-derived | P12, [Board :48](../Validation-Board/ValidationBoard-Transcription.md#L48), through A12.2 to S12.2, [Board :123](../Validation-Board/ValidationBoard-Transcription.md#L123). [SRS.md :250](SRS.md#L250) |  |
| **FR-UP-09** Must | Model-derived | The team's Authenticate Access swimlane, send email notifying customer of booking status. Supports FR-BK-07. [SRS.md :251](SRS.md#L251) | **Inferred.** No board or client statement names an approval or rejection email. It completes the FR-BK-07 loop and rides on the open email-channel assumption AS-01 |

## 5. Cancellation and advisory, CX

| ID | Provenance | Where it came from | Note |
|---|---|---|---|
| **FR-CX-01** Must | Board-derived | P13, [Board :39](../Validation-Board/ValidationBoard-Transcription.md#L39), through A13.3 to S13.3, [Board :84](../Validation-Board/ValidationBoard-Transcription.md#L84). [SRS.md :257](SRS.md#L257) | Canvas caveat applies |
| **FR-CX-02** Must | Board-tested | P13, [Board :39](../Validation-Board/ValidationBoard-Transcription.md#L39), through A13.1 to S13.1, [Board :82](../Validation-Board/ValidationBoard-Transcription.md#L82). Experiment 10, [Board :180](../Validation-Board/ValidationBoard-Transcription.md#L180), 0 percent pivot, which reshaped it from computing refunds to tracking them. [SRS.md :258](SRS.md#L258) | Canvas caveat applies |
| **FR-CX-03** Must | Board-derived | P13, [Board :39](../Validation-Board/ValidationBoard-Transcription.md#L39), through A13.3, with the client's cost of untangling package itineraries. [SRS.md :259](SRS.md#L259) | Canvas caveat applies |
| **FR-CX-04** Should | Model-derived | Supports FR-CX-01, rooted in A13.3. [SRS.md :260](SRS.md#L260) | **Inferred.** The resolved-state rule extends FR-CX-01. No client or board statement states it |

## 6. Payments, PY

| ID | Provenance | Where it came from | Note |
|---|---|---|---|
| **FR-PY-01** Must | Board-tested | P10, [Board :46](../Validation-Board/ValidationBoard-Transcription.md#L46), through A10.3 to S10.3, [Board :119](../Validation-Board/ValidationBoard-Transcription.md#L119). Experiment 8, [Board :178](../Validation-Board/ValidationBoard-Transcription.md#L178), 4 of 5 persevere. [SRS.md :266](SRS.md#L266) |  |
| **FR-PY-02** Should | Board-derived | P10, [Board :46](../Validation-Board/ValidationBoard-Transcription.md#L46), through A10.2 to S10.2, [Board :118](../Validation-Board/ValidationBoard-Transcription.md#L118). [SRS.md :267](SRS.md#L267) | Experiment 6 is pending. The BA chat messages, [BA chat](../01-Interview/BA-Chat-Client-Messages.md), now clarify the channel. The proof uploaded would be proof of payment to the hotel |
| **FR-PY-03** Should | Board-derived | P10, [Board :46](../Validation-Board/ValidationBoard-Transcription.md#L46), through A10.1 to S10.1, [Board :117](../Validation-Board/ValidationBoard-Transcription.md#L117). [SRS.md :268](SRS.md#L268) | The BA chat messages refine where the proof goes. The hotel account, not the business |
| **FR-PY-04** Should | Board-derived, plus a client statement | P10, [Board :46](../Validation-Board/ValidationBoard-Transcription.md#L46), through A10.1, with the client statement that staff record cash collection by hand, [Follow-up :67](../01-Interview/FollowUpQuestions_AndAnswers.md#L67). [SRS.md :269](SRS.md#L269) |  |
| **FR-PY-05** Must | Client statement, board-tested | The client's payment passage, [Transcript :118](../01-Interview/InterviewTranscript.md#L118), and the scam rationale, [Follow-up :31](../01-Interview/FollowUpQuestions_AndAnswers.md#L31). Experiment 10, [Board :180](../Validation-Board/ValidationBoard-Transcription.md#L180), 0 percent pivot, confirmed it. [SRS.md :270](SRS.md#L270) | Constraint class. The system records the hotel deposit, it never processes payments |

## 7. Inquiries and communication, IQ

| ID | Provenance | Where it came from | Note |
|---|---|---|---|
| **FR-IQ-01** Should | Board-derived | P1, [Board :36](../Validation-Board/ValidationBoard-Transcription.md#L36), through A1.1 to S1.1, [Board :74](../Validation-Board/ValidationBoard-Transcription.md#L74). [SRS.md :276](SRS.md#L276) |  |
| **FR-IQ-02** Could | Board-derived | P5, [Board :44](../Validation-Board/ValidationBoard-Transcription.md#L44), through A5.3 to S5.3, [Board :112](../Validation-Board/ValidationBoard-Transcription.md#L112). [SRS.md :277](SRS.md#L277) |  |
| **FR-IQ-03** Could | Board-derived | P6, [Board :45](../Validation-Board/ValidationBoard-Transcription.md#L45), through A6.3 to S6.3, [Board :115](../Validation-Board/ValidationBoard-Transcription.md#L115). [SRS.md :278](SRS.md#L278) |  |
| **FR-IQ-04** Should | Context-inferred | The channel fact is real, guests reach the business on Facebook, Messenger, and TikTok, [Transcript :40](../01-Interview/InterviewTranscript.md#L40). [SRS.md :279](SRS.md#L279) | **Inferred, the weakest evidence in the document.** No client statement asks for mobile optimization. The team generalized the mobile channel into a layout rule. Could priority reflects this |

## 8. Dashboards and monitoring, DB

| ID | Provenance | Where it came from | Note |
|---|---|---|---|
| **FR-DB-01** Must | Board-derived | P1, [Board :36](../Validation-Board/ValidationBoard-Transcription.md#L36), through A1.2 to S1.2, [Board :75](../Validation-Board/ValidationBoard-Transcription.md#L75). [SRS.md :285](SRS.md#L285) | Deliberately canvas-less. A screen, not a flow. See SRS UC-04 |
| **FR-DB-02** Should | Board-derived | P1, [Board :36](../Validation-Board/ValidationBoard-Transcription.md#L36), through A1.3 to S1.3. [SRS.md :286](SRS.md#L286) | Deliberately canvas-less. See SRS UC-04 |
| **FR-DB-03** Should | Model-derived | Supports FR-CX-01 and FR-CX-04, rooted in A7.1. [SRS.md :287](SRS.md#L287) | **Inferred.** The grouped advisory view extends FR-CX-01. Canvas caveat applies |

---

## 9. The non-functional requirements, as a group

The 30 NFRs are **team-chosen engineering constraints**, per the course rule that the team selects which NFRs matter. They are not client-stated requirements, so this audit does not trace them one by one. Where a client fact anchors one, it is named in the requirement's rationale.

Anchored examples. NFR-PRIV-01 cites RA 10173 and the privacy answer, [Follow-up :47](../01-Interview/FollowUpQuestions_AndAnswers.md#L47). NFR-PRIV-05 protects the manifest fields the client listed, [Transcript :126](../01-Interview/InterviewTranscript.md#L126). NFR-REL-03 exists because six requirements ride on the open email assumption AS-01. NFR-USA-03 carries S6.2's progress indicator. The rest, performance targets, hashing, TLS, portability, maintainability, are standard practice selected by the team.

## 10. Summary counts

| Provenance class | Count | Requirements |
|---|---|---|
| Board-tested, experiment completed | 8 | FR-BK-01, FR-BK-02, FR-BK-03, FR-BK-07, FR-UP-04, FR-CX-02, FR-PY-01, FR-PY-05 |
| Board-derived, experiment pending or none | 28 | FR-SC-01 to FR-SC-06, FR-BK-04 to FR-BK-06, FR-BK-08, FR-BK-09, FR-UP-01 to FR-UP-03, FR-UP-05 to FR-UP-08, FR-CX-01, FR-CX-03, FR-PY-02 to FR-PY-04, FR-IQ-01 to FR-IQ-03, FR-DB-01, FR-DB-02 |
| Client statement, direct | 2 | FR-AC-03, FR-AC-04 |
| Model-derived, inferred | 6 | FR-AC-01, FR-AC-02, FR-SC-07, FR-CX-04, FR-DB-03, FR-UP-09 |
| Context-inferred | 1 | FR-IQ-04 |

**Open evidence conflicts that touch this audit.** Experiment 11 tested A8.4 on the board but the chain records A8.2, affecting FR-BK-05 and FR-BK-07. S4.1 exists in two versions, affecting FR-BK-08. Both are recorded in `SRS.md` section 8.1. The retired R-5.3c canvas leaves nine requirements, FR-UP-01 to FR-UP-04, FR-CX-01 to FR-CX-04, and FR-DB-03, without a canvas pending the team's decision.
