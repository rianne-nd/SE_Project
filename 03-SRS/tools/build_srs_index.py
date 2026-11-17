#!/usr/bin/env python3
"""Build AI-readable indexes for 03-SRS from SRS.md.

Run from anywhere:
    python 03-SRS/tools/build_srs_index.py

The generated files are derived views. SRS.md is always authoritative.
"""

from __future__ import annotations

import re
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
SRS = BASE / "SRS.md"
GENERATED = "2026-11-14"


def clean(value: str) -> str:
    value = value.replace("\u2014", "-").replace("\u2013", "-")
    value = value.replace(";", ",")
    value = re.sub(r"\s+", " ", value)
    return value.strip()


def strip_md(value: str) -> str:
    return clean(value.replace("**", "").replace("`", ""))


def cells(line: str) -> list[str]:
    return [cell.strip() for cell in line.strip().strip("|").split("|")]


def anchor(title: str) -> str:
    value = title.lower()
    value = re.sub(r"[^\w\s-]", "", value)
    value = re.sub(r"\s+", "-", value.strip())
    return "#" + value


def link(title: str) -> str:
    return f"[{title}](SRS.md{anchor(title)})"


def srs_line(line_no: int) -> str:
    return f"[{line_no}](SRS.md#L{line_no})"


text = SRS.read_text(encoding="utf-8")
lines = text.splitlines()

headings = []
for number, line in enumerate(lines, 1):
    match = re.match(r"^(#{2,4}) (.+)$", line)
    if match:
        headings.append(
            {
                "line": number,
                "level": len(match.group(1)),
                "title": match.group(2).strip(),
            }
        )

for index, heading in enumerate(headings):
    end = len(lines)
    for following in headings[index + 1 :]:
        if following["level"] <= heading["level"]:
            end = following["line"] - 1
            break
    heading["end"] = end


def block(title: str) -> str:
    for heading in headings:
        if heading["title"] == title:
            start = heading["line"]
            end = heading["end"]
            return "\n".join(lines[start:end])
    raise KeyError(title)


# Functional requirements
functional = []
current_h3 = ""
for number, line in enumerate(lines, 1):
    heading = re.match(r"^### (.+)$", line)
    if heading:
        current_h3 = heading.group(1).strip()
    row = cells(line) if line.startswith("|") else []
    if len(row) == 4 and row[0].startswith("**FR-"):
        functional.append(
            {
                "id": row[0].strip("* "),
                "text": clean(row[1]),
                "priority": row[2],
                "source": strip_md(row[3]),
                "section": current_h3,
                "line": number,
            }
        )

# Non-functional requirements
nonfunctional = []
current_h3 = ""
for number, line in enumerate(lines, 1):
    heading = re.match(r"^### (.+)$", line)
    if heading:
        current_h3 = heading.group(1).strip()
    row = cells(line) if line.startswith("|") else []
    if len(row) == 3 and row[0].startswith("**NFR-"):
        nonfunctional.append(
            {
                "id": row[0].strip("* "),
                "text": clean(row[1]),
                "why": strip_md(row[2]),
                "section": current_h3,
                "line": number,
            }
        )


def rows_in(title: str) -> list[list[str]]:
    """Return body rows for every table in a section, headers excluded."""
    output = []
    in_table = False
    for line in block(title).splitlines():
        if line.startswith("|"):
            if re.match(r"^\|\s*-+", line):
                continue
            row = cells(line)
            if not in_table:
                # First row of a table is its header, never data.
                in_table = True
                continue
            output.append(row)
        else:
            in_table = False
    return output


# Use cases
use_cases = []
for heading in headings:
    if heading["level"] == 4 and heading["title"].startswith("UC-"):
        code, title = heading["title"].split(" ", 1)
        details = {}
        for line in lines[heading["line"] : heading["end"]]:
            row = cells(line) if line.startswith("|") else []
            if len(row) == 2 and row[0].startswith("**"):
                details[row[0].strip("* ")] = clean(row[1])
        use_cases.append(
            {
                "id": code,
                "title": title,
                "actor": details.get("Actor", ""),
                "goal": details.get("Goal", ""),
                "line": heading["line"],
                "end": heading["end"],
            }
        )

