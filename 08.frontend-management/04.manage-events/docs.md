---
title: 'Manage Events'
media_order: frontend-manage-events.png
visible: true
---

Create an Events Booking menu item of type **Manage Events** to let users submit and manage their events from the frontend. When users open the menu item, they see the events they created.

![frontend-manage-events](frontend-manage-events.png "frontend-manage-events")

The list normally contains the current user's own events. Users with **Configure ACL & Options** set to **Allowed** in Events Booking can see all events. Seeing an event and being allowed to perform an action are separate checks.

Review these permissions in **Events Booking -> Options** for the intended user group:

| Action | Permission or setting |
| --- | --- |
| Submit a new event | **Front-end event submission**. See [Submit Event](/frontend-management/submit-event). |
| Edit existing events | **Edit** permits editing events; **Edit Own** permits editing the user's own events. |
| Publish or unpublish an owned event | **Edit State**. Event owners without this permission cannot change its publication status. |
| Delete or cancel an event | Review **Enable Delete Events In Frontend** and **Enable Cancel Events In The Front End** in Configuration. Only enable the actions organizers need. |

Test with an organizer account: create an event, edit it, and confirm which publication controls are available. Do not grant **Configure ACL & Options** merely to let someone manage their own events.
