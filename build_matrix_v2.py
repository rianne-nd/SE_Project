# Builds Interview_Questions_Scoring_Matrix.xlsx  (v2)
# SE1 Group 4 | Client A (travel and tours)
# - Question text entered ONCE in "2. Master Bank"; member sheets and Consensus SYNC from it.
# - One row per question. Each member has their own scoring sheet (author skips own question).
# - 4 scoring criteria. Score = team average of member scores, weighted 0-100.
# - Disagreement flagged when spread across members is >= threshold.

import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import CellIsRule, FormulaRule
from openpyxl.utils import get_column_letter
from openpyxl.workbook.defined_name import DefinedName

OUT = "Interview_Questions_Scoring_Matrix.xlsx"

GRP = "Group 4"
CLIENT = "Client A"
MAXROWS = 60                 # question slots in the master bank
N_CRIT = 4
CRIT = ["Open-endedness", "Neutrality", "Actionability", "Clarity"]
WEIGHTS_START = 6            # Settings row of first weight
MAXSCORE = 100
DISAGREE_THRESHOLD = 2

MEMBERS = [
    "Abuda, Micah Isabelle F.",
    "Munoz, Hannah P.",
    "Reyes, Ryanne Aaliyah Nicole D.",
    "Ciar, Jade Anne Denise C.",
    "Aquino, Naejhel Chae E.",
    "Puno, Edrianne John T.",
    "Nuestro, Aurora Maria Gabrielle P.",
    "Santos, Rick Andrie R.",
]
SHORT = ["Abuda", "Munoz", "Reyes", "Ciar", "Aquino", "Puno", "Nuestro", "Santos"]

# ---- styles ----
NAVY, BLUE, LIGHT = "1F3864", "2E5F8A", "DCE6F1"
GREY, GREEN, AMBER, RED = "F2F2F2", "C6EFCE", "FFEB9C", "FFC7CE"
thin = Side(style="thin", color="BFBFBF")
BORDER = Border(left=thin, right=thin, top=thin, bottom=thin)
H_FONT = Font(bold=True, color="FFFFFF", size=10)
H_FILL = PatternFill("solid", fgColor=BLUE)
H_ALIGN = Alignment(horizontal="center", vertical="center", wrap_text=True)
TOP = Alignment(vertical="top", wrap_text=True)
CTR = Alignment(horizontal="center", vertical="center")
TITLE_FONT = Font(bold=True, size=14, color=NAVY)
SUB_FONT = Font(italic=True, size=10, color="595959")

wb = openpyxl.Workbook()

def header_row(ws, row, labels, widths=None, height=42):
    for i, label in enumerate(labels):
        c = ws.cell(row, 1 + i, label)
        c.font, c.fill, c.alignment, c.border = H_FONT, H_FILL, H_ALIGN, BORDER
        if widths:
            ws.column_dimensions[get_column_letter(1 + i)].width = widths[i]
    ws.row_dimensions[row].height = height

# =====================================================================
# 1. README
# =====================================================================
rd = wb.active
rd.title = "1. README"
rd.sheet_properties.tabColor = NAVY
rd.column_dimensions["A"].width = 3
rd.column_dimensions["B"].width = 30
rd.column_dimensions["C"].width = 96
rd["B2"] = "INTERVIEW QUESTIONS - SCORING MATRIX"
rd["B2"].font = TITLE_FONT
rd["B3"] = "Software Engineering 1 | Group 4 | Client A (anonymized travel and tours business)"
rd["B3"].font = SUB_FONT

docs = [
    ("HOW IT FLOWS", "Question text is typed ONCE in '2. Master Bank'. All eight member sheets and the Consensus sheet pull that text automatically, so nothing needs to be retyped and edits propagate everywhere."),
    ("STEP 1 - ENCODE", "In '2. Master Bank', fill one row per main question: Area, Sub-area, Main Question, Probe Question, Author."),
    ("STEP 2 - SCORE", "Each member opens their own sheet ('M. Name') and enters only 4 numbers per question: Open-endedness, Neutrality, Actionability, Clarity (1-5 each)."),
    ("AUTHOR SKIPS OWN", "A member never scores a question they authored. The sheet shows 'SKIP (you are the author)' automatically and leaves the row blank."),
    ("STEP 3 - CONSOLIDATE", "Nothing to do. 'Consensus' shows each member's weighted score, the team average, the disagreement flag, and the ranking."),
    ("SCORING", "Member weighted score = sum(rating x weight) / sum(weights) x 20, giving 0-100. The team score is the average of all members' weighted scores for that question."),
    ("DISAGREEMENT", "If any two members differ by 2 or more points on the same question, Disagreement reads REVIEW. Those rows are the ones worth discussing as a group."),
    ("SELECTION", "Per area the target is 3 main questions, each with 1 probe. Mark Final Selection YES in the Consensus sheet."),
    ("ANONYMIZED", "The client is recorded only as 'Client A'. Do not add the real business name, account number, or page anywhere in this workbook."),
    ("AI USE", "Per the activity, AI is used only to grammar-check and to check whether a question is leading or open-ended. Record what was used in the Methodology / AI Use column. Question content, scoring, and selection are the group's own work."),
    ("TAB GUIDE", "2. Master Bank = type questions here. M. sheets = one per member, scoring only. Consensus = team scores, ranking, disagreement. 3. Shortlist = the final set in interview order. 4. Settings = criteria, weights, lists."),
    ("NOTE ON SCORES", "Scores appear only after members enter ratings. Blank means not yet scored, not a zero."),
]
r = 5
for label, text in docs:
    rd.cell(r, 2, label).font = Font(bold=True, color=NAVY, size=10)
    rd.cell(r, 2).alignment = TOP
    c = rd.cell(r, 3, text)
    c.alignment = TOP
    rd.row_dimensions[r].height = 32
    r += 1

