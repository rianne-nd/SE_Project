// =====================================================================
// EXPERIMENT C — Booking Information Storage Audit
// =====================================================================
//
// TESTS
// Assumption C: Because the same booking details are kept in more than one
// place, updates are frequently missed in at least one of them, and staff must
// reconcile the difference before acting.
//
// WHO ANSWERS
// The owner and the staff who handle bookings.
//
// WHY THIS IS A FORM AND NOT A COUNT
// An earlier version of this experiment planned to count how many places hold
// a booking's details by reading actual records. That requires access to guest
// conversations. Instead, this form asks staff to describe their own storage
// habits. No customer data is read or requested, which avoids the privacy
// problem entirely.
//
// HOW TO USE
// 1. Go to script.google.com, click New project.
// 2. Delete the editor contents and paste this file.
// 3. Replace CONTACT_EMAIL below with your real address.
// 4. Click Run and approve permissions.
// 5. Open View > Execution log for the edit link and the respondent link.
//
// =====================================================================

// ---- EDIT THIS ONE LINE ----
var CONTACT_EMAIL = "edriannejohn.puno.cics@ust.edu.ph";


function createExperimentC_StorageAudit() {

  var form = FormApp.create("Booking Information Storage and Update Audit");

  // -------------------------------------------------------------------
  // INTRODUCTION
  // -------------------------------------------------------------------
  form.setDescription(
    "Greetings!\n\n" +
    "We are 3rd-year BS Information Technology students from the University of Santo Tomas, " +
    "College of Information and Computing Sciences, currently taking Software Engineering 1.\n\n" +
    "One of the requirements of this course is to gather requirements for a proposed booking " +
    "management system for a travel and tours business.\n\n" +
    "The purpose of this audit is to understand where booking information is currently kept, how " +
    "many places hold the same details, and what happens when something needs to be updated. We " +
    "want to know whether details ever get missed in one place because they were changed in another.\n\n" +
    "This is meant for the business owner and the staff who handle bookings, not for guests. It " +
    "should take about 4 to 5 minutes.\n\n" +
    "Thank you very much for your time."
  );

  // -------------------------------------------------------------------
  // DATA PRIVACY CONSENT
  // -------------------------------------------------------------------
  form.addPageBreakItem()
      .setTitle("Data Privacy Consent")
      .setHelpText(
        "In compliance with the Data Privacy Act of 2012 (RA 10173), your responses will be " +
        "collected strictly for academic research in an undergraduate software engineering project " +
        "focusing on booking information management. Please do not submit guest names, contact " +
        "information, or payment details.\n\n" +
        "All responses remain confidential, will be stored securely, and will be anonymized in all " +
        "reports, referencing your business only as a generic travel agency. Data will be accessed " +
        "solely by the research team and deleted at the end of the school year. Participation is " +
        "voluntary, and you may request data deletion at any time by contacting " + CONTACT_EMAIL + ".\n\n" +
        "By submitting this form, you consent to the collection and processing of your responses " +
        "for this study."
      );

  form.addMultipleChoiceItem()
      .setTitle("Do you agree to participate in this audit?")
      .setChoiceValues([
        "I agree to participate",
        "I do not agree"
      ])
      .setRequired(true);

  form.addTextItem()
      .setTitle("Your role in the business (optional)");

  // -------------------------------------------------------------------
  // SECTION 1 — WHERE INFORMATION IS KEPT
  // -------------------------------------------------------------------
  form.addPageBreakItem()
      .setTitle("Section 1: Where Booking Information Is Kept");

  form.addCheckboxItem()
      .setTitle("For a single booking, where are the customer's details recorded? Select all that apply.")
      .setHelpText("Do not include any actual guest details. We only want to know the types of places used.")
      .setChoiceValues([
        "Physical board or calendar",
        "Excel file or spreadsheet",
        "The guest's Messenger conversation",
        "Staff group chat",
        "Notes app or notebook",
        "The service provider's message thread",
        "Nowhere written down, kept in memory",
        "Somewhere else"
      ])
      .setRequired(true);

  form.addMultipleChoiceItem()
      .setTitle("Thinking of one recent booking, how many separate places hold its details?")
      .setChoiceValues([
        "Only 1 place",
        "2 places",
        "3 places",
        "4 places",
        "5 or more places"
      ])
      .setRequired(true);

  form.addMultipleChoiceItem()
      .setTitle("When someone asks about a booking, how many places do you usually check before you can answer?")
      .setChoiceValues([
        "Just one place",
        "Two places",
        "Three places",
        "More than three places"
      ])
      .setRequired(true);

  // -------------------------------------------------------------------
  // SECTION 2 — WHAT HAPPENS WHEN SOMETHING CHANGES
  // -------------------------------------------------------------------
  form.addPageBreakItem()
      .setTitle("Section 2: When Something Changes");

  form.addMultipleChoiceItem()
      .setTitle("When a detail changes, such as the date or the number of guests, does it get updated everywhere it appears?")
      .setChoiceValues([
        "Yes, always",
        "Usually, but sometimes one is missed",
        "Often only the main record is updated",
        "We usually just remember the change"
      ])
      .setRequired(true);

  form.addMultipleChoiceItem()
      .setTitle("Has a booking detail ever been missed in one place, and you only noticed later?")
      .setChoiceValues([
        "Yes, this has happened more than once",
        "Yes, it has happened once or twice",
        "I am not sure",
        "No, this has never happened"
      ])
      .setRequired(true);

  form.addMultipleChoiceItem()
      .setTitle("When records do not match, what usually happens?")
      .setChoiceValues([
        "We check with the provider to confirm",
        "We ask the staff who handled the booking",
        "We search the messages to find the right version",
        "We trust the board",
        "We trust the messages",
        "This does not happen"
      ])
      .setRequired(true);

  form.addMultipleChoiceItem()
      .setTitle("How much extra time does it usually take to sort out a mismatch?")
      .setChoiceValues([
        "No extra time",
        "A few minutes",
        "10 to 30 minutes",
        "More than 30 minutes"
      ])
      .setRequired(true);

  // -------------------------------------------------------------------
  // SECTION 3 — IMPACT
  // -------------------------------------------------------------------
  form.addPageBreakItem()
      .setTitle("Section 3: What It Costs You");

  form.addCheckboxItem()
      .setTitle("What has gone wrong because details were spread across different places? Select all that apply.")
      .setChoiceValues([
        "A guest was given the wrong date or time",
        "A provider was given outdated information",
        "We had to ask a guest for details again",
        "We almost double-booked or overbooked",
        "It caused a delay in replying to a guest",
        "Nothing has gone wrong so far"
      ])
      .setRequired(true);

  form.addMultipleChoiceItem()
      .setTitle("Has information ever been different between the board and the chat conversation?")
      .setChoiceValues([
        "Yes, more than once",
        "Yes, once or twice",
        "I am not sure",
        "No, never"
      ])
      .setRequired(true);

  // -------------------------------------------------------------------
  // SECTION 4 — OPEN
  // -------------------------------------------------------------------
  form.addPageBreakItem()
      .setTitle("Section 4: In Your Own Words");

  form.addParagraphTextItem()
      .setTitle("What is the most time-consuming part of organizing booking and guest information?")
      .setHelpText("Please answer in your own words.");

  form.addParagraphTextItem()
      .setTitle("If all your booking details were in one place, what would change for you?");

  // -------------------------------------------------------------------
  // CLOSING
  // -------------------------------------------------------------------
  form.addPageBreakItem()
      .setTitle("Thank You")
      .setHelpText(
        "Thank you for your time. Your answers help us understand how booking information is " +
        "currently stored and updated.\n\n" +
        "If you have any questions, or if you would like your response deleted, please contact:\n\n" +
        CONTACT_EMAIL + "\n\n" +
        "University of Santo Tomas, College of Information and Computing Sciences"
      );

  // -------------------------------------------------------------------
  // OUTPUT
  // -------------------------------------------------------------------
  Logger.log("Experiment C form created.");
  Logger.log("Edit link: " + form.getEditUrl());
  Logger.log("Respondent link: " + form.getPublishedUrl());
}
