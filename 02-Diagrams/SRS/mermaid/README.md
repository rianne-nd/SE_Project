# Mermaid source for every generated diagram

Each file holds the exact Mermaid the generator read, **plus a table of every connector**. Compare that table to the drawing.

| Canvas | Mermaid file | draw.io source |
|---|---|---|
| R-3 | [R-3-UseCaseDiagram.md](R-3-UseCaseDiagram.md) | `../drawio/R-3-UseCaseDiagram.drawio` |
| R-5.1a | [R-5.1a-AuthenticateAccessCustomerLogin.md](R-5.1a-AuthenticateAccessCustomerLogin.md) | group drawn, PNG in `../svg/` |
| R-5.1b | [R-5.1b-AuthenticateAccessOwnerAndStaffLog.md](R-5.1b-AuthenticateAccessOwnerAndStaffLog.md) | group drawn, PNG in `../svg/` |
| R-5.2a | [R-5.2a-ManageServicesCustomerSide.md](R-5.2a-ManageServicesCustomerSide.md) | `../drawio/R-5.2a-ManageServicesCustomerSide.drawio` |
| R-5.2b | [R-5.2b-ManageServicesOwnerAndStaffSide.md](R-5.2b-ManageServicesOwnerAndStaffSide.md) | `../drawio/R-5.2b-ManageServicesOwnerAndStaffSide.drawio` |
| R-5.3a | [R-5.3a-ManageBookingCustomerSide.md](R-5.3a-ManageBookingCustomerSide.md) | `../drawio/R-5.3a-ManageBookingCustomerSide.drawio` |
| R-5.3b | [R-5.3b-ManageBookingOwnerAndStaffSide.md](R-5.3b-ManageBookingOwnerAndStaffSide.md) | `../drawio/R-5.3b-ManageBookingOwnerAndStaffSide.drawio` |
| R-5.3c | [R-5.3c-ManageBookingBatchChangeAndAdvisor.md](R-5.3c-ManageBookingBatchChangeAndAdvisor.md) | `../drawio/R-5.3c-ManageBookingBatchChangeAndAdvisor.drawio` |
| R-5.4a | [R-5.4a-ManageInquiriesCustomerSide.md](R-5.4a-ManageInquiriesCustomerSide.md) | `../drawio/R-5.4a-ManageInquiriesCustomerSide.drawio` |
| R-5.4b | [R-5.4b-ManageInquiriesOwnerAndStaffSide.md](R-5.4b-ManageInquiriesOwnerAndStaffSide.md) | `../drawio/R-5.4b-ManageInquiriesOwnerAndStaffSide.drawio` |
| R-5.5a | [R-5.5a-ManageAccountCustomerSide.md](R-5.5a-ManageAccountCustomerSide.md) | `../drawio/R-5.5a-ManageAccountCustomerSide.drawio` |
| R-5.5b | [R-5.5b-ManageAccountOwnerAndStaffSide.md](R-5.5b-ManageAccountOwnerAndStaffSide.md) | `../drawio/R-5.5b-ManageAccountOwnerAndStaffSide.drawio` |
| R-5.6 | [R-5.6-ManageLogsOwner.md](R-5.6-ManageLogsOwner.md) | `../drawio/R-5.6-ManageLogsOwner.drawio` |

Raw `.mmd` for every canvas is in `mmd/`, for pasting into mermaid.live.

**R-3 is different.** A use case diagram is two columns of shapes, not a flow, so it is laid out in `../../tools/build_r3.py`. Its Mermaid describes the associations only.

Table refreshed November 18, 2026, when the diagram set was split into the SRS and SDD folders. The connector count for each canvas sits inside its own file.
