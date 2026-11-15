

**INTRODUCTION → PM**

Good day, everyone. We are Group 4, working with our client, Boracay Jade, a travel and tours company focused on offering a one-stop place for planning and booking trips to Boracay. Today, we'll present our validation board, which we used to guide our analysis of Boracay Jade's operational workflows, identify observable friction in their operations, test the validity of our riskiest assumptions, and develop IT-centered solutions to address them.

We have identified 3 customers or users involved in Boracay Jade's business process--\> the owner, the staff, and Boracay Jade's customers, each with their corresponding sets of problems, assumptions, and solutions.

**P1 → PM**

To begin, one of the very first problems mentioned by the owner during our initial interview about their business was the challenge of monitoring the ongoing coordination between clients and service providers.

This led to our first assumption, where there must be a correlation between the inquiry response times of the staff and the likelihood that a customer would push through with availing Boracay Jade's services to book their trip.

A proposed solution is an automatic inquiry acknowledgment that immediately informs customers their message has been received, buying the team time to respond and giving the customer the assurance that they will receive that response.

Going back to the coordination problem, another assumption is that the owner currently has to dig into individual supplier conversations just to determine the confirmation status of any given booking.

For this, we propose a centralized dashboard showing the real-time booking confirmation status and any pending follow-ups at a glance. 

As for our last assumption under our first problem, the owner cannot tell from a standard booking list if a reservation is lagging, simply because supplier updates are buried in private chats between specific staff and providers.

To solve this, our proposed solution provides a simple indicator badge on the owner's dashboard, color-coded based on how long a booking has been 'pending supplier confirmation.'

**P2 → PM**

Next is problem 2, an issue shared by both the owner and the staff, saying, “We spend a considerable amount of time manually verifying customer booking details.” 

The first assumption we had was that the time required to verify bookings is directly tied to the use of decentralized, paper-based record-keeping. 

To test this, we ran an action research experiment, expecting at least 50% of the past month's records, both physical and digital, to be opened. The results ended up being 100% of records being opened and earned us the validation to persevere. Through this experiment, we learned that staff always check two to four different sources, including both paper books and digital records, when processing a customer's booking.

This fragmented cross-checking slows down verification, risks incomplete information, and causes delays, especially when remote staff have to wait for pictures of the physical booking boards to be sent to them. Our proposed solution to this is a Searchable Cloud Ledger containing customer names, booking details, assigned service providers, and confirmation statuses, all in one unified place. 

Returning to the manual verification problem, under our second assumption, staff manually cross-check that the selected services, travel dates, and number of guests match the customer’s initial request. Our proposed solution streamlines this by using a standardized booking form that automatically captures these exact details up front. 

And finally, for our last assumption in this problem, we assume that the owner or staff must manually double-check every detail before passing any information to the providers. To minimize this effort, our solution introduces an admin view filter that automatically highlights any incomplete fields, such as a missing 'hotel name' or 'pax count', allowing the owner to spot gaps in a booking at a glance.

**P7 → BA \| READY FOR RECORDING ✅**

Moving on to Problem 7, which addresses another operational bottleneck mentioned by the owner. 'When the Coast Guard announces that operations must stop, many bookings are affected at once, and re-coordinating all of them takes a long time.' 

To put this into operational context, travel operations in coastal destinations are impacted by sudden weather disruptions. When local maritime authorities issue a Coast Guard safety advisory, water activities are immediately suspended. This leaves the owner stranded with multiple ongoing tours that need immediate re-coordination.

Under our **Assumption 7.1,** we posited that the prolonged coordination time during a mass cancellation is driven by the friction of looking up each affected booking’s details across fragmented data sources rather than the act of reaching out to suppliers.

