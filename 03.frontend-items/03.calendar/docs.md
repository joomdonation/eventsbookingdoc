---
title: Calendar
media_order: 'calendar.png,calendar_parameters.png'
---

The Calendar layouts display events by month, week, or day. They are separate from [Full Calendar](/frontend-items/full-calendar), which has its own interactive view and formatting settings.

![Calendar](calendar.png)

<a id="details-tab"></a>

## Choose a Menu Item Type

| Events Booking menu item type | Use |
| --- | --- |
| **Calendar - Monthly Layout** | Open a month calendar. |
| **Calendar - Weekly Layout** | Open a weekly schedule. |
| **Calendar - Daily Layout** | Open a daily schedule. |

Create the required menu item, optionally select **Category** on **Details**, and save. Leave Category empty when events should not be restricted to that one category. Then review the settings available for the chosen layout.

For the monthly calendar, a **Category** selected on Details takes precedence over the **Categories** multi-selection. Leave Details empty when using a set of categories under Options.

<a id="options-tab"></a>

## Monthly Layout

![Calendar menu parameters](calendar_parameters.png)

| Setting | Purpose |
| --- | --- |
| **Categories** / **Exclude Categories** | Include or exclude selected event-category assignments. |
| **Locations** / **Exclude Locations** | Include or exclude selected venues. |
| **Created By** / **Speakers** | Restrict events by creator or speaker assignments. |
| **City** / **State** | Filter by venue address. Test with known matching events. |
| **Default Month** / **Default Year** | Set the opening month/year. Use **Current Month** and leave the year empty for the current period. |
| **Start Year** | Choose the starting year for the calendar's year selector. |
| **Hide Past Events** | Choose **Yes**, **No**, or **Use Configuration**. The site's event start/end/cut-off display settings also affect the past-event boundary. |
| **Hide Children Events** | Hide separate child-event entries created by recurring/additional dates. |
| **Hide Full Events** | Omit full events. Leave them visible if visitors need to find their details or waiting-list option through this calendar. |
| **Link Event To Registration Form** | Link event titles to registration rather than details where supported by the event's workflow. |
| **Show Event Icon** | Show an icon beside the event title. |
| **Calendar Legend Position** | Place the legend at the top or bottom. |
| **Override Fallback Menu Item** | Select the fallback menu context for event links; see [Event Links and Menu Routing](/frontend-items#event-links-and-menu-routing). |
| **Intro Text** | Introduce the calendar above the events. |

## Weekly and Daily Layouts

These menu types have a smaller set of options. Set **Default Week Start Date** or **Default Daily Start Date** when the page should open at a particular date. Use **Categories**, **Exclude Categories**, and **Locations** for the available filters. Do not expect all monthly-layout controls to appear on these menu types.

## Check the Calendar

Open the page as an ordinary visitor, navigate to another period, and follow an event link. Check date/time display, location/category filters, multi-day events, and mobile presentation. An event must be published, visible to the visitor, and included by the filters. Hiding past/full events changes the calendar display; it does not change registration deadlines or event capacity.
