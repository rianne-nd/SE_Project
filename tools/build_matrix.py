# Builds Interview_Questions_Scoring_Matrix.xlsx
# Scoring matrix for SE1 Group 4 interview questions (Operations / Process [+ optional 3rd area])

import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import CellIsRule, ColorScaleRule, FormulaRule
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.table import Table, TableStyleInfo

OUT = "Interview_Questions_Scoring_Matrix.xlsx"

# ---------- shared styles ----------
NAVY = "1F3864"
BLUE = "2E5F8A"
LIGHT = "DCE6F1"
GREY = "F2F2F2"
GREEN = "C6EFCE"
AMBER = "FFEB9C"
RED = "FFC7CE"

thin = Side(style="thin", color="BFBFBF")
BORDER = Border(left=thin, right=thin, top=thin, bottom=thin)

H_FONT = Font(bold=True, color="FFFFFF", size=10)
H_FILL = PatternFill("solid", fgColor=BLUE)
H_ALIGN = Alignment(horizontal="center", vertical="center", wrap_text=True)
CELL_ALIGN = Alignment(vertical="top", wrap_text=True)

TITLE_FONT = Font(bold=True, size=14, color=NAVY)
SUB_FONT = Font(italic=True, size=10, color="595959")

wb = openpyxl.Workbook()

# =====================================================================
# SHEET 1: README
# =====================================================================
ws = wb.active
ws.title = "1. README"
ws.sheet_properties.tabColor = NAVY
ws.column_dimensions["A"].width = 3
ws.column_dimensions["B"].width = 26
ws.column_dimensions["C"].width = 92

ws["B2"] = "INTERVIEW QUESTIONS — SCORING & SELECTION MATRIX"
ws["B2"].font = TITLE_FONT
ws["B3"] = "Software Engineering 1 — Group 4 | Client: travel and tours business (anonymized)"
ws["B3"].font = SUB_FONT

rows = [
    ("PURPOSE", "Rank and select interview questions objectively so the group's chosen set is based on agreed criteria rather than preference alone."),
    ("AREA RULE", "The activity requires 2 areas, with a maximum of 3. Set the areas you are tackling in '4. Settings' -> Areas, then only use those values in the Area column."),
    ("HOW TO USE", "1) Each member adds their own questions in '3. Question Bank'. 2) Every member rated by at least 2 other members. 3) Ratings are 1-5 per criterion in columns L-Q. 4) Weighted Score (col H) calculates automatically, Rank (col I) recalculates. 5) Sort or filter by Rank, then copy the chosen rows into '5. Shortlist'."),
    ("SCORING", "Weighted Score = sum of (criterion rating x criterion weight), converted to a 0-100 scale. Weights live in '4. Settings' and can be edited — the total of all weights must stay at 100."),
    ("SELECTION TARGET", "Per area: 3 main questions selected, plus 1 probe each. Use the Status column to mark Selected / Backup / Rejected so the decision trail is documented."),
    ("OWNERSHIP", "The 'Author' column records who wrote each question, for proper acknowledgement. The 'Rated By' column records who scored it, so a rating can always be traced to a person."),
    ("REVIEW FLAGS", "The 'Q Review' column is a self-check per the activity: OPEN (not answerable by yes/no), NEUTRAL (does not assume a particular system/solution), LEADING (needs rewriting), CLOSED (needs rewriting). Use the 'Review Notes' column to say what to fix."),
    ("OPEN ITEMS", "Use 'Open Items / Concerns' for anything unresolved about that question — a fact to confirm, a follow-up email needed, or a concern raised during the meeting."),
    ("BEFORE SUBMITTING", "Anonymize the client in '4. Settings' (name the business only as a generic travel and tours business). Never put the client's real name, account number, or page in this workbook."),
    ("NOTE", "Under the activity rules, AI is permitted only for grammar checking and for checking whether a question is leading or open-ended. All question content and ratings must come from group members."),
]
r = 5
for label, text in rows:
    ws.cell(r, 2, label).font = Font(bold=True, color=NAVY, size=10)
    c = ws.cell(r, 3, text)
    c.alignment = Alignment(wrap_text=True, vertical="top")
    ws.row_dimensions[r].height = 30
    r += 1

ws.cell(r + 1, 2, "SHEET GUIDE").font = Font(bold=True, color=NAVY, size=11)
guide = [
    ("2. Dashboard", "Coverage and score summary — shows whether each area has enough strong questions."),
    ("3. Question Bank", "The main working sheet: all questions, all scores, auto-calculated weighted total and rank."),
    ("4. Settings", "Areas in scope, sub-areas, scoring criteria and weights, status list, team list."),
    ("5. Shortlist", "The final chosen questions for the interview, in the order they will be asked."),
    ("6. Contributors", "Who wrote what and who rated what — acknowledgement and workload balance."),
    ("7. Rating Guide", "What each 1-5 rating means, per criterion, so scores are consistent across members."),
]
r += 2
for label, text in guide:
    ws.cell(r, 2, label).font = Font(bold=True, size=10)
    ws.cell(r, 3, text).alignment = Alignment(wrap_text=True, vertical="top")
    r += 1

# =====================================================================
# SHEET 2: SETTINGS  (built first because other sheets reference it)
# =====================================================================
st = wb.create_sheet("4. Settings")
st.sheet_properties.tabColor = "808080"
st.column_dimensions["A"].width = 30
st.column_dimensions["B"].width = 12
st.column_dimensions["C"].width = 58
st.column_dimensions["D"].width = 12
st.column_dimensions["E"].width = 70

def section(sheet, row, text):
    c = sheet.cell(row, 1, text)
    c.font = Font(bold=True, size=11, color="FFFFFF")
    c.fill = PatternFill("solid", fgColor=BLUE)
    sheet.cell(row, 2).fill = PatternFill("solid", fgColor=BLUE)
    sheet.cell(row, 3).fill = PatternFill("solid", fgColor=BLUE)
    sheet.cell(row, 4).fill = PatternFill("solid", fgColor=BLUE)
    sheet.cell(row, 5).fill = PatternFill("solid", fgColor=BLUE)

st["A1"] = "SETTINGS"
st["A1"].font = TITLE_FONT
st["A2"] = "Edit the weights here — the Question Bank recalculates automatically."
st["A2"].font = SUB_FONT

# --- Group info ---
section(st, 4, "GROUP INFO")
st["A5"] = "Group no."; st["B5"] = "GrpNo"
st["A6"] = "Course / Section"; st["B6"] = "SE1"
st["A7"] = "Client (anonymized)"; st["B7"] = "Travel and tours business"
st["A8"] = "Interview type"; st["B8"] = "Initial Interview"
for rr in range(5, 9):
    st.cell(rr, 1).font = Font(bold=True, size=10)
    st.cell(rr, 2).alignment = Alignment(horizontal="left")

