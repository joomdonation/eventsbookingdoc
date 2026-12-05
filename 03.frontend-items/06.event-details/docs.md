---
title: 'Event Details'
media_order: event_details.png
taxonomy:
    category: [docs]
---

The **Event Details** page displays information about a single event, including its dates and pricing. Visitors can reach it from an events list, a calendar, a module, or a menu item. They can use the registration buttons on the page to sign up.

![Event Details](event_details.png)

## Create a Menu Item

You don't need a menu item for every event, as the lists link to event pages automatically. Create one when you want to link to a particular event, for example your annual conference.

1. Add a menu item and select the **Event Detail** type of **Events Booking**.
2. Choose the **Event**.
3. Save, and open the page on the frontend.

## What the Page Shows

Depending on the event and your settings, the page can contain:

- The event image and description. The short description is used if the description is empty.
- Event properties such as date, location, price, capacity, and [event custom fields](/basic-setup/events/event-custom-fields).
- Group registration rates and ticket types.
- Information about the location.
- The other dates of an event with multiple dates, with their own registration buttons.
- Additional sections added by plugins, such as [speakers](/features/event-content/speakers), [agendas](/features/event-content/agendas), or a [gallery](/features/event-content/gallery).

## Registration and Other Buttons

Registration buttons appear while the visitor can register. The event's **Registration Type** decides whether individual registration, group registration, or both are offered. When the event is full, a waiting list button is offered instead if the [waiting list](/features/registration-options/waiting-list) is enabled.

Other buttons can appear as well, such as saving the event to a personal calendar, inviting a friend, or cancelling the visitor's own registration. Authorized users can also see buttons to edit or publish the event and export its registrants.

If registration buttons are missing, check the event's **Registration Type**, **Registration Access**, registration start and cut-off dates, and capacity. If **Prevent Duplicate Registration** applies, a user who has registered already cannot register again.

## Customize the Page

In **Events Booking -> Configuration** you can adjust, among others:

| Setting | Purpose |
| --- | --- |
| **Show Event Image On Detail Page** and **Display Event Large Image** | Whether and how the image is shown. |
| **Register Buttons Position** | Place the buttons below the event information, above it, or both. |
| **Show Group Registration Rates** | Show or hide the group rates table. |
| **Display Ticket Types** | Show the ticket types of the event. |
| **Show Location Information On Event Details Page** | Show the location's image and description. |
| **Show Children Events In Parent Event Detail Page** | List all dates on the parent event's page. |
| **Show Back Button** and **Show Print Button** | Show or hide these buttons. |

## Who Can View an Event

The visitor needs the event's **Access** level. Guests are asked to log in; logged-in users without access see an error. Unpublished events are shown only to their creator and to Events Booking administrators.
