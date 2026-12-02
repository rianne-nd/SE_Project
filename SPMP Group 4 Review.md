# SPMP Group 4 Review, working SPMP at the repository root

**What was reviewed.** `SPMP Group 4.md` (373 lines, 18 embedded figures, 5 tables) and its PDF export. Reviewed December 2, 2026 in seven passes: structure and numbering, captions, terminology, project consistency (roles, timeline, deliverables, risks, tools), language and encoding, the PDF, and a final double-check of every finding against the exact source lines.

**The verdict.** The SPMP is well built and internally consistent: the roles match the SRS cover exactly, the timeline and deliverables match the project, the risk management complements the SRS risk assessment, and the assumptions and constraints align with the client facts. The findings below are mostly caption and formatting fixes plus one real label conflict.

---

## What checks out, verified

- **Structure.** The four top sections (Introduction, Project Organization, Managerial Process, Work Packages Schedule and Budget) all exist with their subsections, and the Table of Contents anchors work because the body uses real markdown headings
- **Roles match the SRS cover exactly.** All eight members with the same roles: Abuda as Project Manager, Reyes as Business Analyst, Munoz as System Analyst, Aquino Ciar and Puno as Project Developers, Nuestro and Santos as Quality Assurance
- **The deliverables table matches the project.** SPMP, SRS, SDD, STP, and the software system, which is what the team is actually producing
- **The timeline matches reality.** August 10, 2026 to the first week of May 2027, split into SE1 for documentation and SE2 for development, which is exactly where the project stands
- **Waterfall is applied consistently**, from the process model to the seven work-package phases to the dependency diagram
- **The risk table complements the SRS risk assessment.** Contractual, technological, product size, personnel, and customer acceptance risks with impact levels and mitigations. No contradictions with SRS section 2.5.1
- **Assumptions, dependencies, and constraints align with the client facts.** The Central Coast Guard advisories, partner provider coordination, no payment gateway, and the walk-in booking assumptions all match the SRS and the interview findings
- **The resource allocation table names every member's concrete tasks**, including the documentation, diagram, and testing work each person owns
- **The encoding is clean UTF-8** with proper apostrophes and the n in Munoz

## Findings to fix, each verified against the exact line

| # | Priority | Finding | Evidence | Suggested fix |
|---|---|---|---|---|
| 1 | Fix before submission | **The Gantt chart caption calls it a Table but the prose calls it a Figure.** The text says As illustrated in the ProjectLibre Gantt Chart (Figure 4.5.1), while the caption below the chart reads Table 4.5.1. Gantt Chart | Line 335 versus line 337 | Change the caption to **Figure 4.5.1. Gantt Chart** |
| 2 | Fix before submission | **Caption punctuation is mixed.** Figure 2.2.1 uses a colon, Table 2.3.1 uses a period, Table 4.4.1 uses no separator at all | Lines 105, 128, 329 | Pick one style. The SRS uses a colon, so use Figure X.Y.Z: everywhere |
| 3 | Fix before submission | **Three captions are glued to their image on one line** (Figure 3.1.2a, 4.1.5, 4.1.6) and **Figure 4.1.7's caption is not italicized** while every other caption is | Lines 140 to 142, 217, 219, 222 | Put each caption on its own line in italics |
| 4 | Minor | **Software Requirements Specifications** is plural in the deliverables table, but the SRS's own cover says Specification, singular | Line 81 | Change to Software Requirements Specification |
| 5 | Minor | **The resource allocation table uses empty cells** for the continuation rows when a role has several members | Lines 123 to 124 and the QA rows | Acceptable as exported, but repeating the role name in each row reads better |
| 6 | Minor | **GitHub is described as an SE2 tool**, but the team already uses GitHub for SE1 documentation and version control | Line 197 | Update to say GitHub is used from SE1 onward |
| 7 | Verify by hand | The PDF export could not be text verified here because it uses embedded fonts. Confirm all 18 figures render, especially the full-width Gantt chart and the four Validation Board images | PDF is 5 MB | Open the PDF and page through it once against this list |

## Improvement opportunities, optional

1. **Add the User Manual to the deliverables table** if the panel expects it as a separate deliverable, since SRS section 2.6 promises user documentation
2. **Caption Figure 3.1.1 consistently.** It is an image of a SWOT table, so either render it as a real table or keep the figure caption but drop the word Table from the caption
3. **Add owner and stakeholder names to the external organization chart description** (three owner-admins and three field staff are counted but not named), which helps the panel see the client-side contact points
4. **State the milestone dates explicitly in section 1.1** (proposal defense date, SRS approval date) instead of only naming the milestones, so progress can be checked against the plan
5. **Note the actual document repository in the file management section.** The plan mentions Google Drive and GitHub, and the team also keeps working copies on one member's machine, which is where this review ran. One sentence prevents confusion about which copy is authoritative

## Double-check pass

Every finding was re-verified against the exact source line after the list was compiled (lines 335, 337, 105, 128, 329, 140, 222, 81, 123, 197). The suspected missing Figure 4.1.5 was checked and is NOT missing: its caption is glued to the image on line 217, which is finding 3. The 18 uncaptioned images after the Gantt chart were checked and are the markdown image definitions block from the export, not uncaptioned figures.
