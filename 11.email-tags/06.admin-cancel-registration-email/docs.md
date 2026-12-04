---
title: 'Admin Cancel Registration Email'
published: true
---

When an administrator or manager changes a registration to **Cancelled** in registrants management, Events Booking can notify the registrant and administrators. This differs from a registrant [cancelling through their own link](/email-tags/user-cancel-registration-email).

## Configure the Messages

Go to **Components -> Events Booking -> Emails & Messages** and search for these keys or titles:

| Recipient | Subject | Body |
| --- | --- | --- |
| Registrant | **User Registration Cancelled Email Subject** (`user_registration_cancel_subject`) | **User Registration Cancelled Email Message** (`user_registration_cancel_message`) |
| Administrator | `admin_cancel_registration_notification_email_subject` | `admin_cancel_registration_notification_email_body` |

The registrant subject and body must both be filled in. The administrator notification is optional: leave its subject empty to disable it. Administrator recipients follow the applicable **Notification Emails** and event-creator notification settings.

## Supported Tags

Use the registration and event tags in [Common Tags](/email-tags/common-tags). In the administrator notification, these additional tags identify the person who cancelled the registration:

- `[CANCELLED_BY_USER_USERNAME]`
- `[CANCELLED_BY_USER_NAME]`
- `[CANCELLED_BY_USER_EMAIL]`
- `[CANCELLED_BY_USER_ID]`

Cancel a test registration from registrants management and check the delivered messages. Cancelling a whole event uses [Cancel Event Email](/email-tags/cancel-event-email).
