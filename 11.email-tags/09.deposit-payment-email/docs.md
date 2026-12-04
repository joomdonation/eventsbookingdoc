---
title: 'Remaining Payment Email'
visible: true
---

Events Booking emails the registrant and administrators when the remaining payment for a deposit registration is completed. These messages describe the remaining payment transaction, rather than the original deposit.

## Configure the Messages

Go to **Components -> Events Booking -> Emails & Messages** and search for:

| Recipient | Subject | Body |
| --- | --- | --- |
| Administrator | **Remaining Payment Admin Email Subject** | **Remaining Payment Admin Email Body** |
| Registrant | **Remaining Payment User Email Subject** | **Remaining Payment User Email Body** |

The keys are `deposit_payment_admin_email_subject`, `deposit_payment_admin_email_body`, `deposit_payment_user_email_subject`, and `deposit_payment_user_email_body`. In **Tools -> Legacy Emails & Messages**, they are on the **Remaining Payment Messages** tab.

## Supported Tags

Use this payment-specific set instead of assuming that every registration tag is available:

| Tag | Content |
| --- | --- |
| `[REGISTRATION_ID]` | ID of the original registration record. |
| `[PAYMENT_METHOD]` | Title of the payment method used for the remaining payment. |
| `[TRANSACTION_ID]` | Transaction ID of the remaining payment. |
| `[AMOUNT]` | Remaining balance before any processing fee for this payment. |
| `[PAYMENT_AMOUNT]` | Remaining balance including its payment processing fee. |
| `[DUE_AMOUNT]` | Outstanding balance; zero when full payment is recorded. |
| `[INVOICE_NUMBER]` | Formatted invoice number, where assigned. |

You can also use fields collected on the remaining payment form, such as `[FIRST_NAME]`, `[LAST_NAME]`, and `[EMAIL]`. This does not make every registration custom field available.

Event-related tags are described under [Event Information](/email-tags/common-tags#event-information-tags), [Category Information](/email-tags/common-tags#category-information), [Location Information](/email-tags/common-tags#location-information), [Event Creator Information](/email-tags/common-tags#event-creator-information), [Event Custom Fields Information](/email-tags/common-tags#event-custom-fields-information), and [Speakers Information](/email-tags/common-tags#speakers-information). Capacity totals are conditional, as explained in the reference.

Complete a test remaining payment and check that the ID, amount, method, and transaction ID describe that payment correctly. For the earlier request to pay the balance, see [Remaining Payment Reminder Email](/email-tags/deposit-payment-reminder-email).