# Requirement to use case
uc_to_fr = {}
fr_to_uc = {}
for row in rows_in("7.4 Requirement to use case"):
    if len(row) >= 2 and row[0].startswith("UC-"):
        code = row[0].split(" ", 1)[0]
        ids = [item.strip() for item in row[1].split(",") if item.strip()]
        uc_to_fr[code] = ids
        for requirement in ids:
            fr_to_uc.setdefault(requirement, []).append(code)

# Problem to requirement
evidence = []
for row in rows_in("7.1 Problem to requirement"):
    if len(row) >= 6:
        evidence.append(
            {
                "problem": strip_md(row[0]),
                "assumption": strip_md(row[1]),
                "solution": strip_md(row[2]),
                "experiment": strip_md(row[3]),
                "result": strip_md(row[4]),
                "requirement": strip_md(row[5]),
            }
        )

# Excluded and deferred
excluded = []
for row in rows_in("7.2 What was excluded, and why"):
    if len(row) >= 5 and row[0].startswith("**S"):
        excluded.append(
            {
                "solution": strip_md(row[0]),
                "experiment": strip_md(row[1]),
                "result": strip_md(row[2]),
                "data": strip_md(row[3]),
                "replacement": strip_md(row[4]),
            }
        )

# Pending experiments
pending = []
for row in rows_in("7.3 Pending experiments and what they affect"):
    if len(row) >= 4 and row[0].isdigit():
        pending.append(
            {
                "experiment": row[0],
                "assumption": strip_md(row[1]),
                "affects": strip_md(row[2]),
                "if_fails": strip_md(row[3]),
            }
        )

# Entities
entities = []
for row in rows_in("6.1 Entities"):
    if len(row) == 2 and row[0].startswith("**"):
        entities.append({"name": strip_md(row[0]), "purpose": clean(row[1])})

# Glossary
terms = []
for row in rows_in("1.3 Definitions"):
    if len(row) == 2 and row[0].startswith("**"):
        terms.append({"term": strip_md(row[0]), "meaning": clean(row[1])})

# Data dictionary enumerations
enums = []
for row in rows_in("6.2 Data dictionary, first cut"):
    if len(row) == 4 and row[2].strip().lower() == "enum":
        enums.append(
            {
                "entity": strip_md(row[0]),
                "field": strip_md(row[1]),
                "values": strip_md(row[3]),
            }
        )

# Actors
actors = []
for row in rows_in("2.2 User classes and characteristics"):
    if len(row) == 4 and row[0].startswith("**"):
        actors.append(
            {
                "name": strip_md(row[0]),
                "description": clean(row[1]),
                "frequency": clean(row[2]),
                "ability": clean(row[3]),
            }
        )

# Open decisions
decisions = []
for row in rows_in("9. Open decisions for the team"):
    if len(row) >= 3 and row[0].isdigit():
        decisions.append(
            {"number": row[0], "decision": clean(row[1]), "blocks": strip_md(row[2])}
        )

# Known conflicts
conflicts = []
for row in rows_in("8.1 Known conflicts to resolve"):
    if len(row) >= 3 and row[0].startswith("**"):
        conflicts.append(
            {
                "conflict": strip_md(row[0]),
                "detail": clean(row[1]),
                "recommendation": clean(row[2]),
            }
        )

# Static section descriptions
SECTION_NOTES = {
    "1. Introduction": "Purpose, scope, terms, references, document map",
    "2. Overall Description": "Business, users, permission matrix, environment, constraints, assumptions",
    "3. Functional Requirements": f"{len(functional)} FR in eight module groups, each with priority and source",
    "4. Non-Functional Requirements": f"{len(nonfunctional)} NFR in seven quality groups, each with a stated reason",
    "5. System Models": "Use case diagram, six functions, ten UC descriptions, twelve activity canvases",
    "6. Data Requirements": f"{len(entities)} entities, first-cut data dictionary, data rules",
    "7. Traceability": "Problem to requirement, exclusions, pending experiments, requirement to UC",
    "8. Requirements Validation": "Lesson checklist, known conflicts, test method per requirement class",
    "9. Open decisions for the team": f"{len(decisions)} decisions that block requirements or test cases",
}

