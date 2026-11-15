**System Requirements Specification Sheet** 

1\. Introduction 

This documents the purpose and scope of the project 

1.1. Project Purpose 

- [x] ~~Define why there is a need for the project.~~   
- [x] ~~A fishbone analysis may be helpful in identifying  project purpose.~~ 

  Idudulo k na langch

- [ ] Identify project’s beneficiaries and stakeholders.   
- [ ] Introduce the individuals  whom the group interviewed and a summary of the discussion.   
- [ ] Full client interview transcripts must be included in the appendices.   
- [x] ~~Figure R-1: Fishbone diagram~~   
      
  1.2. Project Scope   
- [ ] Describe what the project can do.   
- [ ] Identify project goals and objectives, making sure they are  measurable and attainable based on project plan.   
- [x] ~~A Validation Board will help identify the  project’s scope and limitations.~~   
- [x] ~~Figure R-2: Javelin Board~~ 

2\. Overall description 

2.1.Project perspective 

- [ ] Create a model of the system by identifying who are the system’s actors, what are its  primary functionalities and capabilities   
- [x] ~~Figure R-3: Use case diagram~~   
  2.2.User accounts and characteristics   
- [ ] Identify the users of the system and their characteristics.   
- [ ] Describe how each one will  interact with the system.   
- [ ] Actor interaction must also be identified, if any.   
  2.3.Project functions   
- [ ] Create a model of the system process flow from start to end, including decision trees and  generation of reports, if any.   
- [ ] Figure R-5: Activity diagram   
  2.4. Operating environment   
- [ ] List and describe the system’s functional requirements by identifying what the project is  capable of doing.   
- [ ] Non-functional requirements are those which needed to validate the  project’s performance. Non-functional requirements may include system reliability,  maintainability, efficiency, security and usability.   
- [ ] Identifying non-functional requirements  often entail the need for user acceptance tests (UAT) which would be later identified in the  System Test Plan (STP) document   
- [ ] Table R-1: Functional requirements   
- [ ] Table R-2: Non-functional requirements

  2.5.Design and implementation constraints 

  This documents the limitations, dependencies and possible consequences on the system’s  design, development and implementation 

  2.5.1. Risk assessment  

- [ ] Describe risks involved during system design, development and implementation.    
  2.5.2. Assumptions and dependencies   
- [ ] Describe how the system may affect organization productivity and processes.    
- [ ] Identify factors which may affect the organization upon use of the system.   
  2.6.User documentation   
- [ ] Identify the need for user training and documentation such as user manuals and installation  manuals.   
- [ ] Describe how these will be implemented and what would be the expected  outcomes. 

3\. External Interface Requirements 

3.1.User interfaces 

- [ ] Describe how users will interact with your proposed system via the system’s UI.   
  3.2.Hardware interfaces (if any)   
- [ ] Describe how users will interact with any hardware peripherals used in the proposed  system, if any.   
- [ ] Include how the hardware peripheral will interact or connect with your  proposed system.   
- [ ] Figure R-6: System block diagram   
  3.3.Software interfaces (if any)   
- [ ] In case the organization already has an existing system and your proposed system will need  to be integrated to it, describe how the interaction or connection will occur.    
- [ ] Figure R-7: System integration diagram   
  3.4.Communication interfaces   
- [ ] Describe how the system will be implemented, if online, offline or stand-alone.   
- [ ] In case the  system is online, what would be the requirements needed to access it. 

4\. System features 

- [ ] List down and explain each system requirement, focusing on system’s functional requirements. 4.1.Requirement 1 

4.2.Requirement 2 

4.3.… 

5\. Business rules 

- [ ] Identify who will interact with the system and possible dependencies to and from other offices  in the organization.

  6\. Suggested Appendices 6.1.Interview transcripts


  SUMMARIZED VER NG TRASNSCRIPT


**Interview 1**  
**Company Overview**