This led us to conduct an **experimental interview** using a Google Forms survey tool, deployed to the business owner and staff, with the criterion that the experiment would validate our assumption if the last cancellation event affected more than 5 bookings or required more than an hour of total coordination time. Our survey data validated our premise. 100% of our respondents confirmed that Coast Guard advisories hit 4 or more times per year. Furthermore, 100% of respondents reported that between 6 or up to more than 10 bookings are disrupted in a single advisory event, with coordination times taking anywhere from 1 to 3 hours for the owner.

Based on our **data**, we concluded that Coast Guard advisories occur 4 or more times per year, making this a recurring operational risk rather than an isolated incident. When an advisory is given, they lose time manually opening physical paper lists, searching Messenger chat histories, and cross-checking spreadsheets just to build a list of affected guests. Drafting individual cancellation messages and manually calculating line-item refunds creates a massive operational logjam. 

**To resolve** the lookup and communication overhead, we plan to add date-indexing within the booking record schema. When a Coast Guard advisory is issued, the system tags all bookings scheduled for that specific date. The owner can then trigger a single-click bulk notification that immediately transmits standardized updates to all affected guests, reducing a 1- to 3-hour manual messaging process to an instantaneous automated process.

Following a mass cancellation, a secondary downstream dependency arises. Under **Assumption 7.2**, we identified that the owner must wait for third-party service providers, such as boat operators or resort partners, to confirm alternative reschedule dates before finalizing changes with guests.  In practice, when staff send rebooking requests to multiple suppliers during a storm event, supplier responses arrive asynchronously. 

To resolve this, we made Solution 7.2.  wherein automated follow-up reminder alerts staff to follow up with the supplier or service provider when requested alternative arrangements remain unconfirmed after one business day. 

**P13 → DEV1**

In Boracay, the Philippine Coast Guard suspends water activities during weather events, acting under standing memorandum circulars on heavy weather. Our respondents reported this happening four or more times a year, with each event disrupting six or more, and sometimes more than ten, bookings at once.

So problem 13 states: : “I find it difficult to track and process refunds for guests affected by sudden cancellations due to Coast Guard advisories.”

Our **first assumption**, A13.1, states that, refund details are recorded separately, making it hard to track whether a refund is pending or completed. Booking details are currently located across physical boards, paper lists, calendars, and Messenger chats, leaving no single official record. 

Solution 13.1 adds refund status labels: Pending Review, Approved, Processing, and Completed. Instead of scrolling through messenger chat, the owner reads only one record.

Our **second assumption**, A13.2, states that staff must check each affected booking individually to calculate the amount paid and refund due. Because there is no centralized system, they have to manually cross-reference different sources just to figure out the math. 

Solution 13.2 introduces a refund summary. It lists all bookings affected by a cancellation, showing each customer’s total payments, refunds already issued, and automatically calculates the remaining refund due. This removes the manual calculation for the staff.

Our **third assumption**, A13.3, states that staff spend unnecessary time untangling package itineraries to see which water activities are affected by an advisory. When an advisory is issued, mixed package bookings that combine land transfers, hotels, and water sports must be sorted out manually.

Solution 13.3 adds an advisory management section. Staff input the affected dates and water activities, and the system highlights those bookings at the top of the booking list. So affected bookings do not get buried under the ones that are fine.

Together, the status labels, the refund summary, and the advisory section provide the owner with a single, clear view of a cancellation event.

**P3 → DEV1**

Moving forward from the owners to the staff.

Boracay Jade relies on a mix of physical boards, paper logbooks, and Messenger chats. When staff verify a booking, they cross-check two or more separate sources. One staff said: “Minsan mahirap mag-verify lalo na kapag maraming bookings, kasi handwritten pa yung ibang records and kailangan isa-isahin sa physical board."

So the problem is this: "Verifying a booking takes time because some records are handwritten and must be checked one by one."

For our **first assumption**, A3.1, states that handwritten records cannot be searched by name or date, so each entry has to be read thoroughly. In our survey, five of six respondents said reading and checking booking details takes up the largest part of their verification routine.

