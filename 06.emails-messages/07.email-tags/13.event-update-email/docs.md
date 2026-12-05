---
title: 'Event Update Email'
visible: true
published: true
routes:
    default: "/email-tags/event-update-email"
taxonomy:
    category: [docs]
---

Events Booking emails administrators when someone updates their event from the frontend.

- Go to Events Booking -> Emails & Messages, look at **Submit Event Email Messages** tab, find and change the two items **Event Update Email Subject** and **Event Update Email Body** to suit your needs.
- The following tags are supported:

[USERNAME] : Username of the event creator.
[NAME] : Name of the event creator
[EMAIL] : Email of the event creator
[EVENT_ID]
[EVENT_TITLE]
[EVENT_DATE]
[EVENT_LINK]
