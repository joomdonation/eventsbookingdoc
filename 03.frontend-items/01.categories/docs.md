---
title: Categories
media_order: 'categories_default_layout.png,categories_events_list_layout.png,categories-columns-layout.png'
taxonomy:
    category: [docs]
---

The Categories page is a directory of your event categories. For example, show **Conferences**, **Workshops**, and **Training Courses**, and let visitors open a category to see its events and subcategories. Choose one of the five menu item types below.

| Menu item type | How categories are displayed |
| --- | --- |
| **Categories - Default Layout** | One below the other, with title, thumbnail, and description. |
| **Categories - Columns Layout** | In several columns. |
| **Categories - List Layout** | One below the other, in a compact list style. |
| **Categories - Grid Layout** | As boxes in a grid, with a choice of box styles. |
| **Categories - Events List** | Each category followed by a table of its upcoming events. |

## Categories - Default Layout
![Categories default layout](categories_default_layout.png)

## Categories - Columns Layout
![Categories Columns Layout](categories-columns-layout.png)

## Categories - Events List

![Categories Events List](categories_events_list_layout.png)

This layout saves visitors a click, as they see the events without opening each category. Only upcoming events are listed. The columns of the table follow the **Table Layout** settings in Events Booking configuration.

<a id="details-tab"></a>

## Select the Categories

On the **Details** tab, leave **Category** empty to list top-level categories, or select a category to list its subcategories. For example, select **Training** to list **Beginner Workshops** and **Advanced Workshops**. The page then shows the selected category's name as its heading and its description at the top.

Under **Options**, you can narrow the list:

- **Categories**: Show only the selected categories. They must be at the level chosen above, so don't select subcategories if **Category** is empty.
- **Exclude Categories**: Hide the selected categories.

<a id="options-tab"></a>
<a id="options-tab-1"></a>

## Menu Settings

The settings below are specific to Events Booking. For Grid Layout, some of them are on the **Display Options** tab.

| Setting | Layouts | Purpose |
| --- | --- | --- |
| **Order By** and **Order Direction** | All | Order categories by **Ordering** (the default), **Title**, or **ID**. |
| **Hide Children Categories** | All | Hide the list of subcategories on category pages opened from here. |
| **Hide Children Events** | All | Hide the child events of [recurring events](/basic-setup/events/recurring-events) from the event counts and from the category pages opened from here. |
| **Intro Text** | All | Text at the top of the page. It is replaced by the category description when you select a **Category** on the Details tab. |
| **Image Lazy Loading** and **Lazy Loading Start Index** | All | Delay loading of images until visitors scroll to them, starting from the given position in the list. |
| **Category Description Characters Limit** | All | Shorten long descriptions. Leave it at **0** to show them in full. |
| **Number Columns** | Columns, Grid | Number of categories per row. The default is **3**. |
| **Number Events Per Category** | Events List | Number of events listed under each category. The default is **20**. |
| **Show Subcategories Text** | Default, List, Grid | Add a **Sub-categories** heading above the list when a **Category** is selected. |
| **Thumbnail Position** | Default, List | Show the category image on the **Left** or **Right**. |
| **Category Item Layout** | Grid | Choose the box style: **Default**, **Overlay**, **Image Top**, or **Image Bottom**. |
| **Show Category Description** | Grid | Show or hide descriptions. Not used by the Overlay style. |
| **Enable Hover Effect**, **Hover Background Color**, **Hover Text Color** | Grid | Highlight a box when visitors point at it. Not used by the Overlay style. |
| **Override Fallback Menu Item** | All | See [Menu Items and Links to Events](/frontend-items#event-links-and-menu-routing). |

## Related Configuration

These settings in **Events Booking -> Configuration** also affect the page:

- **Show Empty Categories**: Whether categories without events are listed.
- **Show Number Of Events**: Whether the number of events is shown next to each category name.
- **Categories Per Page**: Number of categories before the list is split into pages.

If a category is missing, check that it is published, that its **Access** level and language allow the visitor to see it, and whether it has events.
