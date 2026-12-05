---
title: 'Event Approved Email'
visible: true
published: true
routes:
    default: "/email-tags/event-approved-email"
taxonomy:
    category: [docs]
---

Events Booking emails the user when an event they submitted from the frontend is approved and published.

- Go to Events Booking -> Emails & Messages, look at **Submit Event Email Messages** tab, find and change the two items **Event Approved Email Subject** and **Event Approved Email Body** to suit your needs.
- The following tags are supported:

[USERNAME] : Username of the event creator.
[NAME] : Name of the event creator
[EMAIL] : Email of the event creator
[EVENT_ID]
[EVENT_TITLE]
[EVENT_DATE]
[EVENT_LINK]
