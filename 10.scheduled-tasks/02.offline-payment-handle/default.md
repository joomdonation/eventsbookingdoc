---
title: 'Offline Payment Handle'
media_order: task-eventsbooking-offline-payment-handle.png
published: true
---

Use this task with [Offline Payment](/basic-setup/payment-plugins/offline-payment) to remind customers about unpaid bookings and, optionally, cancel bookings that remain unpaid. It processes **Pending** offline billing/individual registrations. Mark a registration **Paid** after receiving payment so it is no longer eligible.

Start with reminders only. Enable automatic cancellation after checking your payment instructions, deadlines, and cancellation messages.

Before enabling cancellation, use **Events** to select the paid events you intend to manage. Free-event bookings awaiting approval can also be stored as Pending offline registrations and become eligible for cancellation. Check those approval workflows separately instead of assuming this task only affects bookings with money outstanding.

## Create and Configure the Scheduled Task

1. Enable **Task - Events Booking** under **System -> Plugins**.
2. Go to **System -> Scheduled Tasks**, click **New**, and choose **Events Booking - Offline Payment Handle**.
3. Configure the parameters below, choose a schedule, and save with the task enabled.

The task replaces the older offline-payment system plugin. Use one configured process for this work rather than keeping a legacy trigger active alongside it.

## Task Basic Fields

An hourly schedule is a reasonable starting point: choose **Execution Rule -> Interval, Hours** and set **Interval in Hours** to **1**. Ensure Joomla's scheduler is configured to execute enabled tasks automatically; see [Scheduled Tasks](/scheduled-tasks#running-and-checking-tasks).

**Number Registrants** limits reminder emails per run. Automatic cancellation processes all eligible registrations and is not limited by that reminder batch size.

## Task Parameters

| Setting | How to use it |
| --- | --- |
| **Number Days To Send Reminder** | Default **7**. In Registration Date mode, remind after this many calendar days; in Event Date mode, remind within this many days before the event. Set **0** to disable reminders. |
| **Number Days To Cancel Registration** | Default **0**, which disables cancellation. Enter a positive value only when unpaid bookings should be cancelled automatically. It uses the same date basis as reminders. |
| **Number Registrants** | Maximum reminder records processed per run; default **15**. Use a modest positive batch size and a frequent enough schedule to reach all customers. |
| **Events** | Restrict processing to selected events, or leave empty for all events. |
| **Send Reminder and Cancel Registration Base On** | **Registration Date** measures from the booking date. **Event Date** uses a pre-event window. |

### Registration Date

For example, set reminders to **7** and cancellation to **10** to remind after seven calendar days and cancel after ten. This mode processes a booking only while its event date or registration cutoff is on a future calendar day.

The reminder and cancellation checks run during the same execution. If both deadlines have already passed, a customer can receive a reminder and have the booking cancelled in that run. Schedule the task regularly and leave a suitable interval between the two deadlines.

### Event Date

For example, remind within **7** days before the event and cancel within **3** days. Cancellation applies only to bookings made before that cancellation window; a booking made inside the three-day window is not automatically cancelled by that rule. These are date-based checks, not precise hourly deadlines.

A reminder is processed once for a registration, not every day it remains unpaid. Cancellation changes its status to **Cancelled**, updates group members when applicable, and follows the usual cancellation hooks and messages. It does not delete the booking. See [Cancel Registrations](/registrants-management/cancel-registrations).

## Setup Email Subject and Email Body

Under **Events Booking -> Emails & Messages**, find **Offline Payment Reminder Email Subject** and **Offline Payment Reminder Email Body**. Their message keys are `offline_payment_reminder_email_subject` and `offline_payment_reminder_email_body`.

Explain how to pay and who to contact. See [Offline Payment Reminder Email](/email-tags/offline-payment-reminder-email) for supported tags. Check cancellation messages separately before enabling cancellation.

## Check the Result

Test reminders with a disposable Pending offline booking whose date makes it eligible. Run the task, check the recipient's inbox and **Emails Log** if enabled, and confirm that another run does not repeat that reminder. Test a Paid record and an event outside your **Events** selection too.

Test automatic cancellation separately on a copy of the site with disposable bookings. Confirm the resulting status, group records and messages before enabling it for real registrations.
