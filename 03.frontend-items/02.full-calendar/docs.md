---
title: 'Full Calendar'
media_order: full_calendar.png
---

Full Calendar displays events in an interactive calendar. Visitors can browse dates and switch between the views you enable. Choose it when users need to explore a schedule visually; the separate [Calendar](/frontend-items/calendar) menu types provide another set of monthly, weekly, and daily layouts.

![Full Calendar](full_calendar.png)

<a id="details-tab"></a>

## Create the Calendar

1. Create an **Events Booking -> Full Calendar** menu item.
2. On **Details**, optionally select **Category** to restrict the events.
3. Under **Options**, set any additional event filters and the opening month/year.
4. Under **Calendar Display Options**, enable the required view buttons and choose **Default View**.
5. Save, open the page, change dates, and follow an event link.

<a id="options-tab"></a>

## Event Selection and Links

| Setting | Purpose |
| --- | --- |
| **Categories** / **Exclude Categories** | Include or exclude events with the selected category assignments. |
| **Locations** / **Exclude Locations** | Include or exclude selected venues. |
| **Created By** / **Speakers** | Filter by event creator or speaker assignments. |
| **City** / **State** | Filter by venue address. Test the selected restriction against known events. |
| **Default Month** / **Default Year** | Choose the initial period. **Current Month** and an empty year use the current month/year. |
| **Hide Past Events** | Choose **Yes**, **No**, or **Use Configuration**. Past-event visibility also follows the site's start/end/cut-off display settings. |
| **Hide Children Events** | Hide separate child-event entries from recurring/additional dates. |
| **Hide Full Events** | Omit events that have reached capacity. This can also remove the route visitors would otherwise use to find a full event's waiting list. |
| **Show Filter Bar** | Let visitors filter the calendar by keyword, category, and location. |
| **Link Event To Registration Form** | Open a registration form instead of event details when the event supports that route. Test with your event's registration workflow. |
| **Open Event In New Tab** | Open the event link in a new browser tab. |
| **Override Fallback Menu Item** | Choose a fallback menu context for event links. See [Event Links and Menu Routing](/frontend-items#event-links-and-menu-routing). |
| **Intro Text** | Add introductory content above the calendar. |

The calendar displays only events available to the visitor under the active filters, publication, language, and viewing-access rules. Event display and permission to register are separate.

On this calendar, a **Category** selected on Details takes precedence over the **Categories** multi-selection. Leave the Details selection empty when using a set of categories under Options.

<a id="calendar-display-options"></a>

## Calendar Views

| Setting | Choices / use |
| --- | --- |
| **Show Today Button** | Offer a quick return to the current date. |
| **Show Year Button** | Enable the year view. **Number Months Per Row** controls its month arrangement. |
| **Show Month Button** / **Month View Format** | Offer **Day Grid** or **List** for the monthly view. |
| **Show Week Button** / **Week View Format** | Offer **Time Grid**, **Day Grid**, or **List** for the weekly view. |
| **Show Day Button** / **Day View Format** | Offer **Time Grid**, **Day Grid**, or **List** for the daily view. |
| **Default View** | Choose Month, Week, Day, or Year as the starting view. Keep the corresponding view enabled and check the opening result after changing its format. |
| **Show Weekends** / **Hidden Days** | Control which weekdays appear. |
| **Show None Current Dates** | Control the neighboring-month dates shown in the month grid. |
| **Show All Day Slot** | Show the all-day area in time-grid views. |

Use a list view for a compact schedule, or a time grid when the times within each day matter. Review the chosen views on a narrow screen as well as desktop.

## Date and Time Formatting

The calendar's **Event Time Format** uses calendar/Moment-style tokens. Its menu default is **HH:mm** for a 24-hour clock; **h:mm a** gives a 12-hour clock. This differs from the PHP-style **H:i** used by the main Events Booking date/time settings.

- **Slot Label Format** controls time labels on the time-grid axis; its default is **h:mm a**.
- **Slot Min Time** and **Slot Max Time** define the displayed time range, for example **08:00:00** to **18:00:00**. These are time values, not display-format patterns.
- **Title Format Month** controls the month heading, for example **MMMM YYYY**.
- **Day Header Format Week** controls weekday headings in weekly grid views, for example **ddd M/D**.

Showing event times also depends on **Show Event Time** in Configuration. Check actual headings and event times in every enabled view after changing format fields; formats and settings used by one view do not necessarily control another.

## Check the Result

Test an event with a start/end time, a multi-day event, a full event, and any recurring dates. Check the initial view, navigation, filters, times, language, and event links. Test again while logged out.

If changed events appear stale, **Disable Browser Cache** adds a changing value to event-fetch requests. Check Joomla/template caching as well; this option is specific to the calendar's event requests.
