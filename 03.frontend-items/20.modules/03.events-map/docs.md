---
title: Map
media_order: mod_eb_google_map.png
visible: true
routes:
    default: "/modules/events-map"
taxonomy:
    category: [docs]
---

The **Events Booking - Map** module places a marker on a map for each location which has events. Visitors click a marker to see the location's name, address, and events, and click an event to open it.

![Events Booking Map](mod_eb_google_map.png)

## Before You Start

1. In Events Booking Configuration, choose the **Map Provider**: Google Maps or OpenStreetMap. For Google Maps, enter your **Google Map API Key**.
2. Make sure your [locations](/basic-setup/locations) are published and have correct coordinates. Locations without coordinates are not shown.
3. [Create the module](/modules#create-module).

A location appears only if at least one event there matches the module settings.

## Choose Which Events Are Shown

| Setting | Purpose |
| --- | --- |
| **Categories** / **Exclude Categories** | Show or hide events of the selected categories. |
| **Locations** | Show only the selected locations. Leave it empty to show all. |
| **Hide past events** | Leave out past events. The default is **Yes**. |
| **Hide Children Events** | Leave out the child events of recurring events. The default is **No**. |
| **Duration Filter** | Show only events starting today, tomorrow, this week, next week, this month, or next month. |
| **Max number events per location** | How many events are listed when a marker is clicked. The default is 15. Events are listed by date. |
| **Fallback Menu Item** | Used for the links to events. |

See [Shared Settings](/modules#common-settings) for **Fallback Menu Item**, **Pre Text**, **Post Text**, and **Show On Pages**.

## Size and Position of the Map

These settings are on the **Display Options** tab.

| Setting | Purpose |
| --- | --- |
| **Center Coordinates** | Latitude and longitude at the center of the map, for example `37.09024,-95.712891`. |
| **Width** | Width of the map in percent. The default is 100. |
| **Height** | Height of the map in pixels. The default is 400. |
| **Zoom level** | The initial zoom. The default is 14, which shows a neighbourhood. Use a smaller number to show a larger area. |

The map is centered on:

1. The location being viewed, when the module appears on an Events Booking location page.
2. Otherwise, the **Center Coordinates** of the module.
3. Otherwise, one of the locations shown on the map.
4. If there are no locations, the **Center Coordinates** in Configuration.

If your locations are far apart, enter **Center Coordinates** and lower the **Zoom level** until all markers are visible.

Zooming with the mouse scroll wheel is disabled, so visitors can scroll past the map.

## Use Your Own Marker Image

With Google Maps, you can replace the marker by uploading a PNG image to `media/mod_eb_googlemap/asset/marker/map_marker.png`.

## Troubleshooting

- **The map is empty or shows a Google error:** check the **Map Provider** and API key, and the restrictions of the key in your Google account.
- **A location is missing:** check its coordinates and publishing state, and that it has an event which passes the module filters.

>>> Publish only one Map module on any one page.
