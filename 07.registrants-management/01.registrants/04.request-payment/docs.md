---
title: 'Request Payment'
media_order: send-request-payment.png
routes:
    default: "/registrants-management/request-payment"
taxonomy:
    category: [docs]
---

Use this feature to email a payment link to registrants who still need to pay. For example:

- A registrant chose Offline payment and now wants to pay online, for example through PayPal or Stripe.
- An online payment failed. The registrant can complete the payment from the link without registering again.
- A place became available and you want a waiting list registrant to pay and become an active registrant.

## Send a Payment Request

1. Go to **Events Booking -> Registrants** and select the checkboxes of the registrations.
2. Click **Actions -> Request Payment** in the toolbar.

![send-request-payment](send-request-payment.png "send-request-payment")

The **Request Payment** button appears when **Activate Waiting List Feature** is set to **Yes**, or when the current list contains a Pending registration with an amount to pay.

## Which Registrations You Can Select

- Request payment from the group billing record, not from group members.
- Fully paid registrations cannot be selected.

If one of the selected records is not eligible, an error message is displayed and the records after it are not processed. Registrants without a valid email address do not receive anything.

## Configure the Email

Go to **Events Booking -> Emails & Messages** and set the subject and body of the email.

| Registration | Settings used |
| --- | --- |
| Pending | **Payment Request Email Subject For Pending Registration** and **Request Payment Email Body For Pending Registration**. If they are empty, the two general settings below are used. |
| Other, for example waiting list | **Payment Request Email Subject** and **Request Payment Email Body** |

If a registration which is not Pending uses deposit payment and the remaining amount has not been paid, the [Remaining Payment Reminder Email](/email-tags/deposit-payment-reminder-email) is sent instead.