That said, only one respondent explicitly named handwriting as a primary obstacle, and four reported no major difficulties. But since one respondent and the owner both specified it gets hard when there are many bookings, it can be interpreted as a volume problem rather than an everyday issue. 

Our solution is Solution 3.1: a digital booking record that staff can search or sort by guest name, travel date, and group size. Making verification easier by turning a manual read-through into a quick lookup.

Our second assumption, A3.2, states that manual verification becomes delayed and error-prone during peak seasons because physical boards and chat searches become bottlenecks.

Our solution is Solution 3.2: a booking slot lookup tool. Staff selects an activity, date, time, and group size, and the tool displays logged slot availability, with an automatic warning if the remaining capacity cannot accommodate the group.

In short, Solution 3.1 removes the manual reading, and Solution 3.2 removes the cross-checking.

**P4 → QA1** 

In this part of our presentation, we’ll go through Problem 4

The Problem  
During our interviews, the owner member told us that the staff said: 

“We need a more streamlined way to monitor and update schedule changes.”  
Customers confirm or change their schedules through chat apps like Messenger or SMS. The staff then reads each message and manually enters the change into the booking record. This gave us our pain point: schedule updates are hard to track because they’re spread across different platforms.

First Assumption and Proposed Solution

Our first assumption, A4.1, was:  
“Staff tend to overlook booking and schedule updates sent by other staff because they are buried under other messages.”  
When several staff members handle bookings in the same chat threads, an important update can easily get lost among other messages.  
Our proposed solution, S4.1, is:  
“A visual indicator or alert in the centralized booking record, showing whether a booking was updated within the past 24 hours.”  
This lets staff see recent changes right away without scrolling through chat history, improving visibility and reducing missed updates.

Back to the Problem and the Second Assumption

We also went back to the problem to check another possible root cause. This led to our second assumption, A4.2:  
“Navigating between multiple digital applications increases the time it takes for staff to record a customer’s booking.”  
This applies to the initial recording and logging of customer details. We assumed context switching between apps was creating a time bottleneck.

The Experiment: Action Research

To test this, we ran an action research experiment with this minimum success criterion:  
“It takes more than 15 minutes to manually transfer a booking update from the customer’s chosen communication app to the main booking record.”

The Results

The result was 0 out of 1: the criterion was not met. The transfer took less than 15 minutes, so the assumption was invalidated, and we decided to PIVOT.  
Key Learnings

We learned two things:  
First, task duration is not a bottleneck for staff. They can complete the transfer quickly.  
Second, staff frustration stems from manual booking errors and disorganization, not from task duration. A staff member mentioned, “Sometimes I forget whether I’ve already updated it,” and described having to scroll through long chat threads to find the latest schedule.

Conclusion

These learnings support our first assumption. The real issue is not speed but missed and disorganized updates. That is why S4.1, the 24-hour update indicator, is the stronger direction for Problem 4, focusing on accuracy and visibility rather than speed. That concludes Problem 4\. Thank you\!

**P8 → DEV2**  
Moving on to Problem 8, which focuses on an operational bottleneck experienced on the staff side: *"I have to follow up with customers for missing details, which delays the booking process."*

To put it into operational context, during our client interview with Boracay Jade, staff reported that incoming customer inquiries via Facebook Messenger are frequently incomplete. Customers often send messages saying they want to book a tour without specifying critical parameters like hotel location, exact passenger counts, or preferred tour times. Because staff cannot process or secure provider slots without these fields, a back-and-forth follow-up cycle begins that stalls the booking pipeline.

Under **Assumption 8.1**, we posited that information provided in the booking conversation is often incomplete, forcing staff to ask the customer again before the booking can proceed.

Our proposed solution is **Solution 8.1**: an entry form embedded directly inside the staff dashboard. When creating a booking record for a customer, this form enforces mandatory fields for all required guest information—such as hotel name, total pax, and contact numbers—with active input validation that prevents saving or proceeding until all required details are captured upfront.

