**SYSTEM REQUIREMENTS SPECIFICATION SHEET**

**1\. Introduction**

This section specifies the functional and operational requirements for Boracay Jade Travel and Tours’ proposed web-based booking and coordination system. It presents the existing bottlenecks, underlying operational issues, and stakeholder insights that support the migration toward a centralized digital platform.

**1.1. Project Purpose**  
	  
	Boracay Jade Travel and Tours operates as a local family-owned travel agency situated in Boracay Island, Malay, Aklan. It serves as an operational intermediary coordinating full-service tour packages, transfers, and accommodations between traveling guests and accredited local service providers.

While the agency attracts regular customer inquiries through Facebook and TikTok, its internal booking and coordination workflows rely entirely on manual tools. Staff currently track transaction details using a combination of physical whiteboards, paper booking records, and separate online messaging threads. Manually cross-referencing these scattered sources becomes time-consuming and prone to oversight when inquiry volumes rise during peak tourist seasons or disruptions like weather advisories. 

To identify the root causes behind these operational bottlenecks, an evaluation was conducted using a fishbone diagram.  
![][image1]  
*Figure R-1: Fishbone diagram*

Under the Methods category, the agency lacks formal standard operating procedures regarding the booking lifecycle from initial inquiry to final confirmation. Since operational policies among staff, customers, and partner service providers are undocumented, personnel record transaction details across various physical boards and digital messaging platforms depending on immediate accessibility. Schedule modifications and booking updates are communicated through group chats instead of being logged in a centralized ledger. Retrieving historical records therefore requires staff to manually review past message threads or consult the specific employee who originally processed the transaction. Task allocation is similarly determined by immediate personnel availability rather than defined operational roles which prompts inquiries at the expense of individual accountability and booking ownership. Externally, engagements with service providers rely on verbal arrangements rather than formal written contracts while the absence of strict down-payment requirements leaves the agency without procedural safeguards against last-minute cancellations or rescheduling.

Under the Machines category, the technological and physical tools utilized for documentation are fragmented across separate manual and digital platforms without system integration. These tools operate independently without automated data synchronization since updates encoded in online messaging applications do not automatically reflect on physical tracking records. Booking negotiations conducted through personal messaging accounts likewise remain isolated from the rest of the team until manually transcribed into shared group chats.

Under the Measurements category, operational performance tracking is constrained by metrics that result in discrepancies across total booking tallies. Cancelled or rescheduled reservations are not consistently deducted from final counts while bookings originating from secondary channels are excluded from consolidated totals. Service quality is similarly evaluated through informal and self-curated feedback sources across direct messages and social media engagement rather than standardized assessment tools. Relying on unstandardized feedback mechanisms introduces potential selection bias and limits management visibility into service complaints or operational delays since constructive criticism is neither systematically logged nor quantified.

Finally, under the Man category are the administrative habits that developed among personnel to compensate for the absence of a unified recordkeeping system. Booking details are often encoded belatedly which results in the loss of critical guest context during customer handoffs between staff members. Personnel also rely heavily on capturing and sending photographs of the physical board through group chats to verify schedules across locations. Staff must re-ask clients for previously submitted information scattered across separate chat threads while manual cash payment tracking requires additional verification steps to determine which employee collected the funds. These manual verification practices introduce operational delays for remote personnel and restrict oversight for owners monitoring the business off-site.

All four categories point to the lack of a central database where booking details can be recorded once and accessed by authorized staff at any time. The proposed system solves this problem by replacing disconnected manual records and chat threads with a unified cloud-based booking platform.

**1.2. Project Scope**

The objective of this project is to create a web-based system for the travel and tours agency Boracay Jade by providing a platform that supports service browsing, booking management, inquiry handling, and operational coordination. Historically, Boracay Jade has relied on manual workflows such as physical whiteboards, paper logbooks, and scattered Messenger chats requiring staff to cross-reference multiple sources just to verify a single booking or check slot availability with external service providers. To eliminate these operational bottlenecks, the system provides an intuitive, user-friendly interface tailored for its three core user groups which are identified as the Owner, Staff, and Customers. 

The system contains several functionalities designed to improve operations and user experience across all roles. Customers are able to browse an online service catalog featuring live, color-coded slot availability badges, utilize a guided booking process with clear steps and progress indicators, and view cost summaries detailing itemized prices and payment methods before confirming a booking request. Once a booking request is submitted, automated acknowledgment emails are sent to the customer, while staff and owners manage entries via a centralized, searchable cloud ledger. Staff and owners are equipped with advanced administrative tools, including a booking slot lookup tool with full-capacity toggles to instantly update activity slots, a dedicated tab for incomplete bookings to prevent missed guest details, and mass broadcast messaging capabilities to notify all affected guests simultaneously during weather advisories and cancellations.  

