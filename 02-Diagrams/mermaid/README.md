# Mermaid source for every generated diagram

Each file holds the exact Mermaid the generator read, **plus a table of every connector**. Compare that table to the drawing.

| Canvas | Title | Connectors | Mermaid | draw.io |
|---|---|---|---|---|
| R-5.1 | Login | 25 | [R-5.1-Login.md](R-5.1-Login.md) | `R-5.1-Login.drawio` |
| R-5.2a | Manage Services | Customer Side | 18 | [R-5.2a-ManageServicesCustomerSide.md](R-5.2a-ManageServicesCustomerSide.md) | `R-5.2a-ManageServicesCustomerSide.drawio` |
| R-5.2b | Manage Services | Admin Side | 31 | [R-5.2b-ManageServicesAdminSide.md](R-5.2b-ManageServicesAdminSide.md) | `R-5.2b-ManageServicesAdminSide.drawio` |
| R-5.3a | Manage Booking | Customer Side | 28 | [R-5.3a-ManageBookingCustomerSide.md](R-5.3a-ManageBookingCustomerSide.md) | `R-5.3a-ManageBookingCustomerSide.drawio` |
| R-5.3b | Manage Booking | Admin Side | 23 | [R-5.3b-ManageBookingAdminSide.md](R-5.3b-ManageBookingAdminSide.md) | `R-5.3b-ManageBookingAdminSide.drawio` |
| R-5.3c | Manage Booking | Batch and Advisory | 26 | [R-5.3c-ManageBookingBatchAndAdvisory.md](R-5.3c-ManageBookingBatchAndAdvisory.md) | `R-5.3c-ManageBookingBatchAndAdvisory.drawio` |
| R-5.4a | Manage Inquiries | Customer Side | 20 | [R-5.4a-ManageInquiriesCustomerSide.md](R-5.4a-ManageInquiriesCustomerSide.md) | `R-5.4a-ManageInquiriesCustomerSide.drawio` |
| R-5.4b | Manage Inquiries | Admin Side | 14 | [R-5.4b-ManageInquiriesAdminSide.md](R-5.4b-ManageInquiriesAdminSide.md) | `R-5.4b-ManageInquiriesAdminSide.drawio` |
| R-5.5a | Manage Payments | Customer Side | 13 | [R-5.5a-ManagePaymentsCustomerSide.md](R-5.5a-ManagePaymentsCustomerSide.md) | `R-5.5a-ManagePaymentsCustomerSide.drawio` |
| R-5.5b | Manage Payments | Admin Side | 11 | [R-5.5b-ManagePaymentsAdminSide.md](R-5.5b-ManagePaymentsAdminSide.md) | `R-5.5b-ManagePaymentsAdminSide.drawio` |

**R-3 is different.** A use case diagram is two columns of shapes, not a flow, so it is laid out in `../tools/build_r3.py`. Its Mermaid describes the associations only.

**Verified integrity.** 209 arrows in the source, 209 connectors in the output. Nothing dropped, nothing invented.
