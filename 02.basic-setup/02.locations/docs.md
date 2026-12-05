---
title: Locations

media_order: 'locations.png,new_location.png'
taxonomy:
    category: [docs]
---

Locations are the venues where your events take place, such as conference centers, training rooms, or sports facilities. Adding venue details helps visitors see where an event will be held and find it on a map before registering or attending.

In **Events Booking**, you can create a location once and select it for any events held at that venue. You can include an address, map coordinates, an image, and a description. Depending on your display settings, visitors can view venue information from event listings and event details pages, and browse other events at the same location. Maps use either Google Maps or OpenStreetMap, as configured for your site.

To open **Locations Management**, go to **Events Booking -> Setup -> Locations**.

![Locations Management](locations.png)

## Choose How to Use Locations

Create one location per venue you want to reuse. For example, assign **City Conference Center** to several workshops and put parking instructions and entrance details in the location description. Put an event-specific room number in the event description. Create separate locations for rooms when visitors need to browse events by room or the rooms need different venue details.

A location is optional. For an online event, you can leave **Location** unselected and explain how attendees will join in the event description or confirmation email. Review where you display joining links before adding them to a public description.

## Add or Edit a Location

Click **New** in the toolbar to create a location, or click an existing location's name to edit it.

![Add New Location](new_location.png)

To create a basic location:

1. Enter a **Name**, such as **City Conference Center**. You can leave **Alias** blank to generate it automatically.
2. Enter the venue's **Address**, then choose a search suggestion or use **Get Location From Address** with Google Maps to fill in **Coordinates**.
3. Check the marker's position on the map and adjust it if necessary. See **Set the Map Position** below for details.
4. Set **Published** to **Yes** and click **Save & Close**.

You can add an image, description, and other optional details later. The following sections explain each setting.

### General Information

| Property | Description |
| ------ | ----------- |
| Name | Enter the venue name visitors see, such as **City Conference Center**. This field is required. |
| GSD Venue Mapping | Enter the venue name to use with the Google Structured Data extension by Tassos. This field appears only when its Events Booking integration plugin is enabled. In Google Structured Data, map this field to **Venue** under **Location**. |
| Alias | The alias is used in the URL for the page that lists events at this location. If you leave it blank, Events Booking generates an alias from the location name. |
| Address | Enter the venue's address. Choose a matching search suggestion to position the map marker and fill in the coordinates, or use **Get Location From Address** when Google Maps is selected. See the map instructions below. |
| City | Enter the venue's city. This field appears when an instance of the Events Booking Cities module is published. It provides the city used to group events in that module. |
| State | Enter the venue's state or province. This field appears when an instance of the Events Booking States module is published. It provides the state used to group events in that module. |
| Zip | Enter the venue's ZIP or postal code. This field appears only when postal code entry for locations has been enabled for your site. |
| Coordinates | Enter the latitude and longitude, in that order, separated by a comma, such as **10.7769,106.7009**. These values determine the venue's position on the map. Address searches and dragging the map marker can fill in this field for you. |
| Layout | Choose how to display the list of events at this location. Available options are **Default Layout**, **Table Layout**, and **Timeline Layout**. |
| Created By | The Joomla user recorded as the creator of the location. New locations are assigned to the current user when saved. |
| Image | Choose an image of the venue. It can be displayed with the location description and in event details, depending on your display settings. |
| Published | Choose whether the location is published. |
| Description | Enter information about the venue, such as access instructions, parking, or facilities. This can be displayed on the location page and in event details, depending on your display settings. |
| Language | Choose the location's language, or select **All** for all languages. This field appears only on multilingual sites. |

### Set the Map Position

Set up the map before adding your first venue. Go to **Events Booking -> Configuration**, open the **General** tab, and find **Map Settings**.

