---
title: 'Additional Event Managers'
published: true
media_order: additional-event-managers.png
routes:
    default: "/frontend-management/additional-event-managers"
    aliases:
        - "/plugins/additional-event-managers"
taxonomy:
    category: [docs]
---

When Events Booking limits frontend registrant management to the event owner, use **Events Booking - Additional Event Managers** to let other users work with the registrants of particular events.

## Requirements

- **Only Show Registrants Of Events Owner** is set to **Yes** under **Events Booking -> Configuration -> General**. If it is **No**, users with registrant management permission are not limited to their own events, so adding managers makes no difference.
- Each additional manager has the **Front-end Registrants Management** permission for Events Booking.

## Add Managers

1. Go to **System -> Plugins** and enable **Events Booking - Additional Event Managers**.
2. In the administrator area, add or edit an event and open the **Additional Event Managers** tab.
3. Add a row for each manager, select the user, and save the event.

![additional-event-managers](additional-event-managers.png "additional-event-managers")

The listed users can see the registrants of that event together with those of events they own. Adding someone here does not make them the event owner and does not give them permission to edit the event. Some actions on an individual registration record, and registrant export for the event, still depend on event ownership or wider permissions.

The tab is available in the administrator area only. Sign in as one of the additional managers and test each action they need. Child events have their own manager lists, so check them separately.
