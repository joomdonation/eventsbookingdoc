---
title: 'Auto Registration'
media_order: 'auto-registration-settings.png,auto-register-plugin-settings.png'
visible: true
routes:
    default: "/features/registration-options/auto-registration"
    aliases:
        - "/plugins/auto-registration"
taxonomy:
    category: [docs]
---

Use **Events Booking - Auto Register** to register someone for further events when they register for one event. For example, registering for a full course can automatically register the person for each lesson.

## Set Up

1. Go to **System -> Plugins** and enable **Events Booking - Auto Register**.
2. Add or edit the main event and open the **Auto Registration** tab.
3. Use either or both settings:
   - **Auto Register Event IDs:** IDs of the target events, separated by commas.
   - **Auto Register To All Children Events:** **Yes** includes all child events, created by recurring events or [Additional Dates](/basic-setup/events/additional-dates).
4. Save.

![auto-registration-settings](auto-registration-settings.png "auto-registration-settings")

## Plugin Parameters

| Setting | Default | Purpose |
| --- | --- | --- |
| **Check Accept Registration** | Yes | Skip target events which do not currently accept registrations. **No** registers into them anyway, including events which are full or have registration disabled. |
| **Disable registration for main event if one of auto-register events is full** | No | **Yes** closes the main event when a target event cannot accept registration. |
| **Send Notification Email** | No | Send the registration emails for each automatic registration. |
| **Show On Frontend** | No | Show the tab on the frontend event submission form. |

![auto-register-plugin-settings](auto-register-plugin-settings.png "auto-register-plugin-settings")

## What Happens

- Non-offline registrations are copied to the target events when they are paid.
- Offline payment registrations are copied **when submitted**. Marking the original registration as paid later does not update the copies, so manage their status separately. Waiting list registrations are also stored as offline registrations; test a waiting list case if your main event uses one.
- Each new registration copies the registrant's details and custom field answers, with **no charge**.
- For a group registration, the group members are copied too.
- Cancelling the original registration does not cancel the copies.
- If a target event has its own auto registration settings, they also apply.
- With the shopping cart, test carefully: do not assume the settings of every event in the cart are processed.

Register with a test account and check registrants management for each target event.
