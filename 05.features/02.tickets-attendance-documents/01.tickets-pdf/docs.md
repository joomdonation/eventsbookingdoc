---
title: 'Tickets PDF'
media_order: 'ticket-settings.png,event-ticket-settings.png'
routes:
    default: "/features/tickets-attendance-documents/tickets-pdf"
    aliases:
        - "/advanced-features/tickets-pdf"
taxonomy:
    category: [docs]
---

PDF tickets give registrants a document to print or show at the event, for example a ticket with their name, the event date, a ticket number, and a QR code for [check-in](/features/tickets-attendance-documents/check-in-registrants). A PDF ticket is separate from an invoice or a certificate.

## Enable Tickets PDF feature

PDF tickets are disabled by default.

1. Go to **Events Booking -> Configuration** and open the **Tickets Settings** tab.
2. Set **Activate Tickets PDF** to **Yes**.
3. Design the **Default Ticket Layout** and review the other settings below.
4. Click **Save**.

| Setting | Purpose |
| --- | --- |
| **Send Tickets Via Email** | Attach tickets to registration emails. The default is **Yes**. |
| **Ticket Number Length** | Number of digits in a ticket number, padded with zeros. The default is **5**. |
| **Page Orientation** and **Page Format** | Paper settings used for ticket PDFs. |
| **Default Ticket Background Image** | Background image used when an event does not have its own. |
| **Default Background Position** and **Default Background Size** | Left and top position, and width and height in millimeters, of the background image. The default size is 210 x 297 mm, which matches A4 portrait. |
| **Default Ticket Layout** | Ticket design used when an event does not have its own. |

Keep the **Events Booking - System (DO NOT UNPUBLISH)** plugin enabled. It assigns ticket codes and ticket numbers. If your tickets contain non-English text, choose a suitable font on the **PDF Settings** tab.

![Ticket configuration](ticket-settings.png)

## Enable Tickets PDF for each event

Edit the event and open the **Tickets Settings** tab. This tab appears after you activate the feature in Configuration. Set **Activate Tickets PDF** to **Yes** for each event that needs tickets. New events take the global value as their initial value; check events which existed before you enabled the feature.

| Setting | Purpose |
| --- | --- |
| **Ticket Start Number** | Lowest number to use for the event's tickets. The default is **1**. Changing it does not renumber tickets already issued. |
| **Ticket Prefix** | Text before the number. The default is **TK**, which together with a number length of 5 produces numbers such as `TK00001`. |
| **Ticket Background Image** | Background image for this event. Leave it empty to use the default image. |
| **Background Position** and **Background Size** | Position and size of the background for this event. A value of **0** uses the value from Configuration. |
| **Ticket Layout** | Ticket design for this event. Leave it empty to use the default layout. |

Paper size and orientation always come from Configuration.

![Event ticket settings](event-ticket-settings.png)

## Supported tags

Use tags in a ticket layout to insert event and registration information.

### Event Information tags

For example, **[EVENT_TITLE]**, **[EVENT_DATE]**, **[EVENT_DATE_DATE]**, **[EVENT_DATE_TIME]**, **[EVENT_END_DATE]**, **[LOCATION_NAME]**, **[LOCATION_NAME_ADDRESS]**, **[SHORT_DESCRIPTION]**, and **[DESCRIPTION]**. See [Common Tags](/email-tags/common-tags) for more.

### Registration information

For example, **[ID]**, **[NAME]**, **[FIRST_NAME]**, **[LAST_NAME]**, **[NUMBER_REGISTRANTS]**, **[GROUP_MEMBERS_NAMES]**, **[REGISTRATION_STATUS]**, **[COUPON_CODE]**, **[TICKET_TYPES]** (with the [Ticket Types](/features/registration-options/ticket-types) plugin), and amount tags such as **[TOTAL_AMOUNT]** and **[AMOUNT]**.

For a registration custom field, use its **Name** in uppercase inside brackets. For example, a field named `registration_type` uses **[REGISTRATION_TYPE]**.

On a group member's ticket, these tags use the member's record. Add the **BILLING_** prefix to use information from the group's billing record instead, for example **[BILLING_FIRST_NAME]** or **[BILLING_ORGANIZATION]**.

### Tickets information

| Tag | Content |
| --- | --- |
| **[TICKET_NUMBER]** | The ticket prefix and number. |
| **[REGISTER_DATE]** or **[REGISTRATION_DATE]** | The registration date. |
| **[TICKET_QRCODE]** | QR code containing the registration's unique code, for the [built-in or handheld scanner](/features/tickets-attendance-documents/check-in-registrants). |
| **[QRCODE]** | QR code containing a check-in link which staff open in a browser. |
| **[TICKET_NUMBER_QRCODE]** | QR code containing the ticket number. The check-in scanners do not accept it. |

## How Tickets PDF is generated

Ticket numbers are issued when a registration is successfully paid or completed, for events with tickets enabled. For an offline payment which is still **Pending**, confirm the payment and change the registration to **Paid** first.

| Booking | Result |
| --- | --- |
| Individual registration | One ticket. |
| Group registration where member information is collected | One ticket for each member, with its own ticket number. |
| Group registration without member information | One ticket based on the group's billing details. It does not receive its own sequential ticket number. |
| Shopping cart | Tickets for each event in the cart which has tickets enabled. |

If every attendee needs a separate numbered ticket, collect member information, or use the [Auto Group Members Generator](/features/registration-options/auto-group-members) plugin.

### Registrations made before tickets were enabled

Enabling the feature does not issue tickets for existing registrations. To issue numbers for the **Paid** registrations of one event which do not have them yet:

1. Make sure tickets are enabled for the event.
2. Log in to the administrator area.
3. Open the URL below, replacing `https://domain.com/administrator` with your administrator URL and `100` with the event ID.

`https://domain.com/administrator/index.php?option=com_eventbooking&task=tool.generate_ticket_number_for_registrants&event_id=100`

This does not email the tickets. Check the registrations afterward.

## Deliver PDF tickets to registrants

- **Email attachments:** with **Send Tickets Via Email** set to **Yes**, tickets are attached to registration emails, including the registration approved email. If you use deposits, a registration confirmation sent before the balance is paid normally has no ticket attached.
- **Download link:** insert **[DOWNLOAD_TICKET_LINK]** in a registration email or [reminder email](/emails-messages/email-reminders). Anyone who has the link can download the tickets without logging in. The registration must not be **Pending**, and its balance must be paid in full.
- **Registration History:** account holders can download tickets from a [Registration History](/frontend-items/registration-history) menu item once the registration is **Paid** with full payment.
- **Administrator:** use [Export Tickets](/registrants-management/export-tickets) in Registrants Management.

## Check the result

Complete a test registration, and a group or cart registration if you offer them. Check the email attachment or download link, names, ticket numbers, paper size, background, and fonts. Scan a test ticket with the device you plan to use at the event.
