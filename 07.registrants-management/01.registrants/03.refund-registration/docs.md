---
title: 'Refund Registration'
media_order: refund-registrant.png
routes:
    default: "/registrants-management/refund-registration"
taxonomy:
    category: [docs]
---

Administrators can refund an online payment directly from the Joomla administrator area. The following payment plugins support refunds.

- PayPal (the **Client ID** and **Client Secret** must be entered in the plugin settings)
- PayPal Pro
- Stripe
- Stripe Checkout
- Square Card
- Mollie

## When the Refund Button Is Available

- You are a Super User, an administrator of Events Booking, or your user group has the **Refund Registration** permission.
- The registration was paid with a payment plugin which supports refunds, has an amount greater than 0, and has a transaction ID.
- The record is not a group member. Refund group registrations from the group billing record.
- The registration has not been refunded before.

## Process a Refund

1. Go to **Events Booking -> Registrants**.
2. Click the registration you want to refund.
3. Click **Refund** in the toolbar and confirm.

If the payment gateway rejects the request, an error message is displayed. Otherwise, the record is marked as **Refunded**.

A refund does not cancel the registration. If the registrant will no longer attend, [cancel the registration](/registrants-management/cancel-registrations) as well.

![refund-registrant](refund-registrant.png "refund-registrant")
