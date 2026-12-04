---
title: 'Incomplete Payment Registrations Notification'
published: true
media_order: task-incomplete-payment-registrations-notification.png
---

Use this task to notify administrators about recent **Pending** online registrations, so they can investigate or follow up. It reports registration records; it does not collect payment, cancel a booking or delete it.

The task checks billing/individual records created within the last 48 hours. Offline registrations, Paid records, waiting-list entries and cancelled records are excluded. It also checks for another Paid or offline booking for the same event and matching user or email, to avoid reporting an abandoned attempt when the customer has booked again.

A recent Pending booking may still be completing payment. Check the registration and provider records before treating the message as proof that payment failed.

## Create and configure the scheduled task

1. Enable **Task - Events Booking** under **System -> Plugins**.
2. Go to **System -> Scheduled Tasks**, click **New**, and choose **Events Booking - Incomplete Payment Registrations Notification**.
3. Enter the recipients, subject and message, choose a schedule and save with the task enabled.

![Incomplete payment notification task](task-incomplete-payment-registrations-notification.png)

## Task Basic Fields

For a check every three hours, choose **Execution Rule -> Interval, Hours** and set **Interval in Hours** to **3**. Ensure the scheduler executes tasks automatically; see [Running and Checking Tasks](/scheduled-tasks#running-and-checking-tasks).

Each run examines up to **10** candidate records. The report can contain fewer after repeat-booking checks. Run often enough to process your volume within the 48-hour reporting window. Notification tracking prevents this from being a complete recurring list of all unpaid bookings; use Registrants management for a full review.

## Task Parameters

| Setting | Meaning |
| --- | --- |
| **Notification Emails** | Comma-separated administrator addresses. If empty, the task uses Events Booking's global notification recipients, with its normal sender-address fallback. |
| **Subject** | Email subject. `[IDS]` inserts the reported registration IDs. |
| **Message** | Email body. `[IDS]` inserts IDs and `[LINKS]` inserts administrator links to the records. |

For example, use `Payment not completed for registrations [IDS]` as the subject and this message:

```text
Hello,

The following recent online registrations still have Pending status: [IDS].
Please review the registration and payment records before following up.

[LINKS]
```

`[LINKS]` produces clickable links in the outgoing HTML email. Administrators must sign in with the appropriate permissions to view the records. This task has no single registrant context, so use its `[IDS]` and `[LINKS]` tags rather than assuming individual-registration tags work.

## Check the Result

Use a disposable recent Pending online booking and a recipient address you can check. Run the task, inspect the reported IDs and links, and confirm that Paid/offline test records are not listed. Review **Emails Log** if enabled. A scheduler success alone does not confirm delivery.

The separate [Delete Incomplete Payment Registrations](/scheduled-tasks/delete-incomplete-payment-registrations) task can clean up much older abandoned records after your chosen retention period.
