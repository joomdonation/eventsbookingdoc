---
title: 'Manage Locations'
media_order: 'fontend-locations-management.png,frontend-location-permission.png'
visible: true
---

Users can submit and manage locations for their own events from the frontend. Follow these steps to enable this feature.

## Permission configuration

Go to **Events Booking -> Configuration** or any Events Booking page in the administrator area. Click **Options** in the toolbar, select a user group such as **Registered**, and set **Front-end Locations Creation** to **Allowed**. Check its effective permission and test with an account in that group.

![frontend-location-permission](frontend-location-permission.png "frontend-location-permission")

## Create menu item
Create an Events Booking menu item of type **Manage Locations**. Users can open it to see the locations they created, as shown below.

![fontend-locations-management](fontend-locations-management.png "fontend-locations-management")

From this page, authorized users can create a location or edit one they already created. Users with **Configure ACL & Options** permission in Events Booking can manage all locations.

After saving a location, check that it appears in the user's list and can be selected on the event submission form. **Show All Locations In Frontend Event Submission Form** controls whether that event form offers all published locations or only the user's own locations.