# --- Areas in scope ---
section(st, 10, "AREAS IN SCOPE  (2 required, 3 maximum)")
st["A11"] = "Area"; st["B11"] = "In scope"; st["C11"] = "Focus (what to uncover)"
st["A12"] = "OPERATIONS"; st["B12"] = "YES"; st["C12"] = "The organization and the relevant business work — who the client is and how the business runs."
st["A13"] = "PROCESS";    st["B13"] = "YES"; st["C13"] = "The activities, their sequence, and the transactions — how work moves from start to finish."
st["A14"] = "(optional 3rd)"; st["B14"] = "NO"; st["C14"] = "Leave as NO unless the group decides to add a third area. Then replace the name."
for rr in range(11, 15):
    for cc in range(1, 4):
        st.cell(rr, cc).border = BORDER
        st.cell(rr, cc).alignment = CELL_ALIGN
    st.cell(rr, 1).font = Font(bold=True, size=10)
st["B11"].font = Font(bold=True, size=10)
st["B12"].font = Font(bold=True, size=10)
st["B13"].font = Font(bold=True, size=10)
st["B14"].font = Font(bold=True, size=10)

# --- Sub-areas ---
section(st, 16, "SUB-AREAS")
st["A17"] = "Sub-area"; st["B17"] = "Area"; st["C17"] = "Notes"
subs = [
    ("Organization", "OPERATIONS", "How the business and its services are structured."),
    ("Staffing", "OPERATIONS", "Roles, responsibilities, who does what."),
    ("Suppliers", "OPERATIONS", "Partners, drivers, boat and activity operators."),
    ("Capacity", "OPERATIONS", "Guides, rooms, vehicles, equipment availability."),
    ("Demand", "OPERATIONS", "Booking volume, peak and slow periods."),
    ("Tools", "OPERATIONS", "Systems, apps, records currently in use."),
    ("Reporting", "OPERATIONS", "How performance is tracked and reported."),
    ("Growth", "OPERATIONS", "Changes underway and operational limits."),
    ("Booking", "PROCESS", "Inquiry to confirmed reservation."),
    ("Payment", "PROCESS", "Deposits, balances, receipts."),
    ("Itinerary", "PROCESS", "How a tour package is assembled."),
    ("Scheduling", "PROCESS", "Assignment of dates, times and resources."),
    ("Service Delivery", "PROCESS", "The service day itself, step by step."),
    ("Handoff", "PROCESS", "Transfers of work between people or teams."),
    ("Exceptions", "PROCESS", "Delays, weather, no-shows, rebooking."),
    ("Closure", "PROCESS", "Confirmation the service was completed."),
]
for i, (s, a, n) in enumerate(subs):
    rr = 18 + i
    st.cell(rr, 1, s).font = Font(size=10)
    st.cell(rr, 2, a).font = Font(size=10)
    st.cell(rr, 3, n).alignment = CELL_ALIGN
    for cc in range(1, 4):
        st.cell(rr, cc).border = BORDER

# --- Criteria and weights ---
section(st, 36, "SCORING CRITERIA AND WEIGHTS  (1-5 each; weights must total 100)")
st["A37"] = "Criterion"; st["B37"] = "Weight"; st["C37"] = "What it measures"; st["D37"] = "Col"; st["E37"] = "1 = weak ... 5 = strong"
st["A37"].font = Font(bold=True, size=10); st["B37"].font = Font(bold=True, size=10)
st["C37"].font = Font(bold=True, size=10); st["D37"].font = Font(bold=True, size=10)
st["E37"].font = Font(bold=True, size=10)
for cc in range(1, 6):
    st.cell(37, cc).fill = PatternFill("solid", fgColor=LIGHT)
    st.cell(37, cc).border = BORDER
    st.cell(37, cc).alignment = H_ALIGN

crit = [
    ("Open-endedness", 20, "Can it be answered with yes/no?", "L", "1 = yes/no only ... 5 = invites a full narrative"),
    ("Neutrality", 20, "Does it avoid assuming a solution?", "M", "1 = leads to a system/feature ... 5 = fully neutral about the current reality"),
    ("Actionability", 20, "Will the answer help model process, rules, data, scope or requirements?", "N", "1 = vague ... 5 = directly yields modelable detail"),
    ("Evidence focus", 15, "Does it seek a recent example, step, exception, or handoff?", "O", "1 = opinion only ... 5 = requests a concrete incident"),
    ("Business relevance", 15, "How central is this to the client's actual work?", "P", "1 = peripheral ... 5 = core to operations/process"),
    ("Clarity", 10, "Is the wording simple and unambiguous for a non-technical client?", "Q", "1 = confusing ... 5 = plain and direct"),
]
for i, (name, w, measured, col, anchors) in enumerate(crit):
    rr = 38 + i
    st.cell(rr, 1, name).font = Font(bold=True, size=10)
    st.cell(rr, 2, w).alignment = Alignment(horizontal="center")
    st.cell(rr, 3, measured).alignment = CELL_ALIGN
    st.cell(rr, 4, col).alignment = Alignment(horizontal="center")
    st.cell(rr, 5, anchors).alignment = CELL_ALIGN
    for cc in range(1, 6):
        st.cell(rr, cc).border = BORDER
st.cell(44, 1, "TOTAL WEIGHT").font = Font(bold=True, size=10, color=NAVY)
st.cell(44, 2, "=SUM(B38:B43)").font = Font(bold=True, size=10, color=NAVY)
st.cell(44, 2).alignment = Alignment(horizontal="center")
st.cell(44, 5, 'If this is not 100, scores will be off. Adjust the weights until it reads 100.').font = Font(italic=True, size=9, color="C00000")
st.cell(44, 5).alignment = CELL_ALIGN

# --- Lists ---
section(st, 46, "LISTS  (used for dropdowns)")
st["A47"] = "Status"; st["B47"] = "Review flag"
st["A47"].font = Font(bold=True, size=10); st["B47"].font = Font(bold=True, size=10)
statuses = ["Draft", "For Review", "Reviewed", "Selected", "Backup", "Rejected"]
flags = ["OPEN", "NEUTRAL", "LEADING", "CLOSED", "NEEDS WORK"]
for i, s in enumerate(statuses):
    st.cell(48 + i, 1, s).font = Font(size=10)
for i, f in enumerate(flags):
    st.cell(48 + i, 2, f).font = Font(size=10)

section(st, 56, "TEAM MEMBERS  (feeds the Author / Rated By dropdowns)")
st["A57"] = "Member name"; st["A57"].font = Font(bold=True, size=10)
members = ["Member 1", "Member 2", "Member 3", "Member 4", "Member 5"]
for i, m in enumerate(members):
    st.cell(58 + i, 1, m).font = Font(size=10)

st.cell(64, 1, "AREAS for the Area dropdown:").font = Font(bold=True, size=10, color=NAVY)
for i in range(3):
    st.cell(65 + i, 1, f"=A{12+i}").font = Font(size=10)

# Named ranges for validation
wb.defined_names.add(openpyxl.workbook.defined_name.DefinedName("AreaList", attr_text="'4. Settings'!$A$12:$A$14"))
wb.defined_names.add(openpyxl.workbook.defined_name.DefinedName("SubAreaList", attr_text="'4. Settings'!$A$18:$A$33"))
wb.defined_names.add(openpyxl.workbook.defined_name.DefinedName("StatusList", attr_text="'4. Settings'!$A$48:$A$53"))
wb.defined_names.add(openpyxl.workbook.defined_name.DefinedName("FlagList", attr_text="'4. Settings'!$B$48:$B$52"))
wb.defined_names.add(openpyxl.workbook.defined_name.DefinedName("MemberList", attr_text="'4. Settings'!$A$58:$A$62"))

