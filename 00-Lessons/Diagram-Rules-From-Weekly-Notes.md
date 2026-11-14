# Diagram Rules, extracted from the PM's Weekly Notes

Source: `Weekly Notes.pdf`, the PM's per-meeting record. Weeks 5 through 12.
Everything here is a **rule or constraint given in class**, not an opinion. Several of them change what the SRS and SDD must contain.

---

## 1. What the SRS is

| Item | Rule |
|---|---|
| SRS content | A **written document** plus a **set of models** |
| The SRS models | **Use case diagram** and **activity diagram**. Nothing else |
| What a functional requirement is | A requirement about the project's **functions or features and how they work**. Example, Login, user privilege and access |
| What a non-functional requirement is | Something that **supports the functional requirement to work properly**. You **choose** which apply |
| NFR examples given | **Security**, how to stop shoulder surfing on the front end and how to encrypt the password in the database. **Reliability**, password rules such as 12 characters with mixed types. **Efficiency**, 2FA |
| NFR instruction | **You do not need every NFR.** Choose the ones that matter |
| Role of the SRS | The **bridge** between the system description and the design model. The analysis stage |
| SRS versus SDD | "SRS is technical. **SDD is even more technical**" |

---

## 2. Use case diagram rules

| Rule | Detail |
|---|---|
| **Basis** | The Validation Board. Actors are the supposed customers, functions come from the problems |
| **Maximum main functions** | **5, INCLUDING Login** |
| **Minimum main functions** | **3** |
| **Naming** | Every main function **starts with a verb**, for example Add, Create, Set, Manage, View |
| **Subfunctions** | **Not on the SRS use case diagram.** They belong in the Use Case Description in the SDD |
| **Actors** | Stick figure. Ask which user account does which function |
| **Too many actors** | If actors perform the same function, **consider combining them**, because many actors makes the system look complex |
| **Relationships** | Actor to use case with an association arrow |
| **What is not a function** | **A webpage is not a function.** "FAQ Page" is content, not a function |
| **Tools** | **DIA** offline, or **draw.io** online. In draw.io, scroll to the bottom of the palette, use Actor and Use Case with the association arrow |
| **Deliverable list** | Create a title item list, for example "Manage Content" with View only |

**The Login rule of thumb from the notes.** Not all logins are the same. A system login grants system access. A thumbprint on a phone grants device access. A tapped ID in a building grants physical access. Each has its own preconditions and steps.

---

## 3. Activity diagram rules

| Rule | Detail |
|---|---|
| **One diagram per function** | Explicit rule. Not one per system |
| **Start** | Comes from the **precondition** |
| **End** | Comes from the **postcondition** |
| **Required content** | Know the subfunctions, the process flow, and the decisions |
| **Sync bar** | Used when processes run **simultaneously** |
| **No intersections** | Two processes may **not** meet at one point in UML. Use a sync bar instead. This is the main difference from a plain flowchart |
| **Focus** | Per function, not per whole system |

**The two worked examples given in class.** A Google Workspace login, precondition "you are on the login page", postcondition "you can access the website". And a building access scanner, precondition "enrolled", steps, a decision on whether the ID is recognised, postcondition "can access elevator".

---

## 4. SDD diagram rules

### 4.1 Detailed or extended use case diagram

| Rule | Detail |
|---|---|
| **Scope** | **Main functions plus subfunctions**, unlike the SRS diagram |
| **Includes** | Part of the function. A subfunction the main function cannot do without |
| **Extends** | A subsequence of the function. An optional path |
| **Direction** | The **subfunction points to the main function** |
| **Class example, Login** | Forgot Password **extends** Login, and Email Verification **includes** under Forgot Password. Register Account **extends** Login, and Email Verification **includes** under Register Account |
| **How many** | One combined diagram, but it must cover **all main functions** |

### 4.2 Swimlane diagram

| Rule | Detail |
|---|---|
| **Content** | Process flow, **per lane, per actor** |
| **How many** | **Per main function** |

### 4.3 System sequence diagram

| Rule | Detail |
|---|---|
| **Reference** | The **swimlane** diagram |
| **Content** | Actor and system interaction only |
| **Participants** | Actors, System, and **API** |
| **Message direction** | A message **from an actor goes to the system** |
| **Lifeline** | **Broken lines** |
| **Timeline of the lifeline** | **Solid lines** |
| **Instances** | Counted as a cloud service giving you its services. Kill unused AWS instances or the payment accumulates |
| **Frames** | The box around part of a lifeline. **Alt** for if-else. **Loop** for repetition. **Opt** for optional |
| **Colon notation** | After a colon the object is **general**. `3ITE:SE1` is specific to 3ITE. `:SE1` is general. **For now, use the general form** |
| **How many** | **Per main function** |
| **Layout** | Use **off-page connectors** when the diagram gets long |
| **SE1 versus SE2** | SE1 needs **one** sequence diagram. SE2 needs **subsystem sequence diagrams**, different per function |

### 4.4 Data design

| Item | Rule |
|---|---|
| **ERD** | Use **Crow's Foot** notation. Show the relationships between entities. Show attributes. **The primary key is underlined** |
| **Database diagram** | Required in SE1B |
| **Data dictionary** | List each item with a parameter and a type, for example Username, Parameter `String(20)` |
| **Class diagram** | **One** is needed. Three rows, class name, attributes, methods. **If the database diagram table has two rows, the class diagram needs three** |
| **Class relationships** | **Do not** use Crow's Foot. **Do not** use a dark filled arrow for association. **Do not** use a non-filled arrow for inheritance |

### 4.5 User interface

| Rule | Detail |
|---|---|
| **Mockups** | Balsamiq, Figma, or Canva |
| **Interactivity** | **Not required** in SE1 |
| **SE2 difference** | In SE2 the mockups become **screenshots** of working pages |

---

## 5. Who does what, week 12

| Work | Assigned in class |
|---|---|
| Detailed use case diagram, one Login plus one main function with subfunctions, covering all | **SA group** |
| Swimlane diagram, one main function with actor and system interactions | **BA group** |
| The last SDD diagrams, covering system architecture, decomposition description, data design, and user interface | **SA and Devs** |

**This matters for Ed.** As a Dev, the SDD diagram set eventually falls to Ed as well, so the activity diagram work now is practice for the same modelling skills.

---

## 6. Validation Board grading, from week 8

| Item | Detail |
|---|---|
| Rubric | Maximum 4 points |
| Minimum requirement mentioned | 4 |
| Problem statement and hypothesis | 4 of 4 if there are many options, not just one problem and one assumption. Passing is 3 |
| Number of experiments | Passing is 3. **Best is 5 or more** |
| Deriving insights | 4 of 4 if based on the pivot or persevere decision |
| Consultation | October 15, 2026 |
| Submission | October 26, 2026 |

**The team exceeded the experiment target.** Twelve experiments against a best of 5 or more.

---

## 7. What this changes in our documents

| Affected document | What must change |
|---|---|
| `03-SRS/SRS.md` | The eight module prefixes are **too many**. The use case diagram allows **5 main functions including Login**, so the modules must consolidate to five named with verbs |
| `03-SRS/SRS.md` section 5.1 | Must state the 5-function limit and the Login inclusion |
| `03-SRS/Ed-R5-Activity-Diagram-Brief.md` | Activity diagrams are **one per function**, so five functions. The current plan draws **ten canvases**, not four arbitrary flows. The authoritative flow is `R5-Steps-For-Aurora.md` |
| `04-SDD/` | The figure set is now precisely known, including Crow's Foot, underlined primary keys, the data dictionary format, and the class diagram arrow rules |
