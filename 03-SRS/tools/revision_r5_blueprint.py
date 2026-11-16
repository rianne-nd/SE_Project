"""Rebuild the R-5 blueprint sections for the November 16 model.

Replaces section 2, the function map, and the canvas sections, with eleven canvases
covering the six main functions and the three actors.

Usage: python 03-SRS/tools/revision_r5_blueprint.py
"""

import io
import os

NL = chr(10)
BT = chr(96)
FENCE = BT * 3
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.normpath(os.path.join(HERE, "..", "R5-Steps-For-Aurora.md"))


def canvas(cid, title, pre, post, mermaid):
    L = []
    L.append("### " + cid + " " + title)
    L.append("")
    L.append("**Title:** " + title)
    L.append("**Precondition:** " + pre)
    L.append("**Postcondition:** " + post)
    L.append("")
    L.append(FENCE + "mermaid")
    L.append("flowchart TD")
    for line in mermaid:
        L.append("    " + line)
    L.append(FENCE)
    L.append("")
    return L


def build_section2():
    L = []
    L.append("## 2. The six main functions and the eleven canvases")
    L.append("")
    L.append("Everything below follows the model approved on November 16, 2026. Login and account")
    L.append("creation are combined under **Authenticate Access**, so six functions fit the same")
    L.append("allowance as five. **Owner** and **Staff** are separate actors, and **Admin** is retired.")
    L.append("")
    L.append("| # | Function | Verb first | Actors |")
    L.append("|---|---|---|---|")
    L.append("| 1 | **Authenticate Access** | Yes | Customer, Owner, Staff |")
    L.append("| 2 | **Manage Services** | Yes | Customer, Owner, Staff |")
    L.append("| 3 | **Manage Booking** | Yes | Customer, Owner, Staff |")
    L.append("| 4 | **Manage Inquiries** | Yes | Customer, Owner, Staff |")
    L.append("| 5 | **Manage Account** | Yes | Customer, Owner, Staff |")
    L.append("| 6 | **Manage Logs** | Yes | Owner |")
    L.append("")
    L.append("**Manage Payments is retired as a function.** The payment steps already live inside")
    L.append("Manage Booking, where the customer uploads proof and the staff member verifies it. The")
    L.append("FR-PY requirements stay numbered and now trace to Manage Booking.")
    L.append("")
    L.append("**Eleven canvases.** The class rule is one activity diagram per main function. Six")
    L.append("functions need at least six. Four of them have a customer side and a back-office side")
    L.append("that share almost no steps, and Manage Booking has one more for the batch and advisory")
    L.append("flow, so the set is eleven.")
    L.append("")
    L.append("| Canvas | Function | Side |")
    L.append("|---|---|---|")
    L.append("| R-5.1 | Authenticate Access | All three accounts |")
    L.append("| R-5.2a | Manage Services | Customer |")
    L.append("| R-5.2b | Manage Services | Owner and Staff |")
    L.append("| R-5.3a | Manage Booking | Customer |")
    L.append("| R-5.3b | Manage Booking | Owner and Staff |")
    L.append("| R-5.3c | Manage Booking | Batch change and advisory |")
    L.append("| R-5.4a | Manage Inquiries | Customer |")
    L.append("| R-5.4b | Manage Inquiries | Owner and Staff |")
    L.append("| R-5.5a | Manage Account | Customer |")
    L.append("| R-5.5b | Manage Account | Owner and Staff |")
    L.append("| R-5.6 | Manage Logs | Owner |")
    L.append("")
    L.append("**What changed from the earlier set.** The old R-5.1 Login is now Authenticate Access.")
    L.append("The old R-5.5a and R-5.5b Manage Payments canvases are retired, and their content moved")
    L.append("into R-5.3b. Manage Account and Manage Logs take their place.")
    L.append("")
    L.append("---")
    L.append("")
    return L


