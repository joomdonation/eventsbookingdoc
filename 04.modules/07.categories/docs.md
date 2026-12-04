---
title: Categories
media_order: mod_eb_categories.png
visible: true
---

Visitors can select a category in this module to see its events. To use it, create an instance of **Events Booking - Event Categories** and publish it in a module position in your site template.

Use it as a category navigation list, or choose a visual layout where more space is available. Create and publish your [categories](/basic-setup/categories) first, then follow [Publish a Module](/modules#publish-a-module).

![Events Booking - Event Categories](mod_eb_categories.png)
  
## Module Parameters

- **Parent Category**: Select a parent to display its immediate subcategories. Leave it at the top level to display top-level categories.
- **Categories**: Select only the categories you want from that parent level. Leaving this empty does not remove the Parent Category restriction.
- **Exclude Categories**: Hide selected categories from that level.
- **Number Categories**: Set a maximum number to display. **0** uses the module's default limit of **1,000** categories.
- **Category Item Layout**: Choose the card presentation when using the grid layout. The supplied choices are **Default**, **Overlay**, **Image Top**, and **Image Bottom**.
- **Enable Hover Effect**, **Hover Background Color**, **Hover Text Color**: Adjust card hover styling where supported by the selected item layout.
- **Fallback Menu Item**: Choose a fallback menu context for category links, or leave **Use Default**. See [Links and Layouts](/modules#links-and-layouts).

The supplied layouts under **Advanced -> Layout** are **default** and **grid**. Check a category link after saving. If a category is missing, check its parent, publication, access and language, then the module's include/exclude selections.
