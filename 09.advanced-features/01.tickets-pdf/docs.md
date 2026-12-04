---
title: 'Tickets PDF'
media_order: 'ticket-settings.png,event-ticket-settings.png'
---

PDF tickets give registrants a document to print or show at the event. Include a QR code if staff will use [QR-code check-in](/advanced-features/check-in-registrants). A PDF ticket is separate from an invoice or certificate.

## Enable Tickets PDF feature

1. Go to **Events Booking -> Configuration -> Tickets Settings**.
2. Set **Activate Tickets PDF** to **Yes**.
3. Choose **Page Format** and **Page Orientation**, and design **Default Ticket Layout**. Add a background image if needed.
4. Review **Ticket Number Length** and **Send Tickets Via Email**, then save.

Keep the bundled **Events Booking - System (DO NOT UNPUBLISH)** plugin enabled. It assigns ticket codes and numbers during the registration payment/approval workflow.

![Ticket configuration](ticket-settings.png)

Start with the event title, attendee name, date, ticket number, and the QR code required by your scanner. Use a PDF font that supports your language under **Configuration -> PDF Settings**.

## Enable Tickets PDF for each event

Edit the event and open **Tickets Settings**. Set **Activate Tickets PDF** to **Yes** for events that need tickets.

| Setting | Purpose |
| --- | --- |
| **Ticket Start Number** | Starting number for tickets issued for this event. Existing assigned numbers are not renumbered by changing it. |
| **Ticket Prefix** | Text before the number, such as `TK`. Together with **Ticket Number Length**, this can produce `TK00001`. |
| **Ticket Background Image** | An event-specific background. Leave it empty to use the configured default image. |
| **Ticket Layout** | An event-specific design. Leave it empty to use the default ticket layout. |

Check the background size and position if your design uses a preprinted-style image. Global paper size and orientation still apply.

![Event ticket settings](event-ticket-settings.png)

## Supported tags

Ticket layouts use event and registration information. For a member ticket, attendee values come from that member's record; use billing-prefixed tags when the booking contact's information is needed instead.

### Event Information tags

Use tags such as **[EVENT_TITLE]**, **[EVENT_DATE]**, **[EVENT_END_DATE]**, **[EVENT_DATE_DATE]**, **[EVENT_DATE_TIME]**, **[LOCATION_NAME]**, **[SHORT_DESCRIPTION]**, and **[DESCRIPTION]**. See [Common Tags](/email-tags/common-tags) for descriptions of event information.

### Registration information

Useful tags include **[ID]**, **[FIRST_NAME]**, **[LAST_NAME]**, **[NAME]**, **[NUMBER_REGISTRANTS]**, **[REGISTER_DATE]**, and **[REGISTRATION_STATUS]**. Available registration custom fields use the field **Name** in uppercase inside brackets; for example, `registration_type` uses **[REGISTRATION_TYPE]**.

Registration amount tags such as **[TOTAL_AMOUNT]**, **[DISCOUNT_AMOUNT]**, **[TAX_AMOUNT]**, **[AMOUNT]**, **[DEPOSIT_AMOUNT]**, and **[DUE_AMOUNT]** refer to the record used for that ticket. A member ticket is not a substitute for the booking's invoice. To show the billing contact's first name, for example, use **[BILLING_FIRST_NAME]**.

### Tickets information

| Tag | Content |
| --- | --- |
| **[TICKET_NUMBER]** | Ticket prefix and formatted number. |
| **[REGISTER_DATE]** or **[REGISTRATION_DATE]** | Formatted registration date. |
| **[TICKET_QRCODE]** | QR code containing the unique ticket value for the built-in or handheld scanner. |
| **[QRCODE]** | QR code containing a browser check-in link. |

Use the QR-code tag appropriate to your [check-in method](/advanced-features/check-in-registrants#choose-the-correct-qr-code-tag). Check actual member and billing values in a generated PDF before accepting bookings.

## How Tickets PDF is generated

Ticket assignment is part of the successful payment or approval workflow, rather than a guarantee that every submitted registration immediately receives a ticket. For an offline registration left Pending, confirm payment and approve the registration before expecting the normal ticket-delivery flow. Free events can use Paid status without a monetary payment.

The ticket content depends on the records collected:

| Booking | Ticket result |
| --- | --- |
| Individual registration | One ticket for that registrant. |
| Group registration with member records | A ticket for each member; the billing contact can download the group's tickets together. |
| Group registration without member records | One ticket based on the group billing details, rather than a separately named ticket for each place. |
| Shopping cart | Tickets are prepared for each event with tickets enabled. With **Collect Members Information In Shopping Cart** enabled, stored attendee records provide member tickets for that event. Without attendee records, the event booking uses its shared registration details. |

If you need individually named tickets, collect the attendee details before registration. Entering a quantity alone does not supply separate attendee names.

## Deliver PDF tickets to registrants

- Set **Send Tickets Via Email** to **Yes** to attach tickets to the relevant registration email. Ensure the registration email itself is enabled and test the payment/approval path you use.
- Insert **[DOWNLOAD_TICKET_LINK]** in an applicable registration or [reminder email](/basic-setup/auto-reminder) to offer a download link.
- Account holders can use a [Registration History](/frontend-items/registration-history) menu item to download their tickets when available.
- Administrators can [export tickets](/registrants-management/export-tickets) from Registrants Management.

Registrant self-download requires the registration not to be Pending and the full-payment status to be complete. If you use deposits, check the ticket/download behavior after the initial payment and after the remaining balance is paid; a Paid registration status alone does not mean its full balance has been paid.

## Check the result

Complete an individual registration, then a group or cart test if those workflows are enabled. Check the email attachment or link, names, ticket numbers, QR-code readability, paper size, background, and any non-English text. Scan a test ticket using the staff account and device intended for check-in. Repeat after offline approval or remaining payment where applicable.
