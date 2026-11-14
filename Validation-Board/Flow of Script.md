**Individual Video Recording (45 minutes)**  
**Attire:** Business  
**Layout:** TBA  
**Background:** [UST Zoom](https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcRTSNGhsEpjAQ1fKi-D7Ku7Cu6-aoQpbZN_89ciWt7zUwWPAYs80cwefFg&s=10)  
**Platform:** Zoom OR Google meet (decide where for uniformity)

VIEW NOTES HERE 

**PART ASSIGNMENT**

| INTRODUCTION → PM | P3 → DEV1 | P6 → DEV3 |
| :---- | :---- | :---- |
| **P1 → PM** | **P4 → QA1** | **P10 → QA2** |
| **P2 → PM** | **P8 → DEV2** | **P11 → SA** |
| **P7 → BA** | **P9 → DEV2** | **P12 → SA** |
| **P13 → DEV1** | **P5 → DEV3** | **OUTRO → SA** |

### **Introduction**

Good day, everyone. \[ add more \] Before we dive into the specific problem-solution sets for each user role, let me first give a high-level overview of our Validation Board.

The goal of this board is to map out our key hypotheses, customer pain points, and proposed solutions to ensure every feature we design addresses real, validated needs.

#### **Owner** 

P1 “I find it challenging to monitor all the ongoing coordination between clients and service providers.”

* **A1.1** There is a correlation between inquiry response times and a customer’s likelihood to complete a purchase.  
* **S1.1:** Automatic inquiry acknowledgment informing customers that their message has been received.   
* Back to problem  
* **A1.2** The owner checks individual supplier conversations to determine the current confirmation status of a booking.  
* **S1.2** Dashboard showing booking confirmation status and pending follow-ups  
* Back to problem  
* **A1.3** The owner cannot tell, based on a booking list, whether a booking is lagging because supplier status updates are only visible in the chats between particular staff and suppliers  
* **S1.3:** A simple indicator badge on the owner's view dashboard, color-coded depending on how long the booking has been 'pending supplier confirmation'

P2 “We spend a considerable amount of time manually verifying customer booking details.”

* Scope is both the owner and the staff (gitna ng venn diagram)  
* **A2.1** The time required to verify bookings is directly tied to the use of decentralized and paper-based record-keeping.  
* **(Experiment) Action Research:** At least 50% of the records for the past month (physical and digital) are opened  
* **Result:** 100% PERSEVERE\!  
* **Learning**  
  * 100% of respondents always check both paper books and digital records (examining two to four sources), which delays the verification process and can cause information to be missed or incomplete.   
  * Manual cross-checking slows the verification process  
  * Fragmented record-keeping   
  * It takes even more time to review the physical records kept by the business because they would have to physically check the boards or wait for pictures of the updated board to be forwarded to them  
* **S2.1** Searchable Cloud Ledger containing customer names, booking details, selected services, assigned service providers, confirmation status, etc.  
* Back to problem  
* A2.2 Staff manually check whether the selected services, travel dates, and number of guests match the customer’s request.  
* S2.2: A standardized booking form that captures selected services, travel dates, and guest counts.   
* Back to problem  
* Back to problem  
* A2.3 The owner/staff manually double-check every booking detail before passing any information to the providers  
* S2.3: An admin view filter, highlighting any incomplete fields, for example, 'hotel name', 'pax count', so the owner can see any gaps in a booking at a glance.

P7 “I spend a lot of time re-coordinating bookings affected by the same cancellation notice. ”

* **For owner only**  
* **A7.1** The time to handle a mass cancellation is driven mainly by looking up each affected booking's details across separate sources, rather than by contacting providers. Fewer sources mean faster coordination  
* **(Experiment) AUDIT:** The last cancellation event affected more than 5 bookings, or took over an hour to coordinate  
* **Results:** More than 6 bookings were affected by the last cancellation event. PERSEVERE\!  
* **Learning**  
  * Frequent Coast Guard advisories (4+ times/year) cause mass cancellations, where manually messaging guests and processing refunds creates the main bottleneck.  
* **S7.1** Mass Broadcast Messaging: Tag bookings by date to send single-click bulk notifications to all affected guests during Coast Guard advisories.  
* Back to problem  
* A7.2 The owner must wait for service providers to confirm alternative arrangements before finalizing changes with guests.  
* S7.2: A reminder that alerts staff to follow up with the supplier or service provider when requested alternative arrangements remain unconfirmed. 

