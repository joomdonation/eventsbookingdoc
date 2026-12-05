---
title: 'Mass Mail'
media_order: mass_mail_frontend.png
taxonomy:
    category: [docs]
---

Use this feature to email all registrants for an event from the frontend of your site.

## Permission Configuration
Grant the **Front-end Registrants Management** permission to the relevant user groups as described in [Manage Registrants](/frontend-management/manage-registrants#permission-configuration).

## Create Menu Item
Create an Events Booking menu item of type **Mass Mail**. Users with the **Front-end Registrants Management** permission can open it; guests are asked to log in first.

![Mass Mail Frontend](mass_mail_frontend.png)

## Send an Email

1. Select the **Event**.
2. Choose which registrants receive the email using **Registrants Status**, **Send Email To Group Billing Records**, and **Send Email To Group Members Records**. When check-in is enabled, you can also use **Only Send To Checked-in Registrants**.
3. Enter the **Email Subject** and **Email Message**. You can use the tags listed next to the message. Optionally, add an **Attachment**, a **Reply To Email**, or a **BCC Email**.
4. Click **Send Mails**.

The event list contains published events only:

- If **Only Show Registrants Of Events Owner** is **Yes**, users only see events which they created.
- If **Hide Past Events From Events Dropdown** is **Yes** in Configuration, past events are not listed.

To email only some registrants, select them on the [Manage Registrants](/frontend-management/manage-registrants) page and click **Mass Mail** in the toolbar. For more details about mass mail, see [Mass Mail Registrants](/registrants-management/mass-mail-registrants).
