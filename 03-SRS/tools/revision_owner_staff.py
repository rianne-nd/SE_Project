"""One-off migration, November 16, 2026. Replace the retired Admin actor with Owner and Staff.

Every replacement reports how many times it matched, so a silent miss is visible.
Usage: python 03-SRS/tools/revision_owner_staff.py
"""

import io
import os

NL = chr(10)
HERE = os.path.dirname(os.path.abspath(__file__))
SRS = os.path.normpath(os.path.join(HERE, "..", "SRS.md"))
PLACEHOLDER = "@@KEEP_ADMIN@@"

GLOSSARY_OLD = (
  "| **Admin** | The single back office actor. Covers both the business owner and the staff for now. "
  "An Admin account may carry an owner level or a staff level permission flag internally, but the diagrams treat them as one actor |"
  + NL +
  "| **Owner** | The business owner. Not a separate actor in this version. A permission level carried by an Admin account. Sees all bookings and all payment records |"
  + NL +
  "| **Staff** | Staff who record bookings and coordinate with customers and providers. Not a separate actor in this version. A permission level carried by an Admin account |"
)
GLOSSARY_NEW = (
  "| **Owner** | The business owner. Runs the business, manages the service catalog and the staff accounts, and sees all bookings, payment records, and the staff activity log |"
  + NL +
  "| **Staff** | The staff who record bookings and coordinate with customers and providers. May view the catalog and look up availability, manage bookings and inquiries, and view and update their own account |"
  + NL +
  "| **Admin** | **Retired.** The earlier single back-office actor, replaced by Owner and Staff on November 16, 2026. The name is kept so older files can still be read |"
)

MATRIX_OLD = (
  "| Capability | Customer | Admin |" + NL + "|---|---|---|---|" + NL +
  "| Browse catalog and check availability | Yes | Yes |" + NL +
  "| Create a booking request | Yes | Yes |" + NL +
  "| See all bookings | Own only | Yes |" + NL +
  "| Approve or reject a booking | No | Yes |" + NL +
  "| Manage the service catalog | No | Yes |" + NL +
  "| See payment and proof-of-payment records | Own only | Yes |" + NL +
  "| Send batch or mass notifications | No | Yes |" + NL +
  "| Manage advisories and cancellations | No | Yes |"
)
MATRIX_NEW = (
  "| Capability | Customer | Owner | Staff |" + NL + "|---|---|---|---|" + NL +
  "| Browse catalog and check availability | Yes | Yes | Yes |" + NL +
  "| Create a booking request | Yes | Yes | Yes |" + NL +
  "| See all bookings | Own only | Yes | Yes |" + NL +
  "| Approve or reject a booking | No | Yes | Yes |" + NL +
  "| Manage the service catalog | No | Yes | No |" + NL +
  "| Record or update a booking, including one made on a customer's behalf | No | Yes | Yes |" + NL +
  "| See payment and proof-of-payment records | Own only | Yes | No |" + NL +
  "| Send batch or mass notifications | No | Yes | Yes |" + NL +
  "| Manage advisories and cancellations | No | Yes | Yes |" + NL +
  "| Register and manage staff accounts | No | Yes | No |" + NL +
  "| View the staff activity log | No | Yes | No |"
)

P22_OLD = (
  "| **Admin** | The back office role. Covers the staff member who records bookings and coordinates with providers, "
  "and the owner who runs the business and monitors all bookings and payments. Treated as one actor for now. "
  "The owner and staff split returns in a later phase | Hourly during operating hours | Basic to moderate. "
  "The survey shows staff want faster and more convenient tools, which contradicts the earlier assumption that they are "
  "not comfortable with digital records. The owner already keeps digital backups of board information |"
)
P22_NEW = (
  "| **Owner** | The business owner. Runs the business, manages the service catalog and the staff accounts, "
  "monitors all bookings and payments, and views the staff activity log | Daily, and on demand | "
  "Moderate. Already keeps digital backups of the board information, and asked for visibility without walking to the board |"
  + NL +
  "| **Staff** | The staff who record bookings and coordinate with customers and providers | Hourly during operating hours | "
  "Basic to moderate. The survey shows staff want faster and more convenient tools, which contradicts the earlier assumption "
  "that they are not comfortable with digital records |"
)