# =====================================================================
# 4. SETTINGS  (built early: other sheets reference it)
# =====================================================================
st = wb.create_sheet("4. Settings")
st.sheet_properties.tabColor = "808080"
st.column_dimensions["A"].width = 32
st.column_dimensions["B"].width = 12
st.column_dimensions["C"].width = 60
st.column_dimensions["D"].width = 18
for col in "EFG":
    st.column_dimensions[col].width = 40

def section(ws, row, text, span=4):
    for i in range(span):
        c = ws.cell(row, 1 + i)
        c.fill = PatternFill("solid", fgColor=BLUE)
        c.font = Font(bold=True, size=11, color="FFFFFF")
    ws.cell(row, 1, text)

st["A1"] = "SETTINGS"
st["A1"].font = TITLE_FONT
st["A2"] = "Weights are editable - the Master Bank and Consensus recalculate automatically. Sum of weights does not need to equal 100."
st["A2"].font = SUB_FONT

section(st, 4, "GROUP INFO")
info = [("Group", GRP), ("Course / Section", "SE1"), ("Client (anonymized)", CLIENT),
        ("Interview type", "Initial Interview"), ("Members", len(MEMBERS))]
for i, (k, v) in enumerate(info):
    rr = 5 + i
    st.cell(rr, 1, k).font = Font(bold=True, size=10)
    st.cell(rr, 2, v).alignment = Alignment(horizontal="left")
    st.cell(rr, 2).font = Font(size=10)

# --- criteria + weights ---
section(st, 13, "SCORING CRITERIA AND WEIGHTS  (1-5 per criterion)")
st.cell(14, 1, "Criterion").font = Font(bold=True, size=10)
st.cell(14, 2, "Weight").font = Font(bold=True, size=10)
st.cell(14, 3, "What it measures").font = Font(bold=True, size=10)
weights = [30, 30, 25, 15]
measures = [
    "Can it be answered with yes/no? 1 = yes/no only, 5 = invites a full account.",
    "Does it avoid assuming a solution? 1 = points at a system or feature, 5 = fully neutral.",
    "Will the answer help model process, rules, data, or scope? 1 = vague, 5 = directly usable.",
    "Is the wording plain and unambiguous for a non-technical client? 1 = confusing, 5 = clear.",
]
for i in range(N_CRIT):
    rr = WEIGHTS_START + i
    st.cell(rr, 1, CRIT[i]).font = Font(bold=True, size=10)
    st.cell(rr, 2, weights[i]).alignment = CTR
    st.cell(rr, 3, measures[i]).alignment = TOP
    for cc in range(1, 4):
        st.cell(rr, cc).border = BORDER
wsum_row = WEIGHTS_START + N_CRIT
st.cell(wsum_row, 1, "TOTAL WEIGHT").font = Font(bold=True, size=10, color=NAVY)
st.cell(wsum_row, 2, f"=SUM(B{WEIGHTS_START}:B{WEIGHTS_START+N_CRIT-1})").font = Font(bold=True, size=10, color=NAVY)
st.cell(wsum_row, 2).alignment = CTR
st.cell(wsum_row, 3, "Any total works; scores are normalized to 0-100.").font = Font(italic=True, size=9, color="808080")

# --- scale ---
section(st, wsum_row + 2, "SCORING SCALE")
st.cell(wsum_row + 3, 1, "Max score").font = Font(bold=True, size=10)
st.cell(wsum_row + 3, 2, MAXSCORE).alignment = CTR
st.cell(wsum_row + 4, 1, "Disagreement threshold (points)").font = Font(bold=True, size=10)
st.cell(wsum_row + 4, 2, DISAGREE_THRESHOLD).alignment = CTR
st.cell(wsum_row + 4, 3, "If any two members differ by this much on a question, it is flagged REVIEW.").font = Font(italic=True, size=9, color="808080")

DIS_ROW = wsum_row + 4

