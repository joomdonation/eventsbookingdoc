---
title: Categories
media_order: mod_eb_categories.png
visible: true
routes:
    default: "/modules/categories"
taxonomy:
    category: [docs]
---

The **Events Booking - Event Categories** module lists categories. Visitors select one to see its events. See [Create a Module](/modules#create-module) to add it to your site.

![Events Booking - Event Categories](mod_eb_categories.png)

Select the **Default** or **Grid** layout with **Layout** on the **Advanced** tab. **Default** is a simple list of links. **Grid** shows categories as boxes with their images.

## Choose Which Categories Are Shown

| Setting | Purpose |
| --- | --- |
| **Parent Category** | Show the direct subcategories of this category. Leave it at the top level to show your main categories. |
| **Categories** | Show only some of them. Select categories directly under the **Parent Category**. |
| **Exclude Categories** | Hide the selected categories. |
| **Number Categories** | The maximum number of categories. The default, 0, shows up to 1,000. |
| **Fallback Menu Item** | Used for the category links. See [Shared Settings](/modules#common-settings). |

Categories are shown in their backend ordering. The module is not displayed if no category matches.

## Grid Settings

| Setting | Purpose |
| --- | --- |
| **Number Columns** | Number of columns: 2 (default), 3, 4, or 6. |
| **Category Item Layout** | **Default**, **Overlay**, **Image Top**, or **Image Bottom**. |
| **Enable Hover Effect** | Highlight a category when a visitor points at it. Not available for **Overlay**. |
| **Hover Background Color** / **Hover Text Color** | Colors of the hover effect. |

## Related Configuration Settings

- **Show Number Of Events** displays the number of events with each category, including events of its subcategories.
- **Show Empty Categories** applies to the **Default** layout. When it is disabled, categories without events are left out, so the list can be shorter than **Number Categories**. The **Grid** layout always shows them.
- **Hide Past Events** controls whether past events are counted.

To let visitors browse categories as slides, use the [Categories Slider](/modules/categories-slider).
