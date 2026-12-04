---
title: 'Upcoming Events'
media_order: 'upcoming-events-default-layout.png,upcoming-events-module-params.png,upcoming-events-nice-layout.png'
visible: true
---

Use **Events Booking - Upcoming Events** to display a short event list on a homepage, sidebar, or other module position. Despite its name, it can also show past events or all events using **Display Event Type**.

Follow [Publish a Module](/modules#publish-a-module), then start with **Display Event Type** set to **Upcoming Events**, **Number Events** set to **6**, and no category or location restrictions. Check that published future events appear before adding filters.

![](upcoming-events-nice-layout.png)![](upcoming-events-default-layout.png)
  
## Choose Events

| Setting | Purpose |
| --- | --- |
| **Display Event Type** | Choose **Upcoming Events**, **Past Events**, or **All**. When using **All**, review **Hide Past Events** too. |
| **Categories** | Select the categories whose events to include. Leave empty for no category restriction. Use the selector rather than entering comma-separated IDs. |
| **Exclude Categories** | Exclude events assigned to selected categories. |
| **Locations**, **Speakers**, **Created By** | Restrict the list to selected venues, speakers, or an event creator. Leave unused filters empty. |
| **Duration Filter** | Choose a period such as **Today**, **This Week**, or **Next Month**. |
| **Month**, **From Date**, **To Date** | Narrow the dates further when needed. Avoid combining date filters that exclude the events you expect. |
| **Show Events In Next Number Days** | Restrict upcoming events to a rolling number of days. |
| **Show Children Events** | Choose whether recurring child events are included. |
| **Only Show Featured Events** | Limit the module to events marked as featured. |
| **Only Show User's Registered Events** | Use a personalized list of events for which the current user has registered. Test this as the intended logged-in user. |
| **Number Events** | Set the maximum number to display. The default is **6**. |
| **Order By**, **Order Direction** | For a chronological upcoming list, start with **Event Date** and **ASC**. If you change the ordering controls, check the actual visitor-facing order with your selected display type. |
| **Fallback Menu Item** | Select a fallback menu context for links, or leave **Use Default**. See [Links and Layouts](/modules#links-and-layouts). |

## Choose the Presentation

Under **Advanced -> Layout**, the supplied module layouts are **default**, **improved**, **horizontal**, and **grid**. Use a compact layout in narrow positions and check card layouts in wider positions.

The available **Display Options** depend on the layout. They include **Number Events Per Row**, **Show Short Description**, **Show Category**, **Show Location**, **Show Event Date**, **Show Event End Date**, **Show Thumbnail**, and **Show Price**. Grid also has an **Event Item Layout** and card styling options.

Use **Title Linkable** and **Link Event To Registration Form** to choose whether a linked title opens event details or registration. Review **Show Register Buttons** and **Show Details Button** where available. A display option does not make an otherwise unavailable registration possible.

**Pre Text** and **Post Text** add content above and below the module.

![](upcoming-events-module-params.png)

## Check the Result

Open an assigned page as a visitor and follow an event link. Check the selected layout at desktop and phone widths. If events are missing, first remove module filters, then check publication, access, dates, and whether the events are hidden. Add restrictions one at a time.
