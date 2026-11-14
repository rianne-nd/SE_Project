# Responsible Use of AI in Software Engineering Documents

**Gemini and ChatGPT as assistive tools for documentation and client interview preparation. AI assists. Humans analyze, decide, verify, and remain accountable.**

---

## Why Responsible AI Use Matters

Software Engineering projects are built on real client relationships. Every document, transcript, test result, and requirement must represent what actually happened — not what an AI tool generated on its own. That expectation rests on four pillars.

### Integrity

Project outputs — requirements, designs, and reports — must accurately represent work that was actually performed. AI may improve how something is expressed; it must never manufacture evidence that an activity occurred.

### Accountability

AI tools are never authors, analysts, or team members. Responsibility for every submitted document stays with the student proponents, regardless of how much AI assistance was used.

### Confidentiality

Client data is protected by University policy and the Data Privacy Act of 2012. Passwords, records, and proprietary documents should never reach an external AI platform unless specifically authorized.

### Transparency

Significant AI use must be disclosed — the tool, purpose, and extent — and every output must be verified against the client and the approved project documents before it is trusted.

---

## AI Assists. It Does Not Replace.

Whether it is Gemini supporting project documentation, or ChatGPT helping shape interview questions, the same rule governs both: AI use shall support — never replace — the team's own application of Software Engineering principles.

### What AI CAN help with

- Improving grammar, clarity, and structure
- Rewriting closed or leading questions as open-ended ones
- Explaining SE concepts and technical terminology
- Suggesting test cases and document structures for review
- Transcribing authorized client interviews

### What AI can NEVER be

- An author, analyst, or project team member
- A source of approved requirements
- A substitute for listening and follow-up in the interview
- A validator on the client's behalf

> "Responsibility for all submitted work remains with the student proponents."

---

## Two Tools, Two Strengths

Both tools follow the same rules of responsible use — but each fits a different documentation task. For now, neither is authorized for code generation or debugging.

### GEMINI — Documentation support

- Reviewing SE documents for clarity & consistency
- Improving grammar, structure, and readability
- Suggesting test case documentation for QA to validate
- Transcribing authorized client interview recordings

### CHATGPT — Requirements-gathering interview prep

- Turning vague prompts into focused, contextual ones
- Rewriting closed or leading questions as open-ended
- Organizing questions by Business → Requirements
- Reviewing a draft questionnaire the team already wrote

---

## Appropriate Uses, Across Both Tools

1. **Grammar & Clarity** — Improve writing, organization, and readability.
2. **Rephrasing** — Reword requirements or questions without changing meaning.
3. **Document Review** — Check SE documents for clarity and consistency.
4. **Summarizing** — Condense information the team already gathered.
5. **Concept Explainer** — Clarify SE concepts and technical terms.
6. **Formatting Ideas** — Suggest structures, tables, and diagrams for SE documents.
7. **Test Case Ideas** — Suggest scenarios to document for QA to review.
8. **Interview Transcription** — Transcribe authorized client recordings.
9. **Question Design** — Turn vague prompts into focused, open-ended questions.
10. **Critiquing Drafts** — Review team-prepared work, not just generate new work.

---

## Sort It: Appropriate or Not?

**Activity (5 minutes):** For each action below, decide — is this an APPROPRIATE use of AI, or does it cross a line? Be ready to justify one answer.

| Item | Action |
| :--- | :--- |
| A | Uploading the client's production database to ask AI to "clean it up." |
| B | Asking AI to reword a client-approved requirement for the SRS. |
| C | Prompting AI with "Give me interview questions for an inventory system" with no context. |
| D | Using Gemini to transcribe a client interview the client agreed to record. |
| E | Having ChatGPT draft a plausible client answer because the interview ran short on time. |
| F | Asking AI to review a questionnaire the team already drafted for leading questions. |

---

## Preparing Better Interview Questions

### ❌ Vague prompt, closed question

> "Give me interview questions for an inventory system."
>
> "Do you want an inventory notification feature?"

### ✅ Context + open-ended

> "We are SE students conducting our first interview with a small retail business... suggest open-ended questions about their workflow, people, documents, and problems. Do not assume features."
>
> "What happens when the quantity of an item becomes low?"

Give AI the interview's purpose and context before asking for questions. Then favor open-ended phrasing — it lets the client describe the actual process instead of a Yes/No answer that already assumes a feature.

---

## Ask About Process Before Product

Understand the business and current operations before discussing possible system features. AI can help organize questions along this sequence.

**Sequence:** Business → Process → People → Data → Problems → Requirements

| Category | Sample Question |
| :--- | :--- |
| **BUSINESS** | "Can you describe the main services or transactions handled by your organization?" |
| **PROCESS** | "What happens from the time a customer places an order until the transaction is completed?" |
| **PEOPLE** | "Who is responsible for each part of this process?" |
| **DATA** | "What information do you record during a transaction?" |
| **PROBLEMS** | "Which parts of the current process usually cause delays or errors?" |
| **REQUIREMENTS** | "What information or functions would help you perform this process more efficiently?" |

---

## AI-Assisted Transcription of Client Interviews

**Before recording begins, the interviewee must be told:**

- The interview will be recorded
- The recording supports SE requirements gathering
- An AI transcription tool may process the recording
- The transcript will be used to document requirements
- Recording & transcript will be protected and retained only as necessary

