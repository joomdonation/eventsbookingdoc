---
title: 'Cancel Registrations'
published: true
media_order: registrants-cancel-registration.png
routes:
    default: "/registrants-management/cancel-registrations"
taxonomy:
    category: [docs]
---

You can cancel registrations in either of these ways.

- Edit the registration, change **Status** to **Cancelled**, and save.
- On the Registrants Management screen, select the checkboxes of the registrations and click **Actions -> Cancel Registrations** in the toolbar.

![registrants-cancel-registration](registrants-cancel-registration.png "registrants-cancel-registration")

## Group and Waiting List Registrations

- Cancelling a group billing record also cancels all members of the group.
- **Cancel Registrations** does not cancel a single group member. Cancel the whole group, or [remove the member](/registrants-management/add-edit-registrants) from the group.
- A waiting list entry cancelled with **Cancel Registrations** gets the **Waiting List Cancelled** status.
- Records which are already cancelled are ignored.

## What Happens When You Cancel a Registration

1. The registrant receives the [Admin Cancel Registration Email](/email-tags/admin-cancel-registration-email). Leave its subject empty if you do not want to send it.
2. If the waiting list feature is enabled and a place is available, registrants on the waiting list receive the [Notify Waiting List Email](/email-tags/notify-waiting-list). Leave its subject empty to disable it.
3. If you use the [Move Registrants](/features/registration-options/move-registrants) plugin, it can automatically move registrants from the waiting list and make them active registrants.

Cancelling a registration does not return any money. See [Refund Registration](/registrants-management/refund-registration).
