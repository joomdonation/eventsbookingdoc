---
title: Modules
routes:
    default: "/modules"
taxonomy:
    category: [docs]
---

Events Booking modules show events, search forms, maps, and browsing lists in the positions of your Joomla template, for example in a sidebar or on the homepage. They are installed together with Events Booking.

## Choose a Module

| To... | Module name in Joomla | Guide |
| --- | --- | --- |
| List upcoming, past, or all events | **Events Booking - Upcoming Events** | [Upcoming Events](/modules/upcoming-events) |
| Show a small monthly calendar | **Events Booking - Mini Calendar** | [Mini Calendar](/modules/mini-calendar) |
| Show event locations on a map | **Events Booking - Map** | [Map](/modules/events-map) |
| Show categories in a slider | **Events Booking - Categories Slider** | [Categories Slider](/modules/categories-slider) |
| Show events in a slider | **Events Booking - Advanced Events Slider** | [Advanced Events Slider](/modules/advanced-events-slider) |
| Let visitors search for events | **Events Booking - Search Events** | [Search](/modules/search) |
| Browse events by category | **Events Booking - Event Categories** | [Categories](/modules/categories) |
| Browse events by location | **Events Booking - Events By Location** | [Locations](/modules/locations) |
| Browse events by city | **Events Booking - Events By City** | [Cities](/modules/cities) |
| Browse events by state | **Events Booking - Events By State** | [States](/modules/states) |
| Show the contents of the shopping cart | **Events Booking - Cart Module** | [Cart](/modules/cart) |
| Show the latest registrations in the administrator area | **Events Booking - Latest Registrants** | [Latest Registrants](/modules/latest-registrants) |

To display a whole Events Booking page, such as a full calendar, in a module position, use the [Easy View Module](/frontend-items/modules/easy-view-module).

<a id="create-module"></a>

## Create a Module

1. Go to **Content -> Site Modules** and click **New**.
2. Select the module, using the names in the table above.
3. Enter a **Title**, then choose the settings of the module.
4. Choose a **Position** of your template and set **Status** to **Published**.
5. On the **Menu Assignment** tab, choose the pages on which the module appears. Check **Access** too.
6. Click **Save**, then open one of those pages on the frontend.

<a id="common-settings"></a>

## Settings Shared by Several Modules

Not every module has all of these settings.

| Setting | Purpose |
| --- | --- |
| **Fallback Menu Item** | The menu item used to build links when no menu item fits better. You can select a **Categories**, **Category**, **Calendar**, **Full Calendar**, **Upcoming Events**, or **Search** menu item. With **Use Default**, Events Booking uses the **Default Menu Item** from its Configuration, or finds a suitable menu item itself. It affects the address of the linked page, and which modules and template style appear there. See [Menu Items and Links to Events](/frontend-items#event-links-and-menu-routing). |
| **Pre Text** and **Post Text** | Your own text above and below the content of the module. |
| **Layout** (**Advanced** tab) | Choose one of the layouts of the module, or a layout override of your template. The Search module has its own **Module Layout** setting instead. |
| **Show On Pages** (**Advanced** tab) | Show or hide the module on particular Events Booking or other component pages. See below. |
| **Caching** (**Advanced** tab) | Standard Joomla module caching. Select **No caching** if the content must always be current, or depends on the visitor. |

### Show or Hide a Module on Certain Pages

**Menu Assignment** works with menu items. Use **Show On Pages** when you need to show or hide a module by the type of page, even if that page has no menu item of its own.

Enter a component followed by its view names. Separate views with commas, and components with semicolons. To show the module **only** on those pages, enter for example:

```text
com_eventbooking:category,event
```

This shows the module on Events Booking category and event details pages only. To show it everywhere **except** on certain pages, start the value with `!`:

```text
!com_eventbooking:event,register; com_content:article
```

This hides the module on Events Booking event details and registration pages, and on Joomla articles. The module can only appear on pages selected in **Menu Assignment**. Leave the field empty to show it on all of them.
