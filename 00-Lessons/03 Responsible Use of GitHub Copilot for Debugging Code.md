# Responsible Use of GitHub Copilot for Debugging Code

> **Copilot may help find the bug.**
> **The Developer remains responsible for understanding and fixing it.**

---

## Copilot Assists. The Developer Decides.

Copilot's purpose is to help Developers identify possible causes of errors, understand unfamiliar code, and consider corrections more efficiently. Using it never transfers responsibility for the source code to the AI tool.

### What Copilot CAN help with

- Explaining errors and unfamiliar code behavior
- Tracing variables and execution flow
- Suggesting possible causes and edge cases
- Recommending small, explainable corrections

### What Copilot can NEVER be

- The final authority on whether code is correct
- A substitute for understanding the defect
- A replacement for independent QA re-testing
- An acceptable answer to "why does this work?"

---

## Understand the Problem Before You Ask

When an error occurs, Developers should review the evidence first — Copilot works best on a well-understood problem, not a mystery.

- Error messages
- Input values
- Recent code changes
- Applicable requirements and design specs

Copilot may then assist in diagnosing the problem — once the Developer already knows what "broken" looks like.

---

## From Vague to Effective Prompting

### ❌ "Fix this code."

### ✅ SCENARIO: a sales-transaction function saves the transaction, but stock quantity never updates.

> "This function should save a sales transaction and update inventory. The transaction is saved successfully, but the stock quantity is not updated. Review the following code, identify possible causes, and explain each suggested correction. Do not rewrite unrelated parts of the program."

A good prompt names the expected behavior, the actual behavior, and asks for causes and explanations — not just a rewrite. This keeps Copilot in an analysis role, not an autopilot role.

---

## Ask Copilot to Explain — Not Just Fix

The objective is not simply a corrected snippet, but understanding why the defect occurred.

> "Explain what this error message means and identify the most likely causes."

> "Compare the expected result with the actual result and suggest what parts of the code should be inspected."

> "Trace the possible execution path of this function and identify where the value may become null."

> "Identify possible edge cases that could cause this function to fail."

---

## The Developer's Review Checklist

A suggested fix is considered acceptable only after it has been reviewed and successfully tested by the Developer:

1. Review the suggested correction
2. Understand why it is expected to work
3. Check consistency with the approved system design
4. Implement the correction appropriately
5. Run the affected test cases
6. Check whether it introduced new defects
7. Document significant fixes when required

---

## Stay Inside the Approved Design

**SCENARIO:** While debugging a slow report query, Copilot suggests restructuring the database schema and adding a new caching library.

### ❌ Accepted automatically

The redesign ships without review. It now conflicts with the approved SDD, and no one outside the developer knows the schema changed.

### ✅ Escalated properly

The suggestion is flagged as a major design change, discussed with the Systems Analyst, and documented before any implementation.

Copilot may recommend redesigning functions, changing database structures, adding libraries, or introducing new features. Developers shall not accept such recommendations automatically — debugging activities must remain consistent with the approved SRS and SDD.

> If a correction requires a major design or requirement change, discuss it with the Systems Analyst and document it before implementation.

---

## Developer and QA Responsibilities Stay Separate

Copilot may assist the Developer, but it never replaces QA's independent verification.

**Process Flow:** QA Identifies Defect → Developer Analyzes → Copilot May Assist → Developer Fixes Code → Developer Tests Fix → QA Re-Tests

| Role | Responsibility |
| :--- | :--- |
| **DEVELOPER** | Responsible for correcting the code. |
| **QA PERSONNEL** | Responsible for independently verifying the correction resolves the defect and the functionality still satisfies approved requirements. |

---

## Appropriate Uses for Debugging

| ✅ | ✅ | ✅ | ✅ | ✅ |
| :--- | :--- | :--- | :--- | :--- |
| Explaining compiler or runtime errors | Identifying possible logic errors | Tracing variables and execution flow | Suggesting possible causes of exceptions | Reviewing conditions, loops, and functions |
| Identifying missing validations | Suggesting edge cases | Explaining unfamiliar code | Recommending small code corrections | Reviewing security or performance concerns |

*Plus: suggesting additional Developer-level tests after a fix is made.*

---

## Where the Line Is

### Inappropriate Uses

| ❌ | ❌ | ❌ | ❌ |
| :--- | :--- | :--- | :--- |
| Replace entire modules without understanding the existing implementation | Generate fixes the Developer cannot explain | Bypass the approved system design | Add functionality not approved by the client |
| Fabricate defect reports or test results | Mark a defect resolved without actually testing it | Circumvent QA re-testing | Insert third-party code without checking licensing / IP |

**Also prohibited:** uploading confidential source code, credentials, API keys, personal data, or proprietary client information without authorization.

---

## Protect Project Information

### Never include in prompts or code examples:

| ❌ | ❌ | ❌ | ❌ |
| :--- | :--- | :--- | :--- |
| Passwords & access tokens | Database credentials | Personally identifiable information | API keys |
| Production data | Confidential client information | | |

Use sample values, masked information, or isolated code fragments when seeking AI assistance.

```javascript
// ❌ Instead of:
const apiKey = "sk_live_9f3a...";
connectToProdDB(apiKey);

// ✅ Share with Copilot:
const apiKey = "SAMPLE_KEY";
connectToDB(apiKey); // isolated fragment