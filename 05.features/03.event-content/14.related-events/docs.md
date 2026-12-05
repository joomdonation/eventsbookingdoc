---
title: 'Related Events'
published: true
routes:
    default: "/features/event-content/related-events"
    aliases:
        - "/plugins/related-events"
taxonomy:
    category: [docs]
---

Use **Events Booking - Related Events** to show other events on an event's details page, such as a follow-up workshop or another session of the same programme.

## Set Up Related Events

1. Go to **System -> Plugins** and enable **Events Booking - Related Events**.
2. Add or edit an event and open the **Related Events** tab.
3. Enter the IDs of the events to link in **Related Events IDs (comma separated)**, for example `12,15,20`. IDs are shown in the event list in the administrator area.
4. Save and view the event.

![related_events_settings](related_events_settings.png "related_events_settings")

![related_events_frontend](related_events_frontend.png "related_events_frontend")

The link works in one direction. To show event A on event B as well, edit event B and enter the ID of A. Only published, visible events which the visitor is allowed to access are listed.

## Plugin Settings

- **Number Events Per Row:** default **3**.
- **Show Location**, **Show Price**, **Show Short Description**, and **Show Register Buttons:** default **Yes**.
- **Show Details Buttons:** default **No**.
- **Show On Frontend:** show the tab on the frontend event submission form. Default: **No**.

Showing related events does not require registration for them. To require that, use [Event Dependencies](/features/registration-options/event-dependencies). To register people automatically, use [Auto Registration](/features/registration-options/auto-registration).