SUBSECTION_NOTES = {
    "1.1 Purpose": "Why the SRS exists and who reads it",
    "1.2 Scope": "In scope and out of scope, with the reason for each exclusion",
    "1.3 Definitions": "Business terms used across the document",
    "1.4 References": "Upstream evidence and course material",
    "1.5 Document overview": "One paragraph per section",
    "2.1 Product perspective": "Current manual process and where the system sits",
    "2.2 User classes and characteristics": "Customer, Admin, permission matrix, account level owner and staff flags",
    "2.3 Operating environment": "Devices, browsers, connectivity, hosting",
    "2.4 Constraints": "Limits the design cannot violate",
    "2.5 Assumptions and dependencies": "AS items and their risk",
    "3.1 Identification scheme": "ID format, priority rules, eight module prefixes",
    "3.2 Access control (AC)": "FR-AC-01 to FR-AC-04",
    "3.3 Service catalog and availability (SC)": "FR-SC-01 to FR-SC-07",
    "3.4 Booking intake and records (BK)": "FR-BK-01 to FR-BK-09",
    "3.5 Schedule updates and notifications (UP)": "FR-UP-01 to FR-UP-09",
    "3.6 Cancellation and advisory (CX)": "FR-CX-01 to FR-CX-04",
    "3.7 Payments and refunds (PY)": "FR-PY-01 to FR-PY-05",
    "3.8 Inquiries and communication (IQ)": "FR-IQ-01 to FR-IQ-04",
    "3.9 Dashboards and monitoring (DB)": "FR-DB-01 to FR-DB-03",
    "3.10 Requirement counts": "Counts by module and priority",
    "4.1 Performance": "Response and load targets",
    "4.2 Availability and reliability": "Uptime, durability, backup, email failure",
    "4.3 Security": "Passwords, TLS, sessions, server-side checks, OTP",
    "4.4 Privacy and data protection": "RA 10173, no card data, proof privacy, manifest limits",
    "4.5 Usability": "Staff speed, progress indicator, error messages, mobile width",
    "4.6 Maintainability and portability": "Modules, traceable IDs, browser and host independence",
    "4.7 Scalability and auditability": "Peak volume, catalog growth, audit entries",
    "5.1 Use case diagram": "Course rules for Figure R-3 and the existing diagram",
    "5.2 Use case descriptions": "Ten UC tables with actor, goal, flow, extensions, postconditions",
    "5.3 Activity diagrams": "Ten canvases for five functions and the status of each",
    "5.4 Model gaps carried forward to the SDD": "What the SRS does not model and the SDD must",
    "6.1 Entities": "17 entities and their purpose",
    "6.2 Data dictionary, first cut": "Attributes, types, descriptions",
    "6.3 Data rules": "Integrity and retention rules",
    "7.1 Problem to requirement": "P to A to S to experiment to result to FR",
    "7.2 What was excluded, and why": "Four pivots, including the deferred S9.5",
    "7.3 Pending experiments and what they affect": "Experiments 5, 6, and 7",
    "7.4 Requirement to use case": "UC to FR mapping",
    "8.1 Known conflicts to resolve": "Five contradictions to settle",
    "8.2 Test method per requirement": "Acceptance approach by requirement class",
    "9. Open decisions for the team": "Seven decisions that block work",
}

# Important unnumbered H3 subsections. The map includes these so the five
# function table and the ASCII actor map are directly addressable.
EXTRA_SUBSECTIONS = {
    "The five main functions": "Five functions, their actors, the FR each covers, and the module folded in",
    "Diagram, in text": "ASCII actor to function map for Figure R-3",
    "What belongs in the SDD instead": "Models the SRS leaves to the SDD",
    "Branches inside the five functions that must not be dropped": "Branches that must survive the ten canvases",
}

# FR to R-5 canvas, curated from R5-Steps-For-Aurora.md section 2 and the
# requirement trace under each canvas. A requirement drawn on both sides of a
# function lists both canvases. R-5.4b has no direct FR, by design.
CANVAS_TRACE = {
    "R-5.1a": [f"FR-AC-{number:02d}" for number in range(1, 5)],
    "R-5.1b": [f"FR-AC-{number:02d}" for number in range(1, 5)],
    "R-5.2a": [
        "FR-SC-01",
        "FR-SC-02",
        "FR-SC-04",
        "FR-SC-06",
        "FR-SC-07",
        "FR-IQ-04",
    ],
    "R-5.2b": ["FR-AC-03", "FR-SC-01", "FR-SC-05", "FR-SC-06", "FR-SC-07"],
    "R-5.3a": [
        "FR-BK-01",
        "FR-BK-02",
        "FR-BK-03",
        "FR-BK-05",
        "FR-SC-03",
        "FR-SC-04",
        "FR-UP-06",
        "FR-UP-07",
        "FR-UP-08",
        "FR-PY-01",
        "FR-PY-02",
        "FR-PY-03",
        "FR-PY-05",
    ],
    "R-5.3b": [
        "FR-BK-04",
        "FR-BK-05",
        "FR-BK-06",
        "FR-BK-07",
        "FR-BK-08",
        "FR-UP-09",
        "FR-PY-04",
    ],
    "R-5.3c": [
        "FR-UP-01",
        "FR-UP-02",
        "FR-UP-03",
        "FR-UP-04",
        "FR-CX-01",
        "FR-CX-02",
        "FR-CX-03",
        "FR-CX-04",
        "FR-DB-03",
    ],
    "R-5.4a": ["FR-IQ-01", "FR-IQ-02", "FR-IQ-03"],
    "R-5.4b": [],
    "R-5.5a": ["FR-AC-04"],
    "R-5.5b": ["FR-AC-03", "FR-AC-04"],
    "R-5.6": [],
}

