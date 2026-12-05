---
title: 'Assign Checked-in Registrants To User Groups'
visible: true
published: true
media_order: 'checked_in_registrants_user_groups.png,assign-checked-in-registrants.png'
routes:
    default: "/features/users-access/assign-checked-in-registrants-to-user-groups"
    aliases:
        - "/plugins/assign-checked-in-registrants-to-user-groups"
taxonomy:
    category: [docs]
---

Use **Events Booking - Assign Checked In Registrants To User Groups** to give people access based on actual attendance, for example to allow only checked-in attendees to download presentation files.

## Requirements

The registration must be linked to a Joomla user account. Nothing happens for guests or for group members without accounts. You also need a way to check registrants in, such as registrants management or ticket QR code scanning.

## Set Up

1. Go to **System -> Plugins** and open **Events Booking - Assign Checked In Registrants To User Groups**.
2. Optionally select **Default User Groups**. These are used for every event which has no groups of its own.
3. Enable the plugin and save.
4. To use different groups for an event, edit it, open the **Checked In Registrants Settings** tab, and select **Assign to Joomla Groups**. These replace the default groups for that event.

![assign-checked-in-registrants](assign-checked-in-registrants.png "assign-checked-in-registrants")
![checked_in_registrants_user_groups](checked_in_registrants_user_groups.png "checked_in_registrants_user_groups")

**Show On Frontend** (default **No**) adds the tab to the frontend event submission form.

## When Groups Are Assigned

The groups are added to the account of the checked-in registration record when it is checked in. Checking out, cancelling, or deleting a registration does not remove them.

When you check in registrants manually, check their payment status first if the groups give access to paid material.

Check in a test registration which belongs to a user account, then verify that account's groups.
