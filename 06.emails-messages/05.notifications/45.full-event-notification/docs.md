---
title: 'Full Event Notification'
published: true
media_order: eventbooking-full-event-notification.png
routes:
    default: "/emails-messages/notifications/full-event-notification"
    aliases:
        - "/plugins/full-event-notification"
taxonomy:
    category: [docs]
---

Use **Events Booking - Full Event Notification** to email selected people, typically administrators, when an event reaches its capacity.

## Set Up

Go to **System -> Plugins**, open **Events Booking - Full Event Notification**, adjust its settings, and enable it:

- **Notification Emails** (required): recipients, separated by commas, for example `email1@domain.com,email2@domain.com`.
- **Subject** (required): subject of the email.
- **Message**: body of the email.

## When The Email Is Sent

The event needs an **Event Capacity**. The plugin checks it when an offline payment (or pending free) registration is submitted, and when another registration becomes paid. If the event is then full, the email is sent. Waiting list entries do not trigger it.

It is sent **only once for each event**. If places become free again, or you increase the capacity, filling the event again does not send another email.

## Supported Tags

- [Event Information Tags](/email-tags/common-tags#event-information-tags)
- [Category Information Tags](/email-tags/common-tags#category-information)
- [Event Creator Information Tags](/email-tags/common-tags#event-creator-information)
- [Event Custom Fields Tags](/email-tags/common-tags#event-custom-fields-information), if you use event custom fields

![eventbooking-full-event-notification](eventbooking-full-event-notification.png "eventbooking-full-event-notification")
