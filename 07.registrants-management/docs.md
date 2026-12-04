---
title: 'Manage Registrants'
taxonomy:
    category:
        - docs
media_order: 'registrants-management.png,registrants-management-settings.png,show_hide_columns.png'
---

Use the Registrants Management screen in the administrator area to manage registrations and payments, contact registrants, and export lists and documents. Open it in either of these ways.

1. Go to **Components -> Events Booking -> Registrants**.
2. From any Events Booking page, open **Registrants -> Registrants** in the menu.

![Registrants Management](registrants-management.png)

## Toolbar

- **New**, **Edit**, **Delete**, **Publish**, and **Unpublish** manage individual registration records. See [Add Edit Registrants](/registrants-management/add-edit-registrants).
- **Actions** contains operations on the selected records: cancel registrations, check in and check out, certificates, mass mail, resend email, and request payment.
- **Export** creates Excel and PDF lists, invoices, and tickets.

When badges are enabled and a specific event is selected in the event filter, **Export** also offers **Export Badges**. This opens a printable badge page; see [Name Badge](/advanced-features/name-badge).

Which buttons you see depends on your permissions and on the features you have enabled. For example, the check-in buttons only appear when **Activate Checkin Registrants** is set to **Yes**.

## Search and Filter

- **Search** looks in first name, last name, organization, email, transaction ID, invoice number, ticket number and ticket code, plus any custom field marked as searchable.
- Choose **Registration Date**, **Payment Date**, or **Event Date** in the date filter, then enter a **From** and/or **To** date.
- Filter by category, event, registration status, or check-in status.
- If the selected event uses ticket types, you can also filter by ticket type.

## Registration Status

| Status | Meaning |
| --- | --- |
| Pending | The registration is waiting for payment or approval, for example an offline payment. |
| Paid | The registration is confirmed. A free registration can also have this status; it does not always mean money was received. |
| Cancelled | The registration has been cancelled. |
| Waiting List | The registrant joined the waiting list of a full event. |
| Waiting List Cancelled | A waiting list entry that has been cancelled. |

A refunded registration also shows a **Refunded** label. See [Refund Registration](/registrants-management/refund-registration).

## Screen Settings

Most settings below are under **Events Booking -> Configuration**, on the **Themes** tab, in the **Registrants Management** section.

### Show/Hide Group Billing and Group Member Records
For a group registration, Events Booking stores a group billing record for the person making the booking. When member information is collected, it also stores a separate record for each attendee. Cart bookings with attendee collection enabled also have member records. Choose which records appear in the list:

- **Include Group Billing Records In Registrants Management** (default **Yes**).
- **Include Group Members Records In Registrants Management** (default **No**).

If you set **Allow Filter Registrants By Type** to **Yes**, you can also switch between all records, only billing records, and only member records directly on the screen.

### Show Incomplete Payment Records
Pending records of registrants who chose an online payment method but did not complete the payment are hidden by default. Set **Show Incomplete Payment Records** to **Yes** to list them.

### Show/Hide Columns
You can show or hide columns such as Last Name, Email, Number of Registrants, Registration Date, Amount, Payment Method, Registration Status, Transaction ID, and ID.

![show_hide_columns](show_hide_columns.png "show_hide_columns")

Other columns, such as Checked In, Invoice Number, or Ticket Number, appear when the related feature is enabled. Invoice and ticket numbers in the list are links which download the document.

### Display More Custom Fields
First Name, Last Name, and Email are displayed by default. To show another field, go to **Events Booking -> Setup -> Custom Fields**, edit the field, and set **Show On Registrants Management** to **Yes**.

### Filter Registrants By Custom Fields
To filter registrants by the options they selected in a Radio, List, or Checkboxes field, edit the field and set **Filterable** to **Yes**.

### Change Default Ordering
The latest records appear first (ordered by ID, descending). To change this, adjust **Order By** and **Order Direction** in the **Registrants Management** section.

![registrants-management-settings](registrants-management-settings.png "registrants-management-settings")

## In This Chapter

- [Add Edit Registrants](/registrants-management/add-edit-registrants) — Add, update, publish, or delete registration records.
- [Export Registrants](/registrants-management/export-registrants) — Export registrants to an Excel or CSV file.
- [Refund Registration](/registrants-management/refund-registration) — Refund an online payment.
- [Request Payment](/registrants-management/request-payment) — Email a payment link to a registrant.
- [Import Registrants](/registrants-management/import-registrants) — Add or update registrations from a file.
- [Mass Mail Registrants](/registrants-management/mass-mail-registrants) — Email all registrants of an event.
- [Mass Mail Selected Registrants](/registrants-management/mass-mail-selected-registrants) — Email only the registrants you select.
- [Cancel Registrations](/registrants-management/cancel-registrations) — Cancel one or more registrations.
- [Check-in/ Checkout Registrants](/registrants-management/checkin-checkout-registrants) — Record attendance.
- [Send Certificates](/registrants-management/send-certificates) — Email certificates to registrants.
- [Download Certificates](/registrants-management/download-certificates) — Download certificates as a PDF.
- [Resend Emails](/registrants-management/resend-emails) — Resend a registration confirmation email.
- [Export Registrants PDF](/registrants-management/export-registrants-pdf) — Create a PDF list of registrants.
- [Export Tickets](/registrants-management/export-tickets) — Download tickets as a PDF.
- [Export Invoices](/registrants-management/export-invoices) — Download invoices as a PDF.