# --- sub-areas ---
section(st, wsum_row + 6, "SUB-AREAS")
st.cell(wsum_row + 7, 1, "Sub-area").font = Font(bold=True, size=10)
st.cell(wsum_row + 7, 2, "Area").font = Font(bold=True, size=10)
subs = [
    ("Organization", "OPERATIONS"), ("Staffing", "OPERATIONS"), ("Suppliers", "OPERATIONS"),
    ("Capacity", "OPERATIONS"), ("Demand", "OPERATIONS"), ("Tools", "OPERATIONS"),
    ("Reporting", "OPERATIONS"), ("Growth", "OPERATIONS"),
    ("Booking", "PROCESS"), ("Payment", "PROCESS"), ("Itinerary", "PROCESS"),
    ("Scheduling", "PROCESS"), ("Service Delivery", "PROCESS"), ("Handoff", "PROCESS"),
    ("Exceptions", "PROCESS"), ("Closure", "PROCESS"),
]
SUB_START = wsum_row + 8
for i, (s, a) in enumerate(subs):
    rr = SUB_START + i
    st.cell(rr, 1, s).font = Font(size=10)
    st.cell(rr, 2, a).font = Font(size=10)
    st.cell(rr, 1).border = BORDER
    st.cell(rr, 2).border = BORDER
SUB_END = SUB_START + len(subs) - 1

# --- areas ---
AREA_ROW = SUB_END + 2
section(st, AREA_ROW - 1, "AREAS IN SCOPE  (2 required, 3 maximum)")
st.cell(AREA_ROW, 1, "OPERATIONS").font = Font(bold=True, size=10)
st.cell(AREA_ROW + 1, 1, "PROCESS").font = Font(bold=True, size=10)
st.cell(AREA_ROW + 2, 1, "(optional 3rd)").font = Font(bold=True, size=10)

# --- lists ---
LIST_ROW = AREA_ROW + 4
section(st, LIST_ROW - 1, "LISTS  (drive the dropdowns)")
st.cell(LIST_ROW, 1, "Status").font = Font(bold=True, size=10)
st.cell(LIST_ROW, 2, "Q Review").font = Font(bold=True, size=10)
st.cell(LIST_ROW, 3, "Final Selection").font = Font(bold=True, size=10)
statuses = ["Draft", "For Review", "Reviewed", "Selected", "Backup", "Rejected"]
flags = ["OPEN", "NEUTRAL", "LEADING", "CLOSED", "NEEDS WORK"]
finals = ["YES", "NO", "MAYBE"]
for i, v in enumerate(statuses):
    st.cell(LIST_ROW + 1 + i, 1, v).font = Font(size=10)
for i, v in enumerate(flags):
    st.cell(LIST_ROW + 1 + i, 2, v).font = Font(size=10)
for i, v in enumerate(finals):
    st.cell(LIST_ROW + 1 + i, 3, v).font = Font(size=10)
STAT_START = LIST_ROW + 1
FLAG_START = LIST_ROW + 1
FIN_START = LIST_ROW + 1

# --- members ---
MEM_ROW = LIST_ROW + 8
section(st, MEM_ROW - 1, "TEAM MEMBERS  (drives Author dropdown and the member sheets)")
st.cell(MEM_ROW, 1, "Member name").font = Font(bold=True, size=10)
st.cell(MEM_ROW, 2, "Short name").font = Font(bold=True, size=10)
for i, m in enumerate(MEMBERS):
    st.cell(MEM_ROW + 1 + i, 1, m).font = Font(size=10)
    st.cell(MEM_ROW + 1 + i, 2, SHORT[i]).font = Font(size=10)
AUTH_START = MEM_ROW + 1
AUTH_END = MEM_ROW + len(MEMBERS)
st.cell(AUTH_END + 1, 1, "UNASSIGNED").font = Font(size=10, italic=True)
st.cell(AUTH_END + 2, 1, "TBD").font = Font(size=10, italic=True)

wb.defined_names.add(DefinedName("AreaList", attr_text=f"'4. Settings'!$A${AREA_ROW}:$A${AREA_ROW+2}"))
wb.defined_names.add(DefinedName("SubAreaList", attr_text=f"'4. Settings'!$A${SUB_START}:$A${SUB_END}"))
wb.defined_names.add(DefinedName("StatusList", attr_text=f"'4. Settings'!$A${STAT_START}:$A${STAT_START+len(statuses)-1}"))
wb.defined_names.add(DefinedName("FlagList", attr_text=f"'4. Settings'!$B${FLAG_START}:$B${FLAG_START+len(flags)-1}"))
wb.defined_names.add(DefinedName("FinalList", attr_text=f"'4. Settings'!$C${FIN_START}:$C${FIN_START+len(finals)-1}"))
wb.defined_names.add(DefinedName("AuthorList", attr_text=f"'4. Settings'!$A${AUTH_START}:$A${AUTH_END+2}"))
wb.defined_names.add(DefinedName("MemberList", attr_text=f"'4. Settings'!$A${AUTH_START}:$A${AUTH_END}"))

# =====================================================================
# 2. MASTER BANK
# =====================================================================
mb = wb.create_sheet("2. Master Bank")
mb.sheet_properties.tabColor = "2E75B6"

MB_COLS = [
    ("Q-ID", 9), ("Area", 13), ("Sub-area", 16),
    ("Main Question", 60), ("Probe Question", 60),
    ("Author", 26), ("Status", 12), ("Est. Answer Time (min)", 11),
    ("Q Review", 12), ("Review Notes", 34),
    ("Methodology / AI Use", 42), ("Open Items / Concerns", 34),
]
header_row(mb, 1, [c[0] for c in MB_COLS], [c[1] for c in MB_COLS], height=46)
mb.freeze_panes = "D2"

