---
title: 'Full Calendar'
media_order: full_calendar.png
taxonomy:
    category: [docs]
---

Full Calendar displays events using FullCalendar (https://fullcalendar.io). Visitors can switch between year, month, week, and day views and move through dates without reloading the page.

![Full Calendar](full_calendar.png)

Create an **Events Booking** menu item of type **Full Calendar**. The settings below are specific to Events Booking.

<a id="details-tab"></a>

## Details Tab

- **Category**: Select a category to display only events from that category. Leave it empty to display events from all categories.

<a id="options-tab"></a>

## Options Tab

### Which Events Are Shown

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
| **Link Event To Registration Form** | Clicking an event opens its registration form while registration is possible. Otherwise, it opens the event details page. |
| **Open Event In New Tab** | Keep the calendar open while visitors read about an event. |
| **Show Filter Bar** | Let visitors filter by keyword, category, and location. The category list is hidden when a **Category** is selected on the Details tab, and the location list is hidden when the menu item selects locations. |
| **Override Fallback Menu Item** | See [Menu Items and Links to Events](/frontend-items#event-links-and-menu-routing). |
| **Intro Text** | Text above the calendar. |

## Calendar Display Options Tab

| Setting | Purpose |
| --- | --- |
| **Show Today Button** | Button to return to today. |
| **Show Year Button** and **Number Months Per Row** | Offer a year view, and set how many months are placed side by side. |
| **Show Month Button** and **Month View Format** | Offer a month view as a **Day Grid** or a **List**. |
| **Show Week Button** and **Week View Format** | Offer a week view as a **Time Grid**, **Day Grid**, or **List**. |
| **Show Day Button** and **Day View Format** | Offer a day view as a **Time Grid**, **Day Grid**, or **List**. |
| **Default View** | Open in **Month**, **Week**, **Day**, or **Year** view. Enable the button of the view you choose. |
| **Show Weekends** and **Hidden Days** | Remove weekends or particular days of the week. |
| **Show None Current Dates** | Show the days of the previous and next months in the month grid. |
| **Show All Day Slot** | Show the all-day row in time grid views. Events starting at 00:00 are treated as all-day events, so enable this if you have such events and use a time grid. |
| **Slot Min Time** and **Slot Max Time** | First and last time shown in time grid views, for example **08:00:00** and **20:00:00**. |
| **Disable Browser Cache** | Make the browser always fetch current events. Use it if visitors see outdated data. |

### Date and Time Formats

These settings use [Moment.js format codes](https://momentjs.com/docs/#/displaying/), not the PHP date formats used elsewhere in Joomla.

| Setting | Applies to | Default |
| --- | --- | --- |
| **Event Time Format** | Time shown with each event. | **HH:mm** (24-hour). Enter **h:mm a** for the 12-hour format. |
| **Slot Label Format** | Times down the side of time grid views. | **h:mm a** |
| **Title Format Month** | Calendar title in month view. | **MMMM YYYY** |
| **Title Format Week** | Calendar title in week view. | **MMM D YYYY** |
| **Day Header Format Week** | Column headings in week view. | **ddd M/D** |
| **Title Format Day** | Calendar title in day view. | **MMMM D YYYY** |
| **List Day Format** | Left side of the day headings in list views. | **dddd** |
| **List Day Side Format** | Right side of the day headings in list views. | **MMMM D, YYYY** |

While **Title Format Week** or **List Day Side Format** keeps its default value, the calendar formats those dates to suit the visitor's language. Enter a different value to use your own format.

## Related Configuration

In **Events Booking -> Configuration**, **Calendar Start Date** sets the first day of the week, **Show Event Time** controls whether times are shown, and **Display Event Using Tooltip** shows event information when visitors point at an event. Events use the colors set on their main category.

If an event is missing, check the menu filters, **Hide Past Events**, and that the event and its category are published and visible to the visitor. To place the calendar in a module position, see [Easy View Module](/frontend-items/modules/easy-view-module).