# Canvas status from SRS.md section 5.3 and R5-Steps-For-Aurora.md section 11.
CANVAS_STATUS = {
    "R-5.1a": "Approved and drawn, November 17, 2026. Authenticate Access, customer side. Login with 2FA, account creation, and password recovery",
    "R-5.1b": "Approved and drawn, November 17, 2026. Authenticate Access, Owner and Staff side. Login with 2FA and password recovery",
    "R-5.2a": "Generated. Manage Services, customer side",
    "R-5.2b": "Generated. Manage Services, Owner and Staff side",
    "R-5.3a": "Generated. Manage Booking, customer side, Request stays Pending",
    "R-5.3b": "Generated. Manage Booking, Owner and Staff side, request confirmed into a Booking",
    "R-5.3c": "Generated. Manage Booking, batch change and advisory",
    "R-5.4a": "Generated. Manage Inquiries, customer side",
    "R-5.4b": "Generated. Manage Inquiries, Owner and Staff side",
    "R-5.5a": "Generated. Manage Account, customer side",
    "R-5.5b": "Generated. Manage Account, Owner and Staff side",
    "R-5.6": "Generated. Manage Logs, Owner only",
}

canvas_map: dict[str, list[str]] = {}
for canvas, requirements in CANVAS_TRACE.items():
    for requirement in requirements:
        canvas_map.setdefault(requirement, []).append(canvas)
FR_CANVAS = {key: ", ".join(value) for key, value in canvas_map.items()}

# Use case to R-5 canvas, from R5-Steps-For-Aurora.md section 2.
UC_CANVAS = {
    "UC-01": "R-5.1a, R-5.1b",
    "UC-02": "R-5.2a",
    "UC-03": "R-5.3a",
    "UC-04": "R-5.3b",
    "UC-05": "R-5.3a, R-5.3b",
    "UC-06": "R-5.3b",
    "UC-07": "R-5.3c",
    "UC-08": "R-5.3c",
    "UC-09": "R-5.4a, R-5.4b",
    "UC-10": "R-5.2b",
}

# Requirements that are intentionally not drawn on an R-5 canvas.
NOT_DRAWN = {
    "FR-BK-09": "Not drawn. Uses the same form and validation as R-5.3a. See R-5 section 6.4",
    "FR-UP-05": "Not drawn. Supplier follow-up reminder. See SRS UC-07",
    "FR-DB-01": "Not drawn. Owner dashboard. See SRS UC-04",
    "FR-DB-02": "Not drawn. Owner dashboard. See SRS UC-04",
}

HEADER = f"""# {{title}}

**Generated from `SRS.md` on {GENERATED}. Do not edit this file by hand.**
Edit `SRS.md`, then run `python 03-SRS/tools/build_srs_index.py`.

**Canonical source:** [`SRS.md`](SRS.md). If this file and `SRS.md` disagree, `SRS.md` wins.
"""

