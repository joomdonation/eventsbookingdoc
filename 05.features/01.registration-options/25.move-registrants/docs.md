---
title: 'Move Registrants'

media_order: 'enable-move-registrants.png,move_registrants.png'
routes:
    default: "/features/registration-options/move-registrants"
    aliases:
        - "/plugins/move-registrants"
taxonomy:
    category: [docs]
---

Use **Events Booking - Move Registrants** to fill places automatically from the [waiting list](/features/registration-options/waiting-list) when someone cancels.

## Requirements

The event has a limited **capacity** and the waiting list is enabled. Waiting list entries appear in registrants management with the **Waiting List** status.

## Set Up

1. Go to **System -> Plugins**, open **Events Booking - Move Registrants**, review the parameters below, and enable it.
2. Add or edit an event and open the **Move Registrants Settings** tab. **Enable Move Registrants** is **Yes** by default, so set it to **No** on events which should be handled manually.

![enable-move-registrants](enable-move-registrants.png "enable-move-registrants")

## Plugin Parameters

- **Move Registrant Status:** status given to a moved registration: **Paid** (default) or **Pending**.
- **Allow Moving After Event Started:** default **Yes**. Set to **No** to stop moving once the event has started.
- **Show On Frontend:** default **No**. Show the event tab on the frontend event submission form.

![move_registrants](move_registrants.png "move_registrants")

**No payment is collected when someone is moved.** With the default **Paid** status, a registration for a paid event is marked paid without payment. Choose **Pending** for paid events, and test what your other plugins do: moving a registration, even as **Pending**, can trigger actions normally reserved for paid registrations.

## What Happens

- Moving happens when a paid or pending offline registration is cancelled and the event then has free places. Deleting a record does not trigger it.
- Waiting list entries are processed from the oldest. A group is moved only if the whole group fits; otherwise a later, smaller entry can be moved.
- The moved person receives the registration emails.

Fill a test event, join the waiting list with another test registration, cancel the first, and check the second record's status.
