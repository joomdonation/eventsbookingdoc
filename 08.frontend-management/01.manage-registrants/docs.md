---
title: 'Manage Registrants'
media_order: 'registrants-management-permissions.png,registrants-management-settings.png,frontend-registrants-management.png'
taxonomy:
    category: [docs]
---

## Manage Registrants
Authorized users can manage registrants from the frontend of your site. Most tasks work the same way as in [backend registrants management](/registrants-management). Importing registrants and exporting tickets require the administrator area. Use frontend management in the following situations.

1. You want to let someone manage registrants without giving them access to the administrator area.
2. You let users submit events from the frontend and want them to manage registrants for their own events.

![frontend-registrants-management](frontend-registrants-management.png "frontend-registrants-management")

Follow these steps to enable frontend registrant management.

## Permission Configuration
Go to **Events Booking -> Configuration** or any Events Booking page in the administrator area. Click **Options** in the toolbar, select the user group, such as **Author**, and set **Front-end Registrants Management** to **Allowed**. Joomla permissions are inherited, so child groups such as Editor and Publisher also receive this permission.

![registrants-management-permissions](registrants-management-permissions.png "registrants-management-permissions")

This permission lets users open the screen, view and update registration records, and use actions such as cancel registrations, mass mail, resend email, request payment, and export. Some actions need more permissions:

| Action | Also required |
| --- | --- |
| Add a registration (**New**) | **Create** |
| Show the **Edit** button in the toolbar | **Edit**. Without it, users can still click a record to edit it. |
| **Publish** or **Unpublish** registrations | **Edit State** |
| **Delete** registrations | **Delete**, and **Enable Delete Registrants In frontend** set to **Yes** in Configuration |

Check-in, certificate, and invoice buttons appear only when the related feature is enabled.

## Create menu item
Create an **Events Booking** menu item of type **Manage Registrants**. Users can open it to manage registrants. Guests are asked to log in first.

The menu item has these settings:

| Setting | Purpose |
| --- | --- |
| **Default Category** | Category selected when users open the page. It applies when **Allow Filter Registrants By Category** is set to **Yes** in Configuration. |
| **Show Registrants Of Past Events** | Set to **No** to hide registrants of past events, and the past events in the event filter. |
| **Hide Buttons** | Select the toolbar buttons which you do not want to display. This only hides buttons; use permissions to control what users are allowed to do. |
| **Number Registrants Per Page** | Number of records displayed on each page. |
| **Intro Text** | Text displayed at the top of the page. |

## Limit Users to Their Own Events
If users submit their own events, you can restrict them to managing registrants for those events. Go to **Events Booking -> Configuration**, open the **General** tab, and set **Only Show Registrants Of Events Owner** to **Yes**. Set it to **No** to let users manage registrants for all events.

Users with the **Configure ACL & Options** permission in Events Booking still see all registrants on this screen. To let other users help with particular events, use the [Additional Event Managers](/frontend-management/additional-event-managers) plugin.

## Customization Options
- Go to **Events Booking -> Configuration**, open the **Themes** tab, and find the **Registrants Management** section. There you can:
    - Choose whether to include group billing records and group member records.
    - Show incomplete payment records.
    - Allow filtering registrants by category or by type of record.
    - Change the default sort order. By default, the latest records appear first (ordered by ID, descending).
    - Show or hide columns.
- To show a custom field on the list, go to **Events Booking -> Setup -> Custom Fields**, edit the field, and set **Show On Registrants Management** to **Yes**.

![registrants-management-settings](registrants-management-settings.png "registrants-management-settings")
