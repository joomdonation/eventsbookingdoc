---
title: 'Mini Calendar'
media_order: mini-calendar.png
visible: true
routes:
    default: "/modules/mini-calendar"
taxonomy:
    category: [docs]
---

The **Events Booking - Mini Calendar** module shows one month in a small calendar. Days with events are highlighted, and visitors can move between months and years without reloading the page. See [Create a Module](/modules#create-module) to add it to your site.

![Mini Calendar](mini-calendar.png)

## How Visitors Use It

- The single arrows change the month, and the double arrows change the year.
- Pointing at a highlighted day shows the event title, or the number of events.
- Clicking a day with one event opens that event. Clicking a day with several events opens a list of the events of that day.
- Clicking the month or year heading opens the full [Calendar](/frontend-items/calendar) page for that month.

An event lasting several days is marked on its start date only.

## Settings

| Setting | Purpose |
| --- | --- |
| **Default Month** | The month shown when the page loads. The default is **Current Month**. |
| **Default Year** | The year shown when the page loads. Leave it empty to use the current year. |
| **Category** | Show events of one category only. Leave it at the top level to show all events. If **Show Events From All Children Categories** is enabled in Configuration, events of its subcategories are included. |
| **Fallback Menu Item** | Preferably select a **Calendar** menu item. With **Use Default**, the module looks for one itself. |

Set **Default Month** and **Default Year** to open the calendar at a fixed time, for example the month of an annual festival. Return them to their defaults afterwards, otherwise the calendar keeps opening there.

The first day of the week follows **Calendar Start Date** in Configuration. See [Shared Settings](/modules#common-settings) for **Pre Text**, **Post Text**, and **Show On Pages**.

>>> Publish only one Mini Calendar module on any one page.
