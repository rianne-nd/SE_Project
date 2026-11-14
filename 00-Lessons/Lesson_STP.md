# Lesson: the Software Test Plan, Module 7

**What this file is.** The cleaned notes from the Module 7 class on the Software Test Plan (STP), given on Friday, November 13, 2026. Cross-checked against the SE Manual VER3_2026, Appendix D, which is the STP template our submission follows.

**One flag first.** The class note recorded "Appendix B" for the STP. In SE Manual VER3_2026 the STP is **Appendix D**, while Appendix B is the SRS and Appendix E is the Test Case Template. Confirm with the professor which reference applies to our submission.

**Related files.** `../05-STP/README.md` for the document we will write. `../PROJECT-CHECKLIST.md` section 2.4 for the build list.

---

## 1. Where the STP sits in the course

| Coverage | Phases | Deliverables |
|---|---|---|
| SE1 | Planning, Analysis, Design | SPMP, requirements gathering, SRS, Validation Board, SDD, **STP** |
| SE2 | Coding, Testing, Quality checking, Deployment, Maintenance | The working system, the STD, UAT, sign-off |

**The STP closes the design phase.** It defines what will be checked during the testing, deployment, and maintenance phases. It is the document that tells everyone what "done and correct" will mean. When complete, it is the thickest printed document of the whole project.

**The class flow, in one line.** Coding, then testing, then quality checking. The prelim defense comes after testing. Then deployment, then maintenance, then the final system test and the client's sign-off.

---

## 2. The testing phases

| Phase | Who runs it | When | What it checks |
|---|---|---|---|
| **Alpha** | The QAs, technical people | First. Pre-deployment, locally hosted | The code. Unit testing per unit, module, submodule. Integration testing for how the modules and functions connect |
| **Beta** | End users, non-technical people | Second. Post-deployment, live | The experience. Deployment runs a minimum of two weeks so users actually use the system before answering the questionnaires |
| **System test** | QA and the team | Last | Regression after fixes. Then the Defect Detection Rate and the Software Maturity Index |

**Points that came with the notes.**

- Alpha and beta questionnaires are **different**, because the people answering them are different. Alpha asks technical questions. Beta asks non-technical ones. The beta questionnaire is a Likert scale, 1 to 5. It can also be yes or no questions.
- The system must be **live** for beta and system testing. Only the database may be non-local during alpha.
- **Regression loop:** beta finds an error, QA hands the error to the developer, the developer recodes, QA retests the new code.
- **Maintenance exists because no system is 100 percent perfect.** If beta finds nothing, there is nothing to maintain. That is a good outcome, not a missing phase.
- **Sign-off.** The client signs the Project Sign-Off form. It is part of the project handover and shows the project is done. The STP is one of the documents that supports that sign-off.

---

## 3. What the STP must define

From the class, mapped to the manual's Appendix D structure.

### 3.1 Test Items (manual 1.1)

- The things to test, **identified from the SRS and the SDD**. What we test is what we deliver.
- Start high, application and functional areas such as login success or report generation. Then go low, programs, units, modules, builds, such as password encryption, computation accuracy, data handling.
- **All functional and non-functional requirements need a test case.**
- **All main functions and subfunctions, at minimum.** This is why the project is limited to five main functions.
- The result is a bulleted list of functions and items.

### 3.2 Test Approach (manual 1.2)

**Master Test Plan.** The overall strategy. Required contents per the manual.

- The list of functional and non-functional requirements for testing
- Manual testing as the overall strategy in SE1. Automated testing is also required later, in the capstone
- The testing levels: unit, integration, UAT, system
- The test environment, hardware, and software
- Pre- and post-conditions for each test case
- The test cases themselves

**It depends on the methodology.** Ours is Waterfall, so the order is alpha, then beta, then system test. This is a Waterfall-shaped master test plan. In the capstone the methodology changes, Waterfall is not allowed, so the capstone's master test plan will not look the same. Know the difference.

### 3.3 Acceptance Test Plan (also manual 1.2)

- The detailed plan for the User Acceptance Testing. It is about how the **end users** will test and perceive the system.
- Scope of the UAT, mapped to the requirements through the **Requirements Traceability Matrix**.
- Acceptance criteria per requirement, pass or fail.
- Test scenarios, test procedures, and expected results.
- Re-testing after defects, meaning regression testing.
- Documentation that supports the Project Sign-Off.
- The **UAT questionnaire is not required yet** for SE1. Mention that it will exist and that it will use the Likert scale.

