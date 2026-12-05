---
title: 'Submit Location'
media_order: 'submit-location.png,frontend-location-permission.png'
visible: true
taxonomy:
    category: [docs]
---

You can create a menu item that opens a form for submitting a location directly from the frontend. This is useful when users need to create a location without opening their list of locations first.

## Permission configuration

Go to **Events Booking -> Configuration** or any Events Booking page in the administrator area. Click **Options** in the toolbar, select a user group such as **Registered**, and set **Front-end Locations Creation** to **Allowed**. Joomla permissions are inherited, so child groups such as Author, Editor, and Publisher also receive this permission.

Give this permission to logged in user groups only. Locations created by guests do not belong to a user account.

![frontend-location-permission](frontend-location-permission.png "frontend-location-permission")

## Create menu item
Create an Events Booking menu item of type **Submit Location**. You can add **Intro Text** to be displayed at the top of the form. Guests without permission are asked to log in.

![submit-location](submit-location.png "submit-location")

After saving, users are taken to the [Manage Locations](/frontend-management/manage-locations) page. A published location can then be selected when they [submit events](/frontend-management/submit-event) from the frontend.