# SRS-MAP.md
map_lines = [HEADER.format(title="SRS Map"), ""]
map_lines += [
    "## 1. Fast paths",
    "",
    "| Question | Go to |",
    "|---|---|",
    "| What does requirement FR-X say | [`REQUIREMENTS-INDEX.md`](REQUIREMENTS-INDEX.md) |",
    "| What evidence supports FR-X | [`TRACEABILITY-MAP.md`](TRACEABILITY-MAP.md) |",
    "| What use case covers this feature | Section 5.2 below, or [`REQUIREMENTS-INDEX.md`](REQUIREMENTS-INDEX.md) |",
    "| What diagram covers FR-X | [`TRACEABILITY-MAP.md`](TRACEABILITY-MAP.md) section 5 |",
    "| What is excluded and must never be built | [`TRACEABILITY-MAP.md`](TRACEABILITY-MAP.md) section 2 |",
    "| What is still undecided | Section 7 below, or `SRS.md` section 9 |",
    "| What does a term mean | [`GLOSSARY.md`](GLOSSARY.md) |",
    "| Where did an input come from | [`SOURCES.md`](SOURCES.md) |",
    "",
    "## 2. Document at a glance",
    "",
    "| Item | Count | Where |",
    "|---|---|---|",
    f"| Functional requirements | {len(functional)} | `SRS.md` section 3 |",
    f"| Non-functional requirements | {len(nonfunctional)} | `SRS.md` section 4 |",
    f"| Use case descriptions | {len(use_cases)} | `SRS.md` section 5.2 |",
    f"| Activity canvases | 10 for 5 functions | `R5-Steps-For-Aurora.md` |",
    f"| Entities | {len(entities)} | `SRS.md` section 6.1 |",
    f"| Excluded or deferred solutions | {len(excluded)} | `SRS.md` section 7.2 |",
    f"| Pending experiments | {len(pending)} | `SRS.md` section 7.3 |",
    f"| Open decisions | {len(decisions)} | `SRS.md` section 9 |",
    "",
    "## 3. Section map",
    "",
    "| Section | Lines | What it contains |",
    "|---|---|---|",
]
for heading in headings:
    if heading["level"] == 2:
        note = SECTION_NOTES.get(heading["title"], "See the heading")
        map_lines.append(
            f"| {link(heading['title'])} | {heading['line']}-{heading['end']} | {note} |"
        )
map_lines += ["", "### Subsections", "", "| Subsection | Lines | What it contains |", "|---|---|---|"]
for heading in headings:
    if heading["level"] != 3:
        continue
    if re.match(r"^\d+\.\d+ ", heading["title"]):
        note = SUBSECTION_NOTES.get(heading["title"], "See the heading")
    elif heading["title"] in EXTRA_SUBSECTIONS:
        note = EXTRA_SUBSECTIONS[heading["title"]]
    else:
        continue
    map_lines.append(
        f"| {link(heading['title'])} | {heading['line']}-{heading['end']} | {note} |"
    )
map_lines += [
    "",
    "## 4. Use case index",
    "",
    "| UC | Title | Actor | Goal | Requirements | Canvas | Lines |",
    "|---|---|---|---|---|---|---|",
]
for use_case in use_cases:
    requirements = ", ".join(uc_to_fr.get(use_case["id"], [])) or "See 7.4"
    uc_link = f"[{use_case['id']}](SRS.md{anchor(use_case['id'] + ' ' + use_case['title'])})"
    map_lines.append(
        f"| {uc_link} | {use_case['title']} | {use_case['actor']} | "
        f"{use_case['goal']} | {requirements} | {UC_CANVAS.get(use_case['id'], 'none')} | "
        f"{use_case['line']}-{use_case['end']} |"
    )
map_lines += [
    "",
    "## 5. Entity index",
    "",
    "| Entity | Purpose |",
    "|---|---|",
]
for entity in entities:
    map_lines.append(f"| **{entity['name']}** | {entity['purpose']} |")
map_lines += [
    "",
    "## 6. Excluded and deferred",
    "",
    "The three excluded solutions must never become a feature or a test case. S9.5 is deferred, not deleted, and stays out until its assumption is restated and tested.",
    "",
    "| Solution | Experiment | Result | Replacement |",
    "|---|---|---|---|",
]
for item in excluded:
    map_lines.append(
        f"| {item['solution']} | {item['experiment']} | {item['result']} | {item['replacement']} |"
    )
map_lines += [
    "",
    "## 7. Open decisions",
    "",
    "| # | Decision | Blocks |",
    "|---|---|---|",
]
for item in decisions:
    map_lines.append(f"| {item['number']} | {item['decision']} | {item['blocks']} |")
(BASE / "SRS-MAP.md").write_text("\n".join(map_lines) + "\n", encoding="utf-8")