Going back to the problem of delayed bookings, our second assumption, **Assumption 8.2**, considers that staff lose track of pending bookings because incomplete customer inquiries get buried under new incoming messages in Messenger. During high-volume periods, active inquiries push older, unresolved chats down the inbox thread.

To address this, we formulated **Solution 8.2**: a dedicated "Incomplete Bookings" dashboard tab. This feature automatically tracks and displays how many days an incomplete customer request has been on standby, sorting older pending requests to the top so staff can systematically identify and follow up on delayed bookings.

**P9 → DEV2**  
Transitioning to Problem 9, which addresses mass cancellation management for staff: *"I find it difficult to identify and notify all customers affected by the same cancellation notice."*

Staffs are burdened with manually searching chat histories to figure out which guests are scheduled for water sports on a specific date when maritime authorities issue sea travel advisories.

Under **Assumption 9.1**, we posited that there is no system option to update all affected bookings at once, forcing staff to manually edit each guest's record line-by-line.

Our proposed solution is **Solution 9.1**: a dashboard feature with batch selection checkboxes. This allows staff to select multiple affected bookings simultaneously and update their status in bulk—for example, marking them as "Pending Reschedule" or shifting them to a new travel date with a single click.

Going back to the problem of mass notifications, under **Assumption 9.2**, we identified that the time required to handle mass cancellations scales directly with the number of affected guests. In our interview data, a single advisory can affect over 10 bookings at once, resulting in hours of manual messaging delays.

To solve this, we created **Solution 9.2**: an automated date-triggered notification system. When staff input a Coast Guard suspension date into the dashboard, the system automatically queries the database for all matching itineraries and sends an automated broadcast email to guests, informing them of the cancellation and offering interactive options to reschedule or select replacement activities.

Finally, under **Assumption 9.3**, we posited that during a mass cancellation, staff time is consumed primarily by individually messaging each guest rather than updating database records. This makes it harder to notify all affected customers quickly. 

To resolve this messaging overhead, **Solution 9.3** provides batch email notifications that transmit unified cancellation updates to all affected guests at once, eliminating manual individual messaging and reducing hours of communication overhead to an instantaneous background task.

**P5 → DEV3**  
P5 addresses an operational challenge experienced by the customers, which states that “When reaching out to book or make inquiries, customers expressed that they currently rely on manual replies from staff rather than receiving immediate, automated responses.”  

Under Assumption 5.1, we posited that customers do not find waiting for manual replies to be helpful.

This led us to conduct an action research experiment via google forms, using a benchmark to validate our assumption that 3 out of 5 customers wait more than 24 hours to receive a reply.

Our Result was 0 out of 5; the criterion wasn't met. Therefore, this assumption was invalidated, so we decided to PIVOT.

Through the customer's response, we were able to disprove our initial assumptions and identify some key learnings

        At first, we thought the issue was the slow response times, but the data show the real problem is that there isn’t enough information provided at the start. Customers are getting confused by the lack of pricing, what is included, and timelines, meaning they have to message unnecessarily. 

        And contrary to what we initially thought, most customers receive a reply within an hour. Since replies are already being sent within the customer's expectations, creating an automated system solves a problem that doesn’t exist. We need to look at the process of asking questions so that all interactions are instant and useful.

Since the assumption was invalidated, no solution was pursued for this specific assumption.  
   
Back to the problem. We were able to formulate our second assumption, A5.2: 'Customers must wait for staff to notify them about which pieces of information to provide before their inquiry can be processed.' Because initial messages on Facebook Messenger or TikTok Live are often vague, customers must manually request missing details, such as how many guests are available for a specific activity, date, and pickup location. Therefore, it delays communication with them.

To move this to a proactive approach, we proposed solution S5.2, to develop an online inquiry form that requires customers to indicate their service choice, preferred date, number of guests, and contact information before submitting their request to staff.

