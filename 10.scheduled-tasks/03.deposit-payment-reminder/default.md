---
title: 'Deposit Payment Reminder'
media_order: task-eventsbooking-deposit-payment-reminder.png
published: true
---

Use this task with [Deposit Payment](/basic-setup/deposit-payment) to remind the booking person to pay the remaining balance before the event. It sends a reminder for an eligible billing/individual registration, rather than a separate reminder to each group member.

The event must be published and have a deposit configured. The registration must be **Paid** or **Pending** with an offline payment method, still have its remaining payment outstanding, and not already have been processed for this reminder. Waiting-list and cancelled records are excluded.

## Create and Configure the Scheduled Task

1. Enable **Task - Events Booking** under **System -> Plugins**.
2. Go to **System -> Scheduled Tasks**, click **New**, and choose **Events Booking - Deposit Payment Reminder**.
3. Set the parameters, choose a schedule and save with the task enabled.

![Deposit payment reminder task](task-eventsbooking-deposit-payment-reminder.png)

## Task Basic Fields

For an hourly check, choose **Execution Rule -> Interval, Hours** and set **Interval in Hours** to **1**. Ensure Joomla's scheduler runs tasks automatically; see [Running and Checking Tasks](/scheduled-tasks#running-and-checking-tasks).

Each run processes up to **Number Registrants**, default **15**. A frequent schedule lets later runs reach the rest of the eligible bookings. The task records reminders already processed, so it does not send a daily series of balance reminders.

## Task Parameters

| Setting | Meaning |
| --- | --- |
| **Number Days** | Pre-event reminder window; default **7**. A booking can qualify from seven calendar days before the event through the event day, provided it meets the other conditions. |
| **Number Registrants** | Maximum records processed per run; default **15**. Keep the batch modest, for example 10 to 20. |
| **BCC Email** | Optional single valid email address to receive a copy of each reminder. Leave empty if copies are unnecessary. |

For example, a daily run with **Number Days** set to **7** can remind a qualifying booking six days before the event if that is the next run after it enters the window. It does not wait for an exact seven-day timestamp.

## Setup Email Subject and Email Body

Under **Events Booking -> Emails & Messages**, find **Deposit Payment Reminder Email Subject** and **Deposit Payment Reminder Email Body**. Their keys are `deposit_payment_reminder_email_subject` and `deposit_payment_reminder_email_body`.

Use `[DEPOSIT_PAYMENT_LINK]` to provide the remaining-payment link. In this reminder, `[AMOUNT]` is the outstanding amount. See [Deposit Payment Reminder Email](/email-tags/deposit-payment-reminder-email) for the message context and tags.

## Check the Result

Use a disposable booking with a valid recipient address, an outstanding balance and an event inside the reminder window. Run the task and check the email, payment link, displayed balance and optional BCC copy. Confirm that a fully paid booking and an unpublished event are excluded, then run it again to check that a processed reminder is not repeated.

A successful scheduler result alone does not prove email delivery; check the inbox and **Emails Log** where enabled.
