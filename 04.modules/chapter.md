---
title: Modules
---

Publish Events Booking modules in your Joomla template’s module positions to display events, offer search, or help visitors browse by category or location.

## Publish a Module

1. Go to **Content -> Site Modules** and create a module of the required Events Booking type, or edit an existing instance.
2. Give it a title, select a module position supported by your template, and set **Status** to **Published**.
3. Under **Menu Assignment**, choose the pages where it should appear. Check its **Access** and **Language** as well.
4. Configure its Events Booking options, save, and open an assigned page on the frontend.

Start with unrestricted event filters, then narrow them after the module displays the expected content. A published module still needs a visible template position and matching menu assignment.

### Links and Layouts

Many modules have a **Fallback Menu Item** selector. Leave it at **Use Default** unless you need a particular Events Booking menu context. This is a menu selection, not a field for entering a raw menu ID. Event links can still use an existing menu item for the event or its category; selecting a fallback does not force every event URL to use it. See [Event Links and Menu Routing](/frontend-items#event-links-and-menu-routing).

The Mini Calendar and Cart pages explain their specific menu-context choices. After changing routing, test the destination and which modules appear there.

Where a module offers layouts under **Advanced -> Layout**, choose the layout there and then review its display options. Layout-dependent controls may appear only after you save or change the layout.

## In This Chapter

- [Upcoming Events](/modules/upcoming-events) - Display a filtered event list using compact or card layouts.
- [Mini Calendar](/modules/mini-calendar) - Show a month and link dates to their events.
- [Map](/modules/events-map) — Show event locations on a map.
- [Categories Slider](/modules/categories-slider) - Let visitors browse categories in a slider.
- [Advanced Events Slider](/modules/advanced-events-slider) - Display filtered events in a slider.
- [Search](/modules/search) — Let visitors search by keyword, category, or location.
- [Categories](/modules/categories) — Let visitors browse events by category.
- [Locations](/modules/locations) — Let visitors browse events by venue.
- [Cities](/modules/cities) — Let visitors browse events by city.
- [States](/modules/states) — Let visitors browse events by state.
- [Cart](/modules/cart) — Show selected events and link to checkout.

To embed an Events Booking page rather than one of these purpose-built modules, see [Easy View Module](/advanced-features/easy-view-module).