# =====================================================================
# SHEET 3: RATING GUIDE
# =====================================================================
rg = wb.create_sheet("7. Rating Guide")
rg.sheet_properties.tabColor = "808080"
rg.column_dimensions["A"].width = 22
rg.column_dimensions["B"].width = 8
rg.column_dimensions["C"].width = 34
rg.column_dimensions["D"].width = 34
rg.column_dimensions["E"].width = 34
rg.column_dimensions["F"].width = 34
rg.column_dimensions["G"].width = 34
rg["A1"] = "RATING GUIDE — what each score means"
rg["A1"].font = TITLE_FONT
rg["A2"] = "Use these anchors so two members scoring the same question land on the same number."
rg["A2"].font = SUB_FONT
rg["A3"] = "Rule: if a question is CLOSED or LEADING in the Q Review column, correct it before scoring — do not score a flawed question highly."
rg["A3"].font = Font(italic=True, size=10, color="C00000")

hdr = ["Criterion", "Wt.", "1 — Weak", "2 — Below average", "3 — Acceptable", "4 — Strong", "5 — Excellent"]
for i, h in enumerate(hdr):
    c = rg.cell(5, 1 + i, h)
    c.font = H_FONT; c.fill = H_FILL; c.alignment = H_ALIGN; c.border = BORDER

guide = [
    ("Open-endedness", 20,
     "Yes/no only. 'Do you have problems with X?'",
     "Mostly closed, but invites a short reason.",
     "Open but narrow — one fact per answer.",
     "Open and invites a described sequence.",
     "Open, narrative, and invites examples unprompted."),
    ("Neutrality", 20,
     "Assumes a system or feature. 'Would you like automated alerts?'",
     "Hints at the desired solution.",
     "Neutral wording, mild leading tone.",
     "Asks about current reality only.",
     "Fully neutral and cannot be read as a sales pitch."),
    ("Actionability", 20,
     "Answer gives nothing modelable.",
     "Answer gives vague background only.",
     "Answer yields one modelable detail.",
     "Answer yields steps, rules, or data.",
     "Answer directly populates process, rules, data, or scope."),
    ("Evidence focus", 15,
     "Opinion or general impression only.",
     "General description, no example.",
     "Describes normal practice.",
     "Asks about a recent case or a handoff.",
     "Requests a specific incident with cause and outcome."),
    ("Business relevance", 15,
     "Peripheral to the client's work.",
     "Background context only.",
     "Useful supporting detail.",
     "Addresses a core activity.",
     "Addresses the core activity the system must support."),
    ("Clarity", 10,
     "Long, multi-topic, confusing.",
     "Two questions in one sentence.",
     "Understandable but wordy.",
     "Plain and single-topic.",
     "Plain, direct, understandable by a non-technical client."),
]
for i, row in enumerate(guide):
    rr = 6 + i
    for j, v in enumerate(row):
        c = rg.cell(rr, 1 + j, v)
        c.border = BORDER
        c.alignment = CELL_ALIGN
        if j == 0:
            c.font = Font(bold=True, size=10)
        if j == 1:
            c.alignment = Alignment(horizontal="center")
    rg.row_dimensions[rr].height = 34

rg.cell(14, 1, "SCORE BANDS").font = Font(bold=True, size=11, color=NAVY)
bands = [("85 - 100", "Strong — shortlist candidate."), ("70 - 84", "Good — use as backup or minor edit."),
         ("55 - 69", "Weak — rewrite before using."), ("Below 55", "Reject or rewrite from scratch.")]
for i, (b, m) in enumerate(bands):
    rr = 15 + i
    rg.cell(rr, 1, b).font = Font(bold=True, size=10)
    rg.cell(rr, 2, m).alignment = Alignment(vertical="top")
    rg.merge_cells(start_row=rr, start_column=2, end_row=rr, end_column=4)

rg.cell(20, 1, "AI USE RULE (activity constraint)").font = Font(bold=True, size=11, color=NAVY)
ai = [
    "AI may be used ONLY for grammar checking and for checking whether a question is leading or open-ended.",
    "The 'Q Review' and 'Review Notes' columns are where that check is recorded.",
    "Question content, ratings, and selection decisions must be made by group members.",
    "Anonymize client information before pasting anything into an AI tool.",
]
for i, t in enumerate(ai):
    rr = 21 + i
    rg.cell(rr, 1, "-").font = Font(size=10)
    rg.cell(rr, 2, t).alignment = Alignment(vertical="top", wrap_text=True)
    rg.merge_cells(start_row=rr, start_column=2, end_row=rr, end_column=7)
    rg.row_dimensions[rr].height = 26

# =====================================================================
# SHEET 4: QUESTION BANK
# =====================================================================
qb = wb.create_sheet("3. Question Bank")
qb.sheet_properties.tabColor = "2E75B6"

cols = [
    ("Q-ID", 9),
    ("Area", 13),
    ("Sub-area", 16),
    ("Main Question", 62),
    ("Probe Question", 62),
    ("Author", 13),
    ("Status", 12),
    ("Weighted Score", 11),
    ("Rank", 7),
    ("Priority Flag", 13),
    ("Rated By", 22),
    ("Open-endedness (20)", 11),
    ("Neutrality (20)", 11),
    ("Actionability (20)", 11),
    ("Evidence focus (15)", 11),
    ("Business relevance (15)", 11),
    ("Clarity (10)", 11),
    ("Q Review", 12),
    ("Review Notes", 34),
    ("Open Items / Concerns", 40),
    ("Source / Notes", 26),
    ("Date Added", 12),
    ("Date Reviewed", 12),
    ("Est. Answer Time (min)", 10),
    ("Final Selection", 12),
    ("Order in Interview", 10),
    ("Module / Requirement Link", 22),
]
for i, (name, width) in enumerate(cols):
    qb.column_dimensions[get_column_letter(1 + i)].width = width
    c = qb.cell(1, 1 + i, name)
    c.font = H_FONT; c.fill = H_FILL; c.alignment = H_ALIGN; c.border = BORDER
qb.row_dimensions[1].height = 44
qb.freeze_panes = "D2"

# Number formats + alignment for scoring columns I..R (9..18)
NUM_COLS = [12, 13, 14, 15, 16, 17]      # L..Q ratings
CALC_COLS = [8, 9]                        # H score, I rank

FORMULA_TMPL = (
    "=IF(COUNT(L{r}:Q{r})=0,\"\",ROUND("
    "(L{r}*'4. Settings'!$B$38+M{r}*'4. Settings'!$B$39+N{r}*'4. Settings'!$B$40"
    "+O{r}*'4. Settings'!$B$41+P{r}*'4. Settings'!$B$42+Q{r}*'4. Settings'!$B$43)"
    "/SUM('4. Settings'!$B$38:$B$43)*20,1))"
)
RANK_TMPL = "=IF(H{r}=\"\",\"\",SUMPRODUCT(($H$2:$H$3=$H{r})*1))"

