// =====================================================================
// EXPERIMENT B — Mass Cancellation and Rescheduling Audit
// =====================================================================
//
// TESTS
// Assumption B: The time to handle a mass cancellation is driven mainly by
// looking up each affected booking's details across separate sources, rather
// than by contacting providers. Fewer sources means faster coordination.
//
// WHO ANSWERS
// The business owner or whoever coordinates cancellations.
//
// WHY IT NEEDS NO WAITING
// It asks about a past cancellation event, so no new bookings are required.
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


function createExperimentB_CancellationAudit() {

  var form = FormApp.create("Cancellation and Rescheduling Workflow Audit");

  // -------------------------------------------------------------------
  // INTRODUCTION
  // -------------------------------------------------------------------
  form.setDescription(
    "Greetings!\n\n" +
    "We are 3rd-year BS Information Technology students from the University of Santo Tomas, " +
    "College of Information and Computing Sciences, currently taking Software Engineering 1.\n\n" +
    "One of the requirements of this course is to gather requirements for a proposed booking " +
    "management system for a travel and tours business.\n\n" +
    "The purpose of this audit is to understand what happens when tours or activities have to be " +
    "cancelled or moved at short notice, for example because of weather or a Coast Guard advisory. " +
    "We want to know how many bookings are affected at once, how the changes are coordinated, and " +
    "how each booking's details are located when they need to be moved.\n\n" +
    "This is meant for the business owner and the staff who coordinate bookings, not for guests. " +
    "It should take about 3 to 4 minutes. Please answer about a real past event rather than a " +
    "hypothetical one.\n\n" +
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
        "focusing on cancellation and rescheduling workflows. Please do not submit guest names, " +
        "contact information, or payment details.\n\n" +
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
  // SECTION 1 — THE EVENT
  // -------------------------------------------------------------------
  form.addPageBreakItem()
      .setTitle("Section 1: The Cancellation Event");

  form.addMultipleChoiceItem()
      .setTitle("Has there been a time when tours or activities had to be cancelled or moved because of weather, sea conditions, or a Coast Guard advisory?")
      .setChoiceValues([
        "Yes, more than once",
        "Yes, once",
        "No, not yet"
      ])
      .setRequired(true);

  form.addMultipleChoiceItem()
      .setTitle("Roughly how many bookings were affected by that event?")
      .setChoiceValues([
        "1 to 2 bookings",
        "3 to 5 bookings",
        "6 to 10 bookings",
        "More than 10 bookings",
        "I do not remember"
      ])
      .setRequired(true);

  form.addMultipleChoiceItem()
      .setTitle("How did you find out that operations had to stop?")
      .setChoiceValues([
        "Coast Guard advisory or memorandum",
        "The service provider told us",
        "We saw the weather or sea conditions ourselves",
        "A guest asked about it",
        "Another business told us"
      ])
      .setRequired(true);

  // -------------------------------------------------------------------
  // SECTION 2 — THE WORK INVOLVED
  // -------------------------------------------------------------------
  form.addPageBreakItem()
      .setTitle("Section 2: The Work Involved");

  form.addMultipleChoiceItem()
      .setTitle("Roughly how long did it take to coordinate all the affected bookings?")
      .setChoiceValues([
        "Under 30 minutes",
        "30 minutes to 1 hour",
        "1 to 3 hours",
        "More than 3 hours",
        "It took more than a day"
      ])
      .setRequired(true);

  form.addCheckboxItem()
      .setTitle("What did you have to do for the affected bookings? Select all that apply.")
      .setChoiceValues([
        "Look up each booking one by one",
        "Search through old messages for details",
        "Contact each service provider individually",
        "Message each guest separately",
        "Rearrange the schedule or the board",
        "Process refunds or credits",
        "Nothing much, it was straightforward"
      ])
      .setRequired(true);

  form.addMultipleChoiceItem()
      .setTitle("When you moved a booking, how easy was it to find that booking's original details?")
      .setChoiceValues([
        "Very easy, everything was in one place",
        "Fairly easy",
        "Difficult, I had to search a few places",
        "Very difficult, details were spread out"
      ])
      .setRequired(true);

  form.addCheckboxItem()
      .setTitle("Where did you have to look to find an affected booking's details? Select all that apply.")
      .setChoiceValues([
        "The physical board or calendar",
        "Excel file or spreadsheet",
        "The guest's Messenger conversation",
        "The staff group chat",
        "Notes app or notebook",
        "The service provider's message thread",
        "I asked the staff who handled it",
        "I remembered it"
      ])
      .setRequired(true);

  form.addMultipleChoiceItem()
      .setTitle("Which part took the longest?")
      .setChoiceValues([
        "Finding each booking's details",
        "Contacting the service providers",
        "Informing the guests",
        "Rearranging the schedule or board",
        "Processing refunds or credits"
      ])
      .setRequired(true);

  form.addMultipleChoiceItem()
      .setTitle("Did guests have to repeat information they had already given?")
      .setChoiceValues([
        "Yes, often",
        "Yes, sometimes",
        "Rarely",
        "Never"
      ])
      .setRequired(true);

  // -------------------------------------------------------------------
  // SECTION 3 — OPEN
  // -------------------------------------------------------------------
  form.addPageBreakItem()
      .setTitle("Section 3: In Your Own Words");

  form.addParagraphTextItem()
      .setTitle("What was the hardest part of handling that situation?")
      .setHelpText("Please answer in your own words.");

  form.addParagraphTextItem()
      .setTitle("If you could change one thing about how cancellations are handled, what would it be?");

  // -------------------------------------------------------------------
  // CLOSING
  // -------------------------------------------------------------------
  form.addPageBreakItem()
      .setTitle("Thank You")
      .setHelpText(
        "Thank you for your time. Your answers help us understand how cancellations and " +
        "rescheduling are currently handled.\n\n" +
        "If you have any questions, or if you would like your response deleted, please contact:\n\n" +
        CONTACT_EMAIL + "\n\n" +
        "University of Santo Tomas, College of Information and Computing Sciences"
      );

  // -------------------------------------------------------------------
  // OUTPUT
  // -------------------------------------------------------------------
  Logger.log("Experiment B form created.");
  Logger.log("Edit link: " + form.getEditUrl());
  Logger.log("Respondent link: " + form.getPublishedUrl());
}
