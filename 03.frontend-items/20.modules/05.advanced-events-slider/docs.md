---
title: 'Advanced Events Slider'
media_order: advanced_events_slider.png
visible: true
published: true
routes:
    default: "/modules/advanced-events-slider"
taxonomy:
    category: [docs]
---

The **Events Booking - Advanced Events Slider** module displays events as slides, for example featured events on your homepage. See [Create a Module](/modules#create-module) to add it to your site.

![Advanced Events Slider](advanced_events_slider.png "advanced_events_slider")

Select the **Default** or **Grid** layout with **Layout** on the **Advanced** tab. **Grid** displays each slide as an event card.

## Choose Which Events Are Shown

| Setting | Purpose |
| --- | --- |
| **Display Event Type** | **Upcoming Events** (default), **Past Events**, or **All**. |
| **Hide Past Events** | Shown for **All**. Set to **Yes** to leave out past events. With **No**, the global **Hide Past Events** setting in Configuration still applies. |
| **Categories** / **Exclude Categories** | Show or hide events of the selected categories. Subcategories are not included automatically, so select them too. |
| **Locations** | Show only events at the selected locations. |
| **Speakers** / **Created By** | Show only events with the selected speakers, or created by one user. |
| **Duration Filter** | **All Dates**, **Today**, **Tomorrow**, **This Week**, **Next Week**, **This Month**, or **Next Month**. |
| **Show Children Events** | Include the child events of [recurring events](/basic-setup/events/recurring-events). The default is **Yes**. |
| **Only Show Featured Events** | Show featured events only. |
| **Order By** / **Order Direction** | Order by **Event Date**, **Event Title**, or **Ordering**. For upcoming events, the default of **Event Date** and **ASC** shows the soonest event first. |
| **Number Events** | The total number of slides. The default is 6. |
| **Fallback Menu Item** | Used for links to events. See [Shared Settings](/modules#common-settings). |

The module is not displayed if no event matches.

## Display Options

| Setting | Layouts | Purpose |
| --- | --- | --- |
| **Thumbnail Width** | Default | **Full Width**, or **Auto (Original Size)**. |
| **Show Short Description** | Both | Show the short description. |
| **Short Description Limit (characters)** | Both | Shorten the description. 0 shows it in full. Useful to keep slides at a similar height. |
| **Event Item Layout** | Grid | Style of the event card. |
| **Show Category** | Grid | Show the main category on the event image. |
| **Category Background Color** / **Category Text Color** | Grid | Colors of the category label. |
| **Use Background Color From Category** / **Use Text Color From Category** | Grid | Use the colors set in each category instead. |
| **Event Datetime Color** | Grid | Color of the date and time. |
| **Show Register Buttons** | Grid | Show registration buttons. The default is **Yes**. |

## Slider Settings

| Setting | Purpose |
| --- | --- |
| **Theme** | **Default**, **Sea Green**, or **Skye Blue**. |
| **Arrows** / **Pagination** | Show the navigation arrows, and the dots below the slider. |
| **Number Items** | Slides visible at once. The default is 3. |
| **Auto Play** | Advance the slides automatically. The default is **Yes**. |
| **Auto Play Interval (Milliseconds)** | Time between slides. The default is 5000, which is five seconds. |
| **Speed** | Duration of the slide transition in milliseconds. The default is 300. A larger number gives a slower transition. |
| **Gap** | Space between slides, as a CSS value such as `1em`. |
| **Pre Text** / **Post Text** | Text above and below the slider. |

## Responsive Settings

Set how many slides are visible on smaller screens. With the value 0, the setting of the next larger screen size applies, and finally **Number Items**.

| Setting | Screen width | Suggested value |
| --- | --- | --- |
| **Number Items Extra Small Viewport** | Less than 576px (portrait phones) | 1 |
| **Number Items Small Viewport** | Less than 768px (landscape phones) | 2 |
| **Number Items Medium Viewport** | Less than 992px (tablets) | 2 |
| **Number Items Large Viewport** | Less than 1200px (small desktops) | 3 |
