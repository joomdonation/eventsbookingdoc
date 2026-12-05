---
title: 'Content - Event'
media_order: content_event.png
routes:
    default: "/frontend-items/article-embedding/content-event"
    aliases:
        - "/plugins/content-event"
taxonomy:
    category: [docs]
---

Use **Content - Events Booking Event** to show an event's details inside a Joomla article, or another page which runs Joomla content plugins, such as a K2 item. See the [online demo](https://demo.joomdonation.com/eventsbooking/features/other-features/event-in-article).

1. Go to **System -> Plugins** and enable **Content - Events Booking Event**.
2. In the content, enter `{ebevent ID_OF_EVENT}`, replacing `ID_OF_EVENT` with the event ID. For example:

```
{ebevent 1}
```

3. Save and view the page on the frontend.

![Content Event Plugin](content_event.png)

Nothing is shown if the event does not exist or is unpublished. When editing content in the administrator area, you can also enable the **Button - Event** editor plugin and use the **EB Event** button to choose an event.