# REQUIREMENTS-INDEX.md
index_lines = [HEADER.format(title="Requirements Index"), ""]
index_lines += [
    "## 1. Counts",
    "",
    "| Class | Count |",
    "|---|---|",
    f"| Functional requirements | {len(functional)} |",
    f"| Non-functional requirements | {len(nonfunctional)} |",
    "",
    "| Priority | FR count |",
    "|---|---|",
]
for priority in ["Must", "Should", "Could"]:
    index_lines.append(
        f"| {priority} | {sum(1 for item in functional if item['priority'] == priority)} |"
    )
index_lines += [
    "",
    "## 2. Functional requirements",
    "",
    "Grouped by module. The SRS column links to the exact line.",
    "",
]
modules = [
    ("AC", "Access control"),
    ("SC", "Service catalog and availability"),
    ("BK", "Booking intake and records"),
    ("UP", "Schedule updates and notifications"),
    ("CX", "Cancellation and advisory"),
    ("PY", "Payments and refunds"),
    ("IQ", "Inquiries and communication"),
    ("DB", "Dashboards and monitoring"),
]
for prefix, name in modules:
    items = [item for item in functional if item["id"].startswith(f"FR-{prefix}-")]
    if not items:
        continue
    index_lines += [f"### {prefix}, {name}", "", "| ID | Priority | Requirement | Source | UC | SRS |", "|---|---|---|---|---|---|"]
    for item in items:
        use_cases_for_fr = ", ".join(fr_to_uc.get(item["id"], [])) or "**none**"
        index_lines.append(
            f"| **{item['id']}** | {item['priority']} | {item['text']} | "
            f"{item['source']} | {use_cases_for_fr} | {srs_line(item['line'])} |"
        )
    index_lines.append("")

index_lines += [
    "## 3. Non-functional requirements",
    "",
    "Grouped by quality attribute. Each one names why it matters.",
    "",
]
for section in [
    "4.1 Performance",
    "4.2 Availability and reliability",
    "4.3 Security",
    "4.4 Privacy and data protection",
    "4.5 Usability",
    "4.6 Maintainability and portability",
    "4.7 Scalability and auditability",
]:
    items = [item for item in nonfunctional if item["section"] == section]
    if not items:
        continue
    index_lines += [f"### {section}", "", "| ID | Requirement | Why | SRS |", "|---|---|---|---|"]
    for item in items:
        index_lines.append(
            f"| **{item['id']}** | {item['text']} | {item['why']} | {srs_line(item['line'])} |"
        )
    index_lines.append("")

unmapped = [item for item in functional if item["id"] not in fr_to_uc]
index_lines += [
    "## 4. Coverage gaps",
    "",
    "### Functional requirements with no use case link",
    "",
]
if unmapped:
    index_lines += ["| ID | Requirement | SRS |", "|---|---|---|"]
    for item in unmapped:
        index_lines.append(f"| **{item['id']}** | {item['text']} | {srs_line(item['line'])} |")
else:
    index_lines.append("None. Every FR appears in section 7.4.")
index_lines += [
    "",
    "### Known requirement-level issues",
    "",
    "| Issue | Detail | Where |",
    "|---|---|---|",
    "| FR-SC-06 contradicts the permission matrix | It gives the capacity toggle to Staff and Owner. Section 2.2 and UC-10 give catalog control to Owner only | `SRS.md` section 2.2 and FR-SC-06 |",
    "| FR-SC-05 maps to UC-10, but UC-10 names only the Owner | The staff slot lookup is in FR-SC-05 and R-5.2b, but the use case actor and flow do not include Staff | `SRS.md` section 8.1 and UC-10 |",
    "| Catalog maintenance has no FR | Owner add, edit, and remove actions exist only in UC-10 and the permission matrix | `SRS.md` section 5.2, UC-10 |",
    "| Staff inquiry reply has no FR | UC-09 step 5 says staff answer, but no FR-IQ requirement states the reply | `SRS.md` section 5.2, UC-09 |",
    "",
]
(BASE / "REQUIREMENTS-INDEX.md").write_text("\n".join(index_lines) + "\n", encoding="utf-8")

# TRACEABILITY-MAP.md
trace_lines = [HEADER.format(title="Traceability Map"), ""]
trace_lines += [
    "## 1. Evidence chain",
    "",
    "The full P to A to S to experiment to result to requirement chain. This is the table a panel will ask you to walk.",
    "",
    "| Problem | Assumption | Solution | Experiment | Result | Requirement |",
    "|---|---|---|---|---|---|",
]
for item in evidence:
    trace_lines.append(
        f"| {item['problem']} | {item['assumption']} | {item['solution']} | "
        f"{item['experiment']} | {item['result']} | {item['requirement']} |"
    )
