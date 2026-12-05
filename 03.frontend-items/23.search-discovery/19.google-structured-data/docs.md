---
title: 'Google Structured Data'

routes:
    default: "/frontend-items/search-discovery/google-structured-data"
    aliases:
        - "/plugins/google-structured-data"
taxonomy:
    category: [docs]
---

Use **Events Booking - Google Structured Data** to add [event structured data](https://developers.google.com/search/docs/appearance/structured-data/event) to event lists and event details pages, so that search engines can understand your event information. It does not guarantee a special search result.

## Set Up

1. Go to **System -> Plugins**, open **Events Booking - Google Structured Data**, and enable it.
2. Optionally set **Default Organizer Name**, **Default Organizer URL**, **Default Organizer Type** (Person or Organization), and **Default Performer Name**.
3. To change these for one event, open its **Google Structured Data** tab and enter **Organizer Name**, **Organizer URL**, **Organizer Type**, or **Performer Name**. Event values take priority over the defaults.

**Show On Frontend** (default **No**) adds the tab to the frontend event submission form.

## What Is Included

- Data is only added for events whose **location has an address**, or whose location **name** is a web address (treated as an online event).
- The organizer is included only when both a name and a URL are available.
- Price and availability are included only for events with a **Price** above zero.
- The description comes from the event's meta description, or its short description.

Test a public event page with Google's [Rich Results Test](https://search.google.com/test/rich-results).
