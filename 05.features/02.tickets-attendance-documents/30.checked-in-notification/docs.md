---
title: 'Checked In Notification'
visible: true
published: true
media_order: checked_in_notification.png
routes:
    default: "/features/tickets-attendance-documents/checked-in-notification"
    aliases:
        - "/plugins/checked-in-notification"
taxonomy:
    category: [docs]
---

Use **Events Booking - Checked-in Notification** to email registrants after a successful ticket scan, for example to confirm check-in or send a link to material for attendees.

## Set Up

1. Go to **System -> Plugins**, find **Events Booking - Checked-in Notification**, and enable it.
2. Enter the **Subject** and **Message** of the email. A subject is required.

You can use the [common email tags](/email-tags/common-tags) in both.

![checked_in_notification](checked_in_notification.png "checked_in_notification")

## When The Email Is Sent

The email goes to the registrant's email address after a successful check-in made by **ticket code scanning** through the check-in service used by scanning apps. This includes a check-in reported as successful for a registration which is still pending.

It is **not** sent for a manual or batch check-in from a registrants list, or when a ticket's check-in link is opened directly. Test with the scanning method you will use at the event.
