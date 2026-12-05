---
title: Certificates
media_order: 'certiicate-settings.png,event-certificate-settings.png'
routes:
    default: "/features/tickets-attendance-documents/certificates"
    aliases:
        - "/advanced-features/certificates"
taxonomy:
    category: [docs]
---

Use PDF certificates to recognize attendance at, or completion of, an event or course. You design a shared certificate, customize it for particular events if needed, and then let registrants download it or send it to them yourself.

## Enable Certificate feature

PDF certificates are disabled by default.

1. Go to **Events Booking -> Configuration** and open the **Certificate Settings** tab.
2. Set **Activate Certificate Feature** to **Yes**.
3. Design the **Default Certificate Layout** and review the other settings below.
4. Click **Save**.

| Setting | Purpose |
| --- | --- |
| **Delete Certificate After Sending** | Delete the PDF file from your server after emailing it. The default is **Yes**. |
| **Show Certificate Sent Status** | Add a column to Registrants Management showing whether **Send Certificates** was used for a registration. |
| **Only Allow Download Certificate If Checked In** | Require [check-in](/features/tickets-attendance-documents/check-in-registrants) before the registrant can download a certificate, or before you can send it. |
| **Certificate Prefix** and **Certificate Number Length** | Format of the certificate number. The defaults are **CT** and **5**. The prefix can contain **[EVENT_TITLE]**. |
| **Page Orientation** and **Page Format** | Paper settings used for certificates. |
| **Default Certificate Background Image** | Background used when an event does not have its own. |
| **Default Background Position** and **Default Background Size** | Position and size, in millimeters, of the background image. The default size is 210 x 297 mm; adjust it for landscape pages, for example to 297 x 210 mm for A4 landscape. |
| **Default Certificate Layout** | Design used when an event does not have its own. |

If your certificates contain non-English text, choose a suitable font on the **PDF Settings** tab.

![Certificate configuration](certiicate-settings.png)

## Enable Certificate for each event

Edit the event and open the **Certificate Settings** tab. This tab appears after you activate the feature in Configuration. Set **Activate Certificate Feature** to **Yes** for each event which offers certificates. New events take the global value as their initial value; check events which existed before you enabled the feature.

You can also set a **Certificate Background Image**, **Background Position**, **Background Size**, and **Certificate Layout** for the event. An empty image or layout, or a position or size of **0**, uses the value from Configuration.

Set an accurate **Event End Date** on the event. Registrants cannot download a certificate before that date and time. An event without an end date has no such waiting period.

![Event certificate settings](event-certificate-settings.png)

## Supported tags

### Event Information tags

For example, **[EVENT_TITLE]**, **[EVENT_DATE]**, **[EVENT_DATE_DATE]**, **[EVENT_END_DATE]**, **[EVENT_END_DATE_DATE]**, and **[LOCATION_NAME]**. See [Common Tags](/email-tags/common-tags) for more.

### Registration information

For example, **[NAME]**, **[FIRST_NAME]**, **[LAST_NAME]**, **[ORGANIZATION]**, and **[ID]**. For a registration custom field, use its **Name** in uppercase inside brackets; a field named `registration_type` uses **[REGISTRATION_TYPE]**.

### Certificates information

| Tag | Content |
| --- | --- |
| **[CERTIFICATE_NUMBER]** | The prefix followed by the registration record's ID, padded to the number length. Numbers are therefore not consecutive within an event. |
| **[REGISTER_DATE]** or **[REGISTRATION_DATE]** | The registration date. |

### Group registrations

When member information is collected, generating a certificate from the group billing record produces one certificate for each member. Without member information, it produces one certificate using the billing details.

## How registrants can download certificate

**From Registration History:** account holders can download a certificate from a [Registration History](/frontend-items/registration-history) menu item when all of these are true:

- The registration is **Paid**.
- Certificates are enabled for the event, and the event is not cancelled.
- The event end date has passed.
- The registration is checked in, if **Only Allow Download Certificate If Checked In** is **Yes**.

**From an email link:** insert **[DOWNLOAD_CERTIFICATE_LINK]** in a registration or reminder email. Anyone who has the link can use it without logging in. The same requirements as for Registration History apply, so the link works only for a **Paid** registration. It does not work for a pending, cancelled, or waiting list registration. For a group where member information is collected, the link produces the certificates of the whole group, including the link in group member emails; if check-in is required, the whole group must be checked in.

If you put the link in a [reminder email](/emails-messages/email-reminders), choose a reminder which is sent after the event ends.

## Send or download certificates as an administrator

1. Configure **Certificate Email Subject** and **Certificate Email Body** under **Events Booking -> Setup -> Emails & Messages**. Both are required. See [Certificate Email](/email-tags/certificate-email).
2. Select the registrations in Registrants Management.
3. Click **Actions -> Send Certificates**. See [Send Certificates](/registrants-management/send-certificates).

Sending checks that certificates are enabled for the event, and the check-in requirement if configured. It does **not** check the payment status or the event end date, so select only the people who have earned a certificate.

To get one combined PDF, for example for printing, use **Actions -> Download Certificates**. See [Download Certificates](/registrants-management/download-certificates). The registrant download restrictions do not apply to this action. Do not select both a group billing record and its members, or you will get duplicate certificates.

## Attach certificates to reminder emails

The [Send Reminder Emails](/scheduled-tasks/send-reminder-emails) task can attach certificates to the first, second, or third reminder:

1. Enable the matching certificate option in the task.
2. Configure that reminder to be sent **after** the event starts. The interval is counted from the start, so make it long enough for the event to have ended.

The certificate is attached only for **Paid** registrations of events with certificates enabled, and only to checked-in registrants if you require check-in.

## Check the result

Create a test registration and check the name, certificate number, background, paper size, and fonts. Test the registrant download before and after the event end time, and before and after check-in if required. Send a certificate to a test registration which uses your own email address to check the message and attachment.