P13 I find it difficult to track and process refunds for guests affected by sudden cancellations due to Coast Guard advisories. 

* A13.1 “Refund details are recorded separately, making it difficult to track whether refunds are still pending or have already been completed. ”  
* S13.1: Refund status labels such as Pending Review, Approved, Processing, and Completed.   
* Back to problem  
* A13.2: Staff must check each affected booking individually to determine the amount paid and refund due.   
* S13.2: A refund summary listing all bookings affected by a cancellation, each customer’s total payments, refunds already issued, and automatically calculated remaining refund due.   
* Back to problem  
* A13.3 The staff spends unnecessary time untangling package itineraries like transfers, hotels, and water sports, to see which water activities are affected by the Coast Guard Advisory.  
* S13.3: An advisory management section allows staff to select water activities and dates affected by a PCG advisory. The system automatically highlights affected bookings at the top of the booking list. 

#### **Staff** 

P3 “Verifying a booking takes time because some records are handwritten and must be checked one by one”

* A3.1 Handwritten records cannot be searched by name or date, so each record must be read thoroughly to find them.  
* S3.1: A digital booking record that can be searched or sorted by guest name, date, and pax.  
* Back to problem  
* A3.2 Manual booking verification becomes significantly delayed and error-prone during peak seasons because physical boards and chat searches become operational bottlenecks  
* S3.2: Booking slot lookup tool where staff can select an activity, with the customer's desired date, time, and group size, to view available slots to accommodate their desired addition to the itinerary. This lookup will display a status to indicate whether or not the timeslot is full. Aside from status, it will display the number of available slots, and will reflect a warning when available slots are not enough to accommodate the required pax .

P4 “I have to copy confirmed schedule changes from chat messages into the booking record manually. ”

* A4.1 Nothing automatically moves a chat update into the booking record   
* S4.1: Booking entry with structured fields, so updates are written once into one record   
* Back to problem  
* **A4.2** Navigating between multiple digital applications increases the time it takes for staff to record a customer’s booking (assuming this is the initial recording and logging of customer details)  
* **(Experiment) ACTION RESEARCH:** It takes more than 15 minutes to manually transfer a booking update from their chosen communication app to the main booking record  
* **Results:** 0/1 PIVOT\!  
* **Learning**  
  * Task duration is not a bottleneck for staff.  
  * Staff frustration stems from manual booking mistakes and disorganization rather than task duration.   
* No solution because PIVOT and doesn’t affect anyone

P8 “I have to follow up with customers for missing details, which delays the booking process.”

* A8.1 Information provided in the booking conversation is often incomplete, so staff must ask the customer again before the booking can proceed.   
* S8.1: An entry form when creating a booking record for a customer that contains all required guest information fields (and optional notes) before they can proceed with creating their itinerary.  
* Back to problem  
* A8.2 Staff lose track of pending bookings because incomplete customer inquiries get buried under new incoming messages in Messenger  
* S8.2: A dashboard tab for incomplete bookings that shows how many days a customer has been on standby, helping staff spot and follow up on older requests first.

P9 “I find it difficult to identify and notify all customers affected by the same cancellation notice. “ 

* A9.1 There is no option to update all affected bookings at once  
* S9.1: A dashboard feature with checkboxes that lets staff select multiple bookings at once to change their booking status (e.g., mark as "Pending Reschedule") or shift them to a new date without editing each record individually.  
* Back to problem  
* A9.2 Time handling mass cancellation/rescheduling scales with the number of guests affected  
* S9.2: An option for staff to automatically inform customers with affected itineraries due to weather suspensions by entering canceled dates. Upon entering the affected dates, affected bookings are identified, and an email is sent to the customer to inform them of the cancellation of their activity and to provide them with the option of updating their itinerary in case they wish to choose possible replacement activities.   
* Back to problem  
* A9.3 The time in a mass cancellation is spent messaging each guest, not updating the bookings  
* Batch notification via email that sends the change to all affected guests

#### **Customer**

P5 “I currently rely on manual replies when I reach out, rather than receiving automated responses.”

* A5.1: Customers do not find waiting for manual replies to be helpful.  
* **(Experiment) INTERVIEW:** 3/5 of customers say that they wait for more than 24 hours to receive a reply  
* **Results:** 0/5 PIVOT\!  
* **Learning**   
  * Customer frustration is driven more by unclear trip information than by wait times.  
  * Most customers receive replies within an hour, which isn’t long enough to be frustrating for them.  
