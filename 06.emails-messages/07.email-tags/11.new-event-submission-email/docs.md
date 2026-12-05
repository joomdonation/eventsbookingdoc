---
title: 'New Event Submission Email'
visible: true
routes:
    default: "/email-tags/new-event-submission-email"
taxonomy:
    category: [docs]
---

Events Booking emails the administrator and the user when the user submits an event from the frontend.

## Email sent to administrator

- Go to Events Booking -> Emails & Messages, look at **Submit Event Email Messages** tab, find and change the two items **Admin Email Subject** and **Admin Email Body** to suit your needs.
- The following tags are supported:

[USER_ID]
[USERNAME]
[EMAIL]
[EVENT_ID]
[EVENT_TITLE]
[EVENT_DATE]
[EVENT_LINK]

## Email sent to user

- Go to Events Booking -> Emails & Messages, look at **Submit Event Email Messages** tab, find and change the two items **User Email Subject** and **User Email Body** to suit your needs.
- Supported Tags: Same with the email sent to the administrator.