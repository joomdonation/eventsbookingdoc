---
title: Categories
media_order: 'categories_default_layout.png,categories_events_list_layout.png,categories-columns-layout.png'
---

The Categories page helps visitors browse your event catalog by topic. It lists categories; opening one leads to its events and, where shown, its subcategories. To list events directly, use [Category](/frontend-items/category) or [Upcoming Events](/frontend-items/upcoming-events).

## Choose a Layout

Create an **Events Booking** menu item using one of these types:

| Menu item type | Presentation |
| --- | --- |
| **Categories - Default Layout** | Categories with descriptions and thumbnails. |
| **Categories - Columns Layout** | Categories arranged in columns. |
| **Categories - Events List** | Categories with an event table under each category. |
| **Categories - Grid Layout** | Category cards with selectable image/text arrangements. |
| **Categories - List Layout** | Categories in a list with thumbnail positioning. |

The layout changes presentation; it does not create categories or alter their access settings. Create and publish your [categories](/basic-setup/categories) first.

### Categories - Default Layout

![Categories default layout](categories_default_layout.png)

### Categories - Columns Layout

![Categories Columns Layout](categories-columns-layout.png)

### Categories - Events List

![Categories Events List](categories_events_list_layout.png)

<a id="details-tab"></a>

## Select the Categories

1. Create the menu item and choose the layout.
2. On **Details**, leave **Category** empty to list top-level categories, or select a parent to list its immediate subcategories.
3. Under **Options**, use **Categories** to narrow that list and **Exclude Categories** to omit entries.
4. Save and open the frontend page.

For example, to list the subcategories of **Training**, select **Training** on Details. Selecting an unrelated top-level category under Options does not move it into that parent's list. Only published categories available to the visitor's access level and language are shown.

<a id="options-tab"></a>

## Common Options

| Setting | Purpose |
| --- | --- |
| **Order By** / **Order Direction** | Sort categories by Ordering, Title, or ID, in ascending or descending order. |
| **Hide Children Categories** | Control the subcategory display when a visitor opens a category from this page. This is separate from selecting the parent category on Details. |
| **Hide Children Events** | Hide child-event entries in the event lists reached from the page where that setting applies. |
| **Intro Text** | Introduce the page. When a parent category supplies the page description, check the result with that category selected. |
| **Override Fallback Menu Item** | Choose the fallback menu context for links. See [Event Links and Menu Routing](/frontend-items#event-links-and-menu-routing). |
| **Image Lazy Loading** / **Lazy Loading Start Index** | Optionally defer loading category images from the selected position. Check images when scrolling. |

## Layout-Specific Choices

- **Columns:** set **Number Columns** and, if needed, **Category Description Characters Limit**.
- **Events List:** set **Number Events Per Category**; its menu default is **20**. This limits the event list shown under each category.
- **Grid:** choose **Number Columns** and **Category Item Layout**: **Default**, **Overlay**, **Image Top**, or **Image Bottom**. Review **Show Category Description**, **Category Description Characters Limit**, and optional hover colors/effect.
- **Default** and **List:** use **Thumbnail Position** and **Show Subcategories Text** where useful.

Check the page on desktop and mobile, including a category with a long name, one with no image, and a parent with subcategories. Follow a category link and verify the event layout and menu context as well as the first page.
