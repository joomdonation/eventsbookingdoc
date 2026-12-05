---
title: 'Manage Locations'
media_order: 'fontend-locations-management.png,frontend-location-permission.png'
visible: true
taxonomy:
    category: [docs]
---

Users can create and manage locations for their own events from the frontend. Follow these steps to enable this feature.

## Permission configuration

Go to **Events Booking -> Configuration** or any Events Booking page in the administrator area. Click **Options** in the toolbar, select a user group such as **Registered**, and set **Front-end Locations Creation** to **Allowed**. Joomla permissions are inherited, so child groups such as Author, Editor, and Publisher also receive this permission.

![frontend-location-permission](frontend-location-permission.png "frontend-location-permission")

## Create menu item
Create an Events Booking menu item of type **Manage Locations**. Users can open it to see the locations they created, as shown below. Users with the **Configure ACL & Options** permission in Events Booking see all locations.

This page does not display a login form. Guests without permission are sent to your home page, so set the menu item's **Access** level to **Registered** or another level for logged in users.

![fontend-locations-management](fontend-locations-management.png "fontend-locations-management")

From this page, users can:

- Click **Submit New Location** to create a location.
- Click the name of a location to edit it.
- Delete a location with the **Delete Location** button on its edit form. Before deleting a location, make sure no events still use it.

In the menu item, you can also set **Default Ordering**, **Default Order Direction**, and **Intro Text**.

See [Locations](/basic-setup/locations) for the meaning of location settings and how to set the map position.
