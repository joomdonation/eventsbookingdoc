---
title: 'New Event Submission Email'
visible: true
---

When a signed-in user submits a new event from the frontend, Events Booking can send them a confirmation and notify administrators. These messages describe the event submission, rather than an attendee registration.

## Email sent to administrator

Go to **Components -> Events Booking -> Emails & Messages** and search for `submit_event_admin_email_subject` and `submit_event_admin_email_body`, titled **Admin Email Subject** and **Admin Email Body** in the **Submit Event Email Messages** group. In **Tools -> Legacy Emails & Messages**, use the tab with that group name.

The main category's **Notification Emails** are used when configured; otherwise, the global notification recipients are used. `[EVENT_LINK]` opens the event's administrator edit page, so the recipient needs appropriate administrator access.

## Email sent to user

Search for `submit_event_user_email_subject` and `submit_event_user_email_body`, titled **User Email Subject** and **User Email Body** in the same group. The confirmation goes to the submitting user's valid email address. `[EVENT_LINK]` opens the event's frontend edit form; it does not grant permission to edit the event.

Leaving the subject empty disables the corresponding user or administrator message.

## Supported Tags

| Tag | Content |
| --- | --- |
| `[USER_ID]`, `[USERNAME]`, `[NAME]`, `[EMAIL]` | The signed-in user who submitted the event. |
| `[CATEGORY]` | Main category name. |
| `[EVENT_ID]`, `[EVENT_TITLE]`, `[EVENT_DATE]` | Submitted event details. |
| `[EVENT_LINK]` | The edit link appropriate to the recipient, as described above. |

Other event-related tags, configured common tags, and enabled event custom-field tags can also be used. See [Event Information Tags](/email-tags/common-tags#event-information-tags), but do not assume that a newly submitted event supplies current registration counts. Registration-specific fields such as `[REGISTRANT_ID]` and `[REGISTRATION_DETAIL]` do not belong to this message.

Submit a test event from a frontend user account and check both messages, the creator's name, and each edit link. [Event Approved Email](/email-tags/event-approved-email) and [Event Update Email](/email-tags/event-update-email) are configured separately.