NOTE_OLD = (
  "**Note on the owner only rules.** Because Admin is one actor for now, the rule that only the owner manages the catalog, "
  "and the rule that payment records are restricted, move from the actor level to the **account level**. An Admin account is "
  "flagged as owner level or staff level, and FR-AC-04 is enforced on that flag. The diagrams show one actor. The permission "
  "check still uses two levels. This keeps the client's stated restriction without splitting the actor. **The split returns in a later phase.**"
)
NOTE_NEW = (
  "**Note on the owner only rules.** The client stated that only the owner manages the catalog and that payment records are "
  "restricted. Because Owner and Staff are now separate actors, those rules are enforced at the **actor level** and no account "
  "level flag is needed. Only the Owner manages the service catalog, registers and manages staff accounts, and views the logs, "
  "and only the Owner sees payment records. FR-AC-04 is enforced on the role."
)

FIVE_OLD = (
  "**The existing diagram** is " + chr(96) + "../02-Diagrams/UseCase_Activity.png" + chr(96) + ". It shows two actors, "
  "**Admin** and **Customer**, and four use cases, Login, Manage Services, Manage Booking, Manage Inquiries."
)
FIVE_NEW = (
  "**The existing diagram** is " + chr(96) + "../02-Diagrams/UseCase_Activity.png" + chr(96) + ". It is stale. It shows two "
  "actors, Admin and Customer, and four use cases. The current model is " + chr(96) + "../02-Diagrams/Grp4_UseCase-[UPDATED] 2.0 Use-Case.drawio.png"
  + chr(96) + "."
)

CHANGES_OLD = (
  "1. **Admin remains a single actor for now**, covering both the owner and the staff, because the team decided to keep one back "
  "office role until the owner and staff split is drawn. The old diagram already used Admin, so the figure changes little. Section 2.2 "
  "holds the account level permission flag that preserves the client's restriction."
)
CHANGES_NEW = (
  "1. **Owner and Staff are separate actors.** The earlier single back-office actor, Admin, is retired. The client's restriction is "
  "enforced at the actor level, so only the Owner manages the catalog, the staff accounts, and the logs, and only the Owner sees payment records."
)

FUNCS_OLD = (
  "### The five main functions" + NL + NL +
  "| # | Main function, verb first | Actor | Requirements it covers | Modules folded in |" + NL +
  "|---|---|---|---|---|" + NL +
  "| 1 | **Login** | Customer, Admin | FR-AC-01 to FR-AC-04 | AC |" + NL +
  "| 2 | **Manage Services** | Customer, Admin | FR-SC-01, FR-SC-02, FR-SC-04 to FR-SC-07, FR-IQ-04 | SC, plus FR-IQ-04 |" + NL +
  "| 3 | **Manage Booking** | Customer, Admin | FR-SC-03, FR-SC-07, FR-BK-01 to FR-BK-09, FR-UP-01 to FR-UP-09, FR-CX-01 to FR-CX-04, FR-DB-01 to FR-DB-03 | BK, UP, CX, DB, plus FR-SC-03 and FR-SC-07 from SC |" + NL +
  "| 4 | **Manage Inquiries** | Customer, Admin | FR-IQ-01 to FR-IQ-03 | IQ |" + NL +
  "| 5 | **Manage Payments** | Customer, Admin | FR-PY-01 to FR-PY-05 | PY |"
)
FUNCS_NEW = (
  "### The six main functions" + NL + NL +
  "| # | Main function, verb first | Actor | Requirements it covers | Modules folded in |" + NL +
  "|---|---|---|---|---|" + NL +
  "| 1 | **Authenticate Access** | Customer, Owner, Staff | FR-AC-01 to FR-AC-04 | AC |" + NL +
  "| 2 | **Manage Services** | Customer, Owner, Staff | FR-SC-01, FR-SC-02, FR-SC-04 to FR-SC-07, FR-IQ-04 | SC, plus FR-IQ-04 |" + NL +
  "| 3 | **Manage Booking** | Customer, Owner, Staff | FR-SC-03, FR-SC-07, FR-BK-01 to FR-BK-09, FR-UP-01 to FR-UP-09, FR-CX-01 to FR-CX-04, FR-DB-01 to FR-DB-03, FR-PY-01 to FR-PY-05 | BK, UP, CX, DB, PY, plus FR-SC-03 and FR-SC-07 from SC |" + NL +
  "| 4 | **Manage Inquiries** | Customer, Owner, Staff | FR-IQ-01 to FR-IQ-03 | IQ |" + NL +
  "| 5 | **Manage Account** | Customer, Owner, Staff | FR-AC-03, FR-AC-04 | AC |" + NL +
  "| 6 | **Manage Logs** | Owner | **No numbered requirement yet** | none |"
)

