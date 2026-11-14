# Fishbone Diagrams

**Finding the root causes behind your IT project's risks — and connecting them to the SWOT analysis and validation board**

---

## What We'll Cover Today

- **Define the fishbone diagram** – Understand what a fishbone (Ishikawa / cause-and-effect) diagram is and what problem it solves.
- **Learn its anatomy** – See how the spine, head, bones, and categories fit together to organize root-cause thinking.
- **Walk through how to build one** – Follow a step-by-step process, including the 5 Whys technique for digging past symptoms.
- **See why it matters in project analysis** – Understand how root-cause thinking prevents rework and misdirected fixes on IT projects.
- **Connect it to SWOT and the validation board** – See how a fishbone diagram deepens your SWOT findings and feeds directly into testable assumptions.

---

## What Is a Fishbone Diagram?

A fishbone diagram (also called an Ishikawa diagram or cause-and-effect diagram) is a visual brainstorming tool that maps every possible cause behind a single, specific problem.

The name comes from its shape: a spine leads to a fish "head" holding the problem (the effect), while diagonal "bones" branch off to group related causes into categories.

It was developed by Kaoru Ishikawa in the 1960s for quality management, and it remains one of the most widely used root-cause analysis tools in engineering, manufacturing, and IT project management.

> *[Diagram: Spine leading to a head labeled "Problem (Effect)", with diagonal bones labeled "Categories (People, Process, Technology...)"]*

---

## Anatomy of a Fishbone Diagram

1. **The Head** – The problem or effect you're trying to explain. Written as a specific, observable statement.
2. **The Spine** – The central arrow that all categories attach to, pointing toward the head.
3. **The Bones** – Diagonal lines off the spine, one per cause category (e.g. People, Process, Technology).
4. **The Spurs** – Small branches off each bone listing the specific, concrete causes within that category.

> *[Diagram: Fishbone with categories People, Technology, Process, Requirements, Environment, Management, and specific causes on spurs]*

---

## Common Cause Categories for IT Projects

Manufacturing teams use the classic "6 Ms." For software and IT projects, these six categories work well as a starting point — adapt them to your context.

| Category | Description |
| :--- | :--- |
| **People** | Skills, staffing, roles, training, turnover. |
| **Technology** | Tools, platforms, integrations, technical debt. |
| **Process** | Workflow steps, standards, reviews, handoffs. |
| **Requirements** | Scope clarity, changing needs, sign-off gaps. |
| **Environment** | Vendors, infrastructure, external dependencies. |
| **Management** | Priorities, communication, sponsorship, escalation. |

---

## Why Fishbone Diagrams Matter in Project Analysis

Fixing the wrong thing is expensive. A fishbone diagram makes sure the team is solving the actual cause, not just the loudest symptom.

- **Separates symptoms from causes** – "Users are unhappy" is a symptom. A fishbone pushes the team to find what's actually producing it.
- **Structures group brainstorming** – Categories keep a group discussion organized instead of jumping randomly between ideas.
- **Prevents fixing the wrong thing** – Teams that skip root-cause analysis often "fix" a symptom and watch the same problem return.
- **Reveals cause interactions** – Seeing all categories side by side often shows how a People issue and a Process issue combine to cause the effect.
- **Prioritizes where to dig deeper** – Once causes are mapped, the team can rank which branches are most likely and worth investigating first.
- **Produces testable claims** – Each candidate cause is really a claim about reality — which is exactly what gets tested next.

---

## How to Create a Fishbone Diagram

1. **Define the problem precisely** – Write the effect as a specific, observable statement in the head box – not "the project is bad," but "three of the last four sprints missed their deadline."
2. **Draw the spine and choose categories** – Pick 4–6 cause categories that fit your context (People, Process, Technology, Requirements, Environment, Management).
3. **Brainstorm causes within each category** – Working one bone at a time, list every plausible cause the team can think of – quantity first, judgment later.
4. **Ask "why" to go deeper** – For promising causes, keep asking why it happens until you reach something the team can actually act on (see the 5 Whys, next).
5. **Identify and rank likely root causes** – Discuss which branches best explain the effect, using data or examples wherever you can.
6. **Validate before you act** – Treat the top causes as hypotheses to test — this is exactly where the validation board picks up.

---

## The 5 Whys: Getting Past the First Answer

