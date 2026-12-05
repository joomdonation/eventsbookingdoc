---
title: 'Content Speakers'
published: true
routes:
    default: "/frontend-items/article-embedding/content-speakers"
    aliases:
        - "/plugins/content-speakers"
taxonomy:
    category: [docs]
---

Use **Content - Events Booking Speakers** to display speakers in a Joomla article or another place which runs content plugins, such as a **Custom** module with **Prepare Content** set to **Yes**. Enter the speakers first with the [Speakers](/features/event-content/speakers) feature.

1. Go to **System -> Plugins** and enable **Content - Events Booking Speakers**.
2. In the content, enter `{ebspeakers ID_OF_EVENT}`, replacing `ID_OF_EVENT` with the event ID, or `0` for all speakers:

```
{ebspeakers 1}
```

Displays the speakers of the event with ID 1.

```
{ebspeakers 0}
```

Displays all published speakers.

The plugin has its own **Layout** setting, **Default** or **Slider**, with slider and responsive settings. If nothing appears, check that the event has speakers assigned to it. Child events which only inherit their parent's speakers have none assigned of their own, so use the parent's ID.