ACTOR_NOTE_OLD = (
  "**Admin appears on all five functions.** Manage Inquiries is the only function the owner level does not need in practice, but "
  "because Admin is one actor it is still associated. Note this when drawing, so a reviewer does not ask why the owner sees inquiries."
)
ACTOR_NOTE_NEW = (
  "**Login and account creation are combined under Authenticate Access**, so six functions fit the same allowance as five. "
  "**Manage Payments is folded into Manage Booking**, because the payment steps already live inside that flow. "
  "**Manage Logs carries no numbered requirement yet**, and that is a coverage gap to close before the STP is written."
)

DEC_OLD = (
  "| **Owner and Staff split, decided** | The team decided the owner and staff remain **one back-office actor, Admin**, for now. "
  "The split returns in a later phase | **Decided.** This closes the actor conflict for FR-SC-05, FR-SC-06, and UC-10. Section 2.2 keeps "
  "the client's restriction as an account level permission flag. No actor level split until a later phase |" + NL +
  "| **FR-SC-05 and UC-10 actors, resolved** | FR-SC-05 gives Staff a slot lookup while UC-10 named only the Owner | "
  "**Resolved by the Admin decision.** Admin is one actor, so UC-10 now has Admin and includes the lookup at step 6. No further action |"
)
DEC_NEW = (
  "| **Owner and Staff split, decided** | The team decided on November 16, 2026 that **Owner and Staff are separate actors** and Admin is retired. "
  "This supersedes the earlier one-actor decision | **Resolved.** The client's restriction is enforced at the actor level. Section 2.2 holds the updated "
  "permission matrix. FR-SC-05, FR-SC-06, and UC-10 name the Owner and Staff |" + NL +
  "| **FR-SC-05 and UC-10 actors, resolved** | FR-SC-05 gives Staff a slot lookup while UC-10 named only the Owner | "
  "**Resolved by the split.** Both FR-SC-05 and UC-10 name the Owner and Staff, and the lookup is at step 6 |"
)

PAIRS = [
  (GLOSSARY_OLD, GLOSSARY_NEW),
  (P22_OLD, P22_NEW),
  (MATRIX_OLD, MATRIX_NEW),
  (NOTE_OLD, NOTE_NEW),
  (FIVE_OLD, FIVE_NEW),
  (CHANGES_OLD, CHANGES_NEW),
  (FUNCS_OLD, FUNCS_NEW),
  (ACTOR_NOTE_OLD, ACTOR_NOTE_NEW),
  (DEC_OLD, DEC_NEW),
  ("| Admin, through a browser |", "| The Owner and Staff, through a browser |"),
  ("Customer, Admin", "Customer, Owner, Staff"),
  ("| Admin |", "| Owner and Staff |"),
  ("Admin side", "Owner and Staff side"),
  ("the Admin interface", "the back-office interface"),
  ("An Admin user shall be able to record", "A staff member shall be able to record"),
  ("Admin will keep the provider capacity toggle current", "Staff will keep the provider capacity toggle current"),
  ("one role, Customer or Admin", "one role, Customer, Owner, or Staff"),
  ("to Admin, and within Admin to the owner level flag", "to the Owner and Staff, and within them to the Owner"),
  ("provide Admin a slot lookup. Admin selects an activity", "provide the Owner and Staff a slot lookup. They select an activity"),
  ("provide Admin a capacity toggle", "provide the Owner and Staff a capacity toggle"),
  ("Admin account, owner level", "the Owner account"),
  ("Admin account", "an Owner or Staff account"),
]


def main():
    text = io.open(SRS, encoding="utf-8").read()
    report = []
    for old, new in PAIRS:
        n = text.count(old)
        if n:
            text = text.replace(old, new)
        report.append((n, old[:60].replace(NL, " ")))
    # Protect the one deliberate mention of the retired actor name.
    text = text.replace("| **Admin** | **Retired.**", "| " + PLACEHOLDER + " | **Retired.**")
    # Everything left means the back-office actor.
    left = text.count("Admin")
    text = text.replace("Admin", "the Owner or Staff")
    text = text.replace(PLACEHOLDER, "**Admin**")
    io.open(SRS, "w", encoding="utf-8", newline="").write(text)
    for n, label in report:
        print(str(n).rjust(3) + "  " + label)
    print("global replacements " + str(left))
    remaining = text.count("Admin")
    print("Admin mentions remaining " + str(remaining))


if __name__ == "__main__":
    main()
