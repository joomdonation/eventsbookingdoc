---
title: 'Categories Slider'
media_order: categories_slider.png
visible: true
published: true
routes:
    default: "/modules/categories-slider"
taxonomy:
    category: [docs]
---

The **Events Booking - Categories Slider** module displays categories as slides, with their images, so visitors can pick the type of event they want. See [Create a Module](/modules#create-module) to add it to your site.

![Categories Slider](categories_slider.png "Categories Slider")

## Choose Which Categories Are Shown

| Setting | Purpose |
| --- | --- |
| **Parent Category** | Show the direct subcategories of this category. Leave it at the top level to show your main categories. |
| **Categories** | Show only some of them. Select categories directly under the **Parent Category**. |
| **Exclude Categories** | Hide the selected categories. |
| **Number Categories** | The maximum number of categories. The default, 0, shows up to 1,000. |

Categories are shown in their backend ordering, including categories which have no events. Use **Categories** or **Exclude Categories** to hide those. The module is not displayed if no category matches.

## Display Options

| Setting | Purpose |
| --- | --- |
| **Category Item Layout** | **Default**, **Overlay**, **Image Top**, or **Image Bottom**. The **Overlay** layout places the name on the image and has no description. |
| **Enable Hover Effect** | Highlight a category when a visitor points at it. Not available for **Overlay**. |
| **Hover Background Color** / **Hover Text Color** | Colors of the hover effect. Leave empty to use the default colors. |
| **Fallback Menu Item** | Used for the category links. See [Shared Settings](/modules#common-settings). |

Upload an image for each [category](/basic-setup/categories) to get an even look. The number of events appears with each category if **Show Number Of Events** is enabled in Configuration.

A category opens at its **Category Detail URL** if it has one. Otherwise, it opens its **Categories** menu item if there is one, or the category page.

## Slider Options

| Setting | Purpose |
| --- | --- |
| **Theme** | **Default**, **Sea Green**, or **Skye Blue**. |
| **Arrows** / **Pagination** | Show the navigation arrows, and the dots below the slider. |
| **Number Items** | Slides visible at once. The default is 3. |
| **Auto Play** | Advance the slides automatically, every five seconds. The default is **Yes**. |
| **Speed** | Duration of the slide transition in milliseconds. The default is 300. A larger number gives a slower transition. |
| **Gap** | Space between slides, as a CSS value such as `1em`. |
| **Pre Text** / **Post Text** | Text above and below the slider. |

## Responsive Settings

Set how many slides are visible on smaller screens. With the value 0, the setting of the next larger screen size applies, and finally **Number Items**.

| Setting | Screen width | Suggested value |
| --- | --- | --- |
| **Number Items Extra Small Viewport** | Less than 576px (portrait phones) | 1 |
| **Number Items Small Viewport** | Less than 768px (landscape phones) | 2 |
| **Number Items Medium Viewport** | Less than 992px (tablets) | 2 |
| **Number Items Large Viewport** | Less than 1200px (small desktops) | 3 |
