---
title: 'Smart Search'
routes:
    default: "/frontend-items/search-discovery/smart-search"
    aliases:
        - "/plugins/smart-search"
taxonomy:
    category: [docs]
---

Use **Smart Search - Events Booking** to let visitors find your events with Joomla Smart Search.

1. Go to **System -> Plugins** and enable **Smart Search - Events Booking**.
2. Choose **Index Past Events**. The default, **No**, indexes only events which have not yet started.
3. Go to **Components -> Smart Search** and run the indexer.
4. Make sure your site has a Smart Search menu item or module, then search for the title of a test event.

Events are indexed with their main category as a search filter. After enabling the plugin or changing **Index Past Events**, rebuild the index. If you run the Joomla indexer on a schedule, it includes events as well.
