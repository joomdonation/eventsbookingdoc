---
title: 'Event Approved Email'
visible: true
published: true
---

Events Booking can notify an event creator when their event changes from **Unpublished** to **Published**. This normally confirms approval of a frontend submission. The creator needs a valid account email address; this notification is not sent to creators with Joomla's **Super User** permission.

## Configure the Message

Go to **Components -> Events Booking -> Emails & Messages** and search for **Event Approved Email Subject** (`event_approved_email_subject`) and **Event Approved Email Body** (`event_approved_email_body`). In **Tools -> Legacy Emails & Messages**, these are on the **Submit Event Email Messages** tab.

## Supported Tags

| Tag | Content |
| --- | --- |
| `[USERNAME]`, `[NAME]`, `[EMAIL]` | Event creator's Joomla username, name, and email address. |
| `[EVENT_ID]`, `[EVENT_TITLE]`, `[EVENT_DATE]` | Approved event's ID, title, and formatted start date/time. |
| `[EVENT_LINK]` | Frontend edit link for the event. The recipient still needs permission to edit it. |

Configured common tags and enabled event custom-field tags can also be used. This message does not build the full event or registration tag set: do not assume that tags such as `[EVENT_END_DATE]`, location tags, or registrant fields are available here.

Test with an unpublished event owned by a normal frontend user, then publish it and check the creator's email and edit link. The initial submission confirmation is configured under [New Event Submission Email](/email-tags/new-event-submission-email).