for r in range(2, MAXROWS + 2):
    mb.cell(r, 1, f"Q-{r-1:03d}").font = Font(bold=True, size=10)
    mb.cell(r, 1).alignment = CTR
    for cc in (2, 3):
        mb.cell(r, cc).alignment = CTR
    for cc in (4, 5, 10, 11, 12):
        mb.cell(r, cc).alignment = TOP
    mb.cell(r, 6).alignment = TOP
    mb.cell(r, 8).alignment = CTR
    mb.cell(r, 9).alignment = CTR
    for cc in range(1, 13):
        mb.cell(r, cc).border = BORDER
    mb.row_dimensions[r].height = 62

mb.column_dimensions.group("A", "C", outline_level=1, hidden=False)

# =====================================================================
# MEMBER SHEETS  (one row per question, synced from master)
# =====================================================================
ME_COLS = [
    ("Q-ID", 9), ("Area", 13), ("Main Question", 58), ("Probe Question", 58),
    ("Author", 26), ("Score this?", 15),
    ("Open-endedness (30)", 11), ("Neutrality (30)", 11),
    ("Actionability (25)", 11), ("Clarity (15)", 11),
    ("My Weighted Score", 13), ("My Notes", 34),
]
member_sheets = []
for mi, mname in enumerate(MEMBERS):
    ws = wb.create_sheet(f"M. {SHORT[mi]}")
    ws.sheet_properties.tabColor = "A9D08E"
    member_sheets.append(ws.title)

    ws["A1"] = f"SCORING SHEET - {mname}"
    ws["A1"].font = TITLE_FONT
    ws["A2"] = "Enter 4 ratings per question on a 1-5 scale. Leave rows blank where you are the author. Question text syncs from '2. Master Bank'."
    ws["A2"].font = SUB_FONT
    ws["A3"] = "Progress"
    ws["A3"].font = Font(bold=True, size=10, color=NAVY)
    ws["B3"] = (f'=COUNTIF(K5:K{MAXROWS+4},"<>")&" of "&'
                f'COUNTIF(F5:F{MAXROWS+4},"YES")&" questions scored"')
    ws["B3"].font = Font(bold=True, size=10, color="C00000")

    header_row(ws, 4, [c[0] for c in ME_COLS], [c[1] for c in ME_COLS], height=44)
    ws.freeze_panes = "C5"

    for r in range(5, MAXROWS + 5):
        br = r - 3   # matching master row
        ws.cell(r, 1, f'=IF(\'2. Master Bank\'!D{br}="","",\'2. Master Bank\'!A{br})')
        ws.cell(r, 2, f'=IF(\'2. Master Bank\'!D{br}="","",\'2. Master Bank\'!B{br})')
        ws.cell(r, 3, f'=IF(\'2. Master Bank\'!D{br}="","",\'2. Master Bank\'!D{br})')
        ws.cell(r, 4, f'=IF(\'2. Master Bank\'!E{br}="","",\'2. Master Bank\'!E{br})')
        ws.cell(r, 5, f'=IF(\'2. Master Bank\'!F{br}="","",\'2. Master Bank\'!F{br})')
        ws.cell(r, 6, f'=IF($A{r}="","",IF($E{r}="{mname}","SKIP (you are the author)","YES"))')
        # weighted score: explicit terms, no array formula needed.
        # Guarded so an author cannot contribute a score to their own question.
        wterms = "+".join(
            f"{get_column_letter(7 + k)}{r}*'4. Settings'!$B${WEIGHTS_START + k}"
            for k in range(N_CRIT)
        )
        ws.cell(r, 11, (f'=IF($F{r}<>"YES","",IF(COUNT(G{r}:J{r})=0,"",'
                        f'ROUND(({wterms})'
                        f'/SUM(\'4. Settings\'!$B${WEIGHTS_START}:$B${WEIGHTS_START+N_CRIT-1})*20,1)))'))
        for cc in (1, 2, 5, 6, 11):
            ws.cell(r, cc).alignment = CTR
        for cc in (3, 4, 12):
            ws.cell(r, cc).alignment = TOP
        for cc in range(7, 11):
            ws.cell(r, cc).alignment = CTR
        ws.cell(r, 11).font = Font(bold=True, size=10)
        ws.cell(r, 11).number_format = "0.0"
        for cc in range(1, 13):
            ws.cell(r, cc).border = BORDER
        ws.row_dimensions[r].height = 56

    dv = DataValidation(type="whole", operator="between", formula1="1", formula2="5",
                        allow_blank=True, showErrorMessage=True)
    dv.error = "Rate 1 to 5 only."
    dv.errorTitle = "Invalid rating"
    dv.prompt = "1 = weak, 5 = strong."
    dv.promptTitle = "Rating 1-5"
    ws.add_data_validation(dv)
    dv.add(f"G5:J{MAXROWS+4}")

    ws.conditional_formatting.add(f"F5:F{MAXROWS+4}",
        FormulaRule(formula=['$F5="SKIP (you are the author)"'], fill=PatternFill("solid", fgColor=GREY)))
    ws.conditional_formatting.add(f"F5:F{MAXROWS+4}",
        FormulaRule(formula=['$F5="YES"'], fill=PatternFill("solid", fgColor=AMBER)))
    ws.conditional_formatting.add(f"K5:K{MAXROWS+4}",
        CellIsRule(operator="greaterThanOrEqual", formula=["85"], fill=PatternFill("solid", fgColor=GREEN)))
    ws.conditional_formatting.add(f"K5:K{MAXROWS+4}",
        CellIsRule(operator="lessThan", formula=["70"], fill=PatternFill("solid", fgColor=RED)))