trace_lines += [
    "",
    "## 2. Excluded and deferred",
    "",
    "The three excluded solutions must never appear as features or test cases. S9.5 is deferred, not deleted, and stays out until its assumption is restated and tested.",
    "",
    "| Solution | Experiment | Result | What the data showed | Replacement |",
    "|---|---|---|---|---|",
]
for item in excluded:
    trace_lines.append(
        f"| {item['solution']} | {item['experiment']} | {item['result']} | "
        f"{item['data']} | {item['replacement']} |"
    )
trace_lines += [
    "",
    "## 3. Pending experiments",
    "",
    "| Experiment | Assumption | Affects | If the experiment fails |",
    "|---|---|---|---|",
]
for item in pending:
    trace_lines.append(
        f"| {item['experiment']} | {item['assumption']} | {item['affects']} | {item['if_fails']} |"
    )
trace_lines += [
    "",
    "## 4. Requirement to use case",
    "",
    "| Use case | Requirements |",
    "|---|---|",
]
for use_case in use_cases:
    requirements = ", ".join(uc_to_fr.get(use_case["id"], [])) or "None listed"
    trace_lines.append(f"| {use_case['id']} {use_case['title']} | {requirements} |")
trace_lines += [
    "",
    "## 5. Requirement to R-5 canvas",
    "",
    "Curated from `R5-Steps-For-Aurora.md` section 2. Canvas status is from `SRS.md` section 5.3. That file wins if this table disagrees.",
    "",
    "### Canvas status",
    "",
    "| Canvas | Status |",
    "|---|---|",
]
for canvas, status in CANVAS_STATUS.items():
    trace_lines.append(f"| {canvas} | {status} |")
trace_lines += [
    "",
    "| Requirement | Canvas | Note |",
    "|---|---|---|",
]
for item in functional:
    canvas = FR_CANVAS.get(item["id"], "")
    if canvas:
        trace_lines.append(f"| **{item['id']}** | {canvas} | Mapped |")
    else:
        note = NOT_DRAWN.get(item["id"], "Not drawn. See the SRS use case")
        trace_lines.append(f"| **{item['id']}** | none | {note} |")
trace_lines += [
    "",
    "## 6. Open decisions",
    "",
    "| # | Decision | Blocks |",
    "|---|---|---|",
]
for item in decisions:
    trace_lines.append(f"| {item['number']} | {item['decision']} | {item['blocks']} |")
trace_lines += [
    "",
    "## 7. Known conflicts",
    "",
    "| Conflict | Detail | Recommendation |",
    "|---|---|---|",
]
for item in conflicts:
    trace_lines.append(
        f"| {item['conflict']} | {item['detail']} | {item['recommendation']} |"
    )
trace_lines += [
    "",
    "## 8. Trace gaps found in the R-5 review",
    "",
    "| Gap | Detail | Action |",
    "|---|---|---|",
    "| Catalog maintenance has no FR | Owner add, edit, and remove are in UC-10 and the section 2.2 matrix only | Add FR-SC-08 if a clean trace is wanted |",
    "| Staff inquiry reply has no FR | UC-09 step 5 says staff answer, but no FR states it | Add FR-IQ-05 if a clean trace is wanted |",
    "| FR-SC-06 contradicts section 2.2 | Capacity toggle is given to Staff and Owner, while catalog control is Owner only | Confirm the intended role and fix one side |",
    "| FR-SC-05 maps to UC-10, but UC-10 names only the Owner | The staff slot lookup is in FR-SC-05 and R-5.2b, but the use case actor and flow do not include Staff | Add Staff to UC-10 or move FR-SC-05 to UC-02 |",
    "",
]
(BASE / "TRACEABILITY-MAP.md").write_text("\n".join(trace_lines) + "\n", encoding="utf-8")

# GLOSSARY.md
glossary_lines = [HEADER.format(title="Glossary and ID Scheme"), ""]
glossary_lines += [
    "## 1. Business terms",
    "",
    "| Term | Meaning |",
    "|---|---|",
]
for term in terms:
    glossary_lines.append(f"| **{term['term']}** | {term['meaning']} |")
glossary_lines += [
    "",
    "## 2. Actors",
    "",
    "| Actor | Description | Frequency | Technical ability |",
    "|---|---|---|---|",
]
for actor in actors:
    glossary_lines.append(
        f"| **{actor['name']}** | {actor['description']} | {actor['frequency']} | {actor['ability']} |"
    )