In addition to the search for the cause, we stumbled on our third assumption, A5.3: 'Customers expect to submit their booking requests outside regular operating hours without waiting for staff to get online the next day.' Nighttime travelers and evening TikTok stream viewers frequently message after hours, leaving them stranded until morning for answers about basic policies, weather advisories, or payment terms.

Our solution to that is S5.3 which is to create an FAQ section containing answers to recurring questions customers typically ask when making a booking request, thereby eliminating the need to wait for a staff member’s response.

**P6 → DEV3**  
Next, under Problem 6, one of the main issues our customers face is: "I find it challenging to navigate their social media platform to find the complete information about the services," as the company Boracay Jade Travel and Tours mainly uses Facebook and TikTok for live stream services, meaning the customer has to scroll through the social media posts.

Under Assumption 6.1, we said that customers prefer to navigate the company's services on their own rather than ask via chat. If the customer only has a chat function, they will be forced to repeatedly ask general questions.

We propose S6.1, which is an Online Service Catalog that shows all available services. This is an easy-to-use online catalog that shows customers all the core activities they offer. From airport transfers at Caticlan airport to hotel booking, water sports, and land tours. This allows customers to easily browse all the services available in one place

In our second assumption, A6.2: "Customers cannot easily find the steps needed to book after finding a service they want." This is because even if the customer finds an activity they like on social media, there is no clear guidance to help them book it.

Our suggested solution, as shown in S6.2, is a guided booking system with a clear booking process and a progress bar. This allows the customer to easily book the activity they want with a clear step-by-step process. 

With assumption 6.3: "Customers distrust the authenticity and current quality of the activities seen in static social media posts without verified customer photos or itinerary previews." Since Boracay Jade is an intermediary between the customer and the various suppliers, the static marketing images do not guarantee that the activity is current or of good quality.

We offer solution S6.3, a review section where customers with completed bookings can submit ratings, photos, and the date of their experience. This assures the customer—whether they are a solo joiner or family— the partners are real and current on the island.

Continuing to our fourth assumption, A6.4: "Customers have difficulty assessing the suitability of an activity due to the lack of relevant information in social media posts." Social media captions can be vague about price, time, and age restrictions, making it difficult for different groups to quickly decide.

We propose Solution S6.4, which is Activity filters that let customers narrow their choices by budget, duration, and age suitability. This allows the customer to quickly filter by price, time, and age suitability. This helps as the customer can quickly filter joiner tours and private charters by the number of people in their group.

**P10 → QA2**  
Moving on to P10, the core issue we are addressing is: "I have difficulty finding which payment methods I can use and how to submit my proof of payment before confirming a booking". In our data gathering, respondents repeatedly highlighted this friction point, with one explicitly stating that their biggest frustration is "not getting clear information about the trip, especially the price".

To break this down, A10.1 identifies that the current booking information does not clearly explain where customers should submit their proof of payment. During our interview with our client from Boracay Jade Travel and Tours, he noted that while they prefer cash upon arrival to avoid liability for scams, they also accept online channels like GCash and bank transfers. However, these online transactions require careful manual tracking. To standardize this for the customer, S10.1 is an automated confirmation email that outlines clear payment instructions and specifies exactly where to submit the proof of payment. 

Returning to the problem of submitting proof, A10.2 assumes that customers are willing to upload their proof of payment via an automated confirmation form rather than sending it via chat. The client's team currently tracks payments and guest details primarily through digital messages. To prevent these critical payment records from getting lost in conversational threads, S10.2 introduces a form-based payment upload page.

Again, with payment confusion, we tested A10.3: Customers want to know how much to expect and which payment methods are available before they confirm a booking. Our experiment was an interview, with the success criterion that at least 3 out of 5 respondents must state that they want to know the prices and total cost immediately for the activities they wish to book.

The results validated our assumption: 4 out of 5 respondents agreed, leading to a decision to PERSEVERE\!

