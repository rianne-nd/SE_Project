# Figure R-3 | Use case diagram

**Figure:** R-3
**Source of truth:** `../Blueprint-SRS-Diagrams.md`, section 3
**Actors:** Customer, Admin
**Main functions:** Login, Manage Services, Manage Booking, Manage Inquiries, Manage Payments

This is the structural sketch, meaning who associates with which function. The `.drawio` and `.svg` were built from the same structure, with proper UML actor shapes and ellipses added.

**Caveat worth knowing.** Unlike the ten R-5 canvases, R-3 was not parsed from this Mermaid. It is laid out explicitly in `../tools/build_r3.py`, because a use case diagram is two columns of shapes rather than a flow. So this block is a description, not the literal input. Compare the associations, not the positions.

```mermaid
flowchart LR
    C([Customer]) --- UC1([Login])
    C --- UC2([Manage Services])
    C --- UC3([Manage Booking])
    C --- UC4([Manage Inquiries])
    C --- UC5([Manage Payments])

    A([Admin]) --- UC1
    A --- UC2
    A --- UC3
    A --- UC4
    A --- UC5
```
