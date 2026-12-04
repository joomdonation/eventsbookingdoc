---
title: Certificates
media_order: 'certiicate-settings.png,event-certificate-settings.png'
---

Use PDF certificates to recognize attendance or completion of an event or course. Design a shared certificate, customize it for particular events, then let eligible registrants download it or send it yourself.

Certificate setup controls the design and availability. Sending, administrator downloads, and registrant self-downloads are separate operations with different checks.

## Enable Certificate feature

1. Go to **Events Booking -> Configuration -> Certificate Settings**.
2. Set **Activate Certificate Feature** to **Yes**.
3. Choose **Page Format** and **Page Orientation**, then design **Default Certificate Layout** and select a background image if needed.
4. Review the settings below and save.

| Setting | What to decide |
| --- | --- |
| **Only Allow Download Certificate If Checked In** | Enable it when attendance must be recorded before a registrant downloads a certificate. It also applies to the manual Send Certificates action. |
| **Certificate Prefix** and **Certificate Number Length** | Format certificate numbers, such as `CT00001`. |
| **Delete Certificate After Sending** | Delete the generated server-side PDF after emailing it. This does not remove the recipient's attachment or the registration data used to generate a certificate again. |

Choose a font under **PDF Settings** that supports your language, and test the PDF with your intended names and text.

![Certificate configuration](certiicate-settings.png)

## Enable Certificate for each event

Edit the event and open **Certificate Settings**. Set **Activate Certificate Feature** to **Yes** for events that offer certificates. You can provide an event-specific background image and **Certificate Layout**; an empty image or layout uses the configured default.

Enter an accurate **Event End Date**. Registrant self-download checks this date, so use the actual course or event completion time rather than relying on the event's start time.

![Event certificate settings](event-certificate-settings.png)

## Supported tags

Certificate layouts use information about the event and the registration being printed.

### Event Information tags

Useful examples are **[EVENT_TITLE]**, **[EVENT_DATE]**, **[EVENT_END_DATE]**, **[EVENT_DATE_DATE]**, **[EVENT_DATE_TIME]**, **[EVENT_END_DATE_DATE]**, **[EVENT_END_DATE_TIME]**, and **[LOCATION_NAME]**. See [Common Tags](/email-tags/common-tags) for event information descriptions.

### Registration information

Use **[FIRST_NAME]**, **[LAST_NAME]**, or **[NAME]** for the recipient. Available registration custom fields use the field **Name** in uppercase inside brackets; for example, a `registration_type` field uses **[REGISTRATION_TYPE]**.

Other registration tags include **[ID]**, **[REGISTER_DATE]**, **[NUMBER_REGISTRANTS]**, and **[REGISTRATION_STATUS]**. Amount and payment tags describe the registration record; they do not certify attendance or completion. Test any additional tag with the individual/member/billing record you intend to use.

For group bookings, collect member details to generate separately named certificates. When member collection is enabled, generating from a group billing record can produce certificates for its stored members; selecting only the billing contact does not create names that were never collected.

### Certificates information

- **[CERTIFICATE_NUMBER]** inserts the number formatted using the configured prefix and length.
- **[REGISTER_DATE]** and **[REGISTRATION_DATE]** insert the formatted registration date.

## How registrants can download certificate

In [Registration History](/frontend-items/registration-history), certificate download is offered for a Paid registration when certificates are enabled for the event, the event is not cancelled, its end date has been reached, and any required check-in is recorded.

You can also insert **[DOWNLOAD_CERTIFICATE_LINK]** in an applicable registration or reminder email. Opening the link does not bypass the download checks: Pending registrations are rejected, certificates must be enabled for the event, the event must not be cancelled, its end date must have been reached, and the check-in requirement applies when configured. Test the link as the intended recipient, rather than using your administrator session.

To offer the link in a reminder, configure the reminder for after the event starts and choose an interval that is also after the event ends. Reminder intervals are measured from the start, not the end. See [Email Reminders](/basic-setup/auto-reminder).

## Send or download certificates as an administrator

For manual delivery, configure **Certificate Email Subject** and **Certificate Email Body** under **Events Booking -> Emails & Messages**, then use **Actions -> Send Certificates** in Registrants Management. See [Send Certificates](/registrants-management/send-certificates) and [Certificate Email](/email-tags/certificate-email).

Manual sending checks the event's certificate setting and the optional check-in requirement, but does not automatically wait for the event end date. Select recipients whose attendance, payment, and course-completion requirements you have checked. Do not assume the registrant self-download restrictions apply to every administrator action.

To obtain a combined PDF for printing, use [Download Certificates](/registrants-management/download-certificates). Select the appropriate attendee or billing records to avoid duplicate certificates.

## Attach certificates to reminder emails

The [Send Reminder Emails](/scheduled-tasks/send-reminder-emails) task can attach certificates to the first, second, or third reminder when the corresponding certificate option is enabled. Use an after-start reminder, enable certificates for the event, and check that the selected registrants have Paid status and any required check-in. Schedule it after actual completion if certificates should only be delivered after the event ends.

## Check the result

Create a test registration and verify its name, certificate number, custom fields, background, paper size, and font. Check self-download before and after the event end time, and before and after check-in if required. Test manual email delivery separately, including the subject, body, attachment, and recipient address.