| Setting | What to enter |
| ------ | ----------- |
| Map Provider | Choose **Google Map** or OpenStreetMap. This applies to the whole site. |
| Google Map API Key | Required by Google when you use Google Maps. This field appears only for Google Maps. The location form uses Google's maps and address lookup services, so make sure your key is allowed to use them. |
| OpenStreetMap Tile Server | Optional. Enter the URL of a custom tile server, containing the **{z}**, **{x}**, and **{y}** placeholders. Leave it blank to use the default OpenStreetMap server. This field appears only for OpenStreetMap. |
| Center Coordinates | The starting position of the map when you add a new location. Setting it near your usual venues saves time. |
| Zoom Level | The zoom level used for location maps. |

Click **Save** after changing these settings, then open the location form again.

#### Google Maps

1. Enter the venue address in **Address**.
2. Choose a matching address from the suggestions, or click **Get Location From Address** to find it on the map.
3. Check the marker's position. Drag it to the correct position if necessary. When the address lookup succeeds, dragging the marker updates both **Address** and **Coordinates**.

#### OpenStreetMap

1. Enter at least three characters in **Address**, then choose a matching search suggestion.
2. Check the marker's position. Selecting a suggestion fills in **Coordinates** and any available **City**, **State**, and **Zip** values for fields shown on the form. It also fills in **Name** if you left it empty.
3. Drag the marker if necessary. This updates **Coordinates** and looks up the address for the new position. Review the address and any other values filled in before saving.

You can also enter **Coordinates** manually if you already know the venue's latitude and longitude. Check that the address and coordinates refer to the same venue.

### Translation

On multilingual sites, the form includes **General** and **Translation** tabs when additional languages are configured in Events Booking. Use the **Translation** tab to translate the location's **Name**, **Alias**, and **Description** for each additional language.

See [Multilingual](/features/language-wording/multilingual) for the full setup instructions.

## Assign a Location to an Event

After saving the location, go to **Events Booking -> Events -> Events** and open the event's add/edit form.

1. On the **Basic Information** tab, select the venue in **Location**. This field appears when **Show Location** is set to **Yes** in **Events Booking -> Configuration -> Backend Submit Event Form**. You can also click **Add New Location** next to it to create a venue without leaving the event form.
2. Click **Save & Close**.

Only published locations are available for selection. You can use the same location for multiple events, keeping the venue information in one place. Changes to that location's details apply wherever those events display its venue information.

Depending on your display settings, visitors can view the venue information and map from event listings or event details pages, and browse the events held at that location. For example, to show the venue's image and description on event details pages, set **Show Location Information On Event Details Page** to **Yes** on the **Themes** tab in Configuration, and add an image or description to the location.

## Manage Existing Locations

### Find and Edit Locations

Use the search box to find a location, then click its name to edit it. On multilingual sites, you can also filter the list by language. Click a sortable column heading, such as **Name** or **Address**, to change the list order.

### Publish or Unpublish

Click a location's status icon in the **Published** column to change its status. To update several locations together, select their checkboxes and click **Publish** or **Unpublish** in the toolbar.

Unpublishing removes a location from the location selection list when editing events. It does not clear the location assigned to existing events or change those events' publication status. To change an event's venue, edit its **Location** setting.

### Delete Locations

Before deleting a location, review the events that use it and update their **Location** setting to another venue, or clear the selection if the event no longer needs a location.

Select the location's checkbox, click **Delete**, and confirm the deletion. Deletion permanently removes the location. It does not delete its events or automatically assign them to a replacement venue.

## Check the Result

1. Reopen the saved location and confirm that its address and coordinates were retained.
2. Assign it to a published event and open that event on the frontend.
3. Open the venue information or map where your display settings provide it. Check the marker at a useful zoom level, particularly when a venue has several entrances.
4. If visitors can browse events at the venue, follow that link and confirm the expected events appear.

If the location is missing from the event form, check that it is published. If the **Location** field itself is missing, check that **Show Location** is set to **Yes** under **Events Booking -> Configuration -> Backend Submit Event Form**. If a map or address search does not load, check **Map Provider** and, for Google Maps, **Google Map API Key**. Entering an address alone does not guarantee correct coordinates; always check the saved position.
