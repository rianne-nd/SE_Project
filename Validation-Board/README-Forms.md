# Validation Forms — index

This folder holds one Apps Script file per live form. Paste a file's contents into
script.google.com, replace the email constant at the top, then Run and check View > Execution log.

## Live forms

| Form | File | Tests | Who answers |
|---|---|---|---|
| Reply time | `Form-1-Corrected-AppsScript.gs` | A5.1, guests waiting for manual replies | Past guests |
| Experiment B | `Experiment-B-Cancellation-Audit.gs` | B, mass cancellation coordination | Owner and coordinator |
| Experiment C | `Experiment-C-Storage-Audit.gs` | C, scattered booking details | Owner and staff |

## Retired files

| File | Status | Reason |
|---|---|---|
| `Validation-Forms-AppsScript.gs` | **Deleted** | Held three forms. One duplicated the reply-time form, one covered the abandoned Experiment A, and one is now `Experiment-B-Cancellation-Audit.gs` |

## Not needed

| Experiment | Status |
|---|---|
| Experiment A, customer details lost in threads | Dropped. Testing it required reading guest conversations, which was declined. |

## Before sending any form

1. Replace `CONTACT_EMAIL` at the top of the file with a real address.
2. Confirm the success criterion is written down before collecting answers.
   - Reply time: 3 of 5 guests report waiting over 24 hours
   - Experiment B: the last event affected more than 5 bookings, or coordination took over an hour
   - Experiment C: 3 or more storage locations, and updates confirmed as sometimes missed
3. Turn off automatic email collection in Google Forms if you want anonymous responses.
