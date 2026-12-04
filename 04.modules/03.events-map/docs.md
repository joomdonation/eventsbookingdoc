---
title: Map
media_order: mod_eb_google_map.png
visible: true
---

This module groups events by location on a Google Maps or OpenStreetMap map, depending on the Map Provider setting. To use it, create an instance of **Events Booking - Map** and publish it in a module position in your site template.

Before publishing, configure [Locations](/basic-setup/locations), including their map coordinates, and assign locations to your events. Choose **Map Provider** and its settings in Events Booking Configuration. Follow [Publish a Module](/modules#publish-a-module) to place the map on your site.

![Events Booking Map](mod_eb_google_map.png)

## Module Parameters

- **Center Coordinates**: Enter latitude and longitude separated by a comma, for example **37.09024,-95.712891**. On a location detail page, that location's coordinates take priority. Otherwise, when empty, the module starts with the first matching location where available.
- **Width**: Map width as a percentage.
- **Height**: Map height (in px).
- **Zoom level**: Zoom level of the map.
- **Max number events per location**: Set the maximum number of events to show when visitors click a location marker.
- **Categories**: Choose the categories to display events from. If none are selected, there is no category restriction.
- **Exclude Categories**: Exclude events assigned to the selected categories.
- **Locations**: Choose the locations to include. Leave empty for no location restriction.
- **Hide past events**: Choose whether to show past events on the map.
- **Hide Children Events**: Exclude recurring child events when enabled.
- **Duration Filter**: Restrict events to a period such as **This Week**.
- **Fallback Menu Item**: Select a fallback menu context for event links, or leave **Use Default**. See [Links and Layouts](/modules#links-and-layouts).

Check the map on desktop and mobile, open a location marker, and follow an event link. A location needs to be published and have map coordinates and matching events before it appears. If a venue is missing, check those prerequisites before changing the map center or zoom.
