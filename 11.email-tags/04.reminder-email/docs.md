---
title: 'Reminder Email'
visible: true
---

Event reminder emails can be sent before or after the event starts. Configure the event timing in [Setup Reminder](/basic-setup/auto-reminder), then use the [Send Reminder Emails scheduled task](/scheduled-tasks/send-reminder-emails) to deliver them.

## Configure the Messages

Go to **Components -> Events Booking -> Emails & Messages** and search for:

| Reminder | Subject | Body |
| --- | --- | --- |
| First | **First Reminder Email Subject** (`reminder_email_subject`) | **First Reminder Email Body** (`reminder_email_body`) |
| Second | **Second Reminder Email Subject** (`second_reminder_email_subject`) | **Second Reminder Email Body** (`second_reminder_email_body`) |
| Third | **Third Reminder Email Subject** (`third_reminder_email_subject`) | **Third Reminder Email Body** (`third_reminder_email_body`) |

In **Tools -> Legacy Emails & Messages**, these are on the **Reminder Messages** tab. If you enabled [support for up to six reminders](/tools#support-up-to-6-reminders), configure the additional reminder messages too.

An event's reminder message takes priority over the main category's, which takes priority over the global message. Check the appropriate language and any overrides when a shared edit does not appear.

## Supported Tags

Use the registration and event tags in [Common Tags](/email-tags/common-tags), such as `[FIRST_NAME]`, `[EVENT_TITLE]`, `[EVENT_DATE]`, and `[LOCATION_NAME]`.

The registration fields belong to the **record receiving the reminder**. If the task includes group member records, each member's name and available answers are used. The task's **Send To Group Billing** and **Send To Group Members** settings control which records are included, including stored attendee records from cart bookings.

If the task attaches a certificate, the email still uses the reminder subject and body. It does not use the separate **Certificate Email Subject/Body**.

Test a due reminder for each recipient type your site uses. Check name, event, links, translations, and any attachment; see the task guide for eligible statuses, timing windows, and batch processing.