# =====================================================================
# CONSENSUS
# =====================================================================
cn = wb.create_sheet("Consensus")
cn.sheet_properties.tabColor = "C00000"

CN_COLS = ([("Q-ID", 9), ("Area", 13), ("Sub-area", 16), ("Main Question", 56), ("Probe Question", 56),
            ("Author", 24)]
           + [(f"{SHORT[i]}", 10) for i in range(len(MEMBERS))]
           + [("Team Score", 11), ("Disagreement", 13), ("Rank", 7),
              ("Priority", 11), ("Final Selection", 12)])
header_row(cn, 1, [c[0] for c in CN_COLS], [c[1] for c in CN_COLS], height=46)
cn.freeze_panes = "D2"

SC0 = 7
SC1 = SC0 + len(MEMBERS) - 1
COL_TEAM = SC1 + 1
COL_DIS = SC1 + 2
COL_RANK = SC1 + 3
COL_PRI = SC1 + 4
COL_FIN = SC1 + 5
L_TEAM, L_DIS, L_RANK, L_PRI, L_FIN = (get_column_letter(COL_TEAM), get_column_letter(COL_DIS),
                                       get_column_letter(COL_RANK), get_column_letter(COL_PRI),
                                       get_column_letter(COL_FIN))
L_SC0, L_SC1 = get_column_letter(SC0), get_column_letter(SC1)

for r in range(2, MAXROWS + 2):
    br = r
    cn.cell(r, 1, f'=IF(\'2. Master Bank\'!D{br}="","",\'2. Master Bank\'!A{br})')
    cn.cell(r, 2, f'=IF(\'2. Master Bank\'!D{br}="","",\'2. Master Bank\'!B{br})')
    cn.cell(r, 3, f'=IF(\'2. Master Bank\'!D{br}="","",\'2. Master Bank\'!C{br})')
    cn.cell(r, 4, f'=IF(\'2. Master Bank\'!D{br}="","",\'2. Master Bank\'!D{br})')
    cn.cell(r, 5, f'=IF(\'2. Master Bank\'!E{br}="","",\'2. Master Bank\'!E{br})')
    cn.cell(r, 6, f'=IF(\'2. Master Bank\'!F{br}="","",\'2. Master Bank\'!F{br})')

    for i in range(len(MEMBERS)):
        cc = SC0 + i
        wsname = member_sheets[i].replace("'", "''")
        cn.cell(r, cc, f"=IFERROR('{wsname}'!K{r+3},\"\")")

    cn.cell(r, COL_TEAM, f'=IF(COUNT({L_SC0}{r}:{L_SC1}{r})=0,"",'
                         f'ROUND(AVERAGE({L_SC0}{r}:{L_SC1}{r}),1))')
    cn.cell(r, COL_DIS, f'=IF(COUNT({L_SC0}{r}:{L_SC1}{r})<2,"",'
                        f'IF(MAX({L_SC0}{r}:{L_SC1}{r})-MIN({L_SC0}{r}:{L_SC1}{r})'
                        f">='4. Settings'!$B${DIS_ROW},\"REVIEW\",\"ok\"))")
    cn.cell(r, COL_RANK, f'=IF({L_TEAM}{r}="","",RANK({L_TEAM}{r},${L_TEAM}$2:${L_TEAM}${MAXROWS+1}))')
    cn.cell(r, COL_PRI, f'=IF({L_TEAM}{r}="","",IF({L_TEAM}{r}>=85,"HIGH",IF({L_TEAM}{r}>=70,"MEDIUM","LOW")))')
    cn.cell(r, COL_FIN, "NO")

    for cc in list(range(1, 7)) + [COL_TEAM, COL_DIS, COL_RANK, COL_PRI, COL_FIN]:
        cn.cell(r, cc).alignment = TOP if cc in (4, 5, 6) else CTR
    cn.cell(r, COL_TEAM).font = Font(bold=True, size=10)
    cn.cell(r, COL_TEAM).number_format = "0.0"
    for cc in range(SC0, SC1 + 1):
        cn.cell(r, cc).number_format = "0.0"
    for cc in range(1, COL_FIN + 1):
        cn.cell(r, cc).border = BORDER
    cn.row_dimensions[r].height = 58

cn.conditional_formatting.add(f"{L_TEAM}2:{L_TEAM}{MAXROWS+1}",
    CellIsRule(operator="greaterThanOrEqual", formula=["85"], fill=PatternFill("solid", fgColor=GREEN)))
