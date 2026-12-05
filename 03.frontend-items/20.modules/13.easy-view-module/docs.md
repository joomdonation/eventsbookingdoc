---
title: 'Easy View Module'
published: true
routes:
    default: "/frontend-items/modules/easy-view-module"
    aliases:
        - "/advanced-features/easy-view-module"
taxonomy:
    category: [docs]
---

Use **Events Booking - Easy View** to display an Events Booking page in a module position, for example a calendar or a list of upcoming events beside your site's other content. The module displays the page selected by an Events Booking menu item, using that menu item's settings.

## Set up the module

1. Create an Events Booking menu item for the page you want, such as a full calendar or an upcoming events list. Choose the category, event, layout, and other options in the menu item.
2. If you don't want a visible link to this page, create the item in a menu which no menu module displays. The menu item must be published.
3. Go to **Content -> Site Modules**, click **New**, and select **Events Booking - Easy View**.
4. Set **Menu Item** to the item you created.
5. Choose the template position, menu assignment, and access level, then publish the module.
6. Open a page where the module appears and check its content and links.

To change what the module displays, edit the menu item. For example, select particular categories in an upcoming events menu item to limit the events in the module.

## Query String

Leave **Query String** empty for normal use. It passes extra request values to the displayed page, in the format `name1=value1&name2=value2`, and these override the values from the menu item. For example, `id=3` replaces the ID selected in the menu item.

## Older View module

For older sites which use the **Events Booking - View** module, see [EB View Module](/advanced-features/eb-view-module).
