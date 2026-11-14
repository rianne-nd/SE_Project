# Teaching Responsible AI Use Across the Software Engineering Curriculum

**Seven AI tools, one Waterfall pipeline, and a single rule: AI assists — students remain responsible for requirements, design, code, testing, and documentation.**

---

## Different Tools for Different SDLC Activities

Rather than presenting every AI tool as an alternative to ChatGPT, students learn each tool for the SE activity it actually fits — requirements analysis, coding, research, or visual design.

### The framework

> "AI assists; students remain responsible for requirements, design decisions, code, testing, and documentation."

This single sentence governs how every tool on the next slide gets used — regardless of how capable it is.

### What this looks like in practice

- Documentation tools for requirements & writing
- GitHub Copilot for coding — and only coding
- Elicit for academic journal and paper research
- Canva for diagrams and visual documentation
- Gemini to stay grounded in approved documents

---

## The AI Tool Landscape

| AI Tool | Best SE Use | What Students Learn |
| :--- | :--- | :--- |
| **ChatGPT** | Requirements, documentation, diagrams, code explanation, test cases | General AI-assisted SE work |
| **GitHub Copilot** | Coding, debugging, code explanation, refactoring | Responsible AI-assisted programming |
| **Gemini** | Requirements/document analysis, brainstorming, documentation, working from SRS, references, and client documents | Working with documents and alternative AI outputs |
| **Microsoft Copilot** | Word/Office-based documentation, summaries, presentations | AI-assisted technical documentation |
| **Claude** | Reviewing long SRS/SDD documents, requirements consistency, technical writing | Document analysis and critique |
| **Elicit** | Academic journal and paper research, literature summaries, citation discovery | AI-assisted academic literature review |
| **Canva** | UI concepts, diagrams, presentations, visual documentation | AI-assisted visual communication |

*No single tool covers the whole SDLC — and that's intentional. Matching the tool to the task is itself part of what students are learning.*

---

## The Four Key Activities

1. **Documentation & Analysis**  
   ChatGPT · Gemini · Microsoft Copilot · Claude  
   *Requirements, SRS/SDD review, summaries, technical writing*

2. **Coding**  
   GitHub Copilot  
   *Writing, explaining, debugging, and refactoring source code*

3. **Research**  
   Elicit  
   *Academic journal and paper research, with citations back to the source literature*

4. **Visual Communication**  
   Canva  
   *UI concepts, diagrams, and presentation design*

---

## GitHub Copilot: Assisted vs. Generated

Copilot is introduced deliberately because it teaches the difference between AI-assisted coding and AI-generated coding.

### AI-ASSISTED
Copilot as a learning companion: it suggests, the student traces the logic, tests it, and can explain why it works.

### AI-GENERATED
Copilot as an autopilot: code is accepted and committed without understanding — what GitHub Education explicitly warns against.

Verified students can obtain Copilot Student access through GitHub Education, configured as a learning companion rather than a code generator.

> AI may assist Developers in writing, explaining, debugging, reviewing, and improving source code. However, Developers remain responsible for all code committed to the project repository and must be able to explain, modify, test, and defend any AI-assisted code used in the system.

---

## TOOL SPOTLIGHT: Gemini: Document-Grounded Work

Pedagogically valuable because the course already teaches students to work from approved documentation — not invented ideas. Uploading the actual SRS, SDD, or client documents keeps Gemini's answers anchored to what was really approved.

### EXAMPLE PROMPT
> "Using only the attached SRS, identify the functional requirements related to inventory transactions."

Naming the source document in the prompt — and attaching it — keeps Gemini from filling gaps with plausible-sounding invention the way an ungrounded chatbot answer can. It reinforces a core Waterfall principle instead of undermining it.

> AI should work from approved requirements — not invent new ones.

---

## ONE INTEGRATED APPROACH, NOT ONE "AI LESSON"

### Teaching AI Across the Waterfall SDLC

Responsible AI use is woven through every phase — with documentation support running continuously alongside it.

**Waterfall Phases:**  
Requirements → Design → Coding → Testing → Deployment

**DOCUMENTATION** — runs continuously, not as a single phase: grammar, organization, summaries, and technical explanations throughout.

> Students may use AI to assist in creating Software Engineering artifacts, but AI shall not replace the analysis, decision-making, coding responsibility, testing responsibility, and professional judgment expected of the project team.

---

## AI's Role vs. Human Responsibility, by Stage

| SDLC Stage | What AI May Do | What Stays Human |
| :--- | :--- | :--- |
| **Requirements** | Multiple tools (ChatGPT, Gemini, Claude) generate outputs from the same fictional requirement, for comparison. | Identify hallucinated requirements; confirm real ambiguities with the client. |
| **Design** | Critiques an ERD, suggests UI improvements, explains design alternatives. | Students make the final design decision. |
| **Coding** | GitHub Copilot suggests code. | Developer understands, tests, and can defend the code. |
| **Testing** | Proposes test cases, boundary conditions, and invalid inputs. | QA determines the actual test cases and executes them. |
| **Documentation** | Assists with grammar, organization, summaries, and technical explanations. | Final SRS, SDD, SPMP, and Test Plan must represent the real project. |

*Notice the pattern: AI's column always widens the set of options. The human column always makes the final call.*

---

## Comparing AI Outputs — and Spotting the Gaps

Same fictional requirement given to three tools: *"The system shall automatically apply a loyalty discount to returning customers."*

### ChatGPT
Assumes a tiered discount schedule (5% / 10% / 15%) that was never specified.

### Gemini
Assumes a loyalty-points redemption system the client never described.

### Claude
Flags that "returning customer" is undefined and asks for clarification instead of guessing.

