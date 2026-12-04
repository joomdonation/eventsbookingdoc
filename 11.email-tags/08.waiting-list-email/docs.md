---
title: 'Waiting List Email'
visible: true
---

Events Booking can email the applicant and administrators when someone joins an event's waiting list. Enable the [waiting list feature](/basic-setup/waiting-list) before editing these messages.

## Configure the Messages

Go to **Components -> Events Booking -> Emails & Messages** and search for these titles or keys:

| Recipient | Subject | Body |
| --- | --- | --- |
| Applicant | **Waiting List Confirmation Email Subject** (`watinglist_confirmation_subject`) | **Waiting List Confirmation Email Body** (`watinglist_confirmation_body`) |
| Administrator | **Waiting List Notification Email Subject** (`watinglist_notification_subject`) | **Waiting List Notification Email Body** (`watinglist_notification_body`) |

The keys above intentionally use `watinglist`, as in the extension. In **Tools -> Legacy Emails & Messages**, the messages are on the **Waiting List Messages** tab.

Administrator delivery follows the notification settings. For a group waiting list entry, the confirmation goes to the billing contact; do not assume that each member receives this message.

## Supported Tags

Use the registration and event tags in [Common Tags](/email-tags/common-tags), with registration values belonging to the waiting list entry. For example:

> Hello [FIRST_NAME], you have joined the waiting list for [EVENT_TITLE] on [EVENT_DATE].

Make the wording clear that a waiting list entry is not yet a place in the event. The email sent after a cancellation frees a place is configured separately under [Notify Waiting List Email](/email-tags/notify-waiting-list).
