---
media_order: 'reminder_plugin_settings.png,curl.png,event-reminder-settings.png,system-eb-reminders-plugin.png'
title: "Email Reminders"
routes:
    default: "/emails-messages/email-reminders"
    aliases:
        - "/basic-setup/auto-reminder"
taxonomy:
    category: [docs]
---

Email reminders help attendees prepare for an event or receive follow-up information after it starts. For example, send joining instructions two days before a workshop and a feedback request one day after it starts.

A reminder needs three things: timing on the event, a subject/body, and a process that runs regularly to send it. Configuring only the message does not schedule delivery.

## Set the Event Timing

1. Go to **Events Booking -> Events -> Events** and edit the event.
2. On **Basic Information**, configure **Send First Reminder**, **Send Second Reminder**, and **Send Third Reminder** as needed.
3. For each reminder, enter the interval, choose **Days** or **Hours**, and choose **Before** or **After** the event starts.
4. Leave unused reminders empty or 0, then save.

![Event reminder settings](event-reminder-settings.png)

The timing is relative to the event's start, including for an **After** reminder; it is not relative to the end date. Reminder delivery occurs on an eligible run of the sending process, rather than necessarily at the exact time entered.

Installations configured for additional reminders can expose fourth, fifth, and sixth reminders. See [Support up to 6 reminders](/tools#support-up-to-6-reminders).

## Write the Messages

Under **Events Booking -> Setup -> Emails & Messages**, review **First Reminder Email Subject** and **First Reminder Email Body**, then the corresponding second and third reminder messages. Event and main category message overrides take precedence where configured; see [Emails & Messages](/emails-messages/configuration).

Common placeholders include:

- `[EVENT_DATE]`, `[EVENT_TITLE]`, `[LOCATION_NAME]`, and `[LOCATION]` for event/venue details.
- `[FIRST_NAME]`, `[LAST_NAME]`, and `[TRANSACTION_ID]` for registration details.
- `[REGISTRATION_DETAIL]` for the registration detail block.
- `[DOWNLOAD_CERTIFICATE_LINK]` and `[DOWNLOAD_TICKET_LINK]` when those features are configured.

Use the tags shown for each message and test their output with a real booking.

## Choose a Sending Method

### Joomla Scheduled Task

You can use the [Send Reminder Emails](/scheduled-tasks/send-reminder-emails) task to run reminders through Joomla's scheduler. Follow that guide to configure execution and recipient filters. Choose one email reminder trigger for your site so you can manage its schedule and limits in one place.

### System Plugin

Alternatively, go to **System -> Plugins**, enable **System - Events Booking Reminder**, and review these settings:

| Setting | Purpose |
| --- | --- |
| Cache Time (Minutes) | Minimum interval between traffic-triggered runs; defaults to **20**. Site visits trigger checks, so this is not a guarantee of a run every 20 minutes. |
| Number Registrants | Batch size per reminder; defaults to **15**. Allow enough runs to reach all eligible registrants within your sending window. |
| Send To Group Billing / Send To Group Members | Choose whether the group organizer, individual members, or both receive reminders. Both default to **Yes**. Members need valid email addresses. |
| Send To Unpublished Events | Defaults to **No**. Enable if you intentionally unpublish events but still need their reminders. |
| Only Send To Paid Registrants | With **Yes**, include only **Paid** registrations. With **No** (the default), pending offline registrations are also eligible. Pending online payments, cancelled bookings, and waiting list entries are excluded. |
| BCC Email | Optionally receive a copy of each reminder. |

![Reminder system plugin](system-eb-reminders-plugin.png)

Check the optional checked-in-only filters before using an after-event reminder. These filters can exclude attendees who have not been checked in.

## Trigger the System Plugin with Cron

For predictable checks on a quiet site, use your hosting scheduler to request the plugin's trigger URL:

1. Open **System - Events Booking Reminder** and enter a private value in **Trigger Reminder Code (Leave empty unless you are using cron job to send reminder)**.
2. Configure your hosting scheduler to make a GET request regularly, for example every five minutes, to:

```text
https://domain.com/index.php?trigger_reminder_code=SECRETCODE
```

Replace the domain and **SECRETCODE** with your own values. Include the site's subfolder if Joomla is installed in one. Once a trigger code is set, ordinary visits no longer start this plugin's reminder processing. Keep the plugin enabled and ensure the scheduled request succeeds.

![Hosting cron example](curl.png)

## Limit the Sending Hours

In the system plugin's **Time Ranges**, enter hour pairs separated by commas and separate multiple ranges with semicolons. For example, `8,10;14,18` permits the hours 8–10 and 14–18 in Joomla's **Website Time Zone**. The boundaries are whole hours and include the ending hour. Leave it empty for no hour restriction.

A time range limits eligible runs; it does not start them. Your cron or traffic-triggered checks must still run within the window.

## Check Delivery

Create a test booking for an event whose reminder is due, run your chosen sending process, and check the destination mailbox. To record sent emails, set **Log Emails** to **Yes** in **Events Booking -> Configuration -> General -> Mail Settings**, then review **Events Booking -> Tools -> Emails Log**.

If nothing is sent, check the event interval, subject/body, publication status, registration status, recipient filters, time zone, sending window, and trigger configuration. A reminder already recorded as sent is not resent simply because you edit its message. For balance payment reminders, use the separate [Deposit Payment Reminder](/scheduled-tasks/deposit-payment-reminder) task.
