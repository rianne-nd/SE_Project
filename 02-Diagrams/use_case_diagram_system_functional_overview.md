# Use-Case Diagram — System Functional Overview

> **Scope:** Role-based system interactions across **Owner**, **Customer**, and **Staff** actors for the centralized booking and service management platform.

**Status:** **Finalized.** Transcribed directly from `figure-6.jpg` for inclusion in the SRS and SDD documentation.

> **Repository note, November 18, 2026.** The transcription source image is held as `../03-SRS/BA-Working/figures/figure-6.png`. This file is the authoritative transcription of the submitted use case diagram.

---

## System Overview & Actor Matrix

### High-Level Use-Case Connections

| Use Case Module | Diagram Color | Owner *(Green)* | Customer *(Brown)* | Staff *(Purple)* |
|---|---|---|---|---|
| **1. Authenticate Access** | Yellow / Amber | Yes *(2 actions)* | Yes *(3 actions)* | Yes *(2 actions)* |
| **2. Manage Services** | Blue | Yes *(4 actions)* | Yes *(1 action)* | Yes *(4 actions)* |
| **3. Manage Booking** | Blue | Yes *(7 actions)* | Yes *(7 actions)* | Yes *(7 actions)* |
| **4. Manage Inquiries** | Blue | Yes *(3 actions)* | Yes *(1 action)* | Yes *(3 actions)* |
| **5. Manage Account** | Blue | Yes *(6 actions)* | Yes *(3 actions)* | Yes *(2 actions)* |
| **6. Manage Logs** | Blue | Yes *(2 actions)* | No | No |
| **Total Sub-Use Cases** | — | **24** | **15** | **18** |

---

## Detailed Breakdown by Actor

### 1. Owner *(Left Actor — Green)*

Connected to all **6 high-level use cases** (`Authenticate Access`, `Manage Services`, `Manage Booking`, `Manage Inquiries`, `Manage Account`, and `Manage Logs`):

* **Authenticate Access**
  1. Log in to Account
  2. Forgot Password
* **Manage Services**
  1. View Services
  2. Add Service
  3. Update Service
  4. Remove Service
* **Manage Booking**
  1. View Booking Requests
  2. Approve Booking Request
  3. Reject Booking Request
  4. View Bookings
  5. Create Booking
  6. Update Booking
  7. Cancel Booking
* **Manage Inquiries**
  1. View Inquiries
  2. Respond to Inquiry
  3. Delete Inquiry
* **Manage Account**
  1. View Personal Account
  2. Update Account Details
  3. View User Accounts
  4. Register Staff Account
  5. Update Staff Details
  6. Delete Staff Account
* **Manage Logs**
  1. View Staff Logs
  2. Download Staff Logs

---

### 2. Customer *(Top-Right Actor — Brown)*

Connected to **5 high-level use cases** (`Authenticate Access`, `Manage Services`, `Manage Booking`, `Manage Inquiries`, and `Manage Account`):

* **Authenticate Access**
  1. Register Account
  2. Log in to Account
  3. Forgot Password
* **Manage Services**
  1. View Services
* **Manage Booking**
  1. Create Booking Request
  2. View Booking Request
  3. Update Booking Request
  4. Cancel Booking Request
  5. View Booking
  6. Update Booking
  7. Cancel Booking
* **Manage Inquiries**
  1. Create Inquiry
* **Manage Account**
  1. View Personal Account
  2. Update Account Details
  3. Delete Account

---

### 3. Staff *(Bottom-Right Actor — Purple)*

Connected to **5 high-level use cases** (`Authenticate Access`, `Manage Services`, `Manage Booking`, `Manage Inquiries`, and `Manage Account`):

* **Authenticate Access**
  1. Log in to Account
  2. Forgot Password
* **Manage Services**
  1. View Services
  2. Add Service
  3. Update Service
  4. Remove Service