cn.conditional_formatting.add(f"{L_TEAM}2:{L_TEAM}{MAXROWS+1}",
    CellIsRule(operator="between", formula=["70", "84.99"], fill=PatternFill("solid", fgColor=AMBER)))
cn.conditional_formatting.add(f"{L_TEAM}2:{L_TEAM}{MAXROWS+1}",
    CellIsRule(operator="lessThan", formula=["70"], fill=PatternFill("solid", fgColor=RED)))
cn.conditional_formatting.add(f"{L_DIS}2:{L_DIS}{MAXROWS+1}",
    FormulaRule(formula=[f'${L_DIS}2="REVIEW"'], fill=PatternFill("solid", fgColor=AMBER), font=Font(bold=True, color="9C6500")))
cn.conditional_formatting.add(f"{L_DIS}2:{L_DIS}{MAXROWS+1}",
    FormulaRule(formula=[f'${L_DIS}2="ok"'], fill=PatternFill("solid", fgColor=GREEN)))
cn.conditional_formatting.add(f"A2:A{MAXROWS+1}",
    FormulaRule(formula=[f'${L_FIN}2="YES"'], fill=PatternFill("solid", fgColor=GREEN), font=Font(bold=True)))
cn.conditional_formatting.add(f"B2:B{MAXROWS+1}",
    FormulaRule(formula=['$B2="OPERATIONS"'], fill=PatternFill("solid", fgColor="DDEBF7"), font=Font(bold=True, color="1F4E79")))
cn.conditional_formatting.add(f"B2:B{MAXROWS+1}",
    FormulaRule(formula=['$B2="PROCESS"'], fill=PatternFill("solid", fgColor="E2EFDA"), font=Font(bold=True, color="375623")))
cn.auto_filter.ref = f"A1:{L_FIN}{MAXROWS+1}"

cn.cell(MAXROWS + 3, 1, "Scoring rule: a member's weighted score uses only their own four ratings. The Team Score is the average of those member scores. REVIEW means the spread across members is at or above the threshold in Settings.").font = Font(italic=True, size=9, color="808080")

# =====================================================================
# 3. SHORTLIST
# =====================================================================
sl = wb.create_sheet("3. Shortlist")
sl.sheet_properties.tabColor = "548235"
SL_COLS = [("Order", 8), ("Q-ID", 9), ("Area", 13), ("Sub-area", 16),
           ("Main Question", 58), ("Probe Question", 58), ("Author", 24),
           ("Team Score", 11), ("Reason Selected", 40), ("Asked By", 22)]
header_row(sl, 1, [c[0] for c in SL_COLS], [c[1] for c in SL_COLS], height=38)
sl.freeze_panes = "E2"
sl["A2"] = "Paste the chosen questions here from Consensus (Paste Special -> Values). Target: 3 main questions per area, each with its probe."
sl["A2"].font = Font(italic=True, size=10, color="C00000")
sl.merge_cells("A2:J2")
for r in range(4, 16):
    for cc in range(1, 11):
        sl.cell(r, cc).border = BORDER
        sl.cell(r, cc).alignment = TOP
    sl.cell(r, 8).number_format = "0.0"
sl["A18"] = "SELECTION CHECKLIST"
sl["A18"].font = Font(bold=True, size=11, color=NAVY)
checks = [
    "At least 3 main questions for Operations, each with exactly 1 probe.",
    "At least 3 main questions for Process, each with exactly 1 probe.",
    "Questions flagged LEADING or CLOSED have been rewritten.",
    "Every selected question was scored by all members except its author.",
    "Rows flagged REVIEW have been discussed and the team agrees on the score.",
    "Each member's contribution is recorded in the Master Bank Author column.",
    "The client is referred to only as 'Client A' throughout.",
]
for i, t in enumerate(checks):
    rr = 19 + i
    sl.cell(rr, 1, "[  ]").font = Font(size=11)
    sl.cell(rr, 2, t).alignment = TOP
    sl.merge_cells(start_row=rr, start_column=2, end_row=rr, end_column=10)
    sl.row_dimensions[rr].height = 24

# =====================================================================
# 5. CONTRIBUTORS
# =====================================================================
ct = wb.create_sheet("5. Contributors")
ct.sheet_properties.tabColor = "808080"
CT_COLS = [("Member", 30), ("Short", 12), ("Questions Authored", 15),
           ("Questions Scored", 15), ("Progress", 22), ("Role / Notes", 40)]
header_row(ct, 1, [c[0] for c in CT_COLS], [c[1] for c in CT_COLS], height=38)
for i, m in enumerate(MEMBERS):
    r = 2 + i
    ct.cell(r, 1, m).font = Font(size=10)
    ct.cell(r, 2, SHORT[i]).alignment = CTR
    ct.cell(r, 3, f"=COUNTIF('2. Master Bank'!$F$2:$F${MAXROWS+1},$A{r})").alignment = CTR
    ct.cell(r, 4, f"=COUNT('M. {SHORT[i]}'!$K$5:$K${MAXROWS+4})").alignment = CTR
    ct.cell(r, 5, f'=D{r}&" scored / "&(COUNTA(\'2. Master Bank\'!$D$2:$D${MAXROWS+1})-C{r})&" eligible"').alignment = CTR
    for cc in range(1, 7):
        ct.cell(r, cc).border = BORDER
