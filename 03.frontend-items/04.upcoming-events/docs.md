---
title: 'Upcoming Events'
media_order: 'upcoming_events_timeline_layout.png,upcoming_events_columns_layout.png,upcoming_events_default_layout.png,upcoming_events_table_layout.png,upcoming_events_menu_parameters.png'
---

Use Upcoming Events to present the events visitors can attend next. For example, create one list for all workshops or narrow it to a venue or speaker. For an archive, use [Category](/frontend-items/category) with **Display Events Type** set to **Past Events** instead.

## Choose a Layout

Create an **Events Booking** menu item using one of these types:

| Menu item type | Presentation |
| --- | --- |
| **Upcoming Events - Timeline Layout** | Events arranged along a timeline. |
| **Upcoming Events - Default Layout** | Event summaries with images and properties. |
| **Upcoming Events - Table Layout** | Events in a table for scanning dates and details. |
| **Upcoming Events - Columns Layout** | Event summaries in columns. |
| **Upcoming Events - Grid Layout** | Event cards with display controls for descriptions, categories, and buttons. |
| **Upcoming Events - List Layout** | Event summaries with configurable image and property positions. |

### Upcoming Events - Timeline Layout

![Upcoming Events - Timeline Layout](upcoming_events_timeline_layout.png)

### Upcoming Events - Default Layout

![Upcoming Events - Default Layout](upcoming_events_default_layout.png)

### Upcoming Events - Table Layout

![Upcoming Events - Table Layout](upcoming_events_table_layout.png)

### Upcoming Events - Columns Layout

![Upcoming Events - Columns Layout](upcoming_events_columns_layout.png)

<a id="menu-parameters"></a>
<a id="details-tab"></a>

## Select the Events

1. Choose the layout and, on **Details**, optionally select **Category** to restrict the event list. Leave it empty for events across categories; this page does not list top-level categories.
2. Review category, location, and date filters under **Options**. Start with only the filters you need.
3. Set **Number Events** for the page size and save.
4. Open the page and follow an event link to check its details and registration access.

![Upcoming Events Menu Parameters](upcoming_events_menu_parameters.png)

The upcoming-event boundary follows **Show Upcoming Events** and **Show Upcoming Events Until Event End Date** in Configuration. An event can remain visible according to its start, end, or cut-off timing; visibility is separate from whether registration is still open.

<a id="options-tab"></a>

## Event Filters

| Setting | Purpose |
| --- | --- |
| **Categories** / **Exclude Categories** | Include events assigned to the chosen categories, or exclude events assigned to excluded categories. Additional event categories can also match. |
| **Locations** / **Exclude Locations** | Include or exclude events at selected venues. |
| **Created By** | Limit results to events created by the selected user. |
| **Speakers** | Select speaker assignments to match when using the Speakers feature. |
| **City** / **State** | Filter by the location's city or state. |
| **Default Duration Filter** | Set the initial visitor duration filter, such as Today, This Week, or This Year. |
| **Month** | Restrict events to the selected month. |
| **Show Events In Next Number Days** | Set a moving date window starting today. When used, it supplies the date bounds instead of the fixed From/To dates. |
| **From Date** / **To Date** | Limit event **start dates/times** to the entered bounds. They do not select every event that overlaps the range. |
| **Hide Children Events** | Hide separate child-event entries. For an event series, check the parent and its next dates after applying this option. |
| **Only Show Featured Events** | Show only featured events. |

Filters work together. A venue, date, or excluded-category restriction can remove an event even when it matches another selection. Subcategory event inclusion also depends on **Show Events From All Children Categories** in Configuration; **Hide Children Categories** controls the displayed subcategory list rather than that event-inclusion rule.

## Presentation and Event Links

- **Number Events** sets how many events appear per page; pagination provides access to additional matches.
- **Order By** selects the event sort field. Featured-first configuration can also affect the order.
- **Intro Text** introduces the menu page. Check its appearance with any selected category description.
- **Override Fallback Menu Item** and **Always Use Override Menu Item for Event Links** control link context. See [Event Links and Menu Routing](/frontend-items#event-links-and-menu-routing).

Display choices vary by layout. **Number Columns** applies to Columns and Grid. Grid offers **Event Item Layout**, description length, category colors, and register/details button controls. List/Default offer image and property positioning; Timeline offers event-capacity and availability display choices. Check the actual layout's settings rather than assuming every layout has identical options.

## Check the Result

Test a matching event and one that should be excluded, then check pagination, category filters, event links, and the mobile layout. If an event is missing, check publication, **Hidden**, viewing access, language, dates, and all active filters. A visible Register button does not remove the event's registration access or closing conditions.
