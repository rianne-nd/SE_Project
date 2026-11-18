"""Assemble the submittable SRS document from the project's fact hub.

The requirement tables are parsed out of the generated REQUIREMENTS-INDEX.md, which is
itself generated from SRS.md. SRS.md stays the canonical source. This script only
re-presents the facts in the professor's template order.

Usage: python 03-SRS/tools/build_srs_document.py
"""

import io
import os

NL = chr(10)
BT = chr(96)
HERE = os.path.dirname(os.path.abspath(__file__))
SRC_INDEX = os.path.normpath(os.path.join(HERE, "..", "REQUIREMENTS-INDEX.md"))
OUT = os.path.normpath(os.path.join(HERE, "..", "SRS-Document.md"))
DOC_DIR = os.path.normpath(os.path.join(HERE, ".."))
ROOT_DIR = os.path.normpath(os.path.join(HERE, "..", ".."))
SVG_DIR = os.path.normpath(os.path.join(HERE, "..", "..", "02-Diagrams", "SRS", "svg"))


def code(t):
    return BT + t + BT


def figure(caption, rel_web, rel_local):
    """Embed the figure when the file exists, otherwise mark it as not yet drawn."""
    if os.path.exists(os.path.normpath(os.path.join(ROOT_DIR, rel_local))):
        return "![" + caption + "](" + rel_web + ")"
    return "**" + caption + ".** Not yet drawn."


def activity_figures():
    import glob
    out = []
    out.append("![R-5.1a-AuthenticateAccess-Customer](../02-Diagrams/SRS/svg/R-5.1a-AuthenticateAccess-Customer.png)")
    out.append("![R-5.1b-AuthenticateAccess-OwnerStaff](../02-Diagrams/SRS/svg/R-5.1b-AuthenticateAccess-OwnerStaff.png)")
    files = sorted(glob.glob(os.path.join(SVG_DIR, "R-5*.svg")))
    for path in files:
        name = os.path.basename(path)
        png = os.path.join(SVG_DIR, name[:-4] + ".png")
        web = name if not os.path.exists(png) else name[:-4] + ".png"
        out.append("![" + name[:-4] + "](../02-Diagrams/SRS/svg/" + web + ")")
    return out


def parse_index(path):
    lines = io.open(path, encoding="utf-8").read().split(NL)
    fr, nfr = [], []
    mode = None
    cur = None
    for ln in lines:
        if ln.startswith("## 2. Functional requirements"):
            mode, cur = "fr", None
            continue
        if ln.startswith("## 3. Non-functional requirements"):
            mode, cur = "nfr", None
            continue
        if ln.startswith("## ") and mode:
            mode, cur = None, None
            continue
        if mode and ln.startswith("### "):
            cur = [ln[4:].strip(), []]
            (fr if mode == "fr" else nfr).append(cur)
            continue
        if mode and ln.startswith("| **") and cur is not None:
            cells = [c.strip() for c in ln.strip().strip("|").split("|")]
            cur[1].append(cells)
    return fr, nfr


def md_table(header, rows, aligns):
    out = ["| " + " | ".join(header) + " |", "|" + "|".join(aligns) + "|"]
    for r in rows:
        out.append("| " + " | ".join(r) + " |")
    return out


