---
title: 'SMS Reminders'
media_order: 'plug_eventbookingsms_nexmo.zip,plug_eventbookingsms_twilio.zip,sms-reminder-settings.png,eventsbooking-sms-reminder-plugin.png'
routes:
    default: "/emails-messages/sms-reminders"
    aliases:
        - "/basic-setup/sms-reminder"
taxonomy:
    category: [docs]
---

SMS integration can send event reminders to registrants and notify administrators about new registrations. You need both a sending process and a configured SMS gateway account/plugin. Enabling the reminder process alone does not provide an SMS service.

Email and SMS reminders share the event's reminder timing settings, but have separate messages and sending processes. See [Email Reminders](/emails-messages/email-reminders) if you also want email delivery.

## Configure the Event and Phone Fields

1. Go to **Events Booking -> Events -> Events** and edit the event.
2. On **Basic Information**, configure **Send First Reminder** and **Send Second Reminder** with an interval, **Days** or **Hours**, and **Before** or **After** the event starts. Leave an unused reminder empty or 0.
3. Set **Enable SMS** to **Yes** and save. This field appears when the SMS system plugin is enabled or an SMS reminder scheduled task is available.
4. Check the core **Phone** field under **Events Booking -> Setup -> Custom Fields**. Publish it on the appropriate forms and collect usable phone numbers, including the country prefix required by your gateway.

![Event SMS settings](sms-reminder-settings.png)

For group member reminders, collect a phone number for each member. Shopping cart checkout uses the shared registration contact details; it does not collect separate contact details for every attendee.

<a id="configure-sms-reminder-messages"></a>

## Write SMS Messages

Under **Events Booking -> Setup -> Emails & Messages**, edit **New Registration SMS**, **First Reminder SMS**, and **Second Reminder SMS**. Keep the messages concise and use plain text.

Supported event tags include `[EVENT_DATE]`, `[EVENT_END_DATE]`, `[EVENT_ID]`, `[EVENT_TITLE]`, `[LOCATION_NAME]`, and `[LOCATION_ADDRESS]`.

Registrant tags include `[FIRST_NAME]`, `[LAST_NAME]`, `[ORGANIZATION]`, `[ADDRESS]`, `[ADDRESS2]`, `[CITY]`, `[STATE]`, `[COUNTRY]`, `[PHONE]`, `[FAX]`, `[EMAIL]`, and `[COMMENT]`.

Use a real test booking to check replaced values and the received text. Email-only tags and HTML formatting should not be assumed to work in SMS.

<a id="publish-and-configure-sms-plugin"></a>

## Configure One Gateway Plugin

Go to **System -> Plugins**, configure the gateway you use, and enable it. Gateway plugins send to the same supplied recipient batch, so enable only the intended gateway for a given sending process.

| Plugin | Main settings in the supplied plugin |
| --- | --- |
| Events Booking SMS - Clickatell | **API Token**, **Sender ID**, **Default Prefix**. |
| Events Booking SMS - Clockwork | **API Key**, **Default Prefix**. |
| Events Booking SMS - Textlocal | **API Key**, **Sender**, **Default Prefix**. |
| Events Booking SMS - Nexmo | **API Key**, **API Secret**, **Brand Name** in the separate download. |
| Events Booking SMS - Twilio | **Account SID**, **Auth Token**, **From Phone Number** in the separate download. |

The Nexmo and Twilio packages are retained here as separate downloads:

- [plug_eventbookingsms_nexmo.zip](plug_eventbookingsms_nexmo.zip)
- [plug_eventbookingsms_twilio.zip](plug_eventbookingsms_twilio.zip)

With the supplied Clickatell, Clockwork, and Textlocal plugins, a number starting with **+** is kept, and a leading **00** is changed to **+**. **Default Prefix** is added in front of any other number as entered; a leading zero is not removed. Check this against your registrants' number format.

Install the package through Joomla's extension installer before configuring it. Check that the package supports your Joomla/PHP version and the provider account you intend to use. The downloads use older provider libraries; their presence here is not a current compatibility guarantee.

For provider account and sender requirements, consult the current [Vonage SMS documentation](https://developer.vonage.com/en/messaging/sms/overview) or [Twilio getting started guide](https://www.twilio.com/docs/usage/tutorials/how-to-use-your-free-trial-account). Follow the corresponding provider's current documentation for other gateways. Check account credit, permitted destinations, and sender requirements before testing delivery.

## Choose a Reminder Sending Process

You can configure Joomla's [Send SMS Reminders](/scheduled-tasks/send-sms-reminders) task, or enable **System - Events Booking SMS** under **System -> Plugins**. Choose one reminder trigger and configure its schedule and recipient filters.

For the system plugin, review:

- **Cache Time (Minutes):** minimum interval between traffic-triggered checks; defaults to **20**. Checks require site activity.
- **Number Registrants:** batch size per reminder; defaults to **15**. Allow enough runs to reach everyone.
- **Send to group billing** and **Send to group members:** both default to **Yes**. Choose your recipients and ensure their phone numbers are collected.
- **Send to unpublished events:** defaults to **No**.
- **Only send to paid registrants:** with **Yes**, only **Paid** registrations qualify. With **No**, pending offline registrations can also qualify. Waiting list entries and cancelled bookings are excluded.
- **Time Ranges:** optional whole-hour windows in Joomla's website time zone, for example `8,10;14,18`. Commas separate the start/end hours; semicolons separate ranges. The ending hour is included.

![SMS system plugin settings](eventsbooking-sms-reminder-plugin.png)

## New Registration Notifications to Administrators

In **System - Events Booking SMS**, enter comma-separated **Administrator Phone Numbers** and configure **New Registration SMS**. The event must have **Enable SMS** enabled. They are sent for bookings that have a payment method: offline bookings when saved, and online payments when completed. Do not expect one for a free booking without a payment method. These notifications use registration/payment workflow hooks; they are separate from the scheduled attendee reminders.

The system plugin is needed for these administrator notifications even if a scheduled task sends your attendee reminders.

## Trigger the System Plugin with Cron

For regular checks without relying on site visits, enter a private value in **Trigger Reminder Code (Leave empty unless you are using cron job to send reminder)** and have your hosting scheduler request:

```text
https://domain.com/index.php?trigger_reminder_code=YOUR_SMS_SECRET
```

Replace the domain, include any Joomla subfolder, and use the exact secret configured in the SMS plugin. Keep the plugin enabled. Ordinary visits no longer trigger its reminder processing after a code is set. Use different secrets for email and SMS if both system plugins are enabled and should run separately.

## Check Delivery

Create a test registration whose reminder is due, run the selected process, and inspect both the received SMS and the provider's delivery/error records. Check phone formatting, credentials, sender permissions, credit, event timing, registration status, and recipient filters if nothing arrives. A successful process run alone does not prove delivery to the handset.
