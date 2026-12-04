---
title: 'Easy View Module'
published: true
---

Use **Events Booking - Easy View** to display an Events Booking page in a module position, such as a calendar beside your site's other content. The module uses an Events Booking menu item to select the view and its settings. That menu item can be hidden from navigation.

## Set up the module

1. Create an Events Booking menu item for the view you want, such as **Full Calendar**, an **Upcoming Events** layout, or **Individual Registration Form**. Choose the category, event, filters, and other settings in that menu item.
2. If visitors do not need a navigation link to the page, place the item in a menu that is not displayed by a menu module. Keep the menu item published.
3. Go to **Content -> Site Modules** and create an **Events Booking - Easy View** module.
4. Set **Menu Item** to the item you created.
5. Choose a template position, publish the module, and set its menu assignment and access level.
6. Open a page where the module is assigned and check the displayed content and its links.

To change the events or layout displayed by the module, edit the selected menu item's settings. For example, select particular categories in an Upcoming Events menu item to limit the module to those events.

## Additional settings

- **Query String** passes additional request values to the embedded view. Leave it empty for normal setup through the menu item. Use it only when you need a specific supported request parameter.
- **Show On Pages** can restrict the module to component views, using the syntax described beside that setting. Joomla's module menu assignment still controls which menu items show the module.

For older installations using **Events Booking - View**, see the version-scoped [EB View Module](/advanced-features/eb-view-module) guide.
