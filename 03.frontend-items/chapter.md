---
taxonomy:
    category: [docs]
title: "Displaying Events"
---

# Displaying Events

Use Events Booking menu items to display events and registration pages on your site. Visitors can browse events, register, and view their registration history.

## Choose a Page

| To let visitors... | Use |
| --- | --- |
| Browse a directory of categories | [Categories](/frontend-items/categories) |
| See events on an interactive calendar | [Full Calendar](/frontend-items/full-calendar) |
| See events on a monthly, weekly, or daily calendar | [Calendar](/frontend-items/calendar) |
| See what is coming up | [Upcoming Events](/frontend-items/upcoming-events) |
| Browse the events of one category, including past events | [Category](/frontend-items/category) |
| Read about one event | [Event Details](/frontend-items/event-details) |
| Go straight to the registration form of an event | [Registration Form](/frontend-items/registration-form) |
| Review their own registrations | [Registration History](/frontend-items/registration-history) |
| See who has registered | [Display Registrants List](/frontend-items/display-registrants-list) |
| See who is waiting for a place | [Display Waiting List](/frontend-items/display-waiting-list) |

## Create a Menu Item

1. Open the menu in which you want to add the page, under **Menus** in the Joomla administrator area, and click **New**.
2. Enter a **Title**, such as **Upcoming Workshops**.
3. For **Menu Item Type**, click **Select**, expand **Events Booking**, and choose a type.
4. Choose the category or event if the type asks for one, then adjust the other settings. Settings are on the **Details** tab and the tabs next to it, such as **Options** or **Display Options**.
5. Click **Save**, then open the page on the frontend.

If you don't want the page to appear in your navigation, create the menu item in a menu which no menu module displays.

<a id="event-links-and-menu-routing"></a>

## Menu Items and Links to Events

The menu item used for an event link affects the page's address, active menu item, and modules. When Events Booking builds a link to an event's details, it uses:

1. A menu item which links directly to that event, if there is one.
2. Otherwise, a menu item for the event's main category (or one of its parent categories), such as a **Category** menu item.
3. Otherwise, the menu item of the page the visitor is on.

Several menu types let you change the last choice with **Override Fallback Menu Item**. For example, if your upcoming events list is on the homepage, select another menu item there so event pages don't open with the homepage's modules. Category and Upcoming Events menu items also have **Always Use Override Menu Item for Event Links**, which skips the first two steps.

## More Ways to Display Events

- [Modules](/modules), including [Easy View](/modules/easy-view-module), display events in template positions.
- [Article Embedding](/frontend-items/article-embedding) places Events Booking content inside articles.
- [Attendee Lists](/frontend-items/attendee-lists) groups public registrant and waiting-list display options.
- [Search & Discovery](/frontend-items/search-discovery) covers Smart Search and structured data.