ct.cell(11, 1, "Questions Authored counts the Master Bank Author column. Questions Scored counts rows where the member submitted a weighted score. A member is never eligible to score their own question.").font = Font(italic=True, size=9, color="808080")

# =====================================================================
# 6. RATING GUIDE
# =====================================================================
rg = wb.create_sheet("6. Rating Guide")
rg.sheet_properties.tabColor = "808080"
rg["A1"] = "RATING GUIDE - what each score means"
rg["A1"].font = TITLE_FONT
rg["A2"] = "Fix any question flagged LEADING or CLOSED before scoring it. Do not score a flawed question highly."
rg["A2"].font = Font(italic=True, size=10, color="C00000")
GUIDE_HDR = ["Criterion", "Wt.", "1 - Weak", "2 - Below average", "3 - Acceptable", "4 - Strong", "5 - Excellent"]
GW = [22, 7, 30, 30, 30, 30, 30]
for i, h in enumerate(GUIDE_HDR):
    c = rg.cell(4, 1 + i, h)
    c.font, c.fill, c.alignment, c.border = H_FONT, H_FILL, H_ALIGN, BORDER
    rg.column_dimensions[get_column_letter(1 + i)].width = GW[i]
rg.row_dimensions[4].height = 30

GUIDE = [
    ("Open-endedness", 30, "Yes/no only: 'Do you have problems with X?'", "Mostly closed, allows a short reason.",
     "Open but narrow, one fact per answer.", "Open and invites a described sequence.",
     "Open, narrative, invites examples unprompted."),
    ("Neutrality", 30, "Assumes a system: 'Would you like automated alerts?'", "Hints at the desired solution.",
     "Neutral wording, mildly leading tone.", "Asks about current reality only.",
     "Fully neutral, cannot be read as a sales pitch."),
    ("Actionability", 25, "Answer gives nothing modelable.", "Vague background only.",
     "Yields one modelable detail.", "Yields steps, rules, or data.",
     "Directly populates process, rules, data, or scope."),
    ("Clarity", 15, "Long, multi-topic, confusing.", "Two questions in one sentence.",
     "Understandable but wordy.", "Plain and single-topic.",
     "Plain, direct, clear to a non-technical client."),
]
for i, row in enumerate(GUIDE):
    rr = 5 + i
    for j, v in enumerate(row):
        c = rg.cell(rr, 1 + j, v)
        c.border = BORDER
        c.alignment = CTR if j == 1 else TOP
        if j == 0:
            c.font = Font(bold=True, size=10)
    rg.row_dimensions[rr].height = 42

rg.cell(11, 1, "SCORE BANDS").font = Font(bold=True, size=11, color=NAVY)
for i, (b, m) in enumerate([("85 - 100", "Strong - shortlist candidate."), ("70 - 84", "Good - use as backup or after a small edit."),
                            ("55 - 69", "Weak - rewrite before using."), ("Below 55", "Reject or rewrite from scratch.")]):
    rr = 12 + i
    rg.cell(rr, 1, b).font = Font(bold=True, size=10)
    rg.cell(rr, 2, m).alignment = TOP
    rg.merge_cells(start_row=rr, start_column=2, end_row=rr, end_column=7)

rg.cell(17, 1, "AI USE RULE (activity constraint)").font = Font(bold=True, size=11, color=NAVY)
for i, t in enumerate([
    "AI may be used ONLY for grammar checking and for checking whether a question is leading or open-ended.",
    "Record which tool was used in the 'Methodology / AI Use' column of the Master Bank.",
    "Question content, ratings, and selection decisions are made by group members.",
    "Anonymize client information before pasting anything into an AI tool.",
]):
    rr = 18 + i
    rg.cell(rr, 1, "-").font = Font(size=10)
    rg.cell(rr, 2, t).alignment = TOP
    rg.merge_cells(start_row=rr, start_column=2, end_row=rr, end_column=7)
    rg.row_dimensions[rr].height = 26