# =====================================================================
# SHEET 5: SHORTLIST
# =====================================================================
sl = wb.create_sheet("5. Shortlist")
sl.sheet_properties.tabColor = "548235"
sl_cols = [
    ("Order", 8), ("Q-ID", 9), ("Area", 13), ("Sub-area", 16),
    ("Main Question", 62), ("Probe Question", 62), ("Weighted Score", 12),
    ("Probe Ready?", 12), ("Reason Selected", 40), ("Asked By", 13),
]
for i, (name, width) in enumerate(sl_cols):
    sl.column_dimensions[get_column_letter(1 + i)].width = width
    c = sl.cell(1, 1 + i, name)
    c.font = H_FONT; c.fill = H_FILL; c.alignment = H_ALIGN; c.border = BORDER
sl.row_dimensions[1].height = 34
sl.freeze_panes = "E2"

sl["A2"] = "Fill this sheet by copying the rows you selected from '3. Question Bank' (Paste Special -> Values). Keep one row per main question, with its probe underneath or beside it."
sl["A2"].font = Font(italic=True, size=10, color="C00000")
sl.merge_cells("A2:J2")
sl.row_dimensions[2].height = 18

sl["A4"] = "SELECTION CHECKLIST"
sl["A4"].font = Font(bold=True, size=11, color=NAVY)
checks = [
    "At least 3 main questions for the Operations area, each with exactly 1 probe.",
    "At least 3 main questions for the Process area, each with exactly 1 probe.",
    "If a third area is used, it also has at least 3 main questions with probes.",
    "No question is flagged CLOSED or LEADING in the Q Review column.",
    "Every selected question has been rated by at least 2 members other than the author.",
    "Every selected question can be asked in under 10 minutes.",
    "All client identifiers are anonymized in this workbook.",
    "The author of each selected question is recorded for acknowledgement.",
]
for i, t in enumerate(checks):
    rr = 5 + i
    sl.cell(rr, 1, "[  ]").font = Font(size=11)
    sl.cell(rr, 2, t).alignment = Alignment(vertical="top", wrap_text=True)
    sl.merge_cells(start_row=rr, start_column=2, end_row=rr, end_column=10)
    sl.row_dimensions[rr].height = 24

# =====================================================================
# SHEET 6: CONTRIBUTORS
# =====================================================================
ct = wb.create_sheet("6. Contributors")
ct.sheet_properties.tabColor = "808080"
ct_cols = [("Member", 22), ("Role", 26), ("Questions Authored", 16), ("Questions Rated", 16),
           ("Areas Covered", 24), ("Sub-areas Covered", 34), ("Notes", 40)]
for i, (name, width) in enumerate(ct_cols):
    ct.column_dimensions[get_column_letter(1 + i)].width = width
    c = ct.cell(1, 1 + i, name)
    c.font = H_FONT; c.fill = H_FILL; c.alignment = H_ALIGN; c.border = BORDER
ct.row_dimensions[1].height = 34
for rr in range(2, 12):
    ct.cell(rr, 1, f"='4. Settings'!A{55+rr}").font = Font(size=10)
    for cc in range(1, 8):
        ct.cell(rr, cc).border = BORDER
        ct.cell(rr, cc).alignment = CELL_ALIGN
ct["A14"] = "The Member column pulls from '4. Settings'. Fill in the rest manually."
ct["A14"].font = Font(italic=True, size=10, color="C00000")

# =====================================================================
# SHEET 7: DASHBOARD
# =====================================================================
db = wb.create_sheet("2. Dashboard")
db.sheet_properties.tabColor = "C00000"
db.column_dimensions["A"].width = 3
for col, w in zip("BCDEFGH", [26, 24, 12, 14, 14, 12, 14]):
    db.column_dimensions[col].width = w

db["B2"] = "DASHBOARD — coverage and selection status"
db["B2"].font = TITLE_FONT
db["B3"] = "Everything here recalculates from '3. Question Bank'. Update the bank, not this sheet."
db["B3"].font = SUB_FONT

db["B5"] = "BY AREA"
db["B5"].font = Font(bold=True, size=11, color=NAVY)
hdrs = ["Area", "In scope", "Questions", "Selected", "Avg Score", "Has 3 mains?", "Status"]
for i, h in enumerate(hdrs):
    c = db.cell(6, 2 + i, h)
    c.font = H_FONT; c.fill = H_FILL; c.alignment = H_ALIGN; c.border = BORDER

for i in range(3):
    rr = 7 + i
    sr = 12 + i
    db.cell(rr, 2, f"='4. Settings'!A{sr}").font = Font(bold=True, size=10)
    db.cell(rr, 3, f"='4. Settings'!B{sr}").alignment = Alignment(horizontal="center")
    db.cell(rr, 4, f"=COUNTIF('3. Question Bank'!$B:$B,$B{rr})").alignment = Alignment(horizontal="center")
    db.cell(rr, 5, f'=COUNTIFS(\'3. Question Bank\'!$B:$B,$B{rr},\'3. Question Bank\'!$Y:$Y,"YES")').alignment = Alignment(horizontal="center")
    db.cell(rr, 6, f'=IFERROR(ROUND(AVERAGEIF(\'3. Question Bank\'!$B:$B,$B{rr},\'3. Question Bank\'!$H:$H),1),"")').alignment = Alignment(horizontal="center")
    db.cell(rr, 7, f'=IF($D{rr}>=3,"Yes","NO")').alignment = Alignment(horizontal="center")
    db.cell(rr, 8, f'=IF(AND($C{rr}="YES",$D{rr}<3),"NEEDS MORE QUESTIONS",IF(AND($C{rr}="YES",$D{rr}>=3),"OK","not in scope"))').alignment = Alignment(horizontal="left")
    for cc in range(2, 9):
        db.cell(rr, cc).border = BORDER

db["B11"] = "TOTALS"
db["B11"].font = Font(bold=True, size=11, color=NAVY)
tot = [
    ("Total questions in bank", "=COUNTA('3. Question Bank'!$A$2:$A$500)"),
    ("Questions selected", '=COUNTIF(\'3. Question Bank\'!$Y:$Y,"YES")'),
    ("Areas in scope", '=COUNTIF(\'4. Settings\'!$B$12:$B$14,"YES")'),
    ("Average score (all)", '=IFERROR(ROUND(AVERAGE(\'3. Question Bank\'!$H$2:$H$500),1),"")'),
    ("Highest score", '=IFERROR(MAX(\'3. Question Bank\'!$H$2:$H$500),"")'),
    ("Flagged LEADING / CLOSED", '=COUNTIF(\'3. Question Bank\'!$R:$R,"LEADING")+COUNTIF(\'3. Question Bank\'!$R:$R,"CLOSED")'),
    ("Open items / concerns raised", "=COUNTA('3. Question Bank'!$T$2:$T$500)"),
]
for i, (label, formula) in enumerate(tot):
    rr = 12 + i
    db.cell(rr, 2, label).font = Font(bold=True, size=10)
    db.cell(rr, 3, formula).alignment = Alignment(horizontal="center")
    db.cell(rr, 3).font = Font(bold=True, size=10)
    db.cell(rr, 2).border = BORDER
    db.cell(rr, 3).border = BORDER

