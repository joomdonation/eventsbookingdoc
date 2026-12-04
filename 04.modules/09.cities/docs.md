---
title: Cities
visible: true
---

**Events Booking - Events By City** lists venue cities. Visitors can select a city to open an event search filtered to that city. Use it when visitors commonly choose events by area rather than by an individual venue.

## Before You Start

Enter a consistent **City** for each relevant [location](/basic-setup/locations), publish the locations, and assign them to published events. Cities come from event locations, not from the address fields completed by registrants.

For example, two venues with the same city value appear under one city entry. Keep spelling consistent so the same city is not split into separate entries.

## Publish the Module

1. Create a site module of type **Events Booking - Events By City**.
2. Choose its position, publication status, access and menu assignment as described in [Publish a Module](/modules#publish-a-module).
3. Review these options and save.

| Setting | Purpose |
| --- | --- |
| **Number Cities** | Maximum number of cities to show. **0** applies no count limit. Cities are listed alphabetically. |
| **Show number events** | Show the matching event count beside each city. |
| **Fallback Menu Item** | Select the menu context for the event search links, or leave **Use Default**. |

## Check the Result

Open an assigned frontend page and select a city. Check that the results contain events at venues in that city. Only cities with matching published, non-hidden events accessible to the visitor are listed. The site's **Hide Past Events** setting also affects the list and counts.

If an expected city is absent, check the location's city value and publication, the event's location, publication and access, and the event date. Start with **Number Cities** set to **0** while checking the data.
