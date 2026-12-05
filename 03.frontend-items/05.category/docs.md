---
title: Category
media_order: 'upcoming_events_timeline_layout.png,upcoming_events_columns_layout.png,upcoming_events_default_layout.png,upcoming_events_table_layout.png,category_menu_options.png'
taxonomy:
    category: [docs]
---

The **Category** page lists the events of a category, with its description and subcategories. Visitors can reach it from the Categories page, a menu item, or the Categories module. They can then open an event to see its details or use the registration buttons to sign up. Choose one of the six menu item types below.

| Menu item type | How events are displayed |
| --- | --- |
| **Category - Timeline Layout** | Along a timeline, grouped by date. |
| **Category - Default Layout** | One below the other, with image, details, and description. |
| **Category - Table Layout** | One row per event, good for long lists. |
| **Category - Columns Layout** | In several columns. |
| **Category - Grid Layout** | As cards in a grid. |
| **Category - List Layout** | One below the other, with image, summary, and properties. |

When visitors reach a category without a menu item of its own, for example from the Categories page, the **Layout** selected in the [category settings](/basic-setup/categories) is used.

## Category - Timeline Layout
![Category - Timeline Layout](upcoming_events_timeline_layout.png)

Personally, I think this is the nicest layout to display events from a category.

## Category - Default Layout
![Category - Default layout](upcoming_events_default_layout.png)

## Category - Table Layout
![Category - Table layout](upcoming_events_table_layout.png)

## Category - Columns Layout
![Category - Columns layout](upcoming_events_columns_layout.png)

<a id="menu-parameters"></a>
<a id="details-tab"></a>

## Which Events Are Shown

On the **Details** tab, select the **Category** to display. If you leave it empty, events from all categories are listed. Set **Show Events From All Children Categories** in Configuration to decide whether events of its subcategories are included.

<a id="options-tab"></a>

### Display Events Type

This setting, at the top of the **Options** tab, decides which period the page covers.

| Value | Events shown |
| --- | --- |
| **Use Global** | Follows **Hide Past Events** in Configuration. The option shows the current result, for example **Use Global (Upcoming Events)**. |
| **All Events** | Both past and upcoming events. |
| **Upcoming Events** | Only events which are still to come, as on the [Upcoming Events](/frontend-items/upcoming-events) page. |
| **Past Events** | Only events whose start date, and end date if set, have passed. |

For example, create a menu item with **Past Events** and order it by date, newest first, to give visitors an archive of previous conferences.

### Other Options

![Category Menu Options](category_menu_options.png)

| Setting | Purpose |
| --- | --- |
| **Categories** / **Exclude Categories** | Add events of other categories to the page, or hide events of the selected categories. |
| **Locations** / **Exclude Locations** | Show or hide events at the selected locations. |
| **Created By** / **Speakers** | Show only events created by a user, or with the selected speakers. |
| **City** / **State** | Show only events whose location is in this city or state. |
| **Default Duration Filter** | **All Dates**, **Today**, **Tomorrow**, **This Week**, **Next Week**, **This Month**, **Next Month**, **This Year**, or **Next Year**. |
| **Month** | Show only events starting in a particular month. |
| **From Date** / **To Date** | Show only events whose **Event Date** is within this range. |
| **Hide Children Events** | Hide the child events of [recurring events](/basic-setup/events/recurring-events). The default is **No**. |
| **Only Show Featured Events** | Show featured events only. |
| **Order By** | **Use Configuration**, **Event Title**, **Event Date**, **Cut Off Date**, or **Ordering**. |
| **Order Direction** | **Use Configuration**, **ASC**, or **DESC**. |
| **Number Events** | Number of events per page. |
| **Override Fallback Menu Item** and **Always Use Override Menu Item for Event Links** | See [Menu Items and Links to Events](/frontend-items#event-links-and-menu-routing). |

### Display Settings

These settings are on the **Display Options** tab of the menu item. Which of them are available depends on the layout.

| Setting | Layouts | Purpose |
| --- | --- | --- |
| **Hide Children Categories** | All | Hide the list of subcategories above the events. |
| **Intro Text** | All | Text at the top of the page, used instead of the category description. A general **Intro Text** entered under **Emails & Messages** also replaces the description on pages opened from a Category menu item. |
| **Image Lazy Loading** and **Lazy Loading Start Index** | All | Delay loading of images until visitors scroll to them. |
| **Event Image Type** | Default, List, Timeline | Use the **Thumbnail** or the **Large Image**. |
| **Thumbnail Position** | Default, List, Timeline | Image on the **Left** or **Right**. |
| **Event Properties Position** | Default, List | Place date, location, price, and other properties at the **Right**, **Top**, or **Bottom**, or hide them. |
| **Number Columns** | Columns, Grid | Number of events per row. |
| **Show End Time** | Table | Show the time an event ends. |
| **Show Categories**, **Show Capacity**, **Show Registered**, **Show Available Place** | Timeline | Show this additional information. |

Grid Layout has its own settings for the style of the cards, their colors, the short description, category name, price, and buttons.

If an event is missing, check **Display Events Type**, the other filters, and that the event and category are published and visible to the visitor.
