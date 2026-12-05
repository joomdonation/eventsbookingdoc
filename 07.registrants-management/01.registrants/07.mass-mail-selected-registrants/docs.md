---
title: 'Mass Mail Selected Registrants'
media_order: 'mass-mail-button.png,mass-mail-selected-registrant.png'
routes:
    default: "/registrants-management/mass-mail-selected-registrants"
taxonomy:
    category: [docs]
---

To email only certain registrants, follow these steps on the Registrants Management screen.

1. Select the checkboxes next to the registrants.
2. Click **Actions -> Mass Mail** in the toolbar. A popup opens.
3. Enter the **Email Subject** and **Email Message** (both are required). Optionally set **Reply To Email**, **Bcc Email**, up to three attachments, or choose a **Mail Message Template**.
4. Click **Process** to send the email.

You can use tags in the subject and message, written in uppercase, for example **[FIRST_NAME]**, **[LAST_NAME]**, **[ORGANIZATION]**, **[EVENT_TITLE]**, **[EVENT_DATE]**, **[EVENT_END_DATE]**, **[SHORT_DESCRIPTION]**, **[DESCRIPTION]**, **[REGISTRATION_DETAIL]**, and **[DOWNLOAD_CERTIFICATE_LINK]**.

Records without a valid email address are skipped.

**Mass Mail button**
![mass-mail-button](mass-mail-button.png "mass-mail-button")

**Mass Mail form**
![mass-mail-selected-registrant](mass-mail-selected-registrant.png "mass-mail-selected-registrant")

## Batch SMS
If the Events Booking SMS system plugin is enabled, the **Actions** menu also contains **Batch SMS**. Select the registrants, click it, enter the message, and click **Process**. Registrants without a phone number are skipped.