db["B21"] = "READINESS"
db["B21"].font = Font(bold=True, size=11, color=NAVY)
ready = [
    ("Questions available", "Selected (target 3)", "Operations ready to interview",
     '=IF(AND($D7>=3,$E7>=3),"PASS",IF($D7<3,"ADD MORE QUESTIONS",IF($E7<3,"SELECT "&(3-$E7)&" MORE","FAIL")))'),
    ("Questions available", "Selected (target 3)", "Process ready to interview",
     '=IF(AND($D8>=3,$E8>=3),"PASS",IF($D8<3,"ADD MORE QUESTIONS",IF($E8<3,"SELECT "&(3-$E8)&" MORE","FAIL")))'),
    ("Required areas", "2 or 3", "Areas in scope is valid",
     '=IF(AND(COUNTIF(\'4. Settings\'!$B$12:$B$14,"YES")>=2,COUNTIF(\'4. Settings\'!$B$12:$B$14,"YES")<=3),"PASS","FAIL - must be 2 or 3")'),
    ("Quality screen", "0 flagged", "No leading/closed question in the selection",
     '=IF(AND(COUNTIFS(\'3. Question Bank\'!$Y:$Y,"YES",\'3. Question Bank\'!$R:$R,"LEADING")=0,COUNTIFS(\'3. Question Bank\'!$Y:$Y,"YES",\'3. Question Bank\'!$R:$R,"CLOSED")=0),"PASS","FAIL - fix flagged questions")'),
]
for i, (l1, l2, label, formula) in enumerate(ready):
    rr = 22 + i
    db.cell(rr, 2, label).font = Font(bold=True, size=10)
    db.cell(rr, 3, formula).alignment = Alignment(horizontal="center")
    db.cell(rr, 3).font = Font(bold=True, size=10)
    db.cell(rr, 2).border = BORDER
    db.cell(rr, 3).border = BORDER
    db.cell(rr, 4, l1).font = Font(italic=True, size=8, color="808080")
    db.cell(rr, 5, l2).font = Font(italic=True, size=8, color="808080")

db["B27"] = "BY SUB-AREA"
db["B27"].font = Font(bold=True, size=11, color=NAVY)
for i, h in enumerate(["Sub-area", "Area", "Questions", "Selected", "Avg Score"]):
    c = db.cell(28, 2 + i, h)
    c.font = H_FONT; c.fill = H_FILL; c.alignment = H_ALIGN; c.border = BORDER
for i in range(16):
    rr = 29 + i
    sr = 18 + i
    db.cell(rr, 2, f"='4. Settings'!A{sr}").font = Font(size=10)
    db.cell(rr, 3, f"='4. Settings'!B{sr}").font = Font(size=10)
    db.cell(rr, 4, f"=COUNTIF('3. Question Bank'!$C:$C,$B{rr})").alignment = Alignment(horizontal="center")
    db.cell(rr, 5, f'=COUNTIFS(\'3. Question Bank\'!$C:$C,$B{rr},\'3. Question Bank\'!$Y:$Y,"YES")').alignment = Alignment(horizontal="center")
    db.cell(rr, 6, f'=IFERROR(ROUND(AVERAGEIF(\'3. Question Bank\'!$C:$C,$B{rr},\'3. Question Bank\'!$H:$H),1),"")').alignment = Alignment(horizontal="center")
    for cc in range(2, 7):
        db.cell(rr, cc).border = BORDER

# =====================================================================
# SHEET 8: SCORE TRACE (audit)
# =====================================================================
tr = wb.create_sheet("8. Score Trace")
tr.sheet_properties.tabColor = "808080"
tr.column_dimensions["A"].width = 3
tr.column_dimensions["B"].width = 14
tr["B2"] = "SCORE TRACE — how the weighted score is computed"
tr["B2"].font = TITLE_FONT
tr["B3"] = "Shows the arithmetic for any Q-ID you type in B5, so a rating can be justified on the spot."
tr["B3"].font = SUB_FONT
tr["B5"] = "Q-ID:"; tr["B5"].font = Font(bold=True, size=10)
tr["C5"] = "Q-001"
tr["C5"].font = Font(bold=True, size=11, color="C00000")
tr["C5"].fill = PatternFill("solid", fgColor="FFF2CC")

tr["B7"] = "Step"; tr["C7"] = "Criterion"; tr["D7"] = "Rating"; tr["E7"] = "Weight"; tr["F7"] = "Contribution"
for cc in range(2, 7):
    c = tr.cell(7, cc); c.font = H_FONT; c.fill = H_FILL; c.alignment = H_ALIGN; c.border = BORDER

crit_names = ["Open-endedness", "Neutrality", "Actionability", "Evidence focus", "Business relevance", "Clarity"]
rating_cols = ["L", "M", "N", "O", "P", "Q"]
for i in range(6):
    rr = 8 + i
    tr.cell(rr, 2, i + 1).alignment = Alignment(horizontal="center")
    tr.cell(rr, 3, crit_names[i]).font = Font(size=10)
    tr.cell(rr, 4, f'=IFERROR(INDEX(\'3. Question Bank\'!${rating_cols[i]}:${rating_cols[i]},MATCH($C$5,\'3. Question Bank\'!$A:$A,0)),"")').alignment = Alignment(horizontal="center")
    tr.cell(rr, 5, f"='4. Settings'!B{38+i}").alignment = Alignment(horizontal="center")
    tr.cell(rr, 6, f'=IF($D{rr}="","",$D{rr}*$E{rr})').alignment = Alignment(horizontal="center")
    for cc in range(2, 7):
        tr.cell(rr, cc).border = BORDER

tr.cell(15, 3, "Weighted total (out of 100)").font = Font(bold=True, size=10, color=NAVY)
tr.cell(15, 6, "=IFERROR(ROUND(SUMPRODUCT($D$8:$D$13,$E$8:$E$13)/SUM($E$8:$E$13)*20,1),\"\")").font = Font(bold=True, size=11, color=NAVY)
tr.cell(15, 6).alignment = Alignment(horizontal="center")
tr.cell(15, 6).fill = PatternFill("solid", fgColor="FFF2CC")
tr.cell(15, 6).border = BORDER

tr.cell(17, 3, "Question text").font = Font(bold=True, size=10, color=NAVY)
tr.cell(18, 3, '=IFERROR(INDEX(\'3. Question Bank\'!$D:$D,MATCH($C$5,\'3. Question Bank\'!$A:$A,0)),"")')
tr.cell(18, 3).alignment = Alignment(wrap_text=True, vertical="top")
tr.merge_cells("C18:F20")
tr.cell(21, 3, "Probe text").font = Font(bold=True, size=10, color=NAVY)
tr.cell(22, 3, '=IFERROR(INDEX(\'3. Question Bank\'!$E:$E,MATCH($C$5,\'3. Question Bank\'!$A:$A,0)),"")')
tr.cell(22, 3).alignment = Alignment(wrap_text=True, vertical="top")
tr.merge_cells("C22:F24")
tr.cell(25, 3, "Review notes").font = Font(bold=True, size=10, color=NAVY)
tr.cell(26, 3, '=IFERROR(INDEX(\'3. Question Bank\'!$S:$S,MATCH($C$5,\'3. Question Bank\'!$A:$A,0)),"")')
tr.cell(26, 3).alignment = Alignment(wrap_text=True, vertical="top")
tr.merge_cells("C26:F28")
tr.cell(29, 3, "Open items / concerns").font = Font(bold=True, size=10, color=NAVY)
tr.cell(30, 3, '=IFERROR(INDEX(\'3. Question Bank\'!$T:$T,MATCH($C$5,\'3. Question Bank\'!$A:$A,0)),"")')
tr.cell(30, 3).alignment = Alignment(wrap_text=True, vertical="top")
tr.merge_cells("C30:F32")