glossary_lines += [
    "",
    "## 3. Requirement ID scheme",
    "",
    "| Prefix | Module | Section |",
    "|---|---|---|",
    "| FR-AC | Access control | 3.2 |",
    "| FR-SC | Service catalog and availability | 3.3 |",
    "| FR-BK | Booking intake and records | 3.4 |",
    "| FR-UP | Schedule updates and notifications | 3.5 |",
    "| FR-CX | Cancellation and advisory | 3.6 |",
    "| FR-PY | Payments and refunds | 3.7 |",
    "| FR-IQ | Inquiries and communication | 3.8 |",
    "| FR-DB | Dashboards and monitoring | 3.9 |",
    "| NFR-* | Non-functional requirement | 4 |",
    "",
    "## 4. Priority values",
    "",
    "| Value | Meaning |",
    "|---|---|",
    "| **Must** | Validated by a persevere experiment, or stated directly by the client. The system is not acceptable without it |",
    "| **Should** | Supported by client statements or survey data, but not validated by a completed experiment. Expected in the first release |",
    "| **Could** | Weak or partial evidence. Build only if time allows |",
    "",
    "## 5. Use case IDs",
    "",
    "| ID | Title | Actor |",
    "|---|---|---|",
]
for use_case in use_cases:
    glossary_lines.append(f"| {use_case['id']} | {use_case['title']} | {use_case['actor']} |")
glossary_lines += [
    "",
    "## 6. Diagram IDs",
    "",
    "| ID | Meaning |",
    "|---|---|",
    "| R-1 | Fishbone diagram |",
    "| R-2 | Validation Board |",
    "| R-3 | Main use case diagram |",
    "| R-5 | Activity diagrams, twelve canvases for six functions |",
    "| R-5.1a | Authenticate Access, Customer side |",
    "| R-5.1b | Authenticate Access, Owner and Staff side |",
    "| R-5.2a | Manage Services, Customer side |",
    "| R-5.2b | Manage Services, Owner and Staff side |",
    "| R-5.3a | Manage Booking, Customer side |",
    "| R-5.3b | Manage Booking, Owner and Staff side |",
    "| R-5.3c | Manage Booking, Batch Change and Advisory |",
    "| R-5.4a | Manage Inquiries, Customer side |",
    "| R-5.4b | Manage Inquiries, Owner and Staff side |",
    "| R-5.5a | Manage Account, Customer side |",
    "| R-5.5b | Manage Account, Owner and Staff side |",
    "| R-5.6 | Manage Logs, Owner |",
    "",
    "## 7. Data enum values",
    "",
    "Every enum below is read from the data dictionary in `SRS.md` section 6.2.",
    "",
    "| Entity | Field | Values |",
    "|---|---|---|",
]
for item in enums:
    glossary_lines.append(
        f"| **{item['entity']}** | {item['field']} | {item['values']} |"
    )
glossary_lines += [
    "",
    "### Experiment outcomes",
    "",
    "This is project vocabulary, not a data field in the SRS.",
    "",
    "| Outcome | Meaning |",
    "|---|---|",
    "| Persevere | The assumption was supported, so the solution proceeds |",
    "| Pivot | The assumption was not supported, so the solution is dropped or reshaped |",
    "| Pending | The experiment has no result yet |",
    "",
    "## 8. Terms to avoid",
    "",
    "| Avoid | Use instead | Why |",
    "|---|---|---|",
    "| Separate Owner and Staff actors | Customer and Admin | Admin covers both roles for now, by team decision |",
    "| Manage Login | Login | SRS section 5.1 names the function Login |",
    "| The real business name | Client A | Anonymization rule |",
    "| S9.5 as a feature | Deferred, pending a restated assumption | Experiment 12 pivoted on a negatively phrased assumption |",
    "",
]
(BASE / "GLOSSARY.md").write_text("\n".join(glossary_lines) + "\n", encoding="utf-8")

print(f"Wrote SRS-MAP.md, REQUIREMENTS-INDEX.md, TRACEABILITY-MAP.md, GLOSSARY.md")
print(f"FR: {len(functional)}, NFR: {len(nonfunctional)}, UC: {len(use_cases)}, entities: {len(entities)}")
print(f"Unmapped FR: {', '.join(item['id'] for item in unmapped) or 'none'}")
