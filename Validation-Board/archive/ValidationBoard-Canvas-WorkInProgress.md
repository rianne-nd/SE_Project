# Javelin Validation Board (Transcribed from Images)

## OWNER

**Who is your customer?**
Owner

**Problems**
*   **P7:** "When one cancellation notice affects many bookings, re-coordinating all of them takes a long time"
*   **P13:** "I find it difficult to track and process refunds for guests affected by sudden cancellations due to Coast Guard advisories."
*   **P1:** "I find it challenging to monitor all the ongoing coordination between clients and service providers."
*   **P2:** "We spend a considerable amount of time manually verifying customer booking details."

**Solutions**
*   **S7.2:** A supplier follow-up reminder that alerts staff when requested alternative arrangements remain unconfirmed.
*   **S1.2:** Dashboard showing booking confirmation status and pending follow-ups

**Assumptions**
*   **A7.1:** One cancellation notice affects multiple bookings at once, and re-coordinating them requires re-finding information for each.
*   **A7.2:** The owner must wait for service providers to confirm alternative arrangements before finalizing changes with guests.
*   **A13.1:** Refund details are recorded separately, making it possible to track pending refunds
*   **A13.2:** Staff must check each affected booking individually to determine the amount paid and refund due
*   **A1.1:** There is a correlation between inquiry response times and a customer's likelihood to complete a booking.
*   **A1.2:** The owner checks individual supplier conversations to determine the current confirmation status of a booking.
*   **A2.1:** The time required to verify bookings is directly tied to the use of decentralized and paper-based record-keeping.

---

## STAFF

**Who is your customer?**
Staff

**Problems**
*   **P8:** "I have to follow up with customers for missing details, which delays the booking process"
*   **P3:** It is difficult to keep track of schedule changes between chats/on-ground guides
*   **P4:** "I need a more streamlined way to monitor and update schedule changes."
*   **P9:** "I find it difficult to identify and notify all customers affected by the same cancellation notice."

**Solutions**
*   **S8.1:** Intake form that lists required details before the booking is saved
*   **S8.2 - 8.4:** Customer form with input validation that prevents sending a booking until all required fields are filled.
*   **S8.5:** A structured intake checklist template that ensures staff request all required booking details in a single message.
*   **S3.1:** Searchable booking record by guest name, date, and pax.
*   **S4.1:** Booking entry with structured fields, so updates are written once into one record
*   **S4.2:** A centralized employee booking record
*   **S9.1 - 9.2:** Bulk and automatic date adjustment for affected booking dates
*   **S9.3:** Batch notification that sends the change to all affected guests
*   **S9.4:** Interactive cancellation message with preset reply options (Reschedule / Refund / Alternate Activity) that automatically logs the guest's choice on the booking record.

**Assumptions**
*   **A8.1:** Information provided in the booking conversation is often incomplete, so staff must ask the customer again before the booking can proceed.
*   **A8.2:** Staff cannot confirm a booking until the missing or unconfirmed details are provided, so the booking stays on standby
*   **A8.3:** Because the booking cannot proceed until missing details arrive, the delay comes from waiting on the customer rather than from staff work
*   **A8.4:** Availing services is through messenger makes it difficult to immediately identify missing or incorrect customer details, requiring repeated follow-ups and delaying the booking process.
*   **A8.5:** The delay in logging bookings happens because staff send incomplete requests that don't ask for all necessary details upfront
*   **A3.1:** Retrieving booking details requires staff to navigate and cross-reference multiple communication channels.
*   **A4.1:** Staff and client utilize multiple methods to record activity dates
*   **A4.2:** Navigating between multiple digital applications increases the time it takes for staff to record a customer's booking (assuming this is the initial recording and logging of customer details)
*   **A4.3:** Staff are not proficient in using digital methods of record-keeping between multiple applications
*   **A9.1:** There is no option to update all affected bookings at once
*   **A9.2:** Time handling mass cancellation/rescheduling scales with the number of guests affected
*   **A9.3:** The time in a mass cancellation is spent messaging each guest, not updating the bookings
*   **A9.4:** A one-way cancellation notice won't reduce staff workload because affected guests immediately reply with follow-up requests (reschedule, refund, or alternative activities)

---

## CUSTOMER

**Who is your customer?**
Customer

**Problems**
*   **P10:** "I have difficulty finding which payment methods I can use and how to submit my proof of payment before confirming a booking."
*   **P11:** "I am asked repeatedly to provide the exact same booking details multiple times during the booking process."
*   **P5:** "I currently rely on manual replies when I reach out, rather than receiving automated responses."
*   **P6:** "I find it challenging to navigate their social media platform and locate complete information about the services."
*   **P12:** "I experience delays in getting my bookings or activity availability confirmed during peak hours or busy seasons."

**Solutions**
*   **S10.1:** A confirmation email with payment instructions and stating where to submit proof of payment.
*   **S11.1:** A reservation acknowledgment email summarizing customer details saved for staff processing
*   **S11.2:** Automatically update the staff-side booking table when customers book, reschedule, or cancel.
*   **S6.1:** Online Service Catalog for available services and activities.

