---
title: 'Categories Slider'
media_order: categories_slider.png
visible: true
published: true
---

This module displays event categories in a slider. To use it, create an instance of **Events Booking - Categories Slider** and publish it in a module position in your site template.

Use it to highlight categories such as workshops, conferences, or training. Add category images for a visual slider, then follow [Publish a Module](/modules#publish-a-module).

  
The module has the following parameters.

### Standard Parameters

- **Parent Category**: Choose a parent to display its immediate subcategories. Leave it at the top level to display top-level categories.
- **Categories**: Choose which categories within that parent level to display. This narrows the parent selection; it does not include categories from a different parent.
- **Exclude Categories**: Select the categories you want to hide.
- **Number Categories**: Enter how many categories to display. **0** uses the module's default limit of **1,000** categories.
- **Fallback Menu Item**: Select a fallback menu context for links, or leave **Use Default**. See [Links and Layouts](/modules#links-and-layouts).

## Display Options
- **Category Item Layout**: Choose the layout for each category.
- **Enable Hover Effect**: Choose whether to show an effect when visitors hover over a category. This setting applies only when **Category Item Layout** is set to a layout other than **Overlay**.
- **Hover Background Color**: Set the background color when a visitor hovers over a category.
- **Hover Text Color**: Set the text color when a visitor hovers over a category.

## Slider Options
1. **Theme**: Choose the theme you want to use for the slider.
2. **Arrows**: Choose whether to show navigation arrows.
3. **Pagination**: Choose whether to show pagination controls.
4. **Number Items**: Set how many slides are visible at once.
5. **Auto Play**: Choose whether the slider advances automatically.
6. **Speed**: Set the slide transition duration. Keep the default initially and check the animation after changing it.
7. **Gap**: Set the space between slides using a CSS value such as 1em.

<a id="reponsive-paramers"></a>

## Responsive Parameters

Set how many category slides are visible at different viewport widths.

- **Number Items Extra Small Viewport (less than 576px)**: Set how many slides to show on portrait phones.
- **Number Items Small Viewport (less than 768px)**: Set how many slides to show on landscape phones.
- **Number Items Medium Viewport (less than 992px)**: Set how many slides to show on tablets.
- **Number Items Large Viewport (less than 1200px)**: Set how many slides to show on desktops.

![Categories Slider](categories_slider.png "Categories Slider")

After saving, check that the expected categories appear and their links open the correct pages. Test the slider at phone and desktop widths; the responsive item counts control how many slides are visible, not how many categories are loaded.
