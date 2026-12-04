---
title: 'Manage Registrants'
media_order: 'registrants-management-permissions.png,registrants-management-settings.png,frontend-registrants-management.png'
taxonomy:
    category:
        - docs
---

## Manage Registrants
Authorized users can manage registrants from the frontend of your site. Most tasks work the same way as in [backend registrants management](/registrants-management). Importing registrants requires the administrator area. Use frontend management in the following situations.

1. You want to let someone manage registrants without giving them access to the administrator area.
2. You let users submit events from the frontend and want them to manage registrants for their own events.

![frontend-registrants-management](frontend-registrants-management.png "frontend-registrants-management")

Follow these steps to enable frontend registrant management.

## Permission Configuration
Go to **Events Booking -> Configuration** or any Events Booking page in the administrator area. Click **Options** in the toolbar, select the user group, such as **Author**, and set **Front-end Registrants Management** to **Allowed**. Check the effective permission for the user's groups and test with an account in the intended group; inherited permissions and an explicit denial can affect access.

## Create menu item
Create an **Events Booking** menu item of type **Manage Registrants**. Users can open it to manage registrants.

## Important Settings
If users submit their own events, you can restrict them to managing registrants for those events. Go to **Events Booking -> Configuration** and set **Only Show Registrants Of Events Owner** to **Yes**. Set it to **No** to let users with registrant-management permission manage registrants for all events. Users with **Configure ACL & Options** permission in Events Booking are not restricted to their own events.

For delegated event staff, see [Additional Event Managers](/plugins/additional-event-managers). Test the actions each staff account needs as well as the records it can see.

The **Manage Registrants** menu item also lets you set **Default Category**, **Show Registrants Of Past Events**, **Number Registrants Per Page**, and **Hide Buttons**. Hiding a button changes the screen presentation; it does not grant permissions.

## Customization Options
- In **Events Booking -> Configuration -> Themes -> Registrants Management**, change **Order By** and **Order Direction**, or choose which columns to display. The default order is ID, descending, so the latest records appear first.
- To show or hide a custom field, go to **Events Booking -> Setup -> Custom Fields**, edit the field, and set **Show On Registrants Management** to **Yes** or **No**.

![registrants-management-settings](registrants-management-settings.png "registrants-management-settings")

Before handing access to an organizer, log in as that user and check two events owned by different users. Verify the event filter, visible records, exports and intended management actions.
