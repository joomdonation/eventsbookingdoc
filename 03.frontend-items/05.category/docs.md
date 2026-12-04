---
title: Category
media_order: 'upcoming_events_timeline_layout.png,upcoming_events_columns_layout.png,upcoming_events_default_layout.png,upcoming_events_table_layout.png,category_menu_options.png'
---

The Category page lists events from a selected category. Use it for a section such as **Training**, or create an archive of past events. Visitors can also reach it by following a category link from a [Categories](/frontend-items/categories) page or module.

## Choose a Layout

Create an **Events Booking** menu item with one of these types:

| Menu item type | Presentation |
| --- | --- |
| **Category - Timeline Layout** | Events arranged along a timeline. |
| **Category - Default Layout** | Event summaries with images and properties. |
| **Category - Table Layout** | Events in a table. |
| **Category - Columns Layout** | Event summaries in columns. |
| **Category - Grid Layout** | Event cards with description, category, price, and button controls. |
| **Category - List Layout** | Event summaries with configurable image and property positions. |

### Category - Timeline Layout

![Category - Timeline Layout](upcoming_events_timeline_layout.png)

### Category - Default Layout

![Category - Default layout](upcoming_events_default_layout.png)

### Category - Table Layout

![Category - Table layout](upcoming_events_table_layout.png)

### Category - Columns Layout

![Category - Columns layout](upcoming_events_columns_layout.png)

<a id="menu-parameters"></a>
<a id="details-tab"></a>

## Select a Category and Event Period

1. On the menu item's **Details** tab, select **Category**. This selects events; it does not turn the page into a top-level category directory.
2. Under **Options**, choose **Display Events Type**.
3. Add only the extra filters you need, then save and inspect the frontend page.

| Display Events Type | Use |
| --- | --- |
| **Use Global** | Follow **Hide Past Events** in Configuration. |
| **All Events** | Include past and upcoming events, subject to other filters. |
| **Upcoming Events** | Use the upcoming-event visibility rules configured for the site. |
| **Past Events** | Include events whose start and, when present, end are in the past. |

For example, choose **Past Events** for a workshop archive. Clear conflicting future date or duration filters. Showing an event in an archive does not reopen registration.

Upcoming visibility also depends on **Show Upcoming Events** and **Show Upcoming Events Until Event End Date** in Configuration. Do not use the event's visibility as a substitute for its registration start/cut-off settings.

<a id="options-tab"></a>

## Filters and Subcategories

![Category Menu Options](category_menu_options.png)

| Setting | Purpose |
| --- | --- |
| **Categories** / **Exclude Categories** | Add category selections or exclude matching assignments. Both the event's main and additional category assignments can match. |
| **Locations** / **Exclude Locations** | Include or exclude events at selected venues. |
| **Created By** / **Speakers** | Restrict events to their creator or selected speaker assignments. |
| **City** / **State** | Match the location's city or state. |
| **Default Duration Filter** | Set the initial duration selection, including Today, This Week, This Month, or This Year. |
| **Month** | Restrict event start dates to a selected month. |
| **From Date** / **To Date** | Bound event **start dates/times**. This is not an overlap search for all multi-day events spanning the range. |
| **Only Show Featured Events** | Limit the list to featured events. |
| **Hide Children Events** | Hide separate child-event entries generated for recurring/additional dates. |
| **Hide Children Categories** | Hide the subcategory list above the events. This does not itself exclude events assigned to subcategories. |

**Show Events From All Children Categories** in Configuration controls whether selecting a category includes its descendants' events. The **Categories** multi-selection adds category matches to the chosen category; use one selection approach initially so the result is easy to check. Exclusions and the other active filters can still remove a matching event.

## Presentation and Links

- **Order By** and **Order Direction** control event ordering, with **Use Configuration** available. Featured-first configuration can also affect the order.
- **Number Events** sets the page size; pagination gives access to additional matches.
- **Intro Text** introduces the menu page. Check it together with the category description on the frontend.
- **Override Fallback Menu Item** and **Always Use Override Menu Item for Event Links** control the menu context of event links. See [Event Links and Menu Routing](/frontend-items#event-links-and-menu-routing).

Layout settings differ. **Columns** and **Grid** offer **Number Columns**. Grid provides its own card display controls, including **Show Price**, description length, and register/details buttons. List/Default offer image and property positioning. Timeline can show capacity, registered numbers, and available places. Use the settings shown for your chosen layout.

Check matching and excluded events, pagination, mobile display, and links to event details. Test as an ordinary visitor to catch access or language restrictions hidden by an administrator login.
