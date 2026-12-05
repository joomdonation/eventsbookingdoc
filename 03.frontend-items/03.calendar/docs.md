---
title: Calendar
media_order: 'calendar.png,calendar_parameters.png'
taxonomy:
    category: [docs]
---

The Calendar page displays your events on a calendar. It is a simple alternative to [Full Calendar](/frontend-items/full-calendar), with monthly, weekly, and daily layouts.

![Calendar](calendar.png)

| Menu item type | Shows |
| --- | --- |
| **Calendar - Monthly Layout** | One month in a grid, with month and year selection. |
| **Calendar - Weekly Layout** | The events of one week, listed by day, with time and location. |
| **Calendar - Daily Layout** | The events of one day. |

Visitors can switch between layouts from the calendar page if you set **Activate Weekly View** or **Activate Daily View** to **Yes** in **Events Booking -> Configuration**.

<a id="details-tab"></a>

## Calendar - Monthly Layout

On the **Details** tab, select a **Category** to display only events from that category, or leave it empty.

<a id="options-tab"></a>

### Which Events Are Shown

![Calendar menu parameters](calendar_parameters.png)

| Setting | Purpose |
| --- | --- |
| **Categories** / **Exclude Categories** | Show or hide events of the selected categories. **Categories** is used only when no **Category** is selected on the Details tab. |
| **Locations** / **Exclude Locations** | Show or hide events at the selected locations. |
| **Created By** / **Speakers** | Show only events created by a user, or with the selected speakers. |
| **City** / **State** | Show only events whose location is in this city or state. |
| **Hide Past Events** | **Yes**, **No**, or **Use Configuration** (the default). |
| **Hide Children Events** | Hide the child events of [recurring events](/basic-setup/events/recurring-events). The default is **No**. |
| **Hide Full Events** | Hide events which have reached their capacity. |

### Page and Behavior

| Setting | Purpose |
| --- | --- |
| **Default Month** and **Default Year** | The month shown when the calendar opens. Leave them empty for the current month and year. |
| **Start Year** | First year offered in the year list. Years more than three years before the selected year are not listed. |
| **Link Event To Registration Form** | Clicking an event opens its registration form while registration is possible. Otherwise, it opens the event details page. |
| **Show Event Icon** | Show an icon next to event titles. An event image is shown instead when images are enabled in Configuration and the event has one. |
| **Calendar Legend Position** | Show the category color legend at the **Top** or **Bottom**. |
| **Override Fallback Menu Item** | See [Menu Items and Links to Events](/frontend-items#event-links-and-menu-routing). |
| **Intro Text** | Text above the calendar. If you select a category on the Details tab, or exactly one in **Categories**, that category's description is shown instead. |

## Calendar - Weekly Layout

| Setting | Purpose |
| --- | --- |
| **Category** (Details tab) | Show events of one category. |
| **Default Week Start Date** | The week shown when the page opens. Leave it empty for the current week. |
| **Categories** / **Exclude Categories** | Filter events by category. |
| **Locations** | Show only events at the selected locations. |

## Calendar - Daily Layout

| Setting | Purpose |
| --- | --- |
| **Category** (Details tab) | Show events of one category. |
| **Default Daily Start Date** | The day shown when the page opens. Leave it empty for today. |
| **Categories** / **Exclude Categories** | Filter events by category. |
| **Locations** | Show only events at the selected locations. |

A fixed start date stays the same until you change it, so leave it empty for a calendar which should follow the current date.

## Related Configuration

These settings in **Events Booking -> Configuration** affect the calendar:

- **Calendar Start Date**: First day of the week.
- **Show Event Time**: Show the start time next to event titles.
- **Show Event Thumb**: Use event images on the monthly calendar.
- **Display Event Using Tooltip**: Show event information when visitors point at an event.
- **Show All Days Of Multiple Days Event In Calendar**: Show a multi-day event on each of its days in the monthly layout, not only on its first day.
- **Show Calendar Legend**: Show the colors of your categories. The legend is hidden when a **Category** is selected on the Details tab.

To show a small calendar next to your content, use the [Mini Calendar module](/modules/mini-calendar).
