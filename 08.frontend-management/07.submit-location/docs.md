---
title: 'Submit Location'
media_order: 'submit-location.png,frontend-location-permission.png'
visible: true
---

You can create a menu item that opens a form for submitting a location directly from the frontend. This is useful when users need to create a location without opening their list of locations first.

## Permission configuration

Go to **Events Booking -> Configuration** or any Events Booking page in the administrator area. Click **Options** in the toolbar, select a user group such as **Registered**, and set **Front-end Locations Creation** to **Allowed**. Check its effective permission and test with an account in that group.

![frontend-location-permission](frontend-location-permission.png "frontend-location-permission")

## Create menu item
Create an Events Booking menu item of type **Submit Location**. It opens the form shown below. Users can select the locations they create here when submitting events from the frontend.

![submit-location](submit-location.png "submit-location")

Complete a test location, then open [Manage Locations](/frontend-management/manage-locations) as the same user to confirm that it was saved. Check its availability when [submitting an event](/frontend-management/submit-event#locations-settings), including the setting controlling access to other users' locations.
