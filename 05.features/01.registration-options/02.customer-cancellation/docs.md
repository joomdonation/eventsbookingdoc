---
media_order: 'cancel_registrationpng.png,event-enable-cancel-registration.png'
title: "Customer Cancellation"
routes:
    default: "/features/registration-options/customer-cancellation"
    aliases:
        - "/basic-setup/enable-cancel-registration"
taxonomy:
    category: [docs]
---

Allow self-service cancellation when customers should be able to withdraw from an event before a deadline. Cancelling a registration is different from [cancelling the event itself](/registrants-management/events/cancel-event).

## Allow Cancellation for an Event

1. Go to **Events Booking -> Events -> Events** and edit the event.
2. On **Basic Information**, set **Enable Cancel Registration** to **Yes**.
3. Set **Cancel Before Date** to the last date and time when cancellation is allowed. If it is empty, Events Booking uses the event start date/time.
4. Save the event.

![Event cancellation settings](event-enable-cancel-registration.png)

For example, to close cancellations two days before a workshop, enter that deadline explicitly; this field is a date/time, not a number of days.

## Give Registrants Access to Cancellation

Customers with accounts can log in, find their event in the event listing or details page, and use **Cancel Registration** when available.

![Cancel Registration button](cancel_registrationpng.png)

For customers without accounts, add `[CANCEL_REGISTRATION_LINK]` to **User Email Body** and **User Email Body (Offline Payment)** under **Events Booking -> Setup -> Emails & Messages**, or to the corresponding event message overrides. This gives access through the registration's private link. Check any cart-specific confirmation message when using shopping cart checkout.

The link does not bypass the event's cancellation setting or deadline. Test it using a real registration confirmation, including a guest booking if guests are allowed.

## What Cancellation Does

- Changes the registration status to **Cancelled** and records the cancellation date.
- Cancels the associated member records for a group booking. Self-service cancellation is for the group booking as a whole; do not present it as cancellation of just one attendee.
- Sends the configured administrator notification and customer confirmation. See [User Cancel Registration Email](/email-tags/user-cancel-registration-email).
- Can notify waiting list applicants when a registered place is released. See [Waiting List](/features/registration-options/waiting-list) for notifications and automatic promotion options.

Cancellation does not automatically refund an online payment. Review the payment and arrange the refund separately. A supported payment plugin may provide administrator refund controls; otherwise refund through the payment provider or your normal offline process.

## Check the Setup

Make a test booking, confirm that cancellation is available before the deadline, and complete the cancellation. Check its status, the emails, and any group member records. If the button is missing, verify that the customer is logged into the booking's account, the event allows cancellation, and its deadline has not passed.