**Assumptions**
*   **A10.1:** Booking information does not clearly explain where customers should submit proof of payment.
*   **A10.2:** Customers are willing to upload proof of payment through an automated confirmation form rather than send it through chat.
*   **A10.3:** Customers want to be able to know how much to expect and what payment methods are available before they confirm a booking
*   **A11.1:** Customers expect their personal and booking details to be recorded and used to process their reservations immediately upon confirmation, without needing to provide them again later.
*   **A11.2:** Customers experience booking delays because staff manually transfer booking information between different records.
*   **A5.1:** Customers do not find waiting for manual replies to be helpful because they rely on automated replies, expecting readily prepared information for frequently asked questions when reaching out to the business page.
*   **A6.1:** Customers prefer self-service navigation to discover service information independently over booking through chat
*   **A12.1:** Customers find waiting for schedule updates inconvenient and expect, activity availability, especially during peak seasons, to be readily available for real-time confirmation rather than delayed by manual provider checks.
*   **A12.2:** Customers may abandon their booking or switch to a competitor if confirmation takes too long during time-sensitive travel planning.
*   **A12.3:** Customers assume travel agencies have direct, automated visibility in their partner providers' live slot capacities.

---

## EXPERIMENTS (GET OUT OF THE BUILDING!)

### Experiment 1
*   **Customer:** Customer
*   **Problem:** P5 "I currently rely on manual replies when I reach out, rather than receiving automated responses."
*   **Solution:** [Blank]
*   **Riskiest Assumption:** A5.1 Customers do not find waiting for manual replies to be helpful.
*   **Success Criterion:** INTERVIEW: 3/5 of customers say that they wait for more than 24 hours to receive a reply
*   **Result & Decision:** 0/5 PIVOT!
*   **Learning:** Customer frustration is driven more by unclear trip information than by wait times. Most customers receive replies within an hour, which isn't long enough to be frustrating for them.

### Experiment 2
*   **Customer:** Owner/Staff
*   **Problem:** P2 "We spend a considerable amount of time manually verifying customer booking details."
*   **Solution:** S2.1 Searchable Cloud Ledger containing customer names, booking details, selected services, assigned service providers, confirmation status, etc.
*   **Riskiest Assumption:** A2.1 The time required to verify bookings is directly tied to the use of decentralized and paper-based record-keeping.
*   **Success Criterion:** ACTION RESEARCH: 50% of the records for the past month (physical and digital) are opened
*   **Result & Decision:** 100% PERSEVERE!
*   **Learning:** 100% of respondents always check both paper books and digital records (examining two to four sources), which delays the verification process and can cause information to be missed or incomplete.
    *   Manual cross-checking slows the verification process
    *   Fragmented record-keeping
    *   It takes even more time to review the physical records kept by the business because they would have to physically check the boards or wait for pictures of the updated board to be forwarded to them.

### Experiment 3
*   **Customer:** Owner
*   **Problem:** P7 "When the Coast Guard announces that operations must stop, many bookings are affected at once, and re-coordinating all of them takes a long time"
*   **Solution:** S7.1 Mass Broadcast Messaging: Tag bookings by date to send single-click bulk notifications to all affected guests during Coast Guard advisories.
*   **Riskiest Assumption:** A7.1 The time to handle a mass cancellation is driven mainly by looking up each affected booking's details across separate sources, rather than by contacting providers. Fewer sources mean faster coordination.
*   **Success Criterion:** AUDIT: The last cancellation event affected more than 5 bookings, or took over an hour to coordinate
*   **Result & Decision:** More than 6 bookings were affected by the last cancellation event. PERSEVERE!
*   **Learning:** Frequent Coast Guard advisories (4+ times/year) cause mass cancellations, where manually messaging guests and processing refunds creates the main bottleneck.

### Experiment 4
*   **Customer:** Staff
*   **Problem:** P4 "I need a more streamlined way to monitor and update schedule changes."
*   **Solution:** [Blank]
*   **Riskiest Assumption:** A4.2 Navigating between multiple digital applications increases the time it takes for staff to record a customer's booking (assuming this is the initial recording and logging of customer details)
*   **Success Criterion:** ACTION RESEARCH: It takes more than 15 minutes to manually transfer a booking update from their chosen communication app to the main booking record
*   **Result & Decision:** 0/1 PIVOT!
*   **Learning:** 
    *   Task duration is not a bottleneck for staff.
    *   Staff frustration stems from manual booking mistakes and disorganization, rather than task duration.

### Experiment 8
*   **Customer:** Customer
*   **Problem:** P10 "I have difficulty finding which payment methods I can use and how to submit my proof of payment before confirming a booking."
*   **Solution:** S10.3 A booking cost summary showing the total price and accepted payment methods before confirmation.
*   **Riskiest Assumption:** A10.3 Customers want to be able to know how much to expect and what payment methods are available before they confirm a booking
*   **Success Criterion:** INTERVIEW: At least 3/5 state that they want to immediately know prices and total cost in the activities they wish to book
*   **Result & Decision:** 4/5 PERSEVERE!
*   **Learning:** 
    *   Cost transparency helps customers in their need to budget and prepare for expenses
    *   Hidden fees cause hesitation and booking delays
    *   A displayed price breakdown pushes customers to proceed with the transaction
    *   Availability and clear instructions for payment methods eliminate payment confusion for customers

*(Note: Exp 5 Learning from Image 4 overlaps with Exp 8's learning).*