* A **family-owned local travel agency and tour operator** acting as an intermediary between guests and accredited service providers in Boracay.  
* Serves both **solo travelers, joiners, families, and private groups**, primarily targeting local Filipino tourists.  
* Consists of **around 6 members** split between managing online inquiries/bookings and executing field activities.  
* Operations rely on social media and manual coordination.


**Current Tools and Technology**

* Uses **Facebook, Facebook Messenger, TikTok Live (Boracay Live at 5 PM), and phone calls** for communication and marketing.  
* **Physical whiteboards, manual calendars, and notebooks** for tracking and scheduling.  
* **Cash, GCash, and bank transfers** for payments, recorded manually upon guest arrival.  
* Collects guest logs through **handwritten physical manifests and forms**.

**Current Process**

* Clients usually **message or call** through social media to request itineraries and check activity rates.  
* Availability is verified **manually** by walking over to provider counters or calling partner secretaries.  
* **No-down-payment policy** for tours and water sports; payments are collected **on-site upon arrival** before the activity starts except for hotels that require a **50% deposit**.  
* Bookings affected by **bad weather or Philippine Coast Guard (PCG) memos** are rescheduled or cancelled without refund disputes since no advance fees were collected.


**Main Problems**

* **Heavy reliance on manual coordination** — checking availability and updating physical boards is time-consuming and prone to error.  
* **No centralized booking system** — tracking inquiries and schedules manually creates bottlenecks during busy periods.  
* **Manual payment and record tracking** — leaves room for miscommunication regarding balances or last-minute changes.  
* **Weather and seasonal disruptions** — sudden Coast Guard suspensions require fast manual rescheduling across multiple groups.


**Desired Features for the New System**

* **Online client registration and inquiry form** to collect guest details cleanly before booking.  
* **Centralized appointment and tour scheduler** integrated with **Google Calendar** and **email reminders**.  
* **Flexible booking workflow** for solo travelers, joiners, and private groups with tiered pricing options.  
* **Automated notifications and digital guest manifests** to replace physical paper logs.

**Interview 2**  
**Team structure and roles.** Directly employs 3 staff members including 3 owners, with 2 members handling dual roles across online coordination and field execution. Marketing posts on TikTok Lives and Facebook are managed directly by the owner and his father.

**Partner providers and pricing.** Works with 6 accredited partners (3 water sports, 2 land activities, and 1 hotel), while remaining open to other providers when needed. Provider rates are dynamic depending on season, demand, and group size, and revenue is earned through either a price markup or percentage commission.

**Booking and tracking setup.** Relies on physical booking boards, list calendars, and Messenger group chats to track guest names, dates, headcount, activities, schedules, payment status, and which specific agent collected cash. Past chat logs serve as an informal backup for returning customer preferences and historical records.

**Operational and system-scoped challenges.** Several workflow gaps occur that a centralized system directly addresses the following beecause guest inquiries, schedule changes, and supplier updates are scattered across multiple chat threads and physical boards.

1. **Scattered guest and booking data:** Staff have to search through different chat threads to piece together names, schedules, special health requirements, and changes, often forcing them to re-ask clients for the same information.  
2. **Peak-season bottlenecks and slot conflicts:** Handling high volumes of simultaneous inquiries and last-minute slot availability manually increases the risk of missed follow-ups or double-booking last remaining slots.  
3. **Lack of access control and data privacy:** Sensitive financial logs, payment records, and private guest contact details are mixed into general chat threads instead of being restricted to authorized personnel.  
4. **Manual cash collection and remittance tracking:** Logging which specific staff member collected on-site cash and tracking remittances to the owner’s father relies on manual notes and chat messages, increasing accountability risks.  
5. **Difficulty retrieving historical records:** Looking up returning clients, past activity preferences, or previous transaction records requires manually scrolling through old messages or asking the handling staff.  
6. **Unstructured receipt and confirmation issuance:** Booking confirmations are only sent informally via chat, and formal receipts or booking documents are rarely generated unless explicitly requested.  
7. **Manual multi-provider coordination during disruptions:** Rearranging itineraries across multiple providers during Coast Guard suspensions or bad weather requires contacting suppliers and updating affected guests one by one.

   