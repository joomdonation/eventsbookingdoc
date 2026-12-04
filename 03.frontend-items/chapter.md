---
title: 'Frontend Items'
taxonomy:
    category:
        - docs
---

### Chapter 3

# Frontend Items

Use Events Booking menu items to display your event calendar, event lists, registration forms, and customers' registration history. Start with one event listing or calendar, then add direct links where they help visitors.

## Choose a Page

- [Categories](/frontend-items/categories) - Let visitors choose a category before browsing its events.
- [Full Calendar](/frontend-items/full-calendar) - Offer an interactive calendar with month, week, day, list, and optional year views.
- [Calendar](/frontend-items/calendar) - Use the separate monthly, weekly, or daily calendar layouts.
- [Upcoming Events](/frontend-items/upcoming-events) - List upcoming events across your selected categories and locations.
- [Category](/frontend-items/category) - Display events in a category, including an archive of past events if needed.
- [Event Details](/frontend-items/event-details) - Link directly to one event's information and registration buttons.
- [Registration Form](/frontend-items/registration-form) - Link directly to an event's individual or group form.
- [Registration History](/frontend-items/registration-history) - Give logged-in customers access to their bookings and available documents.
- [Display Registrants List](/frontend-items/display-registrants-list) - Choose who can see attendee information and which fields are displayed.
- [Display Waiting List](/frontend-items/display-waiting-list) - Display waiting applicants using the same viewing permission and public-field controls.

Event submission and staff management pages are covered in [Frontend Management](/frontend-management). Use [modules](/modules) when the display should appear in a template position alongside other content.

## Create and Check a Menu Item

1. In Joomla's menu manager, create a menu item in the required menu.
2. Choose an **Events Booking** menu item type and select a category or event where required.
3. Review the page's filters and layout settings, give it a title, and publish it with the appropriate **Access** and language.
4. Open it as an ordinary visitor. Check the results, follow an event link, and test registration where offered.

A menu item does not publish an event or change its viewing or registration access. If an event is missing, check publication, **Hidden**, category and event access, language, dates, and the menu's filters. Viewing an event and being allowed to register are separate decisions.

## Event Links and Menu Routing

The active Joomla menu item affects the URL, assigned modules, and page settings when a visitor opens an event.

Where available, **Override Fallback Menu Item** selects the fallback menu item for generated links. Events Booking normally looks for a suitable menu item linked to the event or its category first. The selected fallback is used when no matching route is found; leave it empty to use the current page as the fallback.

Category and Upcoming Events menu items also offer **Always Use Override Menu Item for Event Links**. Enable it only when event links should always use the selected override instead of a matching event/category menu item. Select the fallback menu item first. A homepage event listing is one practical use: visitors can open event details under another menu item with the intended module assignments.

These settings control link routing, not event filtering or access. Test a link to an event that already has its own menu item as well as one that does not. Calendar pages offer the fallback selection; do not assume every page or module has the additional always-use option.
