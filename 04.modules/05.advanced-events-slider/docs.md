---
title: 'Advanced Events Slider'
media_order: advanced_events_slider.png
visible: true
published: true
---

Use **Events Booking - Advanced Events Slider** to highlight events in a slider, for example on a homepage. Follow [Publish a Module](/modules#publish-a-module), start with a small number of events and unrestricted filters, and then narrow the selection.
![Advanced Events Slider](advanced_events_slider.png "advanced_events_slider")
  
The module has the following parameters.

### Standard Parameters

1. **Display Event Type**: Choose **Upcoming Events**, **Past Events**, or **All**.
2. **Show Short Description**: Choose whether to show each event’s short description.
3. **Only Show Featured Events**: Set to Yes to show only events marked as Featured.
4. **Categories**: Select which categories to include. Leave this setting blank to include all categories.
5. **Locations**: Select which locations to include. Leave this setting blank to include all locations.
6. **Exclude Categories**: If you want to exclude events from certain categories from being displayed, select these categories in this parameter.
7. **Speakers**: Select speakers to display only events with those speakers.
8. **Show Children Events**: Choose whether to show recurring child events in the module.
9. **Created By**: If you select a user in this parameter, only events created by this user will be displayed.
10. **Duration Filter**: Select the duration which you want to display events from (Today, Tomorrow....).
11. **Number Events**: Enter how many events to display. The default is 6.
12. **Order By**: Start with **Event Date** for a chronological list. Check the displayed order after changing this option.
13. **Order Direction**: Review **ASC** or **DESC** alongside the selected order field and display type, then check the result with known events.
14. **Fallback Menu Item**: Select a fallback menu context for event links, or leave **Use Default**. See [Links and Layouts](/modules#links-and-layouts).

When **Display Event Type** is **All**, also review **Hide Past Events**. Combining several filters narrows the same event list, so add them one at a time if expected events disappear.

## Display Options

Use **Event Item Layout**, **Thumbnail Width**, **Show Category**, and **Show Register Buttons** to choose the card presentation. **Short Description Limit (characters)** can shorten descriptions; **0** leaves them unlimited. Category and event date colors can be customized, or category colors can come from the category settings.

## Slider Settings
1. **Theme**: Choose the theme you want to use for the slider.
2. **Arrows**: Choose whether to show navigation arrows.
3. **Pagination**: Choose whether to show pagination controls.
4. **Number Items**: Set how many slides are visible at once.
5. **Auto Play**: Choose whether the slider advances automatically.
6. **Speed**: Set the slide transition duration. Keep the default initially and check the animation after changing it.
7. **Gap**: Set the space between slides using a CSS value such as 1em.

**Auto Play Interval (Milliseconds)** controls the pause between automatic slide changes. For example, **5000** is five seconds. It is separate from the transition **Speed**.

<a id="reponsive-paramers"></a>

## Responsive Parameters

Set how many event slides are visible at different viewport widths.

- **Number Items Extra Small Viewport (less than 576px)**: Set how many slides to show on portrait phones.
- **Number Items Small Viewport (less than 768px)**: Set how many slides to show on landscape phones.
- **Number Items Medium Viewport (less than 992px)**: Set how many slides to show on tablets.
- **Number Items Large Viewport (less than 1200px)**: Set how many slides to show on desktops.

Check the slider at phone and desktop widths, including navigation arrows, pagination and event links. The responsive item counts change the number of visible slides; **Number Events** controls how many events are loaded. If a registration button is unavailable, check the event's registration conditions rather than the slider settings alone.