> ### NO CONSENT TO RECORD?
> ### NO RECORDING.

The interview may still proceed through conventional note-taking, subject to applicable project requirements.

Also avoid recording passwords, credentials, or financial data. Anonymize sensitive content in transcripts whenever practicable.

---

## The Full Requirements Pipeline

From an AI-assisted question to a validated requirement, nothing skips human review — or the client.

**Pipeline:** Prepare Questions → Client Interview → Recording & Transcription → Human Verification → Requirements Analysis → SRS → Client Validation

AI may touch three points in this chain — helping prepare the questions, transcribing the recording, and organizing the analysis. Every other link is entirely human: conducting the interview, verifying the transcript, and validating the final requirement with the client.

> A requirement suggested or inferred by AI does not become a system requirement until it has been reviewed by the project team and validated by the client.

---

## Don't Let AI Invent Requirements — or Evidence

### ❌ Leading / Assumptive

> "Should the system automatically send SMS notifications when inventory reaches the reorder level?"

Assumes notifications are needed, that SMS is appropriate, and that reorder levels are used — none of which the client has said.

### ✅ Open-ended

> "How do you currently determine when additional stock needs to be ordered?"

The same trap appears elsewhere in the SDLC: AI drafting UAT results before testing happened, inventing a client quote for meeting minutes, or fabricating a citation. The pattern is identical — AI fills a gap with something plausible instead of something real.

> **AI may suggest. The client provides the answers. The team analyzes. The client validates.**

---

## Prohibited Uses of AI

| ❌ | ❌ | ❌ | ❌ |
| :--- | :--- | :--- | :--- |
| Fabricate interviews or transcripts | Generate fictitious client responses | Invent requirements as "client-approved" | Fabricate business processes |
| Create false minutes or records | Generate results for tests never run | Fabricate UAT results or approvals | Fabricate references or citations |

**Also prohibited:** uploading confidential client information without authorization, circumventing academic integrity or data-privacy requirements, and submitting AI-generated work the team cannot explain, verify, or defend.

> AI shall never be used to create evidence that an SDLC activity occurred when it was not actually performed.

---

## Protecting Client & Confidential Information

Instead of writing full identifying detail, describe only what the task needs:

| ❌ Too specific | ✅ Generalized |
| :--- | :--- |
| "ABC Company at [complete address] has the following confidential process..." | "A small retail business currently records inventory transactions manually..." |

### Never upload to any AI tool:

| ❌ | ❌ | ❌ | ❌ |
| :--- | :--- | :--- | :--- |
| Usernames & passwords | Customer & employee records | Financial / payment information | Proprietary client documents |
| API keys & credentials | Government ID numbers | Production databases | Confidential meeting notes or minutes |

> If the AI tool does not need the actual information to perform the task, do not provide the actual information.

---

## Verify Everything, Every Time

One master checklist covers both AI-assisted documents and AI-assisted interview questions.

- Is it accurate, complete, and relevant to our objective?
- Can a non-technical client understand it?
- Is it neutral — or does it suggest an answer or assume a feature?
- Is it consistent with the SRS, SDD, and other approved documents?
- Are citations and references correct?
- Does it avoid confidential or unnecessary personal information?
- Is it free of fabricated, inferred, or unsupported claims?
- Are any items repetitive or asking for information we don't need?

*Items that fail these checks should be revised or removed before they reach the client or the final report.*

---

## TRANSPARENCY IS NOT OPTIONAL

### Disclose Honestly

Significant use of Gemini, ChatGPT, or any AI tool must be disclosed — identifying the tool, purpose, and extent of use, and confirming outputs were reviewed and validated.

### SAMPLE AI USAGE DISCLOSURE

> "Google Gemini and ChatGPT were used to assist in transcribing authorized client interviews, preparing and reviewing interview questions, and improving the organization, grammar, and clarity of selected portions of the project documentation. The project proponents reviewed, verified, corrected, and validated all AI-assisted outputs and assume full responsibility for the accuracy and integrity of the final project documentation."

*Disclosure never transfers responsibility to the AI provider. It exists so instructors, clients, and teammates can trust exactly how much of the work was human judgment and how much was AI assistance — and students remain accountable for every submitted artifact either way.*

---

## The Responsible AI Practice Framework

1. **ASK** — Use AI for a clearly defined documentation task — a report, a document review, an interview question set.
2. **CHECK** — Examine the output for errors, hallucinations, and invented assumptions.
3. **MODIFY** — Adapt the output to fit the actual client, process, and project.
4. **VERIFY** — Confirm against the client, approved documents, or authoritative sources.
5. **DISCLOSE** — Acknowledge significant AI assistance per University policy.

> AI can assist the Software Engineering process, but it cannot perform the process on behalf of the project team.

---

## Humans Decide. AI Assists.

| Role | Responsibility |
| :--- | :--- |
| **Client** | Provides and validates requirements. |
| **Students / Business Analyst** | Analyze the business and prepare documentation and questions. |
| **Systems Analyst** | Translates requirements into design documentation. |

> Do not ask AI what your client needs. Use it to help you ask better questions, write clearer documents, and check your own work — so you can discover and prove what your client actually needs.