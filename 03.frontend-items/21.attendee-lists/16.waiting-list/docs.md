---
title: 'Waiting List'
media_order: registrants_list.png

routes:
    default: "/frontend-items/attendee-lists/waiting-list"
    aliases:
        - "/plugins/waiting-list"
taxonomy:
    category: [docs]
---

Use **Events Booking - Waiting List** to display the people on an event's waiting list on the event details page. This plugin only displays the list; to let people join it, set up the [waiting list feature](/features/registration-options/waiting-list).

## Requirements

- The waiting list is enabled for the event (or globally, when the event uses the default setting).
- The viewer has the **View Registrants List** permission for Events Booking.

## Set Up

Go to **System -> Plugins**, enable **Events Booking - Waiting List**, and choose its **Output Position**: **After register buttons** (default) or **Before register buttons**.

![Registrants List](registrants_list.png)

Entries appear in the order people joined. Remember that their details become visible to everyone with the permission above.

To move people into free places automatically, see [Move Registrants](/features/registration-options/move-registrants).
