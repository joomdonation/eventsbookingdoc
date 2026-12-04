---
title: States
visible: true
---

**Events Booking - Events By State** lists venue states or regions. Visitors can select an entry to open an event search filtered to that state. Use it for a programme covering several regions, with individual [locations](/basic-setup/locations) holding each venue's address.

## Before You Start

Complete the **State** value consistently for your event locations, publish the locations, and assign them to published events. This module uses location data, not the state entered by a registrant on a registration form. Venues sharing the same state value are grouped together.

## Publish the Module

1. Create a site module of type **Events Booking - Events By State**.
2. Choose its position, publication status, access and menu assignment as described in [Publish a Module](/modules#publish-a-module).
3. Review these options and save.

| Setting | Purpose |
| --- | --- |
| **Number States** | Maximum number of state entries to show. **0** applies no count limit. States are listed alphabetically. |
| **Show number events** | Show the matching event count beside each state. |
| **Fallback Menu Item** | Select the menu context for the event search links, or leave **Use Default**. |

## Check the Result

Select a state from the frontend module and check the event results. The list and counts use published locations with published, non-hidden events accessible to the visitor. The site's **Hide Past Events** setting also affects which events are counted.

If an expected entry is missing or appears with an unexpected name, check the state stored on the location, its assigned events and their publication, access and dates. Test with **Number States** set to **0** before limiting the list.
