---
title: 'Offline Payment Reminder Email'
published: true
---

This email reminds a registrant to pay an unpaid offline registration, for example by bank transfer. On current sites it is sent by the [Offline Payment Handle scheduled task](/scheduled-tasks/offline-payment-handle).

Go to **Components -> Events Booking -> Emails & Messages** and search for **Offline Payment Reminder Email Subject** (`offline_payment_reminder_email_subject`) and **Offline Payment Reminder Email Body** (`offline_payment_reminder_email_body`). In **Tools -> Legacy Emails & Messages**, these are on the **Reminder Messages** tab.

## Supported Tags

Use the registration and event tags in [Common Tags](/email-tags/common-tags). Useful examples include `[FIRST_NAME]`, `[EVENT_TITLE]`, `[REGISTRANT_ID]`, `[AMOUNT]`, and `[PAYMENT_LINK]`.

Include your payment instructions and the reference the customer should use. `[AMOUNT]` is the registration amount; for a deposit balance, use the separate [Remaining Payment Reminder Email](/email-tags/deposit-payment-reminder-email).

The task processes qualifying **Pending** offline registrations with an amount above zero. For group registrations, the email goes to the billing contact, rather than each member. Set the reminder timing and batch size in the task, then test with an unpaid offline registration. Editing this message alone does not schedule delivery.
