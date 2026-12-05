---
title: 'Upcoming Events'
media_order: 'upcoming_events_timeline_layout.png,upcoming_events_columns_layout.png,upcoming_events_default_layout.png,upcoming_events_table_layout.png,upcoming_events_menu_parameters.png'
taxonomy:
    category: [docs]
---

The **Upcoming Events** page lists events which are still to come. Visitors can open an event to see its details or use the registration buttons to sign up. Choose one of the six menu item types below.

| Menu item type | How events are displayed |
| --- | --- |
| **Upcoming Events - Timeline Layout** | Along a timeline, grouped by date. |
| **Upcoming Events - Default Layout** | One below the other, with image, details, and description. |
| **Upcoming Events - Table Layout** | One row per event, good for long lists. |
| **Upcoming Events - Columns Layout** | In several columns. |
| **Upcoming Events - Grid Layout** | As cards in a grid. |
| **Upcoming Events - List Layout** | One below the other, with image, summary, and properties. |

## Upcoming Events - Timeline Layout
![Upcoming Events - Timeline Layout](upcoming_events_timeline_layout.png)

Personally, I think this is the nicest layout to display upcoming events.

## Upcoming Events - Default Layout
![Upcoming Events - Default Layout](upcoming_events_default_layout.png)

## Upcoming Events - Table Layout
![Upcoming Events - Table Layout](upcoming_events_table_layout.png)

## Upcoming Events - Columns Layout
![Upcoming Events - Columns Layout](upcoming_events_columns_layout.png)

<a id="menu-parameters"></a>
<a id="details-tab"></a>

## Which Events Are Shown

On the **Details** tab, select a **Category** to list only its events, or leave it empty to list events from all categories.

An event normally stays on the list until both its start date and its cut-off date have passed. If **Show Upcoming Events Until Event End Date** is set to **Yes** in Configuration, its end date is used instead of the cut-off date.

<a id="options-tab"></a>

### Options Tab

![Upcoming Events Menu Parameters](upcoming_events_menu_parameters.png)

| Setting | Purpose |
| --- | --- |
| **Categories** / **Exclude Categories** | Show or hide events of the selected categories. |
| **Locations** / **Exclude Locations** | Show or hide events at the selected locations. |
| **Created By** / **Speakers** | Show only events created by a user, or with the selected speakers. |
| **City** / **State** | Show only events whose location is in this city or state. |
| **Default Duration Filter** | **All Dates**, **Today**, **Tomorrow**, **This Week**, **Next Week**, **This Month**, **Next Month**, **This Year**, or **Next Year**. |
| **Month** | Show only events starting in a particular month. |
| **Show Events In Next Number Days** | Show events starting within this number of days from today. It replaces **From Date** and **To Date**. |
| **From Date** / **To Date** | Show only events whose **Event Date** is within this range. |
| **Hide Children Events** | Hide the child events of [recurring events](/basic-setup/events/recurring-events). While later dates remain, a parent event which has started shows the date of its next child event. The default is **No**. |
| **Only Show Featured Events** | Show featured events only. |
| **Order By** and **Order Direction** | Order events by **Event Date** (the default), **Event Title**, **Cut Off Date**, or **Ordering**. With the default **ASC** direction, the soonest event comes first when ordered by date. Choose **DESC** to reverse the order. |
| **Number Events** | Number of events per page. |
| **Override Fallback Menu Item** and **Always Use Override Menu Item for Event Links** | See [Menu Items and Links to Events](/frontend-items#event-links-and-menu-routing). |

For example, to promote this month's workshops on your homepage, select your **Workshops** category and set **Default Duration Filter** to **This Month**.

### Display Settings

These settings are on the **Display Options** tab of the menu item. Which of them are available depends on the layout.

| Setting | Layouts | Purpose |
| --- | --- | --- |
| **Intro Text** | All | Text at the top of the page. When it is empty, the description of the category selected on the Details tab is shown, unless you have entered a general **Intro Text** under **Emails & Messages**. |
| **Image Lazy Loading** and **Lazy Loading Start Index** | All | Delay loading of images until visitors scroll to them. |
| **Event Image Type** | Default, List, Timeline | Use the **Thumbnail** or the **Large Image**. |
| **Thumbnail Position** | Default, List, Timeline | Image on the **Left** or **Right**. |
| **Event Properties Position** | Default, List | Place date, location, price, and other properties at the **Right**, **Top**, or **Bottom**, or hide them. |
| **Number Columns** | Columns, Grid | Number of events per row. |
| **Show End Time** | Table | Show the time an event ends. |
| **Show Categories**, **Show Capacity**, **Show Registered**, **Show Available Place** | Timeline | Show this additional information. |

Grid Layout has its own settings for the style of the cards, their colors, the short description, category name, and buttons.

## Related Configuration

Some settings in **Events Booking -> Configuration** apply to these pages as well, for example **Display Featured Events On Top**, **Show Search Bar**, **Events Per Page**, and the columns shown in Table Layout.

If an event is missing, check its dates, the menu filters, and that the event and its category are published and visible to the visitor. To list past events, use a [Category](/frontend-items/category) menu item. To show upcoming events beside your content, use the [Upcoming Events module](/modules/upcoming-events).