This opened us up to broader learnings regarding customer behavior at checkout. First, the responses have confirmed that cost transparency helps customers budget and prepare for expenses. It also revealed that hidden fees cause hesitation and booking delays. This was illustrated by a survey respondent who shared an experience in which a 2,000-peso tour package ended up costing twice as much due to hidden, overpriced snorkeling rental fees.

On the other hand, the findings demonstrated that a displayed price breakdown pushes customers to proceed with the transaction. As another customer explicitly stated, "It would help me if I could immediately see the total cost and what I need to prepare before the booking". It became evident that availability and clear instructions for payment methods eliminate payment confusion for customers. 

Driven by these learnings, we formulated Solution 10.3: A booking cost summary showing the total price and accepted payment methods before confirmation. This acts as a transparent final checkpoint before the customer commits to the booking. Instead of discovering extra costs upon arrival, users see a complete breakdown of their chosen tour package to ensure no hidden rental fees or surprise charges are overlooked. 

**P11 → SA \| READY FOR RECORDING ✅**

For **P11**, “I am asked repeatedly to provide the exact same booking details multiple times during the booking process.”

During our follow-up interview, the client explained that he searches through conversations for names, schedules, payments, and changes, then sometimes asks for the same information again to confirm it.

For **A11.1**, customers expect their personal and booking details to be saved and used immediately to process their confirmed reservations, without having to provide them again. For example, a customer who already submitted their travel date expects staff to have that information.

To address this, **S11.1** proposes a reservation acknowledgment email summarizing the customer details saved for staff processing. This gives customers a summary they can check, while staff use the saved information to process the reservation.

Going back to the problem of repeatedly providing booking details, **A11.2** considers delays caused by staff manually transferring information between records. The client described using boards, calendars, and online messages. Updating these separately can add work whenever a booking changes.

Our solution, **S11.2,** automatically updates the staff-side booking table when customers book, reschedule, or cancel. For example, when a customer reschedules, the new date appears in the table without staff having to manually copy it.

**P12 → SA \| READY FOR RECORDING ✅**

Moving to **P12**, “I experience delays in getting my bookings or activity availability confirmed during peak hours or busy seasons.” During our interview, the client explained that changing schedules and capacity require direct provider checks. He also said tracking updates and follow-ups becomes challenging during peak season.

For **A12.1,** customers find waiting inconvenient and expect immediate access to activity availability, especially during busy seasons. For example, they need available schedules before finalizing their itinerary.

Our solution, **S12.1,** displays read-only, live slot availability in the service catalog via color-coded badges, such as “3 slots left for 2:00 PM Paraw Sailing.” This helps customers compare schedules, provided that capacity information stays up to date.

Going back to the problem of delayed confirmation, A12.2 considers whether customers may abandon their booking or choose a competitor when confirmation takes too long. Someone booking for tomorrow, for instance, may seek a faster response elsewhere.

To reduce uncertainty, **S12.2** sends an email upon submission, stating that the booking request is being reviewed and giving an estimated time for confirmation. This reassures customers that their request was received, but does not yet confirm their reservation.

Returning to the same problem, **A12.3** assumes customers expect agencies to have direct, automated access to providers’ live capacities. They may expect staff to instantly know whether a schedule is full, although the interview established that provider coordination is still necessary.

Our solution, **S12.3,** provides a full-capacity toggle in the admin dashboard. When a provider calls or texts that a slot is full, staff activate it, and the catalog displays “Paraw 3:00 PM — Fully Booked.” Customers can then consider another schedule. This toggle marks full schedules, while S12.1 requires updated records to display exact remaining-slot counts.

**OUTRO → SA \| READY FOR RECORDING ✅**

To conclude, our Validation Board serves as the strategic blueprint for aligning customer pain points to IT solutions. By systematically validating these core assumptions across all key roles, we ensure that our development remains focused, efficient, and firmly grounded in user needs. 

