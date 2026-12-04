---
title: 'Notify Waiting List Email'
published: true
---

When a registration is cancelled and waiting list notifications are enabled, Events Booking can email people on the waiting list to tell them that they can try to register. This message is separate from the confirmation sent when someone [joins the waiting list](/email-tags/waiting-list-email).

## Configure the Message

Go to **Components -> Events Booking -> Emails & Messages** and search for:

- **Registrant Waiting List Notification Email Subject** (`registrant_waitinglist_notification_subject`)
- **Registrant Waiting List Notification Email Body** (`registrant_waitinglist_notification_body`)

In **Tools -> Legacy Emails & Messages**, these are on the **Waiting List Messages** tab. The similarly named **Waiting List Notification Email Subject/Body** notify administrators about a new waiting list entry; they are different messages.

The email goes to waiting list applicants with valid email addresses, excluding those who already have a paid or pending offline registration for the event. For a group entry, the recipient is the billing person. Sending the email does not reserve a place or move the entry into the event automatically. See [Waiting List](/basic-setup/waiting-list) and [Move Registrants](/plugins/move-registrants) for those workflows.

## Supported Tags

Registration and event tags from [Common Tags](/email-tags/common-tags) describe the **waiting list recipient**. The additional tags below describe the person whose cancellation triggered the notification.

| Tag | Content |
| --- | --- |
| `[FIRST_NAME]`, `[LAST_NAME]` | Waiting list recipient's name. |
| `[REGISTRANT_FIRST_NAME]`, `[REGISTRANT_LAST_NAME]` | Name on the cancelled registration. |
| `[EVENT_TITLE]`, `[EVENT_DATE]`, `[EVENT_END_DATE]` | Event details. |
| `[EVENT_LINK]` | Public event page where the recipient can check availability and register. |

Test with a full event, a waiting list entry, and a cancellation. Check that the subject and body use the intended person's name.
