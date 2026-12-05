---
title: Cities
visible: true
routes:
    default: "/modules/cities"
taxonomy:
    category: [docs]
---

The **Events Booking - Events By City** module lists, in alphabetical order, the cities in which you have events. Selecting a city opens a search results page with its events. It suits sites which run events at many venues in several cities.

## Set Up the Module

1. Fill in the **City** of your [locations](/basic-setup/locations), spelled the same way for all locations in one city. Different spellings appear as different cities.
2. Make sure your events have a location.
3. [Create the module](/modules#create-module) **Events Booking - Events By City**.

| Setting | Purpose |
| --- | --- |
| **Number Cities** | The maximum number of cities. The default, 0, shows all. |
| **Show number events** | Show the number of events next to each city. The default is **No**. |
| **Fallback Menu Item** | The results page opens under this menu item. A **Search** menu item works well. See [Shared Settings](/modules#common-settings). |

## Which Cities Appear

A city is listed when at least one published location in it has a published event which the visitor is allowed to see. When **Hide Past Events** is enabled in Configuration, only events starting today or later count. The module is not displayed if no city qualifies.

To group events by region instead, use the [States](/modules/states) module.