def build():
    fr, nfr = parse_index(SRC_INDEX)
    nfr_total = sum(len(g[1]) for g in nfr)
    fr_total = sum(len(g[1]) for g in fr)
    L = []
    A = L.append

    A("# System Requirements Specification Sheet")
    A("")
    A("**Project.** The Client A booking and coordination system.")
    A("")
    A("**Course.** Software Engineering 1 and 2, Group 4, 3-IT3, University of Santo Tomas.")
    A("")
    A("**Client.** Client A, a family-run travel and tours business in Boracay.")
    A("")
    A("**Document version.** 1.0, November 16, 2026.")
    A("")
    A("**Canonical facts.** The project's " + code("SRS.md") + " is the source of every "
      "requirement in this document. Where this document and " + code("SRS.md") + " disagree, "
      + code("SRS.md") + " wins.")
    A("")
    A("**Anonymization.** The client is Client A throughout. No real business name, personal "
      "name, account number, or page link appears in this document or in any figure it cites.")
    A("")
    A("---")
    A("")

    A("## 1. Introduction")
    A("")
    A("This section specifies the functional and operational requirements for the proposed "
      "web-based booking and coordination system for Client A. It presents the existing "
      "bottlenecks, the underlying operational issues, and the stakeholder insights that "
      "support the move to a centralized digital platform.")
    A("")

    A("### 1.1 Project Purpose")
    A("")
    A("Client A operates as a local family-owned travel agency in Boracay, serving as an "
      "operational intermediary between travelling guests and accredited local service "
      "providers. The agency coordinates transfers, water sports, land activities, and hotel "
      "accommodations. Customer inquiries arrive through Facebook, Messenger, and TikTok, but "
      "the internal booking and coordination work relies entirely on manual tools.")
    A("")
    A("Staff currently record booking details across physical whiteboards, paper records, and "
      "separate messaging threads. Cross-referencing those sources is slow and error prone, and "
      "it breaks down when inquiry volumes rise during peak season or when a weather advisory "
      "forces mass rescheduling.")
    A("")
    A("The owner stated the problem directly:")
    A("")
    A("> One of the tasks that can take a lot of time is communicating with different people and "
      "checking information repeatedly.")
    A("")
    A("A fishbone analysis was used to trace the causes. Under **Methods**, the agency has no "
      "written standard procedure for the booking lifecycle. Under **Machines**, the "
      "documentation tools are fragmented and do not synchronize. Under **Measurements**, "
      "booking tallies disagree because cancellations are not deducted and secondary channels "
      "are excluded. Under **Man**, personnel compensate with habits such as photographing the "
      "board and re-asking guests for details they have already given. All four branches point "
      "to one root cause, which is the absence of a central record.")
    A("")
    A("**Beneficiaries and stakeholders.** The owner, the staff who handle online inquiries and "
      "coordination, and the guests who book through the business. The system is also intended "
      "to reduce the coordination burden placed on partner service providers.")
    A("")
    A("**Interviews.** The team interviewed the owner and the staff, and surveyed customers. The "
      "findings are summarized in Appendix 6.1, and the full material is held in the project's "
      "interview records.")
    A("")
    A(figure("Figure R-1. Fishbone diagram", "../02-Diagrams/SRS/Fishbone-Diagram-Final-Full.png", "02-Diagrams/SRS/Fishbone-Diagram-Final-Full.png"))
    A("")

    A("### 1.2 Project Scope")
    A("")
    A("The objective is a web-based system that supports service browsing, booking management, "
      "inquiry handling, and operational coordination for Client A. It replaces the "
      "cross-referencing of whiteboards, paper records, and chat threads with one searchable "
      "cloud ledger.")
    A("")
    A("**What the system does.** Customers browse an online service catalog with read-only slot "
      "availability badges, move through a guided booking flow with a visible progress "
      "indicator, and see an itemized cost summary with the accepted payment methods before "
      "confirming. A submitted booking request produces an acknowledgment email. Staff and the "
      "owner work from a centralized searchable ledger, look up slot availability, toggle a "
      "slot to full when a provider reports it, track incomplete bookings, and send one "
      "broadcast to every guest affected by a cancellation.")
    A("")
    A("**Measurable objectives.**")
    A("")
    L.extend(md_table(["Objective", "Traced to"], [
        ["A booking lookup by guest name, date, or pax returns results in under 2 seconds", "NFR-PERF-01"],
        ["An Admin user records a new booking in under 2 minutes", "NFR-USA-01"],
        ["A batch status change for 10 bookings completes in under 1 minute", "NFR-USA-02"],
        ["A batch action on up to 50 bookings completes within 10 seconds with visible progress", "NFR-PERF-04"],
        ["One notification reaches every affected guest without opening each booking", "FR-UP-02"],
    ], ["---", "---"]))
    A("")
    A("**Out of scope.** Payments are settled outside the system in cash, by GCash, or by bank "
      "transfer. The system records payment status and stores proof-of-payment files, and it "
      "does not process a card transaction and does not store card data. Providers do not work "
      "inside the system. Driver scheduling, payroll, and general accounting are out of scope.")
    A("")
    A(figure("Figure R-2. Validation Board", "../Validation-Board/ValidationBoard-Final-Board.png", "Validation-Board/ValidationBoard-Final-Board.png"))
    A("")

    A("## 2. Overall description")
    A("")
    A("This section describes what the system can do and the requirements it must meet.")
    A("")

    A("### 2.1 Project perspective")
    A("")
    A("The system serves three user accounts. **Customer** books and manages their own "
      "arrangements. **Owner** runs the business and holds the highest privilege. **Staff** "
      "handle inquiries, bookings, and coordination.")
    A("")
    A("Every account signs in through one entry point, **Authenticate Access**. Login is a "
      "subfunction of Authenticate Access rather than a separate function, and so are account "
      "creation and password recovery. The six main functions are:")
    A("")
    A("| # | Main function | What it covers |")
    A("|---|---|---|")
    A("| 1 | Authenticate Access | Login, account creation, and password recovery, all reached through one entry point |")
    A("| 2 | Manage Services | The service catalog, and availability lookup and capacity |")
    A("| 3 | Manage Booking | Booking requests, bookings, and batch schedule changes |")
    A("| 4 | Manage Inquiries | Customer questions, and the staff reply |")
    A("| 5 | Manage Account | A user's own account, and staff accounts for the owner |")
    A("| 6 | Manage Logs | The staff activity log, for the owner |")
    A("")
    A(figure("Figure R-3. Use case diagram", "../02-Diagrams/SRS/svg/Grp4_UseCase-[UPDATED] 2.0 Use-Case.drawio.png", "02-Diagrams/SRS/svg/Grp4_UseCase-[UPDATED] 2.0 Use-Case.drawio.png"))
    A("")

    A("### 2.2 User accounts and characteristics")
    A("")
    A("The system has three user accounts. The table shows what each account is, how it is "
      "created, and what it may do.")
    A("")
    L.extend(md_table(
      ["Account", "What it is", "How it is created", "What it may do"],
      [
        ["**Customer**",
         "A guest booking a service, arriving mainly from Facebook, Messenger, or TikTok on a mobile phone",
         "Self-registration through **Create an Account**, or created by the Owner on the guest's behalf",
         "Browse the catalog and availability badges, submit a booking request, view and update their own booking, create an inquiry, view and update their own account, and delete their account"],
        ["**Owner**",
         "The business owner, who runs the business and monitors bookings and payments",
         "Created at system setup. Holds the highest privilege",
         "Everything Staff may do, plus manage the service catalog, register and manage staff accounts, view the staff activity log, and see payment records and guest contact details"],
        ["**Staff**",
         "The staff who answer online inquiries, record bookings, and coordinate with providers and guests",
         "Created by the Owner through **Register Staff Account**",
         "View the catalog and look up availability, record and update bookings, approve or reject a booking request, respond to an inquiry, and view and update their own account"],
      ],
      ["---", "---", "---", "---"],
    ))
    A("")
    A("**Actor interaction.** A customer never sees another customer's record. Staff and the "
      "Owner share the booking ledger. Only the Owner reaches Manage Logs and the staff account "
      "management inside Manage Account. Every account is created once and signs in through "
      "Authenticate Access thereafter.")
    A("")
    A("**Permissions.** Access is enforced on the server for every request, not by hiding "
      "interface elements. Payment records, guest contact details, and proof-of-payment files "
      "are restricted to the Owner. A customer sees only their own booking and payment status.")
    A("")

    A("### 2.3 Project functions")
    A("")
    A("The process flow is documented as **twelve activity canvases across the six main functions**, "
      "because a customer flow and a staff flow share almost no steps. The canvases are:")
    A("")
    A("| Canvas | Function | Side |")
    A("|---|---|---|")
    A("| R-5.1a | Authenticate Access | Customer |")
    A("| R-5.1b | Authenticate Access | Owner and Staff |")
    A("| R-5.2a | Manage Services | Customer |")
    A("| R-5.2b | Manage Services | Owner and Staff |")
    A("| R-5.3a | Manage Booking | Customer |")
    A("| R-5.3b | Manage Booking | Owner and Staff |")
    A("| R-5.3c | Manage Booking | Batch change and weather advisory |")
    A("| R-5.4a | Manage Inquiries | Customer |")
    A("| R-5.4b | Manage Inquiries | Owner and Staff |")
    A("| R-5.5a | Manage Account | Customer |")
    A("| R-5.5b | Manage Account | Owner and Staff |")
    A("| R-5.6 | Manage Logs | Owner |")
    A("")
    A("Each canvas carries a precondition, a postcondition, and a trace to the requirements it "
      "serves.")
    A("")
    A("**Figure R-5. Activity diagrams, twelve canvases.**")
    A("")
    for _fig in activity_figures():
        A(_fig)
        A("")
    A("")

    A("### 2.4 Operating environment")
    A("")
    A("The system runs in a modern browser and needs no client installation. It is hosted so "
      "that the owner, the staff, and customers can reach it from any device. Customers reach it "
      "on mobile data, so the catalog and booking form are sized for a mobile connection.")
    A("")
    A("**Table R-1. Functional requirements.** " + str(fr_total) + " in total, across "
      + str(len(fr)) + " modules. The full evidence chain for each is held in the project's "
      "traceability map.")
    A("")
    fr_rows = []
    for heading, rows in fr:
        label = heading.split(",", 1)[-1].strip() if "," in heading else heading
        fr_rows.append(["**" + label + "**", "", ""])
        for c in rows:
            fr_rows.append([c[0], c[1] if len(c) > 1 else "", c[2] if len(c) > 2 else ""])
    L.extend(md_table(["ID", "Priority", "Requirement"], fr_rows, ["---", "---", "---"]))
    A("")
    A("**Table R-2. Non-functional requirements.** " + str(nfr_total) + " in total. Each names "
      "why it matters.")
    A("")
    nfr_rows = []
    for heading, rows in nfr:
        label = heading.split(" ", 1)[-1].strip() if " " in heading else heading
        nfr_rows.append(["**" + label + "**", "", ""])
        for c in rows:
            nfr_rows.append([c[0], c[1] if len(c) > 1 else "", c[2] if len(c) > 2 else ""])
    L.extend(md_table(["ID", "Requirement", "Why it matters"], nfr_rows, ["---", "---", "---"]))
    A("")

    A("### 2.5 Design and implementation constraints")
    A("")
    A("The system is delivered as a web application in the Waterfall sequence the course "
      "requires. The constraints below shape the design.")
    A("")
    A("- **Hosting.** Locally hosted for the project defense. The system goes online only after "
      "the signed deployment form.")
    A("- **Payments.** Settlement happens outside the system. No card data is captured or stored.")
    A("- **Notification channel.** Email is used for acknowledgments, cancellation notices, and "
      "password recovery. The channel choice is an open decision because customers reach the "
      "business mainly through Messenger.")
    A("- **Provider capacity.** Providers do not work inside the system and most have no formal "
      "contract. Availability is maintained by staff.")
    A("- **Volume.** Peak-season volume was not measured. Performance targets assume the current "
      "single-user pattern.")
    A("- **Privacy.** The Data Privacy Act of 2012, RA 10173, applies. Records are collected for "
      "a stated purpose, access is limited by role, and a deletion path exists on request.")
    A("")

    A("#### 2.5.1 Risk assessment")
    A("")
    A("| # | Risk | Effect | Treatment |")
    A("|---|---|---|---|")
    A("| RK-01 | Customers may not read email | Acknowledgment and cancellation notices go unseen | Confirm the channel, or add an in-app notice alongside email |")
    A("| RK-02 | Staff may not keep the capacity toggle current during peak season | Displayed availability becomes wrong | Make the toggle prominent, and derive availability from confirmed bookings wherever possible |")
    A("| RK-03 | A parallel artefact may survive the physical board | Two records of truth | Confirm whether providers need a board, and if so generate it from the system |")
    A("| RK-04 | Customers may resist entering details in a form after inquiring in chat | The intake path is bypassed | Keep the form short, and keep the staff-recorded path supported |")
    A("| RK-05 | Three customer-facing experiments remain pending | Requirements built on untested assumptions may be unnecessary | Keep those items at Should or Could priority, and retire them first if scope must shrink |")
    A("| RK-06 | Peak-season volume was never measured | Performance targets may be wrong | Re-measure once the system is live, and treat the three-times figure as an assumption |")
    A("| RK-07 | The client's real name could leak into a deliverable | Privacy breach | Anonymize every artefact, including figures, and keep the repository private |")
    A("")

    A("#### 2.5.2 Assumptions and dependencies")
    A("")
    A("| # | Assumption | Why it matters |")
    A("|---|---|---|")
    A("| AS-01 | Email is an acceptable notification channel | Many requirements depend on the notification channel |")
    A("| AS-02 | Staff keep the provider capacity toggle current | FR-SC-06 depends on it |")
    A("| AS-03 | A single booking record can replace the physical board | If not, a parallel artefact survives |")
    A("| AS-04 | Guests accept a form after inquiring in chat | The intake path depends on it |")
    A("| AS-05 | Three customer-facing experiments remain pending | Requirements on untested assumptions may prove unnecessary |")
    A("| AS-06 | One owner or staff member is the reference user for speed targets | Workload figures were not collected |")
    A("")
    A("**Dependencies.** The system depends on an email provider for notifications, on browser "
      "support for the customer side, and on staff discipline for provider capacity. No "
      "dependency is placed on a provider's internal system, because most providers have no "
      "formal contract and no integration capability.")
    A("")

    A("### 2.6 User documentation")
    A("")
    A("Three audiences need documentation. The Owner and Staff need a **user manual** covering "
      "the ledger, the booking lifecycle, the availability and capacity controls, the batch "
      "tools, and the reports. They also need an **installation and configuration guide**. "
      "Customers need only the interface itself, supported by plain-language help text inside "
      "the booking flow.")
    A("")
    A("Training is delivered as a short hands-on session with the Owner and Staff before "
      "deployment, followed by a two-week live use period before user acceptance testing. The "
      "expected outcome is that staff can record a booking and run a batch notification without "
      "assistance.")
    A("")

    A("## 3. External Interface Requirements")
    A("")

    A("### 3.1 User interfaces")
    A("")
    A("The interface is a responsive web application with two faces. The **customer face** "
      "carries the service catalog with availability badges, the guided booking steps, the "
      "inquiry form, and the customer's own account. The **back-office face** carries the "
      "booking ledger, the availability and capacity controls, the incomplete-booking view, the "
      "inquiry queue, the batch notification tools, the staff account management, and the "
      "activity log.")
    A("")
    A("Both faces are usable on a screen 360 pixels wide without horizontal scrolling. The "
      "booking flow always shows how many steps remain. Error messages state what is wrong and "
      "what to do next, in plain language.")
    A("")

    A("### 3.2 Hardware interfaces")
    A("")
    A("The system uses no special hardware. It runs in a browser on an ordinary desktop, "
      "laptop, tablet, or phone. Proof-of-payment and manifest files are uploaded from the "
      "user's own device.")
    A("")
    A("**Figure R-6. System block diagram.** Not yet drawn.")
    A("")

    A("### 3.3 Software interfaces")
    A("")
    A("The business has no existing system to integrate with, so no system-to-system interface "
      "is required. The external software dependencies are an **email service** for "
      "acknowledgments, cancellation notices, and one-time passcodes, and the **hosting and "
      "database** platform. Neither is an integration with a client-owned system.")
    A("")
    A("**Figure R-7. System integration diagram.** Not yet drawn.")
    A("")

    A("### 3.4 Communication interfaces")
    A("")
    A("The system is **online** and reachable from a browser over HTTPS. All traffic uses TLS "
      "and sessions expire after inactivity. A customer needs only a browser and an internet "
      "connection. The staff need the same, plus an email inbox for password recovery. No "
      "client installation, no virtual private network, and no dedicated line is required.")
    A("")

    A("## 4. System features")
    A("")
    A("This section explains the system requirements by module. Every requirement carries an "
      "identifier that is discoverable in the code and the test cases, so traceability survives "
      "into the build.")
    A("")
    idx = 0
    for heading, rows in fr:
        idx += 1
        label = heading.split(",", 1)[-1].strip() if "," in heading else heading
        A("### 4." + str(idx) + " " + label)
        A("")
        A("| ID | Priority | Requirement |")
        A("|---|---|---|")
        for c in rows:
            A("| " + c[0] + " | " + (c[1] if len(c) > 1 else "") + " | " + (c[2] if len(c) > 2 else "") + " |")
        A("")
    A("**NFR summary.** The " + str(nfr_total) + " non-functional requirements are listed in "
      "full in Table R-2 and grouped there by quality attribute.")
    A("")

    A("## 5. Business rules")
    A("")
    A("These rules were stated by the client and constrain the system. Each is enforced or "
      "respected by the design.")
    A("")
    A("| # | Rule | Where it lands |")
    A("|---|---|---|")
    A("| R1 | No down payment is required for services and water sports | Payment status may stay unpaid until the service date |")
    A("| R2 | Hotel accommodations require a 50 percent down payment before booking | The hotel branch of the booking flow |")
    A("| R3 | Payment for services is collected on arrival, or at the activity area before signing | Payment status is recorded, not processed |")
    A("| R4 | Cash is preferred, with GCash and bank transfer accepted | The cost summary lists the accepted methods |")
    A("| R5 | There is no minimum number of participants | No group-size floor in the booking form |")
    A("| R6 | A Coast Guard memorandum suspends operations for a date range, and affected bookings are rescheduled or refunded | The batch change and advisory flow |")
    A("| R7 | A round-trip airport transfer is sold as a single booking | The service catalog treats it as one item |")
    A("| R8 | Group sizes are categorized into ranges labelled small, medium, and large | Tiered pricing. The exact ranges still need confirmation |")
    A("| R9 | A change affecting price, schedule, guest count, or activity must be confirmed with the guest first | Confirmation precedes an update that changes money or dates |")
    A("| R10 | Bookings and payments are tracked so unpaid reservations and outstanding balances are known | The payment status fields and the payment queue |")
    A("| R11 | Guests must be answered, and inquiries must not be left unattended | The inquiry queue and the follow-up reminder |")
    A("")
    A("**Note on R8.** The client gave overlapping ranges. The final ranges must be confirmed "
      "before tiered pricing is built.")
    A("")

    A("## 6. Suggested Appendices")
    A("")
    A("### 6.1 Interview transcripts")
    A("")
    A("The team interviewed the owner and the staff, and surveyed customers. The material is "
      "held in the project's interview records, summarized as follows.")
    A("")
    A("**Company overview.** A family-owned local travel agency and tour operator acting as an "
      "intermediary between guests and accredited service providers in Boracay. It serves solo "
      "travellers, joiners, families, and private groups, mainly local Filipino tourists, with "
      "around six members split between managing online inquiries and executing field "
      "activities.")
    A("")
    A("**Current tools.** Facebook, Messenger, TikTok Live, and phone calls for communication "
      "and marketing. Physical whiteboards, manual calendars, and notebooks for tracking. Cash, "
      "GCash, and bank transfers, recorded manually on arrival. Handwritten manifests for guest "
      "logs.")
    A("")
    A("**Current process.** Clients message or call to request itineraries and rates. "
      "Availability is verified manually by walking to provider counters or calling partner "
      "secretaries. There is no down payment for services, and payment is collected on site. "
      "Bookings affected by weather or a Coast Guard memorandum are rescheduled or cancelled, "
      "with no refund dispute because no advance fee was collected.")
    A("")
    A("**Main problems.** Heavy reliance on manual coordination. No centralized booking record. "
      "Manual payment and record tracking. Weather and seasonal disruption requiring fast "
      "manual rescheduling.")
    A("")
    A("**Desired features.** An online registration and inquiry form, a centralized scheduler "
      "with reminders, a flexible booking workflow with tiered pricing, and automated "
      "notifications with digital guest manifests.")
    A("")
    A("---")
    A("")
    A("**How this document was assembled.** It is generated by "
      + code("03-SRS/tools/build_srs_document.py") + " from the project's fact hub. The "
      "requirement tables are read from the generated " + code("REQUIREMENTS-INDEX.md") + ". "
      "Edit " + code("SRS.md") + ", regenerate the indexes, then regenerate this document, so "
      "the three cannot drift apart.")
    A("")
    return NL.join(L) + NL


def main():
    text = build()
    with io.open(OUT, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    fr, nfr = parse_index(SRC_INDEX)
    print("wrote " + OUT)
    print("modules " + str(len(fr)) + " functional requirements " + str(sum(len(g[1]) for g in fr)))
    print("non-functional groups " + str(len(nfr)) + " requirements " + str(sum(len(g[1]) for g in nfr)))
    print("lines " + str(len(text.split(NL))))


if __name__ == "__main__":
    main()