def build_canvases():
    L = []
    L.append("## 4. Authenticate Access")
    L.append("")
    L.extend(canvas("R-5.1", "Authenticate Access | All Accounts",
      "The user has the system open and does not have a session.",
      "An authenticated session with the dashboard for the role, or a new account, or a new password. Failed attempts are logged.",
      [
        "S([Start]) --> A{What does the user want to do?}",
        "A -->|log in| B[Enter email address or username]",
        "A -->|create an account| CA[Enter name, email, and mobile number]",
        "A -->|recover a password| FP[Enter the registered email]",
        "B --> C[Enter password]",
        "C --> D{Are the credentials valid?}",
        "D -->|no| E[Display Invalid credentials]",
        "E --> F[Log the failed attempt]",
        "F --> G{Recover the password?}",
        "G -->|yes| FP",
        "G -->|no| B",
        "D -->|yes| VE{Is the email address verified?}",
        "VE -->|no| OTP[Send a one-time passcode by email]",
        "OTP --> OTPE[Enter the one-time passcode]",
        "OTPE --> OTPC{Correct and unexpired?}",
        "OTPC -->|no| OTP",
        "OTPC -->|yes| DASH[Load the dashboard for the role]",
        "VE -->|yes| DASH",
        "CA --> OTPCA[Send a one-time passcode by email]",
        "OTPCA --> CAE[Enter the one-time passcode]",
        "CAE --> CAC{Correct and unexpired?}",
        "CAC -->|no| OTPCA",
        "CAC -->|yes| CAS[Set a password]",
        "CAS --> CAR{Meets the password rules?}",
        "CAR -->|no| CARF[Display the rule that failed]",
        "CARF --> CAS",
        "CAR -->|yes| CSAVE[Save the password as a salted hash and create the account]",
        "CSAVE --> DASH",
        "FP --> OTPF[Send a one-time passcode by email]",
        "OTPF --> FPEN[Enter the one-time passcode]",
        "FPEN --> FPC{Correct and unexpired?}",
        "FPC -->|no| OTPF",
        "FPC -->|yes| NP[Enter and confirm a new password]",
        "NP --> NPR{Meets the password rules?}",
        "NPR -->|no| NPRF[Display the rule that failed]",
        "NPRF --> NP",
        "NPR -->|yes| NPSAVE[Save the password as a salted hash]",
        "NPSAVE --> DASH",
        "DASH --> End([End])",
      ]))
    L.append("---")
    L.append("")

    L.append("## 5. Manage Services")
    L.append("")
    L.extend(canvas("R-5.2a", "Manage Services | Customer Side",
      "The customer has the system open.",
      "The customer knows what is offered and what is available, or leaves without choosing.",
      [
        "S([Start]) --> A[Open the service catalog]",
        "A --> B[View the service list with the availability badge]",
        "B --> C{Filter or search?}",
        "C -->|yes| D[Choose budget, duration, or age suitability]",
        "D --> B",
        "C -->|no| E[Open a service]",
        "E --> F[Read description, inclusions, duration, and price]",
        "F --> G{Check availability for a date?}",
        "G -->|yes| H[Choose the activity, date, and group size]",
        "H --> I[View the availability status and slots remaining]",
        "I --> J{Enough slots for the group?}",
        "J -->|no| K[Display a warning and suggest another date]",
        "K --> H",
        "J -->|yes| L[Start a booking request]",
        "G -->|no| L",
        "L --> End1([Ready to book])",
        "E --> M{Leave without choosing?}",
        "M -->|yes| End2([Left the catalog])",
        "M -->|no| B",
      ]))
    L.extend(canvas("R-5.2b", "Manage Services | Owner and Staff Side",
      "The Owner or a staff member is signed in.",
      "The catalog reflects what the business sells, or the availability answer was given.",
      [
        "S([Start]) --> A{What is needed?}",
        "A -->|view the catalog| B[Open Manage Services]",
        "B --> C[View the service list]",
        "C --> D{Owner, and changing the catalog?}",
        "D -->|add| E[Enter name, category, description, and inclusions]",
        "E --> F[Set price, duration, and age suitability]",
        "F --> G[Assign the provider]",
        "G --> H[Save the service]",
        "D -->|update| I[Select the service and change the fields]",
        "I --> J[Save the changes]",
        "D -->|remove| K[Select the service]",
        "K --> L{Has existing bookings?}",
        "L -->|yes| M[Archive the service instead of deleting]",
        "L -->|no| N[Delete the service]",
        "D -->|view only| O[Read the service list]",
        "H --> P[Update the catalog and availability]",
        "J --> P",
        "M --> P",
        "N --> P",
        "O --> P",
        "A -->|look up availability| Q[Choose the activity, date, time, and group size]",
        "Q --> R[View full, slots remaining, or a pax warning]",
        "R --> T{Did a provider report the slot full?}",
        "T -->|yes| U[Toggle the slot to full]",
        "U --> V[Update the customer-facing catalog]",
        "T -->|no| W[Leave the slot as it is]",
        "P --> End1([Catalog current])",
        "V --> End2([Availability updated])",
        "W --> End2",
      ]))
    L.append("**Staff may not add, edit, or remove a service.** Only the Owner manages the catalog.")
    L.append("Staff may look up availability and toggle a slot to full, which is FR-SC-06.")
    L.append("")
    L.append("---")
    L.append("")

    L.append("## 6. Manage Booking")
    L.append("")
    L.extend(canvas("R-5.3a", "Manage Booking | Customer Side",
      "The customer is signed in, or is holding a booking link.",
      "A booking request exists in Pending status, or a request was updated or cancelled.",
      [
        "S([Start]) --> A{What does the customer want?}",
        "A -->|create| B[Start a booking request]",
        "B --> C[Choose the service and the date]",
        "C --> D[Enter the number of guests]",
        "D --> E[Enter name, email, and contact number]",
        "E --> F[View the total price and the payment methods]",
        "F --> G{Confirm?}",
        "G -->|no| H[Return to the catalog]",
        "H --> End1([No booking made])",
        "G -->|yes| I[Submit the booking request]",
        "I --> J[Validate the required fields]",
        "J --> K{Any required field missing?}",
        "K -->|yes| L[Name the missing field]",
        "L --> E",
        "K -->|no| M[Save the request as Pending]",
        "M --> N[Send the acknowledgment email with the estimated confirmation time]",
        "N --> End2([Request Pending])",
        "A -->|view| O[Open the booking list]",
        "O --> P[Open the request or the booking]",
        "P --> Q{What next?}",
        "Q -->|update a request| R[Change the date, guests, or service and save]",
        "Q -->|cancel a request| T[Cancel the pending request]",
        "Q -->|nothing| End3([Viewed])",
        "R --> U[Confirm the change with the guest when the price or the schedule changes]",
        "U --> End4([Request updated])",
        "T --> End5([Request cancelled])",
      ]))
    L.extend(canvas("R-5.3b", "Manage Booking | Owner and Staff Side",
      "The Owner or a staff member is signed in.",
      "The booking is Confirmed, updated, or cancelled, and the customer was notified.",
      [
        "S([Start]) --> A{What is needed?}",
        "A -->|record a booking| B[Open the booking form]",
        "B --> C[Enter the guest details and the service]",
        "C --> D[Check availability]",
        "D --> E{Enough slots?}",
        "E -->|no| F[Suggest another date or activity]",
        "F --> C",
        "E -->|yes| G[Save the booking as Pending]",
        "A -->|review requests| H[Open View Booking Requests]",
        "H --> I[Open a request]",
        "I --> J{Is provider availability verified?}",
        "J -->|no| K[Contact the provider]",
        "K --> J",
        "J -->|yes| L{Approve or reject?}",
        "L -->|reject| M[Reject with a reason]",
        "M --> N[Notify the customer]",
        "N --> End1([Request rejected])",
        "L -->|approve| O[Confirm the request into a Booking]",
        "O --> P[Set the status to Confirmed]",
        "P --> Q[Reduce the remaining slot count]",
        "Q --> R[Notify the customer]",
        "R --> End2([Booking Confirmed])",
        "A -->|manage bookings| T[Open View Bookings]",
        "T --> U[Search or sort by name, date, or pax]",
        "U --> V{What next?}",
        "V -->|update| W[Change the fields, the service, or the date and save]",
        "V -->|cancel| X[Cancel the booking]",
        "V -->|inspect| Y[Review the details, including a red dot when updated in the last 24 hours]",
        "W --> Z[Notify the customer of the change]",
        "X --> Z",
        "Z --> End3([Booking updated])",
        "Y --> End4([Inspected])",
        "G --> End5([Booking recorded as Pending])",
      ]))
    L.extend(canvas("R-5.3c", "Manage Booking | Batch Change and Advisory",
      "A Coast Guard advisory is issued, or a group of bookings needs the same change.",
      "Every affected guest has one notification, and the affected bookings carry the new date or status.",
      [
        "S([Start]) --> A[Open the advisory and batch section]",
        "A --> B[Select the water activities and the date range]",
        "B --> C[Find every booking inside the range]",
        "C --> D[Group the affected bookings]",
        "D --> E[Show the counts, rescheduled, refunded, and unresolved]",
        "E --> F{Choose the action?}",
        "F -->|reschedule| G[Choose the new date]",
        "F -->|cancel and refund| H[Set the status and open the refund summary]",
        "F -->|notify only| I[Leave the dates as they are]",
        "G --> J[Show the affected list before saving]",
        "H --> J",
        "I --> J",
        "J --> K{Confirm the change?}",
        "K -->|no| End1([Nothing changed])",
        "K -->|yes| L[Apply the change to every selected booking]",
        "L --> M[Send one notification to every affected guest]",
        "M --> N{Did every email send?}",
        "N -->|no| O[Record the failures and show them to staff]",
        "N -->|yes| P[Record the verifier and the timestamp]",
        "O --> P",
        "P --> End2([Batch action complete])",
      ]))
    L.append("**The booking lifecycle.** A customer creates a **Booking Request**, which is")
    L.append("**Pending**. Staff verify provider availability and then confirm it into a **Booking**,")
    L.append("which is **Confirmed**. The two states are distinct objects on the detailed use case")
    L.append("diagram and on this canvas.")
    L.append("")
    L.append("**Payment sits inside this flow.** The customer uploads proof after confirmation, and a")
    L.append("staff member verifies or rejects it. That was the retired Manage Payments canvas.")
    L.append("")
    L.append("---")
    L.append("")

    L.append("## 7. Manage Inquiries")
    L.append("")
    L.extend(canvas("R-5.4a", "Manage Inquiries | Customer Side",
      "None. A customer may inquire without an account.",
      "The inquiry is queued and acknowledged, or the FAQ answered it.",
      [
        "S([Start]) --> A[Open the inquiry form or the FAQ]",
        "A --> B{Read the FAQ first?}",
        "B -->|yes| C[Read the FAQ entries]",
        "C --> D{Does the FAQ answer the question?}",
        "D -->|yes| End1([Answered from the FAQ])",
        "D -->|no| E[Submit the inquiry]",
        "B -->|no| E",
        "E --> F[Enter the topic and the details]",
        "F --> G[Submit]",
        "G --> H[Receive the acknowledgment with the expected reply time]",
        "H --> I[Receive the reply by email]",
        "I --> End2([Inquiry answered])",
      ]))
    L.extend(canvas("R-5.4b", "Manage Inquiries | Owner and Staff Side",
      "The Owner or a staff member is signed in.",
      "The inquiry is answered and closed, or converted into a booking request.",
      [
        "S([Start]) --> A[Open the inquiry queue]",
        "A --> B[Review the question]",
        "B --> C{Can it be answered now?}",
        "C -->|no| D[Gather the details from the provider]",
        "D --> C",
        "C -->|yes| E[Reply to the customer]",
        "E --> F[Send the reply by email]",
        "F --> G{Does this become a booking?}",
        "G -->|yes| H[Convert the inquiry into a booking request]",
        "H --> I[Record the conversion]",
        "I --> End1([Converted])",
        "G -->|no| J[Close the inquiry]",
        "J --> End2([Closed])",
      ]))
    L.append("---")
    L.append("")

    L.append("## 8. Manage Account")
    L.append("")
    L.extend(canvas("R-5.5a", "Manage Account | Customer Side",
      "The customer is signed in.",
      "The details are current, or the account is deleted and the logs are kept anonymized.",
      [
        "S([Start]) --> A[Open Manage Account]",
        "A --> B[View personal account details]",
        "B --> C{What next?}",
        "C -->|update| D[Change the name, email, mobile number, or address]",
        "D --> E[Save the changes]",
        "E --> F[Validate the required fields]",
        "F --> G{Valid?}",
        "G -->|no| H[Name the field that failed]",
        "H --> D",
        "G -->|yes| I[Confirm the change by email]",
        "I --> End1([Details updated])",
        "C -->|change password| J[Enter the current password]",
        "J --> K[Enter and confirm the new password]",
        "K --> L{Meets the rules?}",
        "L -->|no| M[Display the rule that failed]",
        "M --> K",
        "L -->|yes| N[Save the password as a salted hash]",
        "N --> End2([Password changed])",
        "C -->|delete account| O[Confirm the deletion]",
        "O --> P[Delete the personal data]",
        "P --> Q[Keep the logs with the identity anonymized]",
        "Q --> End3([Account deleted])",
        "C -->|nothing| End4([Viewed])",
      ]))
    L.extend(canvas("R-5.5b", "Manage Account | Owner and Staff Side",
      "The Owner or a staff member is signed in.",
      "A staff account is created, updated, or removed, or the user's own details are current.",
      [
        "S([Start]) --> A{What is needed?}",
        "A -->|own account| B[View personal account details]",
        "B --> C[Update the details or the password]",
        "C --> End1([Own account updated])",
        "A -->|staff accounts| D[Open View User Accounts]",
        "D --> E{Is the user the Owner?}",
        "E -->|no| F[Display Access denied]",
        "F --> End2([Refused])",
        "E -->|yes| G{What next?}",
        "G -->|register| H[Enter the staff name, email, and mobile number]",
        "H --> I[Set the role and the permissions]",
        "I --> J[Send the invite]",
        "J --> End3([Staff account created])",
        "G -->|update| K[Change the staff details]",
        "K --> End4([Staff account updated])",
        "G -->|delete| L[Confirm the deletion]",
        "L --> M[Delete the staff account]",
        "M --> N[Keep the logs with the identity anonymized]",
        "N --> End5([Staff account deleted])",
      ]))
    L.append("**Data Privacy.** Deleting an account removes the user and the personal data and keeps")
    L.append("the logs, which are anonymized so a row reads User #123 and not a real name.")
    L.append("")
    L.append("---")
    L.append("")

    L.append("## 9. Manage Logs")
    L.append("")
    L.extend(canvas("R-5.6", "Manage Logs | Owner",
      "The Owner is signed in.",
      "The activity log has been reviewed or downloaded.",
      [
        "S([Start]) --> A[Open Manage Logs]",
        "A --> B[View the staff activity log]",
        "B --> C{Filter?}",
        "C -->|by staff| D[Choose a staff member]",
        "C -->|by date| E[Choose a date range]",
        "C -->|no| F[Read the log]",
        "D --> F",
        "E --> F",
        "F --> G{Download?}",
        "G -->|yes| H[Download the log as a file]",
        "H --> I[Record the download in the log]",
        "I --> End1([Log downloaded])",
        "G -->|no| End2([Log reviewed])",
      ]))
    L.append("**Owner only.** Staff cannot reach Manage Logs. That restriction is enforced on the")
    L.append("server, not by hiding the menu entry.")
    L.append("")
    L.append("---")
    L.append("")
    return L


def main():
    text = io.open(SRC, encoding="utf-8").read()
    a1 = text.index("## 2. The five functions and the ten canvases")
    a2 = text.index("## 3. How the diagrams are drawn")
    text = text[:a1] + NL.join(build_section2()) + NL + text[a2:]
    b1 = text.index("## 4. R-5.1 Login")
    b2 = text.index("## 9. What still needs a decision")
    text = text[:b1] + NL.join(build_canvases()) + text[b2:]
    # renumber the trailing sections so the canvas sections own 4 to 9
    for old, new in [
        ("## 9. What still needs a decision", "## 10. What still needs a decision"),
        ("## 10. Who draws what", "## 11. Who draws what"),
        ("## 11. Fixes to the two existing PNGs", "## 12. Fixes to the two existing PNGs"),
        ("## 12. Message to send Aurora", "## 13. Message to send Aurora"),
        ("## 13. Checklist per diagram", "## 14. Checklist per diagram"),
    ]:
        text = text.replace(old, new)
    io.open(SRC, "w", encoding="utf-8", newline="").write(text)
    print("canvases " + str(text.count(FENCE + "mermaid")))
    print("lines " + str(len(text.split(NL))))


if __name__ == "__main__":
    main()
