---
title: 'Upcoming Events'
media_order: 'upcoming-events-default-layout.png,upcoming-events-module-params.png,upcoming-events-nice-layout.png'
visible: true
routes:
    default: "/modules/upcoming-events"
taxonomy:
    category: [docs]
---

The **Events Booking - Upcoming Events** module lists events in a module position, for example the next workshops in a sidebar. Despite its name, it can also list past events, or all events. See [Create a Module](/modules#create-module) to add it to your site.

![](upcoming-events-nice-layout.png)![](upcoming-events-default-layout.png)

## Choose a Layout

Select the layout with **Layout** on the **Advanced** tab.

| Layout | How events are displayed |
| --- | --- |
| **Default** | A compact list. It fits well in a sidebar. |
| **Improved** | A list with the day and month shown in a box beside each event. |
| **Horizontal (Columns)** | Events side by side in columns, with an optional short description. |
| **Grid** | Events as cards in a grid. |

## Choose Which Events Are Shown

| Setting | Purpose |
| --- | --- |
| **Display Event Type** | **Upcoming Events** (default), **Past Events**, or **All**. |
| **Hide Past Events** | Shown for **All**. Set to **Yes** to leave out past events. With **No**, the global **Hide Past Events** setting in Configuration still applies. |
| **Categories** / **Exclude Categories** | Show or hide events of the selected categories. Subcategories are not included automatically, so select them too. |
| **Locations** | Show only events at the selected locations. |
| **Speakers** / **Created By** | Show only events with the selected speakers, or created by one user. |
| **Duration Filter** | **All Dates**, **Today**, **Tomorrow**, **This Week**, **Next Week**, **This Month**, or **Next Month**. |
| **Month** | Show only events starting in one month of the year. |
| **From Date** / **To Date** | Show only events starting within this period. |
| **Show Events In Next Number Days** | Shown for **Upcoming Events**. Show events starting from today up to this number of days ahead. It replaces **From Date** and **To Date**. |
| **Show Children Events** | Include the child events of [recurring events](/basic-setup/events/recurring-events). The default is **Yes**. With **No**, and upcoming events ordered by **Event Date** and **ASC**, a parent event which has already started shows the date of its next child event. |
| **Only Show Featured Events** | Show featured events only. |
| **Only Show User's Registered Events** | Show only events the current user has registered for, including registrations still awaiting offline payment. Guests see no events, so set the module's **Access** to **Registered** to hide it from them, and select **No caching** because the list depends on the visitor. |
| **Order By** / **Order Direction** | Order by **Event Date**, **Event Title**, **Cut Off Date**, or **Ordering**. For upcoming events, the default of **Event Date** and **ASC** shows the soonest event first. |
| **Number Events** | How many events to show. The default is 6. |

If **Display Featured Events On Top** is enabled in Configuration, featured events come first. How long an event counts as upcoming follows your Configuration, as described in [Which Events Are Shown](/frontend-items/upcoming-events#menu-parameters).

## Display Options

These settings are on the **Display Options** tab.

| Setting | Layouts | Purpose |
| --- | --- | --- |
| **Show Category** | All | Show the categories of each event. In **Grid**, the main category appears on the event image. |
| **Show Location** | All | Show the location of each event. |
| **Show Price** | All | Show the price. The default is **No**. |
| **Show Thumbnail** | Default, Improved, Horizontal | Show the event thumbnail. The default is **No**. **Grid** shows it whenever the event has one. |
| **Title Linkable** | Default, Improved, Horizontal | Link the event title to the event. |
| **Link Event To Registration Form** | Default, Improved, Horizontal | Link to the registration form instead of the details page, for events which are accepting registrations. |
| **Show Register Buttons** | Default, Horizontal, Grid | Show registration buttons. Off by default except in **Grid**. In **Default** and **Horizontal**, the buttons are not shown when the shopping cart is activated. |
| **Show Event Date** / **Show Event End Date** | Default | Show the start date, and optionally the end date. |
| **Number Events Per Row** | Horizontal, Grid | Use 1, 2, 3, 4, or 6. The default is 2. |
| **Show Short Description** | Horizontal, Grid | Show the short description. |
| **Short Description Length Limit** | Grid | Shorten the description to this number of characters. 0 shows it in full. |
| **Show Details Button** | Grid | Add a button which opens the event details. |
| **Event Item Layout**, **Category Background Color**, **Event Datetime Color** | Grid | Style the event cards. |

**Fallback Menu Item**, **Pre Text**, **Post Text**, and **Show On Pages** are described in [Shared Settings](/modules#common-settings).

## Example

To promote this month's featured courses on your homepage:

1. Select your **Courses** category in **Categories**.
2. Set **Duration Filter** to **This Month** and **Only Show Featured Events** to **Yes**.
3. Set **Number Events** to 3, and select the **Grid** layout with **Number Events Per Row** set to 3.
4. Assign the module to a wide position on your homepage.

If the module says that there are no upcoming events, check the filters first, then the publishing state, access level, and dates of the events.