* **Manage Booking**
  1. View Booking Requests
  2. Approve Booking Request
  3. Reject Booking Request
  4. View Bookings
  5. Create Booking
  6. Update Booking
  7. Cancel Booking
* **Manage Inquiries**
  1. View Inquiries
  2. Respond to Inquiry
  3. Delete Inquiry
* **Manage Account**
  1. View Personal Account
  2. Update Account Details

---

## Cross-Actor Functional Comparison (SRS / RBAC Reference)

| Module | Sub-Use Case | Owner | Customer | Staff |
|---|---|---|---|---|
| **Authenticate Access** | Register Account | — | Yes | — |
| | Log in to Account | Yes | Yes | Yes |
| | Forgot Password | Yes | Yes | Yes |
| **Manage Services** | View Services | Yes | Yes | Yes |
| | Add Service | Yes | — | Yes |
| | Update Service | Yes | — | Yes |
| | Remove Service | Yes | — | Yes |
| **Manage Booking** | Create Booking Request | — | Yes | — |
| | View Booking Request / Requests | Yes | Yes | Yes |
| | Update Booking Request | — | Yes | — |
| | Cancel Booking Request | — | Yes | — |
| | Approve Booking Request | Yes | — | Yes |
| | Reject Booking Request | Yes | — | Yes |
| | View Booking / Bookings | Yes | Yes | Yes |
| | Create Booking | Yes | — | Yes |
| | Update Booking | Yes | Yes | Yes |
| | Cancel Booking | Yes | Yes | Yes |
| **Manage Inquiries** | Create Inquiry | — | Yes | — |
| | View Inquiries | Yes | — | Yes |
| | Respond to Inquiry | Yes | — | Yes |
| | Delete Inquiry | Yes | — | Yes |
| **Manage Account** | View Personal Account | Yes | Yes | Yes |
| | Update Account Details | Yes | Yes | Yes |
| | Delete Account | — | Yes | — |
| | View User Accounts | Yes | — | — |
| | Register Staff Account | Yes | — | — |
| | Update Staff Details | Yes | — | — |
| | Delete Staff Account | Yes | — | — |
| **Manage Logs** | View Staff Logs | Yes | — | — |
| | Download Staff Logs | Yes | — | — |

---

## Traceability to `ValidationBoard.md` & `FishboneDiagram.md`

| Use Case Module | Addressed Validation Board Solutions | Addressed Fishbone Root Causes |
|---|---|---|
| **Authenticate Access** | Role separation for Owner, Staff, and Customer access; self-service Customer registration (`S6.2`) | Replaces informal personal messaging apps with authenticated system accounts (**Machines**) |
| **Manage Services** | Online Service Catalog (`S6.1`), live slot availability badges (`S12.1`), full-capacity toggle (`S12.3`), activity filters (`S6.4`) | Eliminates scattered social media service posts and photo-based schedule checks (**Methods**, **Man**) |
| **Manage Booking** | Searchable Cloud Ledger (`S2.1`, `S3.1`), booking request/approval workflow (`S5.2`, `S8.1`, `S10.3`), update highlights (`S4.1`), batch/cancellation handling (`S7.1`, `S9.1`–`S9.3`, `S13.1`–`S13.3`) | Centralizes physical boards, calendars, and chat updates into a single synchronized record (**Machines**, **Methods**, **Measurements**) |
| **Manage Inquiries** | Structured inquiry submission (`S5.2`) and centralized staff inquiry view/response (`S1.1`, `S8.2`) | Prevents customer inquiries from getting buried in personal chats or lost during handoffs (**Man**, **Methods**) |
| **Manage Account** | Owner control over staff onboarding/lifecycle (`Register/Update/Delete Staff Account`) and customer profile retention (`S11.1`) | Addresses informal staff work distribution and repeated customer detail requests (**Methods**, **Man**) |
| **Manage Logs** | Owner audit visibility into staff actions (`View/Download Staff Logs`) | Resolves accountability gaps and unrecorded operational changes (**Man**, **Measurements**) |