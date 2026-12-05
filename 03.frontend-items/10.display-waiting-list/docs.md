---
title: 'Display Waiting List'
media_order: 'registrants-list.png,view-registrants-list-permission.png'
taxonomy:
    category: [docs]
---

If you let users join a [waiting list](/features/registration-options/waiting-list) when an event is full, you can display that list on the frontend.

<a id="enable-viewing-registrants-list"></a>

## Give Permission to View the List

The waiting list uses the same permission as the registrants list. Go to **Events Booking -> Configuration** (or another Events Booking page in the administrator area), click **Options** in the toolbar, open the permissions, select the user group, and set **View Registrants List** to **Allowed**. Joomla permissions are inherited, so child groups of the selected group receive it too.

![view-registrants-list-permission](view-registrants-list-permission.png "view-registrants-list-permission")

## How Users Can View the Waiting List

### From the Event Properties

Go to **Events Booking -> Configuration**, open the **Themes** tab, and set both **Show Number Waiting List** and **Show List Of Waiting List** to **Yes**. When an event is full and people are waiting, their number is shown with the event properties, for example on the event details page. Users with permission can click **[View List]** next to it.

### At the Bottom of the Event Details Page

Enable the [Events Booking - Waiting List plugin](/frontend-items/attendee-lists/waiting-list).

### From a Link

There is no separate menu item type for the waiting list. To link to the list of an event, for example from a menu item of type **URL** (under **System Links**) or from an article, use this address:

```
index.php?option=com_eventbooking&view=registrantlist&id=EVENT_ID&registrant_type=3
```

Replace **EVENT_ID** with the ID of your event.

## What the List Shows

People are listed in the order they joined, so the first person is at the top.

![Waiting List](registrants-list.png)

The columns follow the same settings as the [registrants list](/frontend-items/display-registrants-list): set **Show On Public Registrants List** to **Yes** on the custom fields you want to display, and review the **Public Registrants List** section on the **Themes** tab of Configuration. The **Order By** and **Order Direction** settings there do not change the order of the waiting list.

Displaying the list doesn't move anyone into the event. See [Waiting List](/features/registration-options/waiting-list) for how to offer places which become available.