![][image2]  
*Figure R-2: Javelin Board*  
![][image3]  
*Figure R-3: Javelin Board*

![][image4]  
*Figure R-4: Javelin Board*

![][image5]  
*Figure R-5: Javelin Board*

The Validation Board presented above is the framework that determined what features the System must include and what functionalities must be deliberately left out of scope. Through stakeholder interviews and workflow observation, the group identified three distinct customer segments interacting with the business: the owners, the staff, and the customers of Boracay Jade. The board documents thirteen core operational problems across these three groups are articulated in the perspective of the user experiencing it. The team formulated the underlying assumptions for every identified problem that must hold true for the problem to exist and mapped each assumption to a targeted system solution.

The owners find it challenging to monitor ongoing coordination between guests and third-party service providers. They spend an excessive amount of time manually verifying booking details which is a pain point shared with the staff. They spend hours re-coordinating multiple reservations whenever a single weather cancellation notice applies to all of them and they find it difficult to track guest refunds following sudden cancellations. Meanwhile, the staff raised four operational problems whereas handwritten records must be inspected one by one during verification, schedule changes across chat threads are difficult to monitor and update consistently, staff members must repeatedly follow up with guests to obtain missing booking details, and they struggle to quickly identify and notify every guest affected by the same cancellation notice. Finally, the customers raised five problems. They must rely on manual chat replies when inquiring, they find it difficult to locate complete, organized activity information on social media, they experience confusion regarding accepted payment methods and where to submit proof of payment, they are repeatedly asked to provide the same booking details multiple times, and they endure long waiting times for bookings or activity slots to be confirmed during peak tourist seasons.

**2\. Overall description**

This section describes what the System can do and the requirements that it must meet.

**2.1.Project perspective**  
![][image6]  
*Figure R-6: Use case diagram*

**2.2.User accounts and characteristics**  
Identify the users of the system and their characteristics. Describe how each one will  
interact with the system. Actor interaction must also be identified, if any.

The system has three user accounts. The table shows how many of each the business needs, how each account is created, and how each user behaves.

|  |  |  |
| :---- | :---- | :---- |
|  |  |  |
|  |  |  |
|  |  |  |

Explain customer

2.3.Project functions  
Create a model of the system process flow from start to end, including decision trees and  
generation of reports, if any.

**Figure R-: Activity diagram**

2.4. Operating environment  
List and describe the system’s functional requirements by identifying what the project is capable of doing. Non-functional requirements are those which are needed to validate the project’s performance. Non-functional requirements may include system reliability, maintainability, efficiency, security and usability. Identifying non-functional requirements often entail the need for user acceptance tests (UAT) which would be later identified in the System Test Plan (STP) document

**Table R-1: Functional requirements**  
**Table R-2: Non-functional requirements**

2.5.Design and implementation constraints  
This documents the limitations, dependencies and possible consequences on the system’s  
design, development and implementation

2.5.1. Risk assessment  
Describe risks involved during system design, development and implementation.

2.5.2. Assumptions and dependencies  
Describe how the system may affect organization productivity and processes.  
Identify factors which may affect the organization upon use of the system.

2.6.User documentation  
Identify the need for user training and documentation such as user manuals and installation  
manuals. Describe how these will be implemented and what would be the expected  
Outcomes.

3\. External Interface Requirements  
3.1.User interfaces  
Describe how users will interact with your proposed system via the system’s UI.

3.2.Hardware interfaces (if any)  
Describe how users will interact with any hardware peripherals used in the proposed  
system, if any. Also include how the hardware peripheral will interact or connect with your  
proposed system.

**Figure R-: System block diagram**

3.3.Software interfaces (if any)  
In case the organization already has an existing system and your proposed system will need  
to be integrated to it, describe how the interaction or connection will occur.

**Figure R-: System integration diagram**

3.4.Communication interfaces  
Describe how the system will be implemented, if online, offline or stand-alone. In case the  
system is online, what would be the requirements needed to access it.

4\. System features  
List down and explain each system requirement, focusing on system’s functional requirements.  
4.1.Requirement 1  
4.2.Requirement 2  
4.3....

5\. Business rules  
Identify who will interact with the system and possible dependencies to and from other offices  
in the organization.

**6\. Suggested Appendices**

**6.1.Interview transcripts**

This appendix presents the transcripts from the interview conducted with the client. The first section covers the results from the initial interview held on September 21, 2026 via Google Meet, whereas the second section details the follow-up interview conducted via email.

[image1]: <[[IMAGE 1]]>

[image2]: <[[IMAGE 2]]>

[image3]: <[[IMAGE 3]]>

[image4]: <[[IMAGE 4]]>

[image5]: <[[IMAGE 5]]>

[image6]: <[[IMAGE 6]]>