Inside each fishbone category, the first cause the team names is rarely the root one. Ask "why" repeatedly — typically about five times — to get from a symptom to something fixable.

| Step | Question | Answer |
| :--- | :--- | :--- |
| Why 1 | Why did the sprint miss its deadline? | Testing wasn't finished in time. |
| Why 2 | Why wasn't testing finished? | The test environment was unavailable for two days. |
| Why 3 | Why was the environment unavailable? | A shared staging server was blocked by another team. |
| Why 4 | Why was it shared with no schedule? | There is no environment-booking process. |
| Why 5 | Why is there no booking process? | Environment ownership was never assigned to a role. **← root cause** |

---

## Worked Example: Root-Causing "Project Milestone Delays"

A completed fishbone diagram for a recurring IT project problem, with six categories and their most likely causes.

| Category | Causes |
| :--- | :--- |
| **People** | Turnover, Unclear roles, Skill gaps |
| **Technology** | Tech debt, Integration issues, Tool limits |
| **Process** | Rushed reviews, Weak handoffs, No standard steps |
| **Requirements** | Ambiguous scope, Late changes, Missing sign-off |
| **Environment** | Vendor delays, Infra outages, Competing priorities |
| **Management** | Unclear priorities, Poor communication, No escalation path |

**Effect:** The Problem

---

## Another Fishbone Example (Manufacturing)

| Category | Causes |
| :--- | :--- |
| **Inspection** | No measurable standards, No processing standards |
| **Material** | Quality of resources, Damaged/worn materials |
| **Method** | Standing position, Waste motions |
| **Medium** | Workspace cluttering, Motion for resources refill |
| **Equipment** | Automation, Machine misuse |
| **People** | Expertise, Training, Staffing issues |

**Effect:** Assembly Line Process Inefficiencies

---

## Connecting the Tools: From SWOT to Fishbone

SWOT tells you where the risk areas are. A fishbone diagram tells you why a specific one of those risks is actually happening.

| SWOT Analysis | Fishbone Diagram |
| :--- | :--- |
| Names a Weakness or Threat at a broad level – for example, "We keep missing project milestones." It tells the team WHAT area is at risk, across the whole project. | Takes that one Weakness and breaks it into specific, categorized causes – People, Process, Technology, and more – until the team reaches something concrete enough to act on. |

---

## Connecting the Tools: From Fishbone to Validation Board

The three tools form one pipeline: broaden, then narrow, then test.

| SWOT Analysis | Fishbone Diagram | Validation Board |
| :--- | :--- | :--- |
| Surfaces broad risk areas across the whole project (Weaknesses, Threats). | Breaks one risk area into specific, categorized root causes. | Turns the most likely root cause into a hypothesis and tests it with real evidence. |

A fishbone-identified root cause becomes the **Hypothesis** on your validation board — with an **Assumption** to test, a concrete **Experiment**, and a **Metric** that tells you whether to persevere, pivot, or stop.

---

## Homework

### Activity: Build a Fishbone Diagram

**Instructions:**

1. Return to your project group from the SWOT activity. Pick one Weakness or Threat from your SWOT worksheet as the effect.
2. Create a Google Doc file with the filename "Fishbone-GRP#".
3. Draw the spine and head, then choose 4–6 cause categories that fit your project (adapt the six suggested categories as needed).
4. Brainstorm at least 2 causes per category. For your single most likely cause, run the 5 Whys to reach a root cause.
5. Circle the root cause your group finds most convincing — this becomes the hypothesis you'll bring to the validation board.

**Deliverable:** One completed fishbone diagram per group, with the root cause identified and its 5-Whys chain written out.

**Timing:**
- 10 min — pick the effect and categories
- 20 min — brainstorm causes per bone
- 15 min — run the 5 Whys on top causes
- 5 min — determine the PROBLEM

---

## Key Takeaways

- A fishbone (Ishikawa) diagram maps every plausible cause of one specific problem, grouped into categories.
- It has four parts: the head (effect), the spine, the bones (categories), and the spurs (specific causes).
- The 5 Whys technique pushes the team past symptoms to a root cause worth acting on.
- It prevents teams from "fixing" the wrong thing — a costly and common project mistake.
- SWOT finds the risk area, the fishbone finds the root cause, and the validation board tests it.