---
title: 'Prevent Overlap Registration'
visible: true
published: true
routes:
    default: "/features/registration-options/prevent-overlap-registration"
    aliases:
        - "/plugins/prevent-overlap-registration"
taxonomy:
    category: [docs]
---

Use **Events Booking - Prevent Overlap Registration** when one person cannot attend two events at the same time, for example parallel workshops. The plugin applies to all events and has no settings, so enable it only if you want this rule across your site.

Go to **System -> Plugins** and enable **Events Booking - Prevent Overlap Registration**.

## What Is Checked

The new event is compared with other published events for which the person already has a **paid** registration or a **pending offline payment** registration.

- A signed-in user is identified by their user account. Registration is shown as unavailable for overlapping events.
- A guest is identified by the email address entered on the registration form, and is stopped when submitting it.

For group registration, the person completing the billing information is checked, not each group member.

## When Events Overlap

If the new event has an end date, it overlaps another event when that event starts or ends during the new event, or covers the whole of it. If the new event has no end date, it overlaps an event whose start and end date surround its start time. Times which only touch, such as one event ending exactly when the next starts, count as overlapping. Give events end dates so that comparisons are reliable.

| Already registered | New event | Result |
| --- | --- | --- |
| 10:00 - 12:00 | 11:00 - 13:00 | Blocked |
| 10:00 - 12:00 | 09:00 - 13:00 | Blocked |
| 10:00 - 12:00 | 12:00 - 14:00 | Blocked (both include 12:00) |
| 10:00 - 12:00 | 12:15 - 14:00 | Allowed |

All times in this example are on the same day.

## Shopping Cart

With the shopping cart, do not rely on this plugin alone: events placed in the same cart are not compared with each other, and a guest's email is not checked at cart checkout.
