---
title: 'Remaining Payment Reminder Email'
visible: true
---

This email asks the billing registrant to pay the balance of a deposit registration. It is sent by the [Deposit Payment Reminder scheduled task](/scheduled-tasks/deposit-payment-reminder), rather than merely by editing its message.

Go to **Components -> Events Booking -> Emails & Messages** and search for **Deposit Payment Reminder Email Subject** (`deposit_payment_reminder_email_subject`) and **Deposit Payment Reminder Email Body** (`deposit_payment_reminder_email_body`). In **Tools -> Legacy Emails & Messages**, these are on the **Remaining Payment Messages** tab.

## Supported Tags

Use the registration and event tags in [Common Tags](/email-tags/common-tags), with these meanings for the reminder:

| Tag | Content |
| --- | --- |
| `[AMOUNT]` | Remaining balance: the registration amount minus the deposit amount. |
| `[DEPOSIT_PAYMENT_LINK]` | Link to the remaining payment form. |
| `[REGISTRANT_ID]` | Registration record ID. |
| `[FIRST_NAME]`, `[EVENT_TITLE]`, `[EVENT_DATE]` | Billing registrant and event details. |

`[AMOUNT]` here differs from its usual full-registration meaning. It does not include a processing fee which may be added when the remaining payment method is selected.

The task targets qualifying upcoming registrations with an unpaid balance; it does not send a separate reminder to each group member. See the task guide for timing, eligible statuses, and batch size. Test a deposit registration with an outstanding balance, then check the amount and payment link in the delivered email.
