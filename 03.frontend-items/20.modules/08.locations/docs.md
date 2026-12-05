---
title: Locations
media_order: mod_eb_locations.png
visible: true
routes:
    default: "/modules/locations"
taxonomy:
    category: [docs]
---

The **Events Booking - Events By Location** module lists your locations in alphabetical order. Visitors select a location to see the events held there. See [Create a Module](/modules#create-module) to add it to your site.

![Events Booking - Events By Location](mod_eb_locations.png)

## Settings

| Setting | Purpose |
| --- | --- |
| **Number Locations** | The maximum number of locations. The default, 0, shows all. |
| **Show number events** | Show the number of events next to each location. The default is **Yes**. |
| **Hide Location Without Events** | Leave out locations which have no events to show. The default is **No**. |
| **Fallback Menu Item** | The location page opens under this menu item. See [Shared Settings](/modules#common-settings). |

Only published [locations](/basic-setup/locations) are listed. Events are counted according to the visitor's access, and past events are not counted when **Hide Past Events** is enabled in Configuration.

If you have many venues, set **Hide Location Without Events** to **Yes** to keep the list short. To show venues on a map instead, use the [Map](/modules/events-map) module.
