---
title: 'Failure Payment Notification'
published: true
routes:
    default: "/emails-messages/notifications/failure-payment-notification"
    aliases:
        - "/plugins/failure-payment-notification"
taxonomy:
    category: [docs]
---

Use **Events Booking - Failure Payment Notification** to email selected people, typically administrators, when a payment gateway reports that a registration payment failed.

## Set Up

Go to **System -> Plugins**, open **Events Booking - Failure Payment Notification**, adjust its settings, and enable it:

- **Notification Emails**: recipients, separated by commas. If empty, the **Notification Emails** of the event are used, then those in Events Booking Configuration, then the site's sender address.
- **Subject** and **Message** (both required).

## Supported Tags

- `[REASON]`: the failure reason returned to Events Booking, usually by the payment gateway.
- The registration and event [email tags](/email-tags/common-tags), for example `[FIRST_NAME]`, `[LAST_NAME]`, `[ID]`, `[EVENT_TITLE]`.

## Limitations

The email is sent when the person is shown the registration failure page with an error from the payment attempt. It is therefore not sent when someone simply abandons or cancels at the gateway without an error, and not every payment gateway reports errors this way. Reloading the failure page can send it again.

To follow up on registrations which were never paid, see [Scheduled Tasks](/scheduled-tasks). Test failed payments with your gateway's test mode before relying on the notification.
