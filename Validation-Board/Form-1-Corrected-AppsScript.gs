// =====================================================================
// GOOGLE APPS SCRIPT — Experiment 1 form (corrected)
// Tests A5.1: customers do not find waiting for manual replies helpful
// =====================================================================
//
// HOW TO USE
// 1. Go to script.google.com and click New project.
// 2. Delete the editor contents, then paste this file.
// 3. Replace the two email placeholders below with your real addresses.
// 4. Click Run and approve permissions.
// 5. Open View > Execution log for the edit link and the respondent link.
//
// WHAT CHANGED FROM THE ORIGINAL DRAFT
// - Added an introduction. The original had none.
// - Added a Data Privacy Act of 2012 consent section with a recorded agreement.
// - Q5 rewritten. It asked how "helpful" waiting is, which is an odd premise
//   and produces a predictable low score.
// - Q6 expanded to capture what respondents did while waiting.
// - Q7 replaced. The original asked whether they would prefer automated replies,
//   which names the solution and leads the answer. The replacement asks what
//   happened to their booking because of the wait.
// - Q8 kept but moved to the end, because it is a wish-list question.
//
// =====================================================================

function createForm1_CustomerResponseExperience() {

  // ---- EDIT THESE TWO LINES ----
  var GROUP_MEMBER_1_EMAIL = "your.name.cics@ust.edu.ph";
  var GROUP_MEMBER_2_EMAIL = "teammate.name.cics@ust.edu.ph";

  var form = FormApp.create("Travel Booking Inquiry Experience Survey");

  // -------------------------------------------------------------------
  // INTRODUCTION
  // -------------------------------------------------------------------
  form.setDescription(
    "Greetings!\n\n" +
    "We are 3rd-year BS Information Technology students from the University of Santo Tomas, " +
    "College of Information and Computing Sciences, currently taking Software Engineering 1.\n\n" +
    "One of the requirements of this course is to gather requirements for a proposed booking " +
    "management system for a travel and tours business. Before we design anything, we want to " +
    "understand how travellers currently reach booking providers and what happens while they " +
    "wait for an answer.\n\n" +
    "The purpose of this survey is to measure how long replies usually take, how that wait affects " +
    "your plans, and what you do in the meantime. Your answers will be used as validation data, so " +
    "that anything we propose is based on real experience rather than our own assumptions.\n\n" +
    "This should take about 3 to 4 minutes. There are no right or wrong answers, and we are only " +
    "interested in your honest experience. You may skip any question you prefer not to answer.\n\n" +
    "Thank you very much for your time."
  );

  // -------------------------------------------------------------------
  // DATA PRIVACY ACT OF 2012
  // -------------------------------------------------------------------
  form.addPageBreakItem()
      .setTitle("Data Privacy Consent")
      .setHelpText(
        "In compliance with the Data Privacy Act of 2012 (Republic Act No. 10173).\n\n" +
        "WHAT WE COLLECT\n" +
        "Your answers to this survey, and optionally your email address if you choose to provide it.\n\n" +
        "WHY WE COLLECT IT\n" +
        "To gather requirements for an academic software engineering project. Your answers will be " +
        "summarized and used in our project documentation and in a classroom presentation.\n\n" +
        "HOW IT IS STORED\n" +
        "Responses are stored in a secured Google Forms account accessible only to the researchers " +
        "named at the end of this form. They are kept until the end of the school year and then deleted.\n\n" +
        "HOW IT IS SHARED\n" +
        "Only summarized results are shared with our professor. No individual answer is ever " +
        "published in a way that identifies you. We do not sell or share your data with anyone else.\n\n" +
        "YOUR RIGHTS\n" +
        "Participation is completely voluntary. You may skip any question you do not wish to answer, " +
        "and you may withdraw at any time by simply closing this form. If you provide your email " +
        "address, you may request access to, correction of, or deletion of your response by " +
        "contacting us at the addresses below.\n\n" +
        "By proceeding, you confirm that you have read and understood the above."
      );

  form.addMultipleChoiceItem()
      .setTitle("Do you agree to participate in this survey?")
      .setChoiceValues([
        "I agree to participate",
        "I do not agree"
      ])
      .setRequired(true);

  form.addTextItem()
      .setTitle("Email address (optional)")
      .setHelpText("Provide this only if you are willing to be contacted for a short follow-up question. You may leave it blank.");

  // -------------------------------------------------------------------
  // SECTION 1 — SCREENING AND CHANNELS
  // -------------------------------------------------------------------
  form.addPageBreakItem()
      .setTitle("Section 1: Your Booking Experience");

  form.addMultipleChoiceItem()
      .setTitle("In the last 24 months, have you booked or inquired about a trip, tour, or accommodation through a travel agency or booking provider?")
      .setChoiceValues([
        "Yes",
        "No"
      ])
      .setRequired(true);

  form.addCheckboxItem()
      .setTitle("How do you usually reach out to a travel agency or booking service with questions? Select all that apply.")
      .setChoiceValues([
        "Social media messaging, such as Facebook Messenger or Instagram",
        "Messaging apps, such as WhatsApp, Viber, or Telegram",
        "Email",
        "Live chat on a website",
        "Phone call",
        "Walk in or in person",
        "Other"
      ])
      .setRequired(true);

  // -------------------------------------------------------------------
  // SECTION 2 — WHAT HAPPENED
  // -------------------------------------------------------------------
  form.addPageBreakItem()
      .setTitle("Section 2: Your Last Inquiry");

  form.addMultipleChoiceItem()
      .setTitle("When you send an inquiry through chat or email, how do you usually receive a reply?")
      .setChoiceValues([
        "A manual reply from a person",
        "An immediate automated response or chatbot",
        "An instant automated acknowledgment, then a person replies later",
        "It varies, or I am not sure"
      ])
      .setRequired(true);

  form.addMultipleChoiceItem()
      .setTitle("On average, how long do you usually wait before receiving a reply?")
      .setChoiceValues([
        "Less than 1 hour",
        "1 to 6 hours",
        "6 to 24 hours",
        "More than 24 hours",
        "Several days, or no reply at all"
      ])
      .setRequired(true);

  // -------------------------------------------------------------------
  // SECTION 3 — THE COST OF WAITING
  // -------------------------------------------------------------------
  form.addPageBreakItem()
      .setTitle("Section 3: What the Wait Costs You");

  form.addCheckboxItem()
      .setTitle("While waiting for a reply, what did you do? Select all that apply.")
      .setHelpText("Think about your most recent inquiry.")
      .setChoiceValues([
        "Waited and did nothing else",
        "Sent a follow-up message",
        "Contacted another provider as well",
        "Searched online for the information myself",
        "Almost gave up on booking",
        "Gave up and booked elsewhere",
        "Something else"
      ])
      .setRequired(true);

  form.addMultipleChoiceItem()
      .setTitle("How satisfied were you with how quickly you received a reply?")
      .setChoiceValues([
        "Very satisfied",
        "Satisfied",
        "Neutral",
        "Dissatisfied",
        "Very dissatisfied"
      ])
      .setRequired(true);

  form.addScaleItem()
      .setTitle("How much did the wait affect your plans?")
      .setBounds(1, 5)
      .setLabels("Not at all", "A great deal")
      .setRequired(true);

  // -------------------------------------------------------------------
  // SECTION 4 — EXISTING FRUSTRATIONS
  // -------------------------------------------------------------------
  form.addPageBreakItem()
      .setTitle("Section 4: Frustrations");

  form.addCheckboxItem()
      .setTitle("What usually frustrates you when you have to wait for a reply? Select all that apply.")
      .setChoiceValues([
        "Delayed planning, or losing a booking slot while waiting",
        "Not getting quick answers to simple questions like price, availability, or inclusions",
        "Having to send follow-up messages",
        "Slow or unclear customer service",
        "Not knowing whether my message was received at all",
        "I have no frustrations, I am fine with waiting"
      ])
      .setRequired(true);

  form.addParagraphTextItem()
      .setTitle("What is the most frustrating part of inquiring about a trip or tour?")
      .setHelpText("Please answer in your own words. This is the most useful question for us.");

  // -------------------------------------------------------------------
  // SECTION 5 — OPTIONAL, WISH LIST
  // -------------------------------------------------------------------
  form.addPageBreakItem()
      .setTitle("Section 5: Optional");

  form.addParagraphTextItem()
      .setTitle("Optional. If a booking provider could tell you something instantly while you wait for a person to reply, what would be most useful to you?")
      .setHelpText("Examples: prices, available dates, what is included, payment options. You may skip this.");

  form.addTextItem()
      .setTitle("Anything else you would like to share about your experience?");

  // -------------------------------------------------------------------
  // CLOSING
  // -------------------------------------------------------------------
  form.addPageBreakItem()
      .setTitle("Thank You")
      .setHelpText(
        "Thank you for taking the time to answer our survey. Your responses help us understand " +
        "how travellers currently inquire about trips and tours, and how waiting affects their plans.\n\n" +
        "If you have any questions, or if you would like your response deleted, please contact:\n\n" +
        GROUP_MEMBER_1_EMAIL + "\n" +
        GROUP_MEMBER_2_EMAIL + "\n\n" +
        "University of Santo Tomas, College of Information and Computing Sciences"
      );

  // -------------------------------------------------------------------
  // SETTINGS AND OUTPUT
  // -------------------------------------------------------------------
  // Collect email addresses only if you need them. Leave commented to keep
  // responses anonymous, since the form already offers an optional email field.
  // form.setCollectEmail(true);

  Logger.log("Form 1 created.");
  Logger.log("Edit link: " + form.getEditUrl());
  Logger.log("Respondent link: " + form.getPublishedUrl());
}
