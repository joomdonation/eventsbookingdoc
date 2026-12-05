---
title: 'Registrant List'
media_order: registrants_list.png

routes:
    default: "/frontend-items/attendee-lists/registrants-list"
    aliases:
        - "/plugins/registrants-list"
taxonomy:
    category: [docs]
---

Use **Events Booking - Registrant List** to display who is attending directly on the event details page.

## Set Up

1. Make sure the visitors who should see the list have the **View Registrants List** permission for Events Booking. Only they see it.
2. Go to **System -> Plugins** and enable **Events Booking - Registrant List**.
3. Choose its **Output Position**: **After register buttons** (default) or **Before register buttons**.

![Registrants List](registrants_list.png)

The list includes paid registrations and pending offline payment registrations. Whether group billing and group member records are shown, and which information is displayed, follows your public registrant list settings in Events Booking.

**Check privacy before granting this permission to the public.** Names and any other displayed fields become visible to everyone who has it.

Test the event page while signed out and with a user who should see the list. For people waiting for a place, see [Waiting List](/frontend-items/attendee-lists/waiting-list).
