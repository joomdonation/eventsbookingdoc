---
title: 'Link To Event Or Registration Form Of Old Event'
published: true
---

If an event link opens the wrong or deleted event, inspect its destination and the menu used to build it.

1. Go to **Events Booking -> Tools -> Purge URLs**, reopen the event list and test the link again.
2. Under **Configuration -> SEF Router Settings**, review **Insert Event ID**. Including the ID helps distinguish events with the same name/alias. Changing this setting changes event URLs, so review existing links when applying it.
3. Review the event/category menu items and their fallback routing settings. A fallback menu item and an always-use override serve different purposes; see [Event Links and Menu Routing](/frontend-items#event-links-and-menu-routing).

If the problem remains, provide both the incorrect URL and the intended event ID. See [Tools](/tools#purge-urls) for URL-cache maintenance.
