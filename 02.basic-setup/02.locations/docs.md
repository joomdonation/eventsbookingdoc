---
title: Locations
taxonomy:
    category:
        - docs
media_order: 'locations.png,new_location.png'
---

Locations are reusable venues for your events, such as conference centers, training rooms, or sports facilities. Keep the address, map position, image, and venue description in one place, then select the location for each event held there.

Go to **Events Booking -> Setup -> Locations** to manage venues. From this list, you can search, filter, sort, publish, unpublish, and delete locations.

![Locations navigation and venue list](locations.png?crop=40,110,1795,570)

## Choose How to Use Locations

Create one location per venue you want to reuse. Put shared parking and entrance instructions in the location description, and event-specific room details in the event description. Create separate locations for rooms when visitors need to browse events by room or the rooms need different venue details.

A location is optional. For an online event, you can leave **Location** unselected and explain how attendees will join in the confirmation email or event description. Only put joining links in a public description if they should be available to all visitors.

Editing a shared location updates the venue information displayed for all events assigned to it.

## Add or Edit a Location

Click **New** to create a location, or select a location name to edit it. Start with the venue details and map position, then adjust its content and listing layout as needed.

![Location address, coordinates, layout, and map marker](new_location.png?crop=30,205,1765,635)

[View the full location form](new_location.png).

| Setting | Guidance |
| --- | --- |
| **Name** | Required. Use the venue name visitors will recognize. |
| **Address** | Enter the full venue address and select a search result to fill in **Coordinates**. Google Maps also provides **Get Location From Address**. |
| **Coordinates** | The saved map position: latitude, then longitude, separated by a comma, such as `10.7769,106.7009`. See [Set the Map Position](#set-the-map-position). |
| **Image** | Optional venue illustration, shown with venue information where supported by the frontend layout. |
| **Description** | Shared venue details, such as parking, accessibility, and entrance instructions. |
| **Layout** | How the location page lists its events: **Default Layout**, **Table Layout**, or **Timeline Layout**. An explicitly requested Table or Timeline layout, such as from a menu item, takes priority. |
| **Published** | Keep published so the location is available for selection in event forms. Unpublishing does not remove existing assignments. |

See the [full settings reference](#full-settings-reference) below for all fields, including optional integrations and multilingual settings.

## Set the Map Position

Before adding your first venue, configure **Configuration -> General -> Map Settings**. The provider applies to both location editing and frontend maps.

| Setting | Guidance |
| --- | --- |
| **Map Provider** | Choose **Google Map** or **OpenStreetMap**. |
| **Google Map API Key** | Shown for Google Maps. Use a key with **Maps JavaScript API** and **Geocoding API** enabled in the same Google Cloud project, with billing enabled and website restrictions that allow your site. See Google's [API key setup](https://developers.google.com/maps/documentation/javascript/get-api-key) and [Geocoding service setup](https://developers.google.com/maps/documentation/javascript/geocoding). |
| **OpenStreetMap Tile Server** | Shown for OpenStreetMap. Leave blank for the default server, or enter a custom tile URL with `{z}`, `{x}`, and `{y}` placeholders. This changes map tiles, not the address search service. |
| **Center Coordinates** | Starting map position for new locations. Set it near your usual venues; existing locations use their saved coordinates. |
| **Zoom Level** | Zoom for frontend maps and the OpenStreetMap editor. The Google Maps location editor starts at zoom level 14. |

Save configuration changes before reopening the location form.

### Google Maps

Enter **Address**, then choose a matching suggestion or use **Get Location From Address**. Check the marker and drag it if necessary. When the address lookup succeeds, dragging updates both **Address** and **Coordinates**; review the resulting address before saving.

### OpenStreetMap

Enter at least three characters in **Address**, then choose a matching suggestion. This positions the marker and fills in **Coordinates**, plus any available **City**, **State**, and **Zip** values for fields shown on the form. It also fills in **Name** if empty.

Dragging the marker updates **Coordinates** and looks up the address at the new position. Review any address fields filled in before saving. Address search uses Photon; address lookup after dragging uses Nominatim. These services are separate from the tile server.

For either provider, you can enter **Coordinates** manually. Typing an address alone does not set the map position. After saving, check the venue's frontend map, especially when a venue has several entrances.

## Assign a Location to an Event

In **Events Booking -> Events -> Events**, open the event and select **Location** on the **Basic Information** tab. **Add New Location** beside the selector lets you create a venue without leaving the event form.

Only published locations are offered. If the field is hidden, enable **Show Location** under **Configuration -> Backend Submit Event Form**.

Visitors can open venue information or a map where the frontend layout displays a location link. With coordinates but no image or description, the standard location link opens a map popup. Adding an image or description makes it open the full venue page instead.

To display venue content directly below the event details, enable **Show Location Information On Event Details Page** under **Configuration -> Themes** and give the location an **Image** or **Description**. This content setting is separate from displaying the event's location link or map.

## Common Issues

| Symptom | What to check |
| --- | --- |
| A venue is missing from the event's **Location** selector | Check that the location is published. If the entire field is missing, enable **Show Location** under **Configuration -> Backend Submit Event Form**. |
| The map shows the wrong place | Check the saved **Coordinates**, in latitude,longitude order. Select an address search result or position the marker; entering an address alone does not update the coordinates. |
| Google Maps or address lookup fails | Check **Google Map API Key**, the enabled APIs, billing, and website restrictions; see [Map Settings](#set-the-map-position). |
| OpenStreetMap displays but address search returns no suggestions | Enter at least three characters and check that the site can reach Photon. Changing the tile server does not change address search. |
| Venue content is missing below event details | Enable **Show Location Information On Event Details Page** and add an **Image** or **Description** to the assigned location. An address alone does not display this content block. |

## Full Settings Reference

### General Information

These fields appear on the main form, under **General** when translation tabs are available.

| Field | Description |
| --- | --- |
| Name | Required venue name shown to visitors. |
| GSD Venue Mapping | Venue name for Google Structured Data by Tassos. Shown only when its Events Booking integration plugin is enabled; map it to **Venue** under **Location** in that extension. |
| Alias | Used in the location's event listing URL; generated from **Name** when blank. |
| Address | Venue address; use [map positioning](#set-the-map-position) to set coordinates. |
| City | City used by the Events Booking Cities module. Shown when an instance of that module is published. |
| State | State or province used by the Events Booking States module. Shown when an instance of that module is published. |
| Zip | Postal code. Shown when postal code entry for locations has been enabled for the site. |
| Coordinates | Saved latitude and longitude; see [Set the Map Position](#set-the-map-position). |
| Layout | Event listing layout; see [Add or Edit a Location](#add-or-edit-a-location) for choices and precedence. |
| Created By | Joomla user who owns the location. New locations are assigned to the current user when saved. For frontend management, users without administrator permission can manage only their own locations and also need permission to add locations. |
| Image | Venue image; see [Assign a Location to an Event](#assign-a-location-to-an-e) for display settings. |
| Published | Only published locations are offered in event selection. Existing events can still display an unpublished location's venue information. |
| Description | Shared venue content; see [Assign a Location to an Event](#assign-a-location-to-an-e) for display settings. |
| Language | Location language, or **All**. Shown only on multilingual sites. |

### Translation

On multilingual sites with additional languages configured in Events Booking, use this tab to translate **Name**, **Alias**, and **Description**. See [Multilingual](/advanced-features/multilingual) for setup instructions.