### 3.4 Features to be tested (manual 2.1)

- What the **users** will be testing. A user's view of what the system does, not a technical description.
- Sections 1.1 and 2.1 look almost the same. **The difference is the point of view.** 1.1 is the technical description, 2.1 is the user's view. Users do not understand technical terminology, they understand functions and processes as they relate to their job.
- Overlap between the two sections is allowed. A test case can serve both.

**The example from class, Login with the security requirement.**

| Section | Wording |
|---|---|
| 1.1, technical | The password is encrypted in the user accounts table |
| 2.1, user view | The password is hidden while typing, for example shown as dots or asterisks |

### 3.5 Item Pass or Fail Criteria (manual 2.2)

| Level | Criterion |
|---|---|
| Alpha | Expected result equals actual result means **pass**. Not equal means **fail**. The Notes column holds the link to the photo of the error |
| Beta | **Likert scale, 1 to 5.** The questionnaire must be built so a one point difference is distinguishable. Yes or no questions are also allowed |
| System test | **Defect Detection Rate formula** and **Software Maturity Index level formula.** Both can be computed even without a maintenance phase, from the results of the earlier tests |

### 3.6 Test cases

- **One test case, one table.**
- **One test case can have multiple scenarios.** The class example, Login: username and password match, username and password do not match, username or password is missing.
- **Required test cases depend on the requirements.** All functional and non-functional requirements get a test case. **Minimum for SE1: one test case per main function.**

**The fields, per the class.**

| Field | What goes in it |
|---|---|
| **Test steps** | The sequence of actions. Example, enter username, enter password, click the login button. A click is an action, so it needs no test data |
| **Test data** | The concrete sample. Password123, because the reliability rule expects uppercase, lowercase, and numbers. lorem ipsum for long text. JPG and PNG for images, and if the rule says images only, a PDF upload must not work |
| **Expected result** | Defined by us. It appears at the **last action**, not per step |
| **Actual result** | Defined by us, filled during execution in SE2 |
| **Status** | Pass or fail |
| **Post-condition** | Different from the expected result. After the expected result, what is true? Example, the access is saved to the audit logs and the dashboard opens |
| **Dependencies** | The functions that must exist before this one can be tested. Login is typically first |

**What waits for SE2.** The executed results, the actual result column, and the "executed by" tracking. The SE1 STP is mainly a narrative plan with the test case tables designed.

### 3.7 Requirements Traceability Matrix (RTM)

- The STP must **mention** the RTM. The RTM itself is created in **SE2**. Say so in the document.
- Monitored by the PM and the BA. Actively managed by the SA and the BA.
- It monitors every requirement: module, category, description, and how many test cases were conducted. It makes sure every requirement has a test case.
- The class described three sheets, with the third one more detailed than the others.
- The mapping direction per the manual: **SRS requirement, FR or NFR, to the SDD model, to a specific test case ID.**
- Our SRS section 7 already traces problem, to assumption, to experiment, to requirement. That is the seed for the RTM.

### 3.8 Test deliverables (manual 2.3)

**For SE1, include in the document:**

- All tables of test cases.

**The SE2 final submission adds:**

- The Software Test Document
- Test design specifications
- Tools and their output
- The executed test cases

**One rule to keep.** Test cases are documented at all times, including failures and errors. Date and time logs matter for tracking the system's integrity.

---

## 4. What good looks like for our SE1 submission

1. **Mainly narrative.** The class said plainly: for SE1, it is mainly a narrative document.
2. **Every requirement traceable.** No test case without a requirement behind it.
3. **The pivoted solutions never appear without new evidence.** S5.1, S4.2, and S13.2 are excluded. S9.5 is deferred. None become test cases until resolved. The same rule that shaped the SRS shapes the STP.
4. **Sections 1.1 and 2.1 deliberately mirror each other**, one technical, one from the user's point of view.
5. **Planned versus executed is marked clearly**, so no one mistakes the plan for results.

---

## 5. Open items from this lesson

| # | Item | Note |
|---|---|---|
| 1 | The appendix reference | Class said Appendix B, the manual says Appendix D. Confirm with the professor |
| 2 | The Panopto recordings | The STP definitions were also recorded in Panopto. Use them to double-check section wording |
| 3 | The UAT questionnaire | Not required for SE1. Draft it in SE2, prelim period |
| 4 | The RTM tool | Not yet decided. Spreadsheet or a sheet in the document. Decide when SE2 starts |
| 5 | Automated testing | Not required in SE1. Required in the capstone. Mention only if asked |