# =====================================================================
# POPULATE THE QUESTION BANK
# =====================================================================
# (id, area, subarea, main, probe, author, status, ratings[6], review, reviewnotes, openitems, source, estmin, final, order, link)
BANK = [
 ("Q-001","OPERATIONS","Organization",
  "Can you walk us through how your travel and tours business is organized - the main services you offer, and the people or groups responsible for each one?",
  "When a day gets busy across transfers, tours, and rooms at the same time, who decides which activity or booking gets prioritized, and how is that decision passed on to the rest of the team?",
  "Member 1","Draft",[5,5,4,4,5,4],"OPEN","","","Operations bank O1-A",8,"","",""),
 ("Q-002","OPERATIONS","Organization",
  "Of the services you offer - transfers, water activities, land tours, and rooms - which ones use the same staff and resources, and which run separately?",
  "Where do two services depend on the same person, vehicle, or room, and what happens when both need it at once?",
  "Member 1","Draft",[5,5,5,4,5,4],"OPEN","","","Operations bank O1-B",8,"","",""),
 ("Q-003","OPERATIONS","Staffing",
  "Who makes up your team, and what does each person handle in a normal working day?",
  "When someone calls in absent or the day turns unusually busy, who covers their work, and how do you decide?",
  "Member 2","Draft",[5,5,4,4,5,5],"OPEN","","","Operations bank O2-A",7,"","",""),
 ("Q-004","OPERATIONS","Staffing",
  "Which roles in the business deal directly with guests, and which ones handle the work behind the scenes?",
  "At which point does a booking move from the front-line staff to the behind-the-scenes staff, and how is that handoff done?",
  "Member 2","Draft",[5,5,4,5,4,4],"OPEN","","","Operations bank O2-B",7,"","",""),
 ("Q-005","OPERATIONS","Demand",
  "How do your bookings and guest inquiries typically flow into the business over a normal week or month, and what does a peak period look like compared with a slow period?",
  "During your busiest period, at what point in the day or week does the workload become difficult to manage, and what do you usually do when that happens?",
  "Member 3","Draft",[5,5,5,4,5,4],"OPEN","","","Operations bank O3-A",9,"","",""),
 ("Q-006","OPERATIONS","Demand",
  "What does an inquiry usually look like when it first comes in, and how does it reach the business - through which channels?",
  "Do inquiries arrive mainly during certain hours, and what happens to the ones that arrive while the team is already out on a tour?",
  "Member 3","Draft",[5,5,4,4,4,4],"OPEN","","","Operations bank O3-B",8,"","",""),
 ("Q-007","OPERATIONS","Suppliers",
  "Besides your own staff, who else do you work with to deliver a service - for example transport drivers, or boat and activity operators - and how do those working relationships operate?",
  "When a partner or supplier is late, unavailable, or cannot deliver what was booked, how is that handled, and who is the point of contact for it?",
  "Member 4","Draft",[5,5,5,4,5,3],"OPEN","","","Operations bank O4-A",9,"","",""),
 ("Q-008","OPERATIONS","Suppliers",
  "For activities you do not run yourself, how do you arrange them on behalf of a guest?",
  "How do you confirm that a partner has actually accepted the booking, and what happens when their confirmation comes late or not at all?",
  "Member 4","Draft",[5,5,5,4,4,4],"OPEN","","","Operations bank O4-B",8,"","",""),
 ("Q-009","OPERATIONS","Capacity",
  "How do you keep track of the resources and services - guides, rooms, vehicles - that are available at any given time?",
  "Has there been a time when a resource or service was double-booked, or confirmed to two guests at once? Can you walk us through what happened and how it was resolved?",
  "Member 5","Draft",[5,5,5,5,5,5],"OPEN","","","Operations bank O5-A",9,"","",""),
 ("Q-010","OPERATIONS","Capacity",
  "Once a vehicle, guide, or room is assigned to a booking, where is that recorded, and how does the rest of the team see that it is already taken?",
  "What happens when a booking is cancelled or moved - how quickly does that resource become available again, and who updates it?",
  "Member 5","Draft",[5,5,5,4,5,4],"OPEN","","","Operations bank O5-B",8,"","",""),
 ("Q-011","OPERATIONS","Capacity",
  "How do you decide whether you have enough capacity to accept a new booking on a given day?",
  "When guests let you know at short notice or do not show up, what does that do to your plan for the rest of the day?",
  "Member 1","Draft",[5,5,5,4,5,4],"OPEN","","","Operations bank O5-C",8,"","",""),
 ("Q-012","OPERATIONS","Tools",
  "What tools, apps, or records do you currently use to run your daily operations?",
  "Which parts of the work still depend on memory, chat threads, or paper rather than a shared record?",
  "Member 2","Draft",[5,4,4,4,5,5],"NEUTRAL","","","Operations bank O7-A",8,"","",""),
 ("Q-013","OPERATIONS","Tools",
  "How do you currently keep guest details, bookings, and payments organized across the different services?",
  "When you need to look up a past booking or a guest's history, how do you find it, and how long does that usually take?",
  "Member 2","Draft",[5,4,5,4,4,4],"OPEN","","","Operations bank O7-B",8,"","",""),
 ("Q-014","OPERATIONS","Reporting",
  "How do you currently know how the business is performing - for example bookings, revenue, or missed services?",
  "What do you need to know regularly that you cannot currently see or confirm easily?",
  "Member 3","Draft",[5,4,4,3,4,4],"OPEN","","","Operations bank O8-A",8,"","",""),
 ("Q-015","OPERATIONS","Reporting",
  "What information do you prepare or check on a regular basis, who uses it, and how often is it needed?",
  "If you were away for a week, what would your staff struggle to report or reconstruct?",
  "Member 3","Draft",[5,5,4,4,4,4],"OPEN","","","Operations bank O8-B",8,"","",""),
 ("Q-016","OPERATIONS","Growth",
  "What is changing most in your business right now - in the services you offer, the guests you serve, or the way you work?",
  "What is the biggest operational limitation you face today in taking on more guests?",
  "Member 4","Draft",[5,4,4,3,4,4],"OPEN","","","Operations bank O10-A",7,"","",""),
 ("Q-017","OPERATIONS","Growth",
  "If the business doubled its bookings next season, what would need to change first in how you operate?",
  "What has stopped you from making that change so far?",
  "Member 4","Draft",[5,4,4,3,4,4],"OPEN","","","Operations bank O10-B",7,"","",""),
 ("Q-018","PROCESS","Booking",
  "Can you walk us through how a tour package or itinerary is created when a guest wants to book a tour?",
  "Once a guest expresses interest in a tour, what information do you need to gather from them before you can build the itinerary, and in what order do you usually collect it?",
  "Member 5","Draft",[5,5,5,4,5,5],"OPEN","","","Process probe set Q1",9,"","",""),
 ("Q-019","PROCESS","Itinerary",
  "What usually changes a standard package - a custom route, a specific pick-up time, a group size that does not fit the usual setup, or a tight schedule - and how do you adjust the itinerary when that happens?",
  "Who decides the final route, timing, and price of a package, and what rules or considerations guide those decisions - for example travel time between stops, tide or weather conditions, or the operator's schedule?",
  "Member 5","Draft",[5,5,5,5,5,4],"OPEN","","","Process probe set Q2-Q3",9,"","",""),
 ("Q-020","PROCESS","Booking",
  "Once the itinerary is finalized, what exactly does the guest receive, in what form is it given to them, and who else internally needs to see it before the tour day?",
  "When has an itinerary not matched what actually happened on the day of the tour, and what caused the difference?",
  "Member 1","Draft",[5,5,5,5,5,4],"OPEN","","","Process probe set Q4-Q5",9,"","",""),
 ("Q-021","PROCESS","Booking",
  "Can you walk us through how a guest booking is processed from the moment the inquiry is received until the service is completed?",
  "At which steps in that sequence do delays, errors, or rework usually occur, and what do you do to recover from them?",
  "Member 2","Draft",[5,5,5,4,5,4],"OPEN","","","Process bank P1",10,"","",""),
 ("Q-022","PROCESS","Payment",
  "How does a booking move from an inquiry to a confirmed reservation, and what information or payment must the guest provide before you consider it final?",
  "What are the common cases where a guest changes, cancels, or fails to complete a payment, and how do you currently track what is still unpaid or unconfirmed?",
  "Member 3","Draft",[5,5,5,4,5,4],"OPEN","","","Process bank P2",9,"","",""),
 ("Q-023","PROCESS","Service Delivery",
  "On the day of the service itself, what are the steps from the guest's pickup or meeting point until the service ends, and who is responsible at each point?",
  "What information do you hand over to the driver, guide, or boat operator before the service starts, and how does the office know the service has been completed?",
  "Member 4","Draft",[5,5,5,5,5,4],"OPEN","","","Process bank P3",10,"","",""),
 ("Q-024","PROCESS","Exceptions",
  "What happens when the normal process cannot be followed - for example a delayed flight, bad weather, an unavailable boat, or a guest who does not show up?",
  "In those situations, who is authorized to change the schedule, rebook, or issue a refund, and how is that decision recorded afterward?",
  "Member 5","Draft",[5,5,5,5,5,4],"OPEN","","","Process bank P4",9,"","",""),
 ("Q-025","PROCESS","Handoff",
  "When a booking is passed from the person who took the inquiry to the person who will deliver the service, what information goes with it?",
  "Has a booking ever been delivered incorrectly because information was missing or changed after the handoff? Can you walk us through it?",
  "Member 1","Draft",[5,5,5,5,4,4],"OPEN","","","Process - handoff coverage",9,"","",""),
 ("Q-026","PROCESS","Scheduling",
  "How are the dates and times for a booking decided once the guest has chosen a service?",
  "When a guest wants a date or time that is already taken, what do you usually offer instead, and who makes that decision?",
  "Member 2","Draft",[5,5,5,4,5,5],"OPEN","","","Process - scheduling coverage",8,"","",""),
 ("Q-027","PROCESS","Closure",
  "How do you confirm that a service was actually completed as booked?",
  "What happens after the service ends - is there any follow-up with the guest, and where is the result recorded?",
  "Member 3","Draft",[5,4,5,4,4,4],"OPEN","","","Process - closure coverage",8,"","",""),
]