The student's task: sort each output into "hallucinated — discard" or "plausible — confirm with the client." Only Claude's clarifying question moves the requirement forward without inventing anything.

---

## From ERD Critique to Tested Code

### DESIGN
AI reviews an ERD for a library system and flags a missing foreign key between Loan and Member, suggesting a normalized Fine table.

The Systems Analyst evaluates the suggestion and makes the final call — AI critiques, it doesn't decide.

### CODING
Copilot suggests a formula for calculating overdue fines on a loan record.

The Developer traces the logic, tests same-day returns and multi-day loans, and can explain why it works before committing it.

*Why this pairing matters: design and coding sit back-to-back in Waterfall, and AI's role narrows at each step — broad critique during Design, a single targeted suggestion during Coding, with human judgment closing the gap both times.*

---

## WORKED EXAMPLE • TESTING & DOCS

### Proposed Cases vs. Executed Tests

### TESTING
For a "max 5 items per order" rule, AI proposes boundary values: 0 items, 5 items, 6 items, and a negative quantity.

QA decides which proposed cases actually need automated tests, writes them, and executes them.

### DOCUMENTATION
AI cleans up the grammar and structure of the Test Plan's introduction section.

The pass/fail counts and defect list still must reflect exactly what QA actually ran — AI cannot generate results.

*The common thread: AI can widen the set of possibilities — more boundary cases, cleaner prose — but only a human can confirm what actually happened. A proposed test case is not a result; a well-written paragraph is not a real defect count.*

---

## The Official AI Policy

The use of Artificial Intelligence (AI) tools in Software Engineering Projects is permitted, provided such use complies with the UST Guidelines on Integrity in Research and Publication, the Intellectual Property Code (RA 8293), the Data Privacy Act of 2012 (RA 10173), and all applicable University policies on academic integrity and responsible use of technology.

AI tools are intended to assist students throughout the development process and shall not replace the students' own analysis, design decisions, programming, testing, documentation, or professional judgment.

**Officially named tools under this policy:**

- ChatGPT
- Gemini
- Claude
- Microsoft Copilot
- GitHub Copilot
- Elicit
- *"...and similar systems"*

*This is the actual, binding policy for SE1 and SE2 — not a recommendation. Every tool discussed in this deck is used within these terms.*

---

## Appropriate Uses, Per the Manual

Students may use AI tools for activities such as:

- ✅ Brainstorming project ideas and possible software solutions
- ✅ Improving grammar, clarity, and technical writing
- ✅ Generating sample test cases and test data
- ✅ Explaining software engineering concepts and programming techniques
- ✅ Refining software requirements and documentation
- ✅ Assisting in code generation, debugging, and code explanation
- ✅ Creating diagrams, illustrations, or presentation materials

*All project outputs remain the sole responsibility of the development team. AI-generated content must be critically reviewed, validated, modified, and verified before it goes into any deliverable.*

---

## What the Policy Prohibits

- ❌ Fabricate or falsify client requirements, documentation, software artifacts, test results, defect reports, or project records
- ❌ Generate fictitious interview responses, client feedback, UAT results, evaluation forms, or acceptance reports
- ❌ Produce source code students do not understand or cannot explain during demonstrations or oral defenses
- ❌ Upload confidential client info, proprietary documents, source code, databases, credentials, or personal data to public AI platforms without the client's explicit authorization
- ❌ Circumvent academic integrity policies by submitting AI-generated work as one's own without substantial human contribution or proper disclosure

*Failure to disclose significant AI assistance, misuse, fabrication, or unauthorized disclosure of confidential client information may result in academic or disciplinary action.*

---

## REQUIRED WHENEVER AI SUBSTANTIALLY CONTRIBUTES

### The AI Usage Disclosure Statement

Whenever AI has substantially contributed to a document, source code, diagram, presentation, or other artifact, the disclosure statement must identify:

- Name of the AI tool used
- Version or model (if known)
- Brief description of how the tool was used
- Developer or provider
- Purpose of use
- Statement that outputs were reviewed, validated, and approved by the team

> AI tools shall not be credited as project authors, developers, or contributors. The project team shall remain fully accountable for the originality, accuracy, completeness, legality, and integrity of all submitted work.

---

## Ownership and Confidentiality

### During development
Students are recognized as the project developers and authors of the software system throughout the SDLC.

### Client data
All client information is confidential — used solely for developing, testing, implementing, and maintaining the approved system. Anonymized or sample data is encouraged whenever practicable.

### At Project Sign-Off
The client becomes the owner of the deployed system and its deliverables. Students continue to be recognized as the original developers and authors under RA 8293.

### Portfolio use
Students may include the project in their academic portfolio, provided no confidential business information, trade secrets, or personal data is disclosed without the client's written authorization.

---

## Five Verbs Students Can Actually Remember

1. **ASK** – Ask AI for assistance.
2. **CHECK** – Check whether the output is correct.
3. **MODIFY** – Modify it to fit the actual project.
4. **TEST** – Test anything that affects the software.
5. **DISCLOSE** – Disclose via the required AI Usage Disclosure Statement.

*A quick way to hold the official AI Policy in mind — it applies identically whether the tool is ChatGPT, Copilot, or Elicit.*

---

## The Governing Principle

The use of AI shall support — not replace — the learning objectives of Software Engineering 1 and 2. Students are expected to demonstrate mastery of software engineering principles, system analysis and design, development, testing, documentation, and professional practice, regardless of the AI tools used.

### On assessment:
Students should never be evaluated on whether they avoided AI. They should be evaluated on whether they used it responsibly — and can explain and defend what they produced. This is not just guidance — it is the official AI Policy of the SE Manual (v3_2026), grounded in RA 8293 and RA 10173.

**ASK → CHECK → MODIFY → TEST → DISCLOSE**