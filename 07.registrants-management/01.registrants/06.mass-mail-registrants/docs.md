---
title: 'Mass Mail Registrants'
media_order: mass-mail-registrants-of-one-event.png
routes:
    default: "/registrants-management/mass-mail-registrants"
taxonomy:
    category: [docs]
---

To email the registrants of an event, go to **Components -> Events Booking -> Mass Mail**.

| Setting | Description |
| --- | --- |
| **Event** | The event whose registrants receive the email. |
| **Registrants Status** | Only registrants with this status receive the email. The default, **Paid And Offline Payment Registrants**, covers paid registrations plus pending ones which use offline payment. |
| **Send Email To Group Billing Records** | Whether to email the billing contact of group registrations. |
| **Send Email To Group Members Records** | Whether to email each group member. |
| **Only Send To Checked-in Registrants** | Available when check-in is enabled. |
| **Attachment**, **Second Attachment**, **Third Attachment** | Up to three files. Only the file types allowed in **Attachment File Types** (Configuration) can be used. |
| **Reply To Email** | A custom reply-to address. |
| **Bcc Email** | Addresses which receive a copy of each email. Separate multiple addresses with commas. |
| **Email Subject** | The subject of the email. |
| **Mail Message Template** | Available when you have published mass mail templates (**Setup -> Mass Mail Templates**). |
| **Email Message** | The body of the email. You can use the tags listed next to the field, such as **[FIRST_NAME]**, **[LAST_NAME]**, **[EVENT_TITLE]**, and **[EVENT_DATE]**. |

Complete the form and click **Send Mails** in the toolbar.

![mass-mail-registrants-of-one-event](mass-mail-registrants-of-one-event.png "mass-mail-registrants-of-one-event")

## Good to Know

- Records without a valid email address are skipped.
- Set **Prevent Duplicate Mass Mail** to **Yes** in Configuration so that each email address receives the message only once, even if it has several registrations.
- If your site sends ICS files and the event has not started yet, the event ICS file is attached.
- To email a hand-picked list of registrants, possibly from several events, use [Mass Mail Selected Registrants](/registrants-management/mass-mail-selected-registrants).
