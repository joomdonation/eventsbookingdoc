---
title: Map

media_order: event-map.png
routes:
    default: "/features/event-content/map-plugin"
    aliases:
        - "/plugins/map-plugin"
taxonomy:
    category: [docs]
---

By default, visitors click the **Location Name** on the event details page to open a map. Enable **Events Booking - Map** to display the map directly on that page.

## Requirements

- The event has a [location](/basic-setup/locations) with an **address** and map **coordinates**. No map is shown without them, or on the print view.
- The map service is chosen in **Events Booking -> Configuration -> General** with **Map Provider**. Google Maps requires a **Google Map API Key**.

## Set Up

Go to **System -> Plugins**, enable **Events Booking - Map**, and adjust its settings:

| Setting | Default | Purpose |
| --- | --- | --- |
| **Map Height** | 500 | Height of the map in pixels. |
| **Disable Scrollwheel** | Yes | Prevent the mouse wheel from zooming the Google map. |
| **Output Position** | After register buttons | Show the map after the register buttons (in tabs when several plugins use that position) or before them. |

The initial zoom comes from **Zoom Level** in Configuration.

![event-map](event-map.png "event-map")

View an event to confirm that the marker is in the right place.
