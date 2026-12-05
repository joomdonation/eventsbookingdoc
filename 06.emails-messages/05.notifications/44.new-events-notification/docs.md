---
title: 'New Events Notification'
published: true
media_order: eventbooking-new-event-notification.png
routes:
    default: "/emails-messages/notifications/new-events-notification"
    aliases:
        - "/plugins/new-events-notification"
taxonomy:
    category: [docs]
---

Use **Events Booking - New Event Notification** to email members of selected user groups when an event is created, for example to tell administrators that a frontend submission needs review.

## Set Up

Go to **System -> Plugins**, open **Events Booking - New Event Notification**, adjust its settings, and enable it:

| Setting | Purpose |
| --- | --- |
| **User Groups** | Groups whose members receive the email. Select each group directly. |
| **For Events Created From** | **Frontend**, **Backend**, or **Both** (default). |
| **Subject** | Subject of the email. |
| **Message** | Body of the email. |

**User Groups**, **Subject**, and **Message** are all required; otherwise nothing is sent.

The email is sent when an event is first saved, whether or not it is published. Later edits send nothing. Blocked users are skipped. Each member receives a separate email, so check your mail server's limits before selecting large groups.

## Supported Tags

You can use these tags in the subject and message:

- [Event Information Tags](/email-tags/common-tags#event-information-tags)
- [Category Information Tags](/email-tags/common-tags#category-information)
- [Event Creator Information Tags](/email-tags/common-tags#event-creator-information)
- [Event Custom Fields Tags](/email-tags/common-tags#event-custom-fields-information), if you use event custom fields
- Tags about the recipient: `[USER_ID]`, `[USERNAME]`, `[NAME]`, `[EMAIL]`

![eventbooking-new-event-notification](eventbooking-new-event-notification.png "eventbooking-new-event-notification")