# =====================================================================
# SEED THE QUESTIONS THE GROUP HAS ALREADY WRITTEN
# =====================================================================
SEED = [
    ("OPERATIONS", "Itinerary",
     "Can you walk us through how a tour package or itinerary is created when a guest wants to book a tour?",
     "How do you usually check if the selected tours or activities are available on the guest's preferred date?",
     "Reyes, Ryanne Aaliyah Nicole D.",
     "Probe author: Munoz. Probing question checked with ChatGPT for appropriateness and relevance; confirmed to explore a specific itinerary step.",
     "Author attribution to confirm - main credited to Reyes, probe credited to Munoz."),
    ("OPERATIONS", "Capacity",
     "How do you keep track of resources and services (guides, rooms, vehicles) that are available at any given time?",
     "Was there a time when a resource or service was double-booked, or confirmed to two guests at once? Can you walk us through what happened and how it was resolved?",
     "UNASSIGNED",
     "Probe verified with Gemini for leading wording and grammar.",
     "AUTHOR NEEDED for both main and probe."),
    ("OPERATIONS", "Organization",
     "How do your tour packages handle different types of tourists (solo, joiners, groups)?",
     "What kind of adjustments are made, or what do you customize, based on the number of guests you will accommodate for the day?",
     "Reyes, Ryanne Aaliyah Nicole D.",
     "Structure corrected with Grammarly.",
     "Author attribution to confirm."),
    ("PROCESS", "Booking",
     "How do you currently collect information from guests when they book?",
     "What details do you need from the guest before building or offering an itinerary?",
     "UNASSIGNED",
     "Main question grammar-checked with Grammarly and run through Gemini to confirm it is open-ended. Probe built with Gemini, anchored on anonymized baseline business information and the main question.",
     "AUTHOR NEEDED for both main and probe."),
    ("PROCESS", "Exceptions",
     "How are itinerary changes, cancellations, supplier issues, or other feedback recorded and managed?",
     "What are the steps you take when a client requests a last-minute modification or cancellation?",
     "UNASSIGNED",
     "Main grammar-checked with Grammarly. Probe organized with Gemini and checked to confirm it is not leading.",
     "AUTHOR NEEDED for both main and probe."),
    ("PROCESS", "Booking",
     "What difficulties did you face in the past when a guest was booking?",
     "How was this difficulty handled or resolved?",
     "UNASSIGNED",
     "Main and probe grammar-checked with Grammarly.",
     "AUTHOR NEEDED for both main and probe."),
]
for i, (area, sub, main, probe, author, method, notes) in enumerate(SEED):
    r = 2 + i
    mb.cell(r, 2, area).font = Font(size=10)
    mb.cell(r, 3, sub).font = Font(size=10)
    mb.cell(r, 4, main).alignment = TOP
    mb.cell(r, 5, probe).alignment = TOP
    mb.cell(r, 6, author).font = Font(size=10)
    mb.cell(r, 7, "Draft").alignment = CTR
    mb.cell(r, 9, "NEUTRAL").alignment = CTR
    mb.cell(r, 11, method).alignment = TOP
    mb.cell(r, 12, notes).alignment = TOP

# ---------- validation ----------
def add_dv(ws, dv, ref):
    ws.add_data_validation(dv)
    dv.add(ref)

add_dv(mb, DataValidation(type="list", formula1="=AreaList", allow_blank=True, showDropDown=False), f"B2:B{MAXROWS+1}")
add_dv(mb, DataValidation(type="list", formula1="=SubAreaList", allow_blank=True, showDropDown=False), f"C2:C{MAXROWS+1}")
add_dv(mb, DataValidation(type="list", formula1="=AuthorList", allow_blank=True, showDropDown=False), f"F2:F{MAXROWS+1}")
add_dv(mb, DataValidation(type="list", formula1="=StatusList", allow_blank=True, showDropDown=False), f"G2:G{MAXROWS+1}")
add_dv(mb, DataValidation(type="list", formula1="=FlagList", allow_blank=True, showDropDown=False), f"I2:I{MAXROWS+1}")
add_dv(mb, DataValidation(type="whole", operator="between", formula1="1", formula2="60", allow_blank=True), f"H2:H{MAXROWS+1}")
add_dv(cn, DataValidation(type="list", formula1="=FinalList", allow_blank=True, showDropDown=False), f"{L_FIN}2:{L_FIN}{MAXROWS+1}")

mb.conditional_formatting.add(f"B2:B{MAXROWS+1}",
    FormulaRule(formula=['$B2="OPERATIONS"'], fill=PatternFill("solid", fgColor="DDEBF7"), font=Font(bold=True, color="1F4E79")))
mb.conditional_formatting.add(f"B2:B{MAXROWS+1}",
    FormulaRule(formula=['$B2="PROCESS"'], fill=PatternFill("solid", fgColor="E2EFDA"), font=Font(bold=True, color="375623")))
mb.conditional_formatting.add(f"I2:I{MAXROWS+1}",
    FormulaRule(formula=['OR($I2="LEADING",$I2="CLOSED")'], fill=PatternFill("solid", fgColor=RED)))
mb.conditional_formatting.add(f"E2:E{MAXROWS+1}",
    FormulaRule(formula=['AND($D2<>"",$E2="")'], fill=PatternFill("solid", fgColor=RED)))
mb.conditional_formatting.add(f"F2:F{MAXROWS+1}",
    FormulaRule(formula=['OR($F2="UNASSIGNED",$F2="TBD")'], fill=PatternFill("solid", fgColor=AMBER)))

# ---------- tab order ----------
order = ["1. README", "2. Master Bank", "Consensus", "3. Shortlist",
         "5. Contributors", "6. Rating Guide", "4. Settings"] + [f"M. {s}" for s in SHORT]
wb._sheets = [wb[n] for n in order]

wb.save(OUT)
print("saved", OUT)
print("sheets:", len(wb._sheets))
print("members:", len(MEMBERS), "| criteria:", N_CRIT, "| seeded questions:", len(SEED))
