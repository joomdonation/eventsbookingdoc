---
title: 'Event Update Email'
visible: true
published: true
---

Events Booking emails administrators when an existing event is saved from the frontend. This is separate from the first submission and approval messages.

## Configure the Message

Go to **Components -> Events Booking -> Emails & Messages** and search for **Event Update Email Subject** (`event_update_email_subject`) and **Event Update Email Body** (`event_update_email_body`). In **Tools -> Legacy Emails & Messages**, these are on the **Submit Event Email Messages** tab.

Recipients come from the global **Notification Emails** setting. The creator details below refer to the event's owner, which may differ from the user who edited it.

## Supported Tags

| Tag | Content |
| --- | --- |
| `[USERNAME]`, `[NAME]`, `[EMAIL]` | Event creator's Joomla username, name, and email address. |
| `[EVENT_ID]`, `[EVENT_TITLE]`, `[EVENT_DATE]` | Updated event's ID, title, and formatted start date/time. |
| `[EVENT_LINK]` | Administrator edit link for the event. |

Configured common tags and enabled event custom-field tags can also be used. Like the approval message, this email does not build the full event or registration tag set; use the tags listed here rather than assuming that every [Common Tag](/email-tags/common-tags) is available.

Save a test event from the frontend and check the administrator message, including the owner details and edit link. See [New Event Submission Email](/email-tags/new-event-submission-email) for messages about a new event.