start_row = 2
for i, row in enumerate(BANK):
    r = start_row + i
    (qid, area, sub, main, probe, author, status, ratings, review, rnotes, openitems, source, estmin, final, order, link) = row
    qb.cell(r, 1, qid).font = Font(bold=True, size=10)
    qb.cell(r, 2, area).font = Font(size=10)
    qb.cell(r, 3, sub).font = Font(size=10)
    qb.cell(r, 4, main).alignment = CELL_ALIGN
    qb.cell(r, 5, probe).alignment = CELL_ALIGN
    qb.cell(r, 6, author).font = Font(size=10)
    qb.cell(r, 7, status).alignment = Alignment(horizontal="center")
    qb.cell(r, 8, FORMULA_TMPL.format(r=r))
    qb.cell(r, 8).font = Font(bold=True, size=10)
    qb.cell(r, 8).number_format = "0.0"
    qb.cell(r, 8).alignment = Alignment(horizontal="center")
    qb.cell(r, 9, f'=IF(H{r}="","",RANK(H{r},$H$2:$H${start_row+len(BANK)-1}))')
    qb.cell(r, 9).alignment = Alignment(horizontal="center")
    qb.cell(r, 10, f'=IF(H{r}="","",IF(H{r}>=85,"HIGH",IF(H{r}>=70,"MEDIUM","LOW")))')
    qb.cell(r, 10).alignment = Alignment(horizontal="center")
    qb.cell(r, 11, "").alignment = CELL_ALIGN
    for j, val in enumerate(ratings):
        c = qb.cell(r, 12 + j, val)
        c.alignment = Alignment(horizontal="center")
        c.border = BORDER
    qb.cell(r, 18, review).alignment = Alignment(horizontal="center")
    qb.cell(r, 19, rnotes).alignment = CELL_ALIGN
    qb.cell(r, 20, openitems).alignment = CELL_ALIGN
    qb.cell(r, 21, source).alignment = CELL_ALIGN
    qb.cell(r, 22, "").alignment = Alignment(horizontal="center")
    qb.cell(r, 23, "").alignment = Alignment(horizontal="center")
    qb.cell(r, 24, estmin).alignment = Alignment(horizontal="center")
    qb.cell(r, 25, "NO").alignment = Alignment(horizontal="center")
    qb.cell(r, 26, "").alignment = Alignment(horizontal="center")
    qb.cell(r, 27, link).alignment = CELL_ALIGN
    for cc in range(1, 28):
        qb.cell(r, cc).border = BORDER
    qb.row_dimensions[r].height = 58

last = start_row + len(BANK) - 1

# blank formatted rows below for new entries
for r in range(last + 1, last + 41):
    qb.cell(r, 8, FORMULA_TMPL.format(r=r)).number_format = "0.0"
    qb.cell(r, 8).alignment = Alignment(horizontal="center")
    qb.cell(r, 9, f'=IF(H{r}="","",RANK(H{r},$H$2:$H${last}))').alignment = Alignment(horizontal="center")
    qb.cell(r, 10, f'=IF(H{r}="","",IF(H{r}>=85,"HIGH",IF(H{r}>=70,"MEDIUM","LOW")))').alignment = Alignment(horizontal="center")
    for j in range(6):
        qb.cell(r, 12 + j).alignment = Alignment(horizontal="center")
        qb.cell(r, 12 + j).border = BORDER
    qb.cell(r, 25, "NO").alignment = Alignment(horizontal="center")
    for cc in range(1, 28):
        if cc not in (8, 9, 10):
            qb.cell(r, cc).border = BORDER
        if cc in (4, 5, 19, 20, 21, 27):
            qb.cell(r, cc).alignment = CELL_ALIGN