* No solution because pivot  
* Back to problem  
* A5.2: Customers must wait for staff to tell them which details to provide before their inquiry can be processed.   
* S5.2: An online inquiry form that requires customers to enter their chosen service, preferred date, number of guests, and contact details before submitting it for staff review.   
* Back to problem  
* A5.3: Customers expect to submit their booking requests outside regular operating hours without waiting for staff to get online the next day.  
* S5.3 An FAQ section containing a collection of commonly asked questions that customers typically have during the booking process to help answer similar questions without having to wait for a staff member to reply.

P6 “I find it challenging to navigate their social media platform and locate complete information about the services.”

* A6.1: Customers prefer the option to navigate through services that are offered by the company on their own, rather than inquiring through chat.  
* S6.1: Online Service Catalog for available services and activities.  
* Back to problem  
* A6.2: Customers cannot easily identify the steps needed to book after finding a service they want.   
* S6.2: A guided booking process with clear steps and a progress indicator.   
* Back to problem  
* A6.3:  Customers doubt the authenticity and current quality of the activities shown in static social media posts without verified customer photos or itinerary previews.  
* S6.3 A review section allowing customers with completed bookings to submit ratings, photos, and the date of their experience  
* Back to problem  
* A6.4: Customers struggle to evaluate activity suitability because relevant information is scattered or omitted in social media posts.   
* S6.4 Activity filters that let customers narrow their choices by budget, duration, and age suitability.


P10 “I have difficulty finding which payment methods I can use and how to submit my proof of payment before confirming a booking.“

* A10.1 Booking information does not clearly explain where customers should submit proof of payment.   
* S10.1: A confirmation email with payment instructions and stating where to submit proof of payment.   
* Back to problem  
* A10.2: Customers are willing to upload proof of payment through an automated confirmation form rather than send it through chat.   
* S10.2: Form-based payment upload page.  
* Back to problem  
* **A10.3** Customers want to be able to know how much to expect and what payment methods are available before they confirm a booking  
* **(Experiment) INTERVIEW:** At least 3/5 state that they want to immediately know prices and total cost in the activities they wish to book  
* Results: 4/5 PERSEVERE\!  
* Learning  
  * Cost transparency helps customers in their need to budget and prepare for expenses  
  * Hidden fees cause hesitation and booking delays  
  * A displayed price breakdown pushes customers to proceed with the transaction   
  * Availability and clear instructions for payment methods eliminate payment confusion for customers  
* **S10.3** A booking cost summary showing the total price and accepted payment methods before confirmation.

P11 “I am asked repeatedly to provide the exact same booking details multiple times during the booking process.”

* A11.1  Customers expect their personal and booking details to be recorded and used to process their reservations immediately upon confirmation, without needing to provide them again later.  
* S11.1: A reservation acknowledgment email summarizing customer details saved for staff processing   
* Back to problem  
* A11.2 Customers experience booking delays because staff manually transfer booking information between different records.   
* S11.2: Automatically update the staff-side booking table when customers book, reschedule, or cancel

P12 “I experience delays in getting my bookings or activity availability confirmed during peak hours or busy seasons.”

* A12.1  Customers find waiting for schedule updates inconvenient and expect activity availability, especially during peak seasons, to be readily available for real-time confirmation rather than delayed by manual provider checks.   
* S12.1 In the service catalog, there is a read-only live slot availability that has color-coded badges. (e.g., 3 slots left for 2:00 PM Paraw Sailing  
* Back to problem  
* A12.2 Customers may abandon their booking or switch to a competitor if confirmation takes too long during time-sensitive travel planning.  
* S12.2 Upon submitting a booking request, an email is sent to the customer to confirm that their booking request is being reviewed and processed, with an indicated estimated time for when they can receive their booking confirmation  
* Back to problem  
* A12.3 Customers assume travel agencies have direct, automated visibility in their partner providers’ live slot capacities.  
* S12.3 In the admin dashboard, there is a full capacity toggle that, when a staff member receives a call or text from the provider saying the time slot is full, they can tap the toggle, and the customer's view in the service catalog page will reflect that a specific date and time slot is full (e.g. Paraw 3:00 PM \- Fully Booked)

### **Outro**

To conclude, our Validation Board serves as the strategic blueprint for aligning customer pain points to IT solutions. By systematically validating these core assumptions across all key roles, we ensure that our development remains focused, efficient, and firmly grounded in user needs.