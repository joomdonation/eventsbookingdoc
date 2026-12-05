---
title: 'Manage Events'
media_order: frontend-manage-events.png
visible: true
taxonomy:
    category: [docs]
---

Create an Events Booking menu item of type **Manage Events** to let users manage their events from the frontend. Users must log in to open it. They see the events they created. Users with the **Configure ACL & Options** permission in Events Booking see all events.

![frontend-manage-events](frontend-manage-events.png "frontend-manage-events")

## Permissions and Settings
Permissions are set by clicking **Options** on any Events Booking page in the administrator area. The two settings are under **Events Booking -> Configuration**, on the **General** tab.

| Action | Required |
| --- | --- |
| **New** | **Front-end event submission** permission. See [Submit Event](/frontend-management/submit-event). |
| **Edit** | **Edit Own** permission for the user's own events, or **Edit** permission. |
| **Publish** and **Unpublish** | **Edit State** permission. It applies to the user's own events. |
| **Delete** | **Enable Delete Events In Frontend** set to **Yes** (default **No**). Users can delete their own events. |
| **Cancel Event** | **Enable Cancel Events In The Front End** set to **Yes** (default **No**). Users can cancel their own events. |

Users with the **Configure ACL & Options** permission can publish, delete, and cancel any event, but the two settings above still need to be enabled for deleting and cancelling.

## Cancel or Delete an Event
- **Cancel Event** keeps the event and changes its status to Cancelled. Its paid registrations and offline payment registrations are cancelled too, and those registrants receive the [Cancel Event Email](/email-tags/cancel-event-email). Cancel one event at a time; if you select several, only the first one is cancelled.
- **Delete** removes the selected events permanently.

Cancelling an event does not refund payments.

## Menu Item Settings
In the menu item, you can set **Default Order By**, **Default Order Direction**, and **Intro Text**. On the **Display Settings** tab, you can show or hide the category, event type, event date, number of registrants, status, and ID columns.