bank_last = last + 40

# ---------- data validation ----------
dv_area = DataValidation(type="list", formula1="=AreaList", allow_blank=True, showDropDown=False)
dv_area.error = "Choose an area from '4. Settings'. Only 2 areas (max 3) are in scope."
dv_area.errorTitle = "Area not in scope"
qb.add_data_validation(dv_area)
dv_area.add(f"B2:B{bank_last}")

dv_sub = DataValidation(type="list", formula1="=SubAreaList", allow_blank=True, showDropDown=False)
qb.add_data_validation(dv_sub)
dv_sub.add(f"C2:C{bank_last}")

dv_author = DataValidation(type="list", formula1="=MemberList", allow_blank=True, showDropDown=False)
qb.add_data_validation(dv_author)
dv_author.add(f"F2:F{bank_last}")

dv_status = DataValidation(type="list", formula1="=StatusList", allow_blank=True, showDropDown=False)
qb.add_data_validation(dv_status)
dv_status.add(f"G2:G{bank_last}")

dv_score = DataValidation(type="whole", operator="between", formula1="1", formula2="5",
                          allow_blank=True, showErrorMessage=True)
dv_score.error = "Rate from 1 to 5 only. See the '7. Rating Guide' sheet for what each score means."
dv_score.errorTitle = "Invalid rating"
dv_score.prompt = "1 = weak, 5 = strong. See the Rating Guide sheet."
dv_score.promptTitle = "Rating 1-5"
qb.add_data_validation(dv_score)
dv_score.add(f"L2:Q{bank_last}")

dv_flag = DataValidation(type="list", formula1="=FlagList", allow_blank=True, showDropDown=False)
qb.add_data_validation(dv_flag)
dv_flag.add(f"R2:R{bank_last}")

dv_final = DataValidation(type="list", formula1='"YES,NO,MAYBE"', allow_blank=True, showDropDown=False)
qb.add_data_validation(dv_final)
dv_final.add(f"Y2:Y{bank_last}")

dv_min = DataValidation(type="whole", operator="between", formula1="1", formula2="60", allow_blank=True)
dv_min.error = "Enter the estimated answer time in minutes (1-60)."
dv_min.errorTitle = "Invalid minutes"
qb.add_data_validation(dv_min)
dv_min.add(f"X2:X{bank_last}")

# ---------- conditional formatting ----------
# Score bands on H
qb.conditional_formatting.add(f"H2:H{bank_last}",
    CellIsRule(operator="greaterThanOrEqual", formula=["85"], fill=PatternFill("solid", fgColor=GREEN)))
qb.conditional_formatting.add(f"H2:H{bank_last}",
    CellIsRule(operator="between", formula=["70", "84.99"], fill=PatternFill("solid", fgColor=AMBER)))
qb.conditional_formatting.add(f"H2:H{bank_last}",
    CellIsRule(operator="lessThan", formula=["70"], fill=PatternFill("solid", fgColor=RED)))

# Review flags
qb.conditional_formatting.add(f"R2:R{bank_last}",
    FormulaRule(formula=[f'OR($R2="LEADING",$R2="CLOSED")'], fill=PatternFill("solid", fgColor=RED)))
qb.conditional_formatting.add(f"R2:R{bank_last}",
    FormulaRule(formula=[f'$R2="NEEDS WORK"'], fill=PatternFill("solid", fgColor=AMBER)))
qb.conditional_formatting.add(f"R2:R{bank_last}",
    FormulaRule(formula=[f'$R2="OPEN"'], fill=PatternFill("solid", fgColor=GREEN)))

# Selected rows
qb.conditional_formatting.add(f"A2:A{bank_last}",
    FormulaRule(formula=['$Y2="YES"'], fill=PatternFill("solid", fgColor=GREEN)))
qb.conditional_formatting.add(f"Y2:Y{bank_last}",
    FormulaRule(formula=['$Y2="YES"'], fill=PatternFill("solid", fgColor=GREEN), font=Font(bold=True)))

# Empty probe warning
qb.conditional_formatting.add(f"E2:E{bank_last}",
    FormulaRule(formula=['AND($D2<>"",$E2="")'], fill=PatternFill("solid", fgColor=RED)))

# Area colour coding
qb.conditional_formatting.add(f"B2:B{bank_last}",
    FormulaRule(formula=['$B2="OPERATIONS"'], fill=PatternFill("solid", fgColor="DDEBF7"), font=Font(bold=True, color="1F4E79")))
qb.conditional_formatting.add(f"B2:B{bank_last}",
    FormulaRule(formula=['$B2="PROCESS"'], fill=PatternFill("solid", fgColor="E2EFDA"), font=Font(bold=True, color="375623")))

# Autofilter
qb.auto_filter.ref = f"A1:AA{last}"

# ---------- dashboard conditional formatting ----------
db.conditional_formatting.add("C7:C9",
    FormulaRule(formula=['$C7="YES"'], fill=PatternFill("solid", fgColor=GREEN)))
db.conditional_formatting.add("C7:C9",
    FormulaRule(formula=['$C7="NO"'], fill=PatternFill("solid", fgColor=GREY)))
db.conditional_formatting.add("H7:H9",
    FormulaRule(formula=['$H7="NEEDS MORE QUESTIONS"'], fill=PatternFill("solid", fgColor=RED)))
db.conditional_formatting.add("H7:H9",
    FormulaRule(formula=['$H7="OK"'], fill=PatternFill("solid", fgColor=GREEN)))
db.conditional_formatting.add("C22:C25",
    FormulaRule(formula=['$C22="PASS"'], fill=PatternFill("solid", fgColor=GREEN), font=Font(bold=True, color="006100")))
db.conditional_formatting.add("C22:C25",
    FormulaRule(formula=['LEFT($C22,4)="FAIL"'], fill=PatternFill("solid", fgColor=RED), font=Font(bold=True, color="9C0006")))
db.conditional_formatting.add("C22:C25",
    FormulaRule(formula=['OR(LEFT($C22,3)="ADD",LEFT($C22,6)="SELECT")'], fill=PatternFill("solid", fgColor=AMBER), font=Font(bold=True, color="9C6500")))

# Shortlist conditional formatting
sl.conditional_formatting.add("H3:H40",
    FormulaRule(formula=['$H3="NO"'], fill=PatternFill("solid", fgColor=RED)))

# ---------- tab order (README, Dashboard, Bank, Settings, Shortlist, Contributors, Guide, Trace) ----------
order = ["1. README", "2. Dashboard", "3. Question Bank", "4. Settings",
         "5. Shortlist", "6. Contributors", "7. Rating Guide", "8. Score Trace"]
wb._sheets = [wb[name] for name in order]

wb.save(OUT)
print("saved", OUT)
print("question rows:", len(BANK), "| last row:", last)
print("tab order:", " | ".join(s.title for s in wb._sheets))