---
title: 'Event Dependencies'

media_order: event-dependencies.png
routes:
    default: "/features/registration-options/event-dependencies"
    aliases:
        - "/plugins/event-dependencies"
taxonomy:
    category: [docs]
---

Use **Events Booking - Event Dependencies** when people must register for another event first, for example a basic course before the advanced course.

## Set Up

1. Go to **System -> Plugins** and enable **Events Booking - Event Dependencies**.
2. Edit the event which has the requirement (the advanced course) and open the **Dependency Events** tab.
3. Complete these fields and save:
   - **Dependency Event IDs (comma separated):** IDs of the required events, for example `10,11`.
   - **Dependency Type:** **All Events** (default) requires all of them; **One Of The Events** requires at least one.

![event-dependencies](event-dependencies.png "event-dependencies")

The plugin setting **Show On Frontend** (default **No**) adds the tab to the frontend event submission form.

## What Is Checked

The user must be **signed in**. Guests cannot register for an event with dependencies. The requirement is met by a **paid** registration, or a **pending offline payment** registration, linked to the user's account. Attendance and check-in are not required. With the shopping cart, required events already in the cart also count.

Example with dependency IDs `10,11`:

| User's registrations | All Events | One Of The Events |
| --- | --- | --- |
| None, or guest | Blocked | Blocked |
| Event 10 only | Blocked | Allowed |
| Events 10 and 11 | Allowed | Allowed |

A registration made as a guest does not count unless it has been linked to the user's account.

Test with a user who meets the requirement and one who does not